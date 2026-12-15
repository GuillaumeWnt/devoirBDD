"""Application CLI autonome — Exploration Spatiale & Planétologie (PostgreSQL 3NF).

Un seul fichier Python minimaliste qui :
  1. Crée la base PostgreSQL si absente et initialise les 8 tables, 6 index et 279 missions
     directement depuis le SQL embarqué ci-dessous (aucun fichier externe requis).
  2. Propose : Auth MD5 & profils, CRUD vérifié, 3 états SQL, Graphe/Dijkstra,
     démo Transactions/ACID et audit/benchmark Index + EXPLAIN ANALYZE.

Lancement :
  uv run python app.py        # Méthode moderne (uv)
  python app.py               # Méthode classique (venv + pip install -r requirements.txt)
"""

import getpass
import heapq
import re
import sys
from typing import Any

import psycopg
from psycopg import sql

# ====================================================================
# 1. CONFIGURATION POSTGRESQL (à adapter selon votre poste local)
# ====================================================================

DB_CONFIG: dict[str, Any] = {
    "host": "localhost",
    "port": 5432,
    "dbname": "exploration_spatiale",
    "user": "postgres",
    "password": "EcranVoiture",  # Mot de passe pédagogique local (à sécuriser en production)
}

Conn = psycopg.Connection[tuple[Any, ...]]


def configurer_utf8() -> None:
    """Force l'encodage UTF-8 sur la console Windows."""
    for flux in (sys.stdout, sys.stderr):
        if hasattr(flux, "reconfigure"):
            flux.reconfigure(encoding="utf-8", errors="replace")


def connecter(dbname: str | None = None, autocommit: bool = False) -> Conn:
    """Ouvre une connexion PostgreSQL à partir de DB_CONFIG."""
    return psycopg.connect(
        host=str(DB_CONFIG["host"]),
        port=int(DB_CONFIG["port"]),
        dbname=dbname or str(DB_CONFIG["dbname"]),
        user=str(DB_CONFIG["user"]),
        password=str(DB_CONFIG["password"]),
        autocommit=autocommit,
    )


def assurer_base_existe() -> None:
    """Crée la base de données PostgreSQL si elle n'existe pas encore."""
    nom_base = str(DB_CONFIG["dbname"])
    with connecter(dbname="postgres", autocommit=True) as conn, conn.cursor() as cur:
        cur.execute("SELECT 1 FROM pg_database WHERE datname = %s;", (nom_base,))
        if cur.fetchone() is None:
            cur.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(nom_base)))
            print(f"[INIT] Base PostgreSQL '{nom_base}' créée.")


def initialiser_bdd(conn: Conn, forcer: bool = False) -> None:
    """Crée les 8 tables, les 6 index et insère les données embarquées (transaction ACID)."""
    with conn.cursor() as cur:
        cur.execute("SELECT to_regclass('public.profil');")
        row = cur.fetchone()
        deja_prete = row is not None and row[0] is not None

    if deja_prete and not forcer:
        rep = input("Base déjà initialisée. Réinitialiser schéma + données ? (o/N) : ").strip().lower()
        if rep != "o":
            return

    conn.rollback()
    with conn.transaction(), conn.cursor() as cur:
        cur.execute(SQL_SCHEMA)
        cur.execute(SQL_SEED)
    print("[INIT] Schéma (8 tables + 6 index) et données (15 astres, 279 missions) initialisés.")


# ====================================================================
# 2. OUTILS CLI MINIMALISTES
# ====================================================================


def saisir_texte(invite: str, optionnel: bool = False) -> str | None:
    while True:
        val = input(invite).strip()
        if val:
            return val
        if optionnel:
            return None
        print("[!] Valeur obligatoire.")


def saisir_nombre(invite: str, flottant: bool = False, optionnel: bool = False) -> Any:
    while True:
        brut = input(invite).strip().replace(",", ".")
        if not brut and optionnel:
            return None
        try:
            val = float(brut) if flottant else int(brut)
            if flottant and val <= 0:
                print("[!] La valeur doit être > 0.")
                continue
            return val
        except ValueError:
            print("[!] Nombre invalide.")


def afficher_resultat(conn: Conn, titre: str, query: str, params: tuple[Any, ...] = ()) -> list[tuple[Any, ...]]:
    """Exécute un SELECT et affiche un tableau lisible en console."""
    with conn.cursor() as cur:
        cur.execute(query, params)
        rows = cur.fetchall()
        entetes = [col.name for col in (cur.description or [])]

    print(f"\n=== {titre} ===")
    if not rows:
        print("  (Aucun résultat)")
        return []

    textes = [[("NULL" if v is None else str(v)) for v in row] for row in rows]
    largeurs = [max(len(h), *(len(r[i]) for r in textes)) for i, h in enumerate(entetes)]
    ligne_h = " | ".join(h.ljust(largeurs[i]) for i, h in enumerate(entetes))
    print(ligne_h)
    print("-" * len(ligne_h))
    for r in textes:
        print(" | ".join(r[i].ljust(largeurs[i]) for i in range(len(entetes))))
    print(f"({len(rows)} ligne(s))")
    return rows


def a_droit(user: dict[str, Any], cle: str) -> bool:
    if user[cle]:
        return True
    print(f"[ACCÈS REFUSÉ] Action interdite pour le profil '{user['profil']}'.")
    return False


# ====================================================================
# 3. AUTHENTIFICATION & GESTION DES COMPTES (MD5)
# ====================================================================


def saisir_mdp(invite: str) -> str:
    """Masque la saisie du mot de passe en terminal interactif."""
    return (getpass.getpass(invite) if sys.stdin.isatty() else input(invite)).strip()


def lister_utilisateurs(conn: Conn) -> None:
    afficher_resultat(
        conn,
        "COMPTES UTILISATEURS (EMPREINTES MD5)",
        """
        SELECT u.id_utilisateur AS id, u.username, u.nom_complet, p.nom_profil AS profil,
               LEFT(u.password_hash, 12) || '...' AS hash_md5
        FROM utilisateur u
        INNER JOIN profil p ON u.id_profil = p.id_profil
        ORDER BY u.id_utilisateur;
        """,
    )


def authentifier(conn: Conn) -> dict[str, Any] | None:
    print("\n=== CONNEXION (démo : tlenfant/password | admin/admin123 | s.curie/science123 | invite/invite123) ===")
    query = """
        SELECT u.id_utilisateur, u.username, u.nom_complet, p.nom_profil, p.peut_ecrire, p.peut_supprimer
        FROM utilisateur u
        INNER JOIN profil p ON u.id_profil = p.id_profil
        WHERE u.username = %s AND u.password_hash = md5(%s);
    """
    for essai in range(1, 4):
        username = input("Utilisateur (vide pour retour) : ").strip()
        if not username:
            return None
        mdp = saisir_mdp("Mot de passe : ")
        with conn.cursor() as cur:
            cur.execute(query, (username, mdp))
            row = cur.fetchone()
        if row:
            user = {
                "id": int(row[0]),
                "username": str(row[1]),
                "nom": str(row[2]),
                "profil": str(row[3]),
                "ecrire": bool(row[4]),
                "supprimer": bool(row[5]),
            }
            print(f"[OK] Connecté : {user['nom']} ({user['profil'].upper()})")
            return user
        print(f"[ERREUR] Identifiants invalides ({essai}/3).")
    return None


def creer_compte(conn: Conn) -> None:
    """Crée un nouvel utilisateur avec son profil et son mot de passe haché en MD5."""
    afficher_resultat(
        conn,
        "PROFILS DISPONIBLES",
        "SELECT id_profil AS id, nom_profil, peut_ecrire, peut_supprimer, description FROM profil ORDER BY id_profil;",
    )
    username = saisir_texte("Nouvel identifiant (username) : ")
    nom = saisir_texte("Nom complet : ")
    mdp = saisir_mdp("Mot de passe (sera haché par md5) : ")
    if not mdp:
        print("[!] Le mot de passe ne peut pas être vide.")
        return
    id_profil = saisir_nombre("ID du profil attribué (1=admin, 2=scientifique, 3=observateur) : ")
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO utilisateur (username, nom_complet, password_hash, id_profil) "
                "VALUES (%s, %s, md5(%s), %s) RETURNING id_utilisateur, password_hash;",
                (username, nom, mdp, id_profil),
            )
            row = cur.fetchone()
        conn.commit()
        if row:
            print(f"[OK] Compte '{username}' (#{row[0]}) créé (hash MD5 : {row[1]}).")
    except psycopg.Error as err:
        conn.rollback()
        print(f"[ERREUR SQL] {err}")


def supprimer_compte(conn: Conn, user_connecte: dict[str, Any] | None = None) -> None:
    """Supprime un compte : mot de passe du compte requis, sauf pour un administrateur."""
    lister_utilisateurs(conn)
    cible = saisir_texte("Username du compte à supprimer : ")
    if not cible:
        return
    if user_connecte and cible == user_connecte["username"]:
        print("[!] Impossible de supprimer le compte actuellement connecté.")
        return

    try:
        # Cas 1 : déjà connecté en administrateur -> suppression sans mot de passe du compte ciblé
        if user_connecte and user_connecte["supprimer"]:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM utilisateur WHERE username = %s RETURNING id_utilisateur, username;", (cible,))
                suppr = cur.fetchone()
            conn.commit()
        else:
            # Cas 2 : au démarrage ou profil non-admin -> mot de passe du compte OU authentification admin
            mode = input(
                "Validation : 1=Mot de passe du compte à supprimer | 2=Admin (sans mot de passe du compte) : "
            ).strip()
            if mode == "1":
                mdp_cible = saisir_mdp(f"Mot de passe du compte '{cible}' : ")
                with conn.cursor() as cur:
                    cur.execute(
                        "DELETE FROM utilisateur WHERE username = %s AND password_hash = md5(%s) "
                        "RETURNING id_utilisateur, username;",
                        (cible, mdp_cible),
                    )
                    suppr = cur.fetchone()
                conn.commit()
            elif mode == "2":
                admin_user = saisir_texte("Identifiant administrateur : ")
                admin_mdp = saisir_mdp("Mot de passe administrateur : ")
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        SELECT u.username
                        FROM utilisateur u
                        INNER JOIN profil p ON u.id_profil = p.id_profil
                        WHERE u.username = %s AND u.password_hash = md5(%s) AND p.peut_supprimer = TRUE;
                        """,
                        (admin_user, admin_mdp),
                    )
                    if cur.fetchone() is None:
                        print("[ACCÈS REFUSÉ] Identifiants administrateur invalides.")
                        return
                    if cible == admin_user:
                        print("[!] Un administrateur ne peut pas s'auto-supprimer via le mode admin.")
                        return
                    cur.execute(
                        "DELETE FROM utilisateur WHERE username = %s RETURNING id_utilisateur, username;",
                        (cible,),
                    )
                    suppr = cur.fetchone()
                conn.commit()
            else:
                print("[!] Opération annulée.")
                return

        if suppr:
            print(f"[DELETE] Compte '{suppr[1]}' (#{suppr[0]}) supprimé (missions associées -> responsable NULL).")
        else:
            print("[ERREUR] Compte introuvable ou mot de passe incorrect.")
    except psycopg.Error as err:
        conn.rollback()
        print(f"[ERREUR SQL] {err}")


def menu_accueil(conn: Conn) -> dict[str, Any] | None:
    """Écran de démarrage : connexion, création ou suppression de comptes."""
    while True:
        print(
            "\n=== ACCUEIL — EXPLORATION SPATIALE ===\n"
            " 1. Se connecter (tlenfant/password | s.curie/science123 | invite/invite123)\n"
            " 2. Créer un nouveau compte (choix du profil)\n"
            " 3. Supprimer un compte (mot de passe du compte, ou admin sans mot de passe)\n"
            " 4. Voir les comptes existants\n"
            " 0. Quitter"
        )
        choix = input("Choix : ").strip()
        if choix == "0":
            return None
        if choix == "1":
            user = authentifier(conn)
            if user:
                return user
        elif choix == "2":
            creer_compte(conn)
        elif choix == "3":
            supprimer_compte(conn)
        elif choix == "4":
            lister_utilisateurs(conn)
        else:
            print("[!] Choix invalide (0 à 4).")


def gerer_utilisateurs(conn: Conn, user: dict[str, Any]) -> None:
    lister_utilisateurs(conn)
    choix = input("\nAction : 1=Créer un compte | 2=Supprimer un compte | Entrée=Retour : ").strip()
    if choix == "1":
        creer_compte(conn)
    elif choix == "2":
        supprimer_compte(conn, user_connecte=user)


# ====================================================================
# 4. CRUD MINIMALISTE (INSERT, UPDATE AVANT/APRÈS, DELETE VÉRIFIÉ)
# ====================================================================


def lister_corps(conn: Conn) -> None:
    afficher_resultat(
        conn,
        "CORPS CÉLESTES (15)",
        "SELECT id_corps AS id, nom, type_corps, distance_soleil_ua AS dist_ua FROM corps_celeste ORDER BY id_corps;",
    )


def lister_missions(conn: Conn) -> None:
    filtre = input("Filtrer les missions (mot-clé ou vide = 15 dernières ajoutées) : ").strip()
    if filtre:
        motif = f"%{filtre}%"
        afficher_resultat(
            conn,
            f"MISSIONS FILTRÉES ('{filtre}')",
            """
            SELECT m.id_mission AS id, m.nom_mission, m.date_lancement, m.pays_operateur,
                   m.type_mission, COALESCE(c.nom, '-') AS cible
            FROM mission m LEFT JOIN corps_celeste c ON m.id_corps = c.id_corps
            WHERE m.nom_mission ILIKE %s OR m.pays_operateur ILIKE %s OR COALESCE(c.nom, '') ILIKE %s
            ORDER BY m.id_mission DESC LIMIT 20;
            """,
            (motif, motif, motif),
        )
    else:
        afficher_resultat(
            conn,
            "15 DERNIÈRES MISSIONS ENREGISTRÉES (PAR ID DÉCROISSANT)",
            """
            SELECT m.id_mission AS id, m.nom_mission, m.date_lancement, m.pays_operateur,
                   m.type_mission, COALESCE(c.nom, '-') AS cible
            FROM mission m LEFT JOIN corps_celeste c ON m.id_corps = c.id_corps
            ORDER BY m.id_mission DESC LIMIT 15;
            """,
        )


def inserer_mission(conn: Conn, user: dict[str, Any]) -> None:
    if not a_droit(user, "ecrire"):
        return
    lister_corps(conn)
    nom = saisir_texte("Nom mission : ")
    date_l = saisir_texte("Date lancement AAAA-MM-JJ (optionnel, ex. 2026-12-07) : ", optionnel=True)
    pays = saisir_texte("Pays / agence : ")
    type_m = saisir_texte("Type mission (ex. Lunar Orbiter) : ")
    lanceur = saisir_texte("Lanceur (optionnel) : ", optionnel=True)
    masse = saisir_nombre("Masse kg (optionnel) : ", flottant=True, optionnel=True)
    id_corps = saisir_nombre("ID corps cible (optionnel, voir liste ci-dessus) : ", optionnel=True)
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO mission (
                    nom_mission, date_lancement, pays_operateur, type_mission,
                    lanceur, masse_kg, id_corps, id_responsable
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s) RETURNING id_mission;
                """,
                (nom, date_l, pays, type_m, lanceur, masse, id_corps, user["id"]),
            )
            row = cur.fetchone()
        conn.commit()
        if row:
            print(f"\n[INSERT OK] Mission '{nom}' enregistrée avec l'ID #{row[0]}.")
            afficher_resultat(
                conn,
                "PREUVE D'ENREGISTREMENT (visible via option 16)",
                """
                SELECT m.id_mission AS id, m.nom_mission, m.date_lancement, m.pays_operateur,
                       m.type_mission, COALESCE(c.nom, '-') AS cible
                FROM mission m LEFT JOIN corps_celeste c ON m.id_corps = c.id_corps
                WHERE m.id_mission = %s;
                """,
                (row[0],),
            )
    except psycopg.Error as err:
        conn.rollback()
        print(f"[ERREUR SQL] Insertion annulée : {err}")


def inserer_echantillon(conn: Conn, user: dict[str, Any]) -> None:
    if not a_droit(user, "ecrire"):
        return
    lister_missions(conn)
    code = saisir_texte("Code tube unique (ex. CHG-05-OCE) : ")
    roche = saisir_texte("Type de roche : ")
    masse = saisir_nombre("Masse en grammes (> 0) : ", flottant=True)
    id_mission = saisir_nombre("ID mission (relation 1:1) : ")
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO echantillon (code_tube, type_roche, masse_grammes, id_mission)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (id_mission) DO UPDATE
                    SET code_tube = EXCLUDED.code_tube,
                        type_roche = EXCLUDED.type_roche,
                        masse_grammes = EXCLUDED.masse_grammes
                RETURNING id_echantillon;
                """,
                (code, roche, masse, id_mission),
            )
            row = cur.fetchone()
        conn.commit()
        if row:
            print(f"[UPSERT 1:1] Échantillon #{row[0]} ('{code}') enregistré pour mission #{id_mission}.")
    except psycopg.Error as err:
        conn.rollback()
        print(f"[ERREUR SQL] {err}")


def inserer_trajectoire(conn: Conn, user: dict[str, Any]) -> None:
    if not a_droit(user, "ecrire"):
        return
    lister_corps(conn)
    dep = saisir_nombre("ID départ : ")
    arr = saisir_nombre("ID arrivée : ")
    dv = saisir_nombre("Delta-v en m/s (> 0) : ", flottant=True)
    jours = saisir_nombre("Durée en jours (> 0) : ", flottant=True)
    transfert = saisir_texte("Type de transfert : ")
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO trajectoire_orbitale (id_corps_depart, id_corps_arrivee, delta_v_ms, duree_jours, type_transfert)
                VALUES (%s, %s, %s, %s, %s) RETURNING id_trajectoire;
                """,
                (dep, arr, dv, jours, transfert),
            )
            row = cur.fetchone()
        conn.commit()
        if row:
            print(f"[INSERT] Trajectoire #{row[0]} créée.")
    except psycopg.Error as err:
        conn.rollback()
        print(f"[ERREUR SQL] {err}")


def modifier_enregistrement(conn: Conn, user: dict[str, Any]) -> None:
    if not a_droit(user, "ecrire"):
        return
    choix = input("Modifier : 1=Mission | 2=Échantillon : ").strip()
    try:
        if choix == "1":
            lister_missions(conn)
            id_m = saisir_nombre("ID mission : ")
            nouveau_type = saisir_texte("Nouveau type de mission : ")
            nouveau_lanceur = saisir_texte("Nouveau lanceur (vide = inchangé) : ", optionnel=True)
            with conn.cursor() as cur:
                cur.execute("SELECT nom_mission, type_mission, lanceur FROM mission WHERE id_mission = %s;", (id_m,))
                avant = cur.fetchone()
                if not avant:
                    print("[!] Mission introuvable.")
                    return
                cur.execute(
                    "UPDATE mission SET type_mission = %s, lanceur = COALESCE(%s, lanceur) "
                    "WHERE id_mission = %s RETURNING nom_mission, type_mission, lanceur;",
                    (nouveau_type, nouveau_lanceur, id_m),
                )
                apres = cur.fetchone()
            conn.commit()
            print(f"[UPDATE] Avant : {avant}\n[UPDATE] Après : {apres}")
        elif choix == "2":
            afficher_resultat(
                conn,
                "ÉCHANTILLONS",
                "SELECT id_echantillon AS id, code_tube, type_roche, masse_grammes FROM echantillon ORDER BY id_echantillon;",
            )
            id_e = saisir_nombre("ID échantillon : ")
            roche = saisir_texte("Nouveau type de roche : ")
            masse = saisir_nombre("Nouvelle masse (g) : ", flottant=True)
            with conn.cursor() as cur:
                cur.execute("SELECT code_tube, type_roche, masse_grammes FROM echantillon WHERE id_echantillon = %s;", (id_e,))
                avant = cur.fetchone()
                if not avant:
                    print("[!] Échantillon introuvable.")
                    return
                cur.execute(
                    "UPDATE echantillon SET type_roche = %s, masse_grammes = %s "
                    "WHERE id_echantillon = %s RETURNING code_tube, type_roche, masse_grammes;",
                    (roche, masse, id_e),
                )
                apres = cur.fetchone()
            conn.commit()
            print(f"[UPDATE] Avant : {avant}\n[UPDATE] Après : {apres}")
    except psycopg.Error as err:
        conn.rollback()
        print(f"[ERREUR SQL] {err}")


def supprimer_enregistrement(conn: Conn, user: dict[str, Any]) -> None:
    if not a_droit(user, "supprimer"):
        return
    choix = input("Supprimer : 1=Échantillon | 2=Mission | 3=Trajectoire : ").strip()
    requetes = {
        "1": (
            "DELETE FROM echantillon WHERE id_echantillon = %s RETURNING id_echantillon, code_tube;",
            "SELECT COUNT(*) FROM echantillon WHERE id_echantillon = %s;",
        ),
        "2": (
            "DELETE FROM mission WHERE id_mission = %s RETURNING id_mission, nom_mission;",
            "SELECT COUNT(*) FROM mission WHERE id_mission = %s;",
        ),
        "3": (
            "DELETE FROM trajectoire_orbitale WHERE id_trajectoire = %s RETURNING id_trajectoire, type_transfert;",
            "SELECT COUNT(*) FROM trajectoire_orbitale WHERE id_trajectoire = %s;",
        ),
    }
    if choix not in requetes:
        return
    if choix == "1":
        afficher_resultat(conn, "ÉCHANTILLONS", "SELECT id_echantillon AS id, code_tube, type_roche FROM echantillon ORDER BY 1;")
    elif choix == "2":
        lister_missions(conn)
    else:
        afficher_graphe(conn)

    id_cible = saisir_nombre("ID à supprimer : ")
    q_del, q_verif = requetes[choix]
    try:
        with conn.cursor() as cur:
            cur.execute(q_del, (id_cible,))
            suppr = cur.fetchone()
            if not suppr:
                print("[!] Enregistrement introuvable.")
                return
            conn.commit()
            cur.execute(q_verif, (id_cible,))
            restant = cur.fetchone()
            nb = restant[0] if restant else -1
        print(f"[DELETE] Supprimé : {suppr} | [VÉRIF] Lignes restantes : {nb}")
    except psycopg.Error as err:
        conn.rollback()
        print(f"[ERREUR SQL] {err}")


# ====================================================================
# 5. LES 3 ÉTATS SQL MULTI-TABLES
# ====================================================================


def etat_1(conn: Conn) -> None:
    afficher_resultat(
        conn,
        "ÉTAT 1 (INNER JOIN 5 TABLES) : MISSIONS SUIVIES & INSTRUMENTS",
        """
        SELECT m.nom_mission, m.date_lancement, c.nom AS cible,
               COALESCE(u.nom_complet, 'Non assigné') AS responsable,
               i.nom_instrument, mi.role
        FROM mission m
        INNER JOIN corps_celeste c ON m.id_corps = c.id_corps
        LEFT JOIN utilisateur u ON m.id_responsable = u.id_utilisateur
        INNER JOIN mission_instrument mi ON m.id_mission = mi.id_mission
        INNER JOIN instrument_scientifique i ON mi.id_instrument = i.id_instrument
        WHERE m.echec_lancement = FALSE
        ORDER BY m.date_lancement DESC, m.nom_mission, i.nom_instrument;
        """,
    )


def etat_2(conn: Conn) -> None:
    afficher_resultat(
        conn,
        "ÉTAT 2 (LEFT JOIN) : COUVERTURE DES 15 CORPS CÉLESTES",
        """
        SELECT c.nom AS astre, c.type_corps, c.distance_soleil_ua AS dist_ua,
               COUNT(m.id_mission) AS nb_missions,
               SUM(CASE WHEN m.echec_lancement THEN 1 ELSE 0 END) AS echecs,
               COALESCE(TO_CHAR(MAX(m.date_lancement), 'YYYY-MM-DD'), 'Aucune') AS dernier_tir
        FROM corps_celeste c
        LEFT JOIN mission m ON c.id_corps = m.id_corps
        GROUP BY c.id_corps, c.nom, c.type_corps, c.distance_soleil_ua
        ORDER BY nb_missions DESC, c.distance_soleil_ua ASC NULLS LAST, c.nom;
        """,
    )


def etat_3(conn: Conn) -> None:
    afficher_resultat(
        conn,
        "ÉTAT 3 (GROUP BY + HAVING) : BILAN DES ÉCHANTILLONS PAR ASTRE",
        """
        SELECT c.nom AS astre, COUNT(e.id_echantillon) AS nb_echantillons,
               ROUND(SUM(e.masse_grammes), 2) AS masse_totale_g,
               ROUND(AVG(e.masse_grammes), 2) AS masse_moyenne_g
        FROM corps_celeste c
        INNER JOIN mission m ON c.id_corps = m.id_corps
        INNER JOIN echantillon e ON m.id_mission = e.id_mission
        GROUP BY c.nom
        HAVING COUNT(e.id_echantillon) >= 1
        ORDER BY masse_totale_g DESC;
        """,
    )


# ====================================================================
# 6. GRAPHE ORIENTÉ PONDÉRÉ & DIJKSTRA
# ====================================================================


def afficher_graphe(conn: Conn) -> None:
    afficher_resultat(
        conn,
        "RÉSEAU ORBITAL (GRAPHE ORIENTÉ PONDÉRÉ)",
        """
        SELECT t.id_trajectoire AS id, cd.nom AS depart, ca.nom AS arrivee,
               t.delta_v_ms, t.duree_jours,
               CASE WHEN tr.id_trajectoire IS NOT NULL THEN 'Double sens' ELSE 'Sens unique' END AS sens,
               t.type_transfert
        FROM trajectoire_orbitale t
        INNER JOIN corps_celeste cd ON t.id_corps_depart = cd.id_corps
        INNER JOIN corps_celeste ca ON t.id_corps_arrivee = ca.id_corps
        LEFT JOIN trajectoire_orbitale tr
            ON tr.id_corps_depart = t.id_corps_arrivee AND tr.id_corps_arrivee = t.id_corps_depart
        ORDER BY cd.nom, t.delta_v_ms;
        """,
    )


def dijkstra(
    adjacence: dict[str, list[tuple[str, float, float, str]]],
    depart: str,
    arrivee: str,
    critere: str = "delta_v",
) -> list[tuple[str, str, float, float, str]] | None:
    """Algorithme de Dijkstra : trouve le chemin de coût minimal (delta_v ou duree)."""
    if depart == arrivee:
        return []

    # 1. Initialisation : file de priorité (coût cumulé, sommet) et dictionnaire des distances
    file_priorite: list[tuple[float, str]] = [(0.0, depart)]
    meilleurs_couts: dict[str, float] = {depart: 0.0}
    precedents: dict[str, tuple[str, float, float, str]] = {}

    # 2. Parcours glouton : on extrait toujours le sommet non traité au coût le plus faible
    while file_priorite:
        cout_actuel, sommet = heapq.heappop(file_priorite)
        if cout_actuel > meilleurs_couts.get(sommet, float("inf")):
            continue
        if sommet == arrivee:
            break

        # 3. Relaxation des arêtes sortantes du sommet courant
        for voisin, dv, jours, transfert in adjacence.get(sommet, []):
            poids = dv if critere == "delta_v" else jours
            nouveau_cout = cout_actuel + poids
            if nouveau_cout < meilleurs_couts.get(voisin, float("inf")):
                meilleurs_couts[voisin] = nouveau_cout
                precedents[voisin] = (sommet, dv, jours, transfert)
                heapq.heappush(file_priorite, (nouveau_cout, voisin))

    if arrivee not in precedents:
        return None

    # 4. Reconstruction du chemin optimal en remontant depuis l'arrivée jusqu'au départ
    etapes: list[tuple[str, str, float, float, str]] = []
    courant = arrivee
    while courant != depart:
        prec, dv, jours, transfert = precedents[courant]
        etapes.append((prec, courant, dv, jours, transfert))
        courant = prec
    etapes.reverse()
    return etapes


def itineraire_dijkstra(conn: Conn) -> None:
    """Charge le graphe orbital depuis PostgreSQL puis appelle dijkstra()."""
    with conn.cursor() as cur:
        cur.execute("SELECT id_corps, nom FROM corps_celeste ORDER BY id_corps;")
        corps = {int(r[0]): str(r[1]) for r in cur.fetchall()}
        cur.execute(
            """
            SELECT cd.nom, ca.nom, t.delta_v_ms, t.duree_jours, t.type_transfert
            FROM trajectoire_orbitale t
            INNER JOIN corps_celeste cd ON t.id_corps_depart = cd.id_corps
            INNER JOIN corps_celeste ca ON t.id_corps_arrivee = ca.id_corps;
            """
        )
        adjacence: dict[str, list[tuple[str, float, float, str]]] = {}
        for dep, arr, dv, j, tr in cur.fetchall():
            adjacence.setdefault(str(dep), []).append((str(arr), float(dv), float(j), str(tr)))

    print("\n" + " | ".join(f"#{k}:{v}" for k, v in corps.items()))
    id_dep = saisir_nombre("ID départ : ")
    id_arr = saisir_nombre("ID arrivée : ")
    if id_dep not in corps or id_arr not in corps:
        print("[!] ID invalide.")
        return

    critere = "duree" if input("Critère : 1=Delta-v (défaut) | 2=Durée : ").strip() == "2" else "delta_v"
    depart, arrivee = corps[id_dep], corps[id_arr]
    etapes = dijkstra(adjacence, depart, arrivee, critere)

    if etapes is None:
        print(f"[!] Aucun chemin orienté de {depart} vers {arrivee}.")
        return
    if not etapes:
        print("Déjà sur place (0 m/s, 0 j).")
        return

    print(f"\n[OK] Chemin optimal Dijkstra ({critere}) {depart} -> {arrivee} :")
    for u, v, dv, j, tr in etapes:
        print(f"  {u} -> {v} | {dv:.0f} m/s | {j:.1f} j ({tr})")
    print(f"  TOTAL : {sum(e[2] for e in etapes):.0f} m/s | {sum(e[3] for e in etapes):.1f} jours")


# ====================================================================
# 7. DÉMO TRANSACTIONS SQL & PROPRIÉTÉS ACID
# ====================================================================


def _compter_externe(nom_mission: str) -> int:
    with connecter() as c2, c2.cursor() as cur2:
        cur2.execute("SELECT COUNT(*) FROM mission WHERE nom_mission = %s;", (nom_mission,))
        row = cur2.fetchone()
    return int(row[0]) if row else 0


def demo_acid(conn: Conn, user: dict[str, Any]) -> None:
    if not a_droit(user, "ecrire"):
        return
    choix = input("ACID : 1=ROLLBACK auto (Atomicité/Cohérence/Isolation) | 2=COMMIT multi-tables : ").strip()
    conn.rollback()

    if choix == "1":
        nom = "TX-ACID-ROLLBACK-DEMO"
        try:
            with conn.transaction(), conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO mission (nom_mission, date_lancement, pays_operateur, type_mission, id_corps, id_responsable)
                    VALUES (%s, CURRENT_DATE, 'ESA', 'Test ACID', (SELECT id_corps FROM corps_celeste WHERE nom = 'Moon'), %s)
                    RETURNING id_mission;
                    """,
                    (nom, user["id"]),
                )
                row = cur.fetchone()
                id_m = row[0] if row else -1
                print(f"[TX] Étape 1 : mission '{nom}' insérée (#{id_m}).")
                print(f"[ISOLATION] Connexion 2 voit {_compter_externe(nom)} ligne avant COMMIT.")
                print("[TX] Étape 2 : insertion masse négative (-5 g) -> violation CHECK...")
                cur.execute(
                    "INSERT INTO echantillon (code_tube, type_roche, masse_grammes, id_mission) VALUES ('TX-ERR', 'Test', -5, %s);",
                    (id_m,),
                )
        except psycopg.Error as err:
            print(f"[COHÉRENCE + ROLLBACK] {str(err).splitlines()[0]}")
        print(f"[ATOMICITÉ] Lignes '{nom}' restantes après ROLLBACK : {_compter_externe(nom)}")

    elif choix == "2":
        lister_corps(conn)
        afficher_resultat(conn, "INSTRUMENTS", "SELECT id_instrument AS id, nom_instrument FROM instrument_scientifique ORDER BY 1;")
        nom = saisir_texte("Nom mission : ")
        id_corps = saisir_nombre("ID corps : ")
        id_instr = saisir_nombre("ID instrument : ")
        code = saisir_texte("Code tube échantillon : ")
        masse = saisir_nombre("Masse (g > 0) : ", flottant=True)
        try:
            with conn.transaction(), conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO mission (nom_mission, date_lancement, pays_operateur, type_mission, id_corps, id_responsable) "
                    "VALUES (%s, CURRENT_DATE, 'ESA', 'Mission ACID', %s, %s) RETURNING id_mission;",
                    (nom, id_corps, user["id"]),
                )
                row = cur.fetchone()
                id_m = row[0] if row else -1
                cur.execute(
                    "INSERT INTO mission_instrument (id_mission, id_instrument, role) VALUES (%s, %s, 'Principal');",
                    (id_m, id_instr),
                )
                cur.execute(
                    "INSERT INTO echantillon (code_tube, type_roche, masse_grammes, id_mission) VALUES (%s, 'Basalte', %s, %s);",
                    (code, masse, id_m),
                )
                print(f"[ISOLATION] Avant COMMIT -> Connexion 2 voit {_compter_externe(str(nom))} ligne.")
            print(f"[DURABILITÉ] Après COMMIT -> Connexion 2 voit {_compter_externe(str(nom))} ligne.")
        except psycopg.Error as err:
            print(f"[ROLLBACK] {err}")


# ====================================================================
# 8. INDEXATION & BENCHMARK EXPLAIN (ANALYZE, VERBOSE, BUFFERS)
# ====================================================================


def menu_index_explain(conn: Conn, user: dict[str, Any]) -> None:
    choix = input("Index : 1=Inventaire schéma public | 2=Benchmark EXPLAIN Avant/Après : ").strip()
    if choix == "1":
        afficher_resultat(
            conn,
            "INDEX ACTIFS DU SCHÉMA PUBLIC (PK / UNIQUE / EXPLICITES)",
            """
            SELECT t.relname AS table_nom, i.relname AS index_nom,
                   CASE WHEN ix.indisprimary THEN 'PK' WHEN ix.indisunique THEN 'UNIQUE' ELSE 'EXPLICITE' END AS origine,
                   pg_size_pretty(pg_relation_size(i.oid)) AS taille,
                   pg_stat_get_numscans(i.oid) AS scans
            FROM pg_index ix
            JOIN pg_class t ON t.oid = ix.indrelid
            JOIN pg_class i ON i.oid = ix.indexrelid
            JOIN pg_namespace n ON n.oid = t.relnamespace
            WHERE n.nspname = 'public'
            ORDER BY t.relname, ix.indisprimary DESC, ix.indisunique DESC, i.relname;
            """,
        )
        return

    if choix != "2" or not a_droit(user, "ecrire"):
        return

    vol = saisir_nombre("Nombre de lignes TEMP TABLE [défaut 200000 ; 1000000 pour TP] : ", optionnel=True) or 200_000
    cible = input("Code paquet [défaut TEL-3] : ").strip() or "TEL-3"
    q_exp = "EXPLAIN (ANALYZE, VERBOSE, BUFFERS) SELECT * FROM telemetrie_spatiale WHERE code_paquet = %s;"

    try:
        with conn.cursor() as cur:
            print(f"\n[1/4] Génération de {vol:,} lignes dans TEMP TABLE telemetrie_spatiale...")
            cur.execute("DROP TABLE IF EXISTS telemetrie_spatiale;")
            cur.execute(
                """
                CREATE TEMP TABLE telemetrie_spatiale (
                    id_telemetrie BIGSERIAL PRIMARY KEY,
                    code_paquet VARCHAR(30) NOT NULL,
                    id_mission INTEGER NOT NULL,
                    debit_kbps NUMERIC(6, 2),
                    bande_frequence VARCHAR(20)
                );
                """
            )
            cur.execute(
                """
                INSERT INTO telemetrie_spatiale (code_paquet, id_mission, debit_kbps, bande_frequence)
                SELECT 'TEL-' || i, floor(random() * 279)::int + 1, ROUND((3 + random() * 7)::numeric, 2),
                       (ARRAY['BANDE_S', 'BANDE_X', 'BANDE_KA'])[1 + floor(random() * 3)::int]
                FROM generate_series(1, %s) AS g(i);
                """,
                (vol,),
            )
            cur.execute("ANALYZE telemetrie_spatiale;")
            conn.commit()

            cur.execute(q_exp, (cible,), prepare=False)
            avant = [str(r[0]) for r in cur.fetchall()]
            print("\n[2/4] AVANT index (Seq Scan) :\n  " + "\n  ".join(avant))

            cur.execute("CREATE INDEX idx_tel_code ON telemetrie_spatiale (code_paquet);")
            cur.execute("ANALYZE telemetrie_spatiale;")
            conn.commit()

            cur.execute(q_exp, (cible,), prepare=False)
            apres = [str(r[0]) for r in cur.fetchall()]
            print("\n[3/4] APRÈS index (Index Scan) :\n  " + "\n  ".join(apres))

            cur.execute(
                "SELECT pg_size_pretty(pg_table_size('telemetrie_spatiale')), "
                "pg_size_pretty(pg_indexes_size('telemetrie_spatiale'));"
            )
            tailles = cur.fetchone()
            cur.execute("DROP TABLE IF EXISTS telemetrie_spatiale;")
            conn.commit()

        motif = re.compile(r"Execution Time:\s*([0-9.]+)\s*ms")
        t1 = next((float(m.group(1)) for line in avant if (m := motif.search(line))), None)
        t2 = next((float(m.group(1)) for line in apres if (m := motif.search(line))), None)
        if t1 and t2:
            print(f"\n[4/4] GAIN : {t1:.3f} ms -> {t2:.3f} ms (x{t1 / t2:.1f})")
        if tailles:
            print(f"      TAILLE : Table = {tailles[0]} | Index = {tailles[1]}")
    except psycopg.Error as err:
        conn.rollback()
        print(f"[ERREUR SQL] {err}")


# ====================================================================
# 9. BOUCLE PRINCIPALE
# ====================================================================


def main() -> None:
    configurer_utf8()
    try:
        assurer_base_existe()
    except psycopg.OperationalError as err:
        print(f"[ERREUR CONNEXION] {err}\n-> Vérifiez DB_CONFIG (notamment 'password') en haut de app.py.")
        return

    with connecter() as conn:
        initialiser_bdd(conn)
        user = menu_accueil(conn)
        if not user:
            return

        actions = {
            "1": lambda: inserer_mission(conn, user),
            "2": lambda: inserer_echantillon(conn, user),
            "3": lambda: inserer_trajectoire(conn, user),
            "4": lambda: modifier_enregistrement(conn, user),
            "5": lambda: supprimer_enregistrement(conn, user),
            "6": lambda: etat_1(conn),
            "7": lambda: etat_2(conn),
            "8": lambda: etat_3(conn),
            "9": lambda: afficher_graphe(conn),
            "10": lambda: itineraire_dijkstra(conn),
            "11": lambda: gerer_utilisateurs(conn, user),
            "13": lambda: demo_acid(conn, user),
            "14": lambda: menu_index_explain(conn, user),
            "15": lambda: initialiser_bdd(conn, forcer=True) if a_droit(user, "supprimer") else None,
            "16": lambda: lister_missions(conn),
        }

        while True:
            print(
                f"\n=== EXPLORATION SPATIALE | {user['nom']} ({user['profil']}) ===\n"
                " 1. Insérer mission        |  6. État 1 (INNER JOIN)    | 11. Gérer comptes (MD5)\n"
                " 2. Échantillon 1:1        |  7. État 2 (LEFT JOIN)     | 12. Retour accueil / Changer\n"
                " 3. Trajectoire graphe     |  8. État 3 (GROUP/HAVING)  | 13. Démo Transactions ACID\n"
                " 4. Modifier (Avant/Après) |  9. Réseau orbital         | 14. Index & EXPLAIN ANALYZE\n"
                " 5. Supprimer (vérif.)     | 10. Itinéraire Dijkstra    | 15. Réinitialiser la base\n"
                "16. Voir/chercher missions |  0. Quitter"
            )
            choix = input("Choix : ").strip()
            if choix == "0":
                break
            if choix == "12":
                nouveau = menu_accueil(conn)
                if nouveau:
                    user = nouveau
                else:
                    break
            elif choix in actions:
                actions[choix]()
            else:
                print("[!] Option invalide.")


# ====================================================================
# 10. SQL EMBARQUÉ (SCHÉMA 8 TABLES + 6 INDEX + DONNÉES COMPLÈTES)
# ====================================================================

SQL_SCHEMA = r"""
DROP TABLE IF EXISTS echantillon CASCADE;
DROP TABLE IF EXISTS mission_instrument CASCADE;
DROP TABLE IF EXISTS trajectoire_orbitale CASCADE;
DROP TABLE IF EXISTS instrument_scientifique CASCADE;
DROP TABLE IF EXISTS mission CASCADE;
DROP TABLE IF EXISTS utilisateur CASCADE;
DROP TABLE IF EXISTS profil CASCADE;
DROP TABLE IF EXISTS corps_celeste CASCADE;

CREATE TABLE profil (
    id_profil SERIAL PRIMARY KEY,
    nom_profil VARCHAR(40) NOT NULL UNIQUE,
    peut_ecrire BOOLEAN NOT NULL DEFAULT FALSE,
    peut_supprimer BOOLEAN NOT NULL DEFAULT FALSE,
    description VARCHAR(150) NOT NULL
);

CREATE TABLE utilisateur (
    id_utilisateur SERIAL PRIMARY KEY,
    username VARCHAR(60) NOT NULL UNIQUE,
    nom_complet VARCHAR(100) NOT NULL,
    password_hash VARCHAR(64) NOT NULL,
    id_profil INTEGER NOT NULL REFERENCES profil (id_profil) ON DELETE RESTRICT
);

CREATE TABLE corps_celeste (
    id_corps SERIAL PRIMARY KEY,
    nom VARCHAR(100) NOT NULL UNIQUE,
    code_wikidata VARCHAR(20) UNIQUE,
    type_corps VARCHAR(60) NOT NULL,
    distance_soleil_ua NUMERIC(10, 4) CHECK (distance_soleil_ua > 0),
    diametre_km NUMERIC(10, 2) CHECK (diametre_km > 0),
    masse_kg DOUBLE PRECISION CHECK (masse_kg > 0),
    gravite_m_s2 NUMERIC(6, 2) CHECK (gravite_m_s2 > 0),
    vitesse_liberation_km_s NUMERIC(6, 2) CHECK (vitesse_liberation_km_s > 0),
    periode_orbitale_jours NUMERIC(10, 2) CHECK (periode_orbitale_jours > 0),
    temperature_moyenne_c NUMERIC(6, 1),
    nb_lunes INTEGER CHECK (nb_lunes >= 0),
    a_des_anneaux BOOLEAN,
    champ_magnetique BOOLEAN,
    date_decouverte DATE
);

CREATE TABLE trajectoire_orbitale (
    id_trajectoire SERIAL PRIMARY KEY,
    id_corps_depart INTEGER NOT NULL REFERENCES corps_celeste (id_corps) ON DELETE CASCADE,
    id_corps_arrivee INTEGER NOT NULL REFERENCES corps_celeste (id_corps) ON DELETE CASCADE,
    delta_v_ms NUMERIC(9, 2) NOT NULL CHECK (delta_v_ms > 0),
    duree_jours NUMERIC(7, 1) NOT NULL CHECK (duree_jours > 0),
    type_transfert VARCHAR(80) NOT NULL,
    CONSTRAINT uq_trajectoire_orientee UNIQUE (id_corps_depart, id_corps_arrivee),
    CONSTRAINT chk_corps_differents CHECK (id_corps_depart <> id_corps_arrivee)
);

CREATE TABLE mission (
    id_mission SERIAL PRIMARY KEY,
    nom_mission VARCHAR(100) NOT NULL UNIQUE,
    date_lancement DATE,
    pays_operateur VARCHAR(80) NOT NULL,
    type_mission VARCHAR(120) NOT NULL,
    tentative BOOLEAN NOT NULL DEFAULT FALSE,
    echec_lancement BOOLEAN NOT NULL DEFAULT FALSE,
    lanceur VARCHAR(60),
    masse_kg NUMERIC(10, 2) CHECK (masse_kg > 0),
    id_corps INTEGER REFERENCES corps_celeste (id_corps) ON DELETE RESTRICT,
    id_responsable INTEGER REFERENCES utilisateur (id_utilisateur) ON DELETE SET NULL
);

CREATE TABLE instrument_scientifique (
    id_instrument SERIAL PRIMARY KEY,
    nom_instrument VARCHAR(100) NOT NULL UNIQUE,
    type_mesure VARCHAR(100) NOT NULL
);

CREATE TABLE mission_instrument (
    id_mission INTEGER NOT NULL REFERENCES mission (id_mission) ON DELETE CASCADE,
    id_instrument INTEGER NOT NULL REFERENCES instrument_scientifique (id_instrument) ON DELETE RESTRICT,
    role VARCHAR(100) NOT NULL,
    PRIMARY KEY (id_mission, id_instrument)
);

CREATE TABLE echantillon (
    id_echantillon SERIAL PRIMARY KEY,
    code_tube VARCHAR(40) NOT NULL UNIQUE,
    type_roche VARCHAR(100) NOT NULL,
    masse_grammes NUMERIC(10, 2) NOT NULL CHECK (masse_grammes > 0),
    id_mission INTEGER NOT NULL UNIQUE REFERENCES mission (id_mission) ON DELETE CASCADE
);

CREATE INDEX idx_utilisateur_id_profil ON utilisateur (id_profil);
CREATE INDEX idx_mission_id_corps ON mission (id_corps);
CREATE INDEX idx_mission_id_responsable ON mission (id_responsable) WHERE id_responsable IS NOT NULL;
CREATE INDEX idx_mission_pays_date ON mission (pays_operateur, date_lancement DESC);
CREATE INDEX idx_trajectoire_arrivee_depart ON trajectoire_orbitale (id_corps_arrivee, id_corps_depart);
CREATE INDEX idx_mission_instrument_instrument ON mission_instrument (id_instrument);
"""

SQL_SEED = r"""
INSERT INTO profil (nom_profil, peut_ecrire, peut_supprimer, description) VALUES
('administrateur', TRUE,  TRUE,  'Accès complet : consultation, saisie, modification et suppression'),
('scientifique',   TRUE,  FALSE, 'Consultation, saisie et modification des données scientifiques'),
('observateur',    FALSE, FALSE, 'Consultation seule des états et du réseau orbital');

INSERT INTO utilisateur (username, nom_complet, password_hash, id_profil) VALUES
('tlenfant', 'Thibault Lenfant',       md5('password'),   1),
('admin',    'Administrateur Mission', md5('admin123'),   1),
('s.curie',  'Sophie Curie',           md5('science123'), 2),
('invite',   'Observateur Public',     md5('invite123'),  3);

INSERT INTO corps_celeste (
    nom, code_wikidata, type_corps, distance_soleil_ua, diametre_km,
    masse_kg, gravite_m_s2, vitesse_liberation_km_s, periode_orbitale_jours,
    temperature_moyenne_c, nb_lunes, a_des_anneaux, champ_magnetique, date_decouverte
) VALUES
('Mercury', 'Q308', 'Planet', 0.387, 4879.0, 3.3e+23, 3.7, 4.3, 88.0, 167.0, 0, FALSE, TRUE, NULL),
('Venus', 'Q313', 'Planet', 0.7233, 12104.0, 4.87e+24, 8.9, 10.4, 224.7, 464.0, 0, FALSE, FALSE, NULL),
('Earth', 'Q2', 'Planet', 1.0, 12756.0, 5.97e+24, 9.8, 11.2, 365.2, 15.0, 1, FALSE, TRUE, NULL),
('Mars', 'Q111', 'Planet', 1.524, 6792.0, 6.42e+23, 3.7, 5.0, 687.0, -65.0, 2, FALSE, FALSE, NULL),
('Jupiter', 'Q319', 'Planet', 5.204, 142984.0, 1.898e+27, 23.1, 59.5, 4331.0, -110.0, 95, TRUE, TRUE, NULL),
('Saturn', 'Q193', 'Planet', 9.572, 120536.0, 5.68e+26, 9.0, 35.5, 10747.0, -140.0, 274, TRUE, TRUE, NULL),
('Uranus', 'Q324', 'Planet', 19.16, 51118.0, 8.68e+25, 8.7, 21.3, 30589.0, -195.0, 28, TRUE, TRUE, '1781-03-13'),
('Neptune', 'Q332', 'Planet', 30.18, 49528.0, 1.02e+26, 11.0, 23.5, 59800.0, -200.0, 16, TRUE, TRUE, '1846-09-23'),
('Pluto', 'Q339', 'Dwarf planet', 39.48, 2376.0, 1.3e+22, 0.6, 1.2, 90560.0, -225.0, 5, FALSE, NULL, '1930-02-18'),
('Moon', NULL, 'Moon', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL),
('Comet', NULL, 'Small body', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL),
('Asteroid', NULL, 'Small body', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL),
('Titan', NULL, 'Moon', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL),
('Sun', NULL, 'Star', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL),
('Ganymede', NULL, 'Moon', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);

INSERT INTO trajectoire_orbitale (id_corps_depart, id_corps_arrivee, delta_v_ms, duree_jours, type_transfert)
SELECT cd.id_corps, ca.id_corps, v.delta_v_ms, v.duree_jours, v.type_transfert
FROM (VALUES
    ('Earth',    'Moon',     13200.00,    3.0, 'Injection translunaire et alunissage'),
    ('Moon',     'Earth',     2800.00,    3.0, 'Retour balistique avec aérofreinage'),
    ('Earth',    'Mars',     13600.00,  210.0, 'Transfert de Hohmann aller'),
    ('Mars',     'Earth',     6300.00,  210.0, 'Retour martien avec aérofreinage'),
    ('Earth',    'Venus',    12800.00,  146.0, 'Transfert de Hohmann vers Vénus'),
    ('Venus',    'Earth',    10500.00,  146.0, 'Retour vénusien avec aérofreinage'),
    ('Saturn',   'Titan',     1800.00,   16.0, 'Insertion orbitale saturnienne vers Titan'),
    ('Titan',    'Saturn',    2100.00,   16.0, 'Remontée orbitale de Titan vers Saturne'),
    ('Moon',     'Mars',      4800.00,  215.0, 'Transfert interplanétaire depuis orbite lunaire'),
    ('Venus',    'Mercury',   5100.00,  105.0, 'Assistance gravitationnelle vénusienne'),
    ('Earth',    'Jupiter',  16500.00, 1800.0, 'Transfert direct vers système jovien'),
    ('Mars',     'Jupiter',   5200.00,  950.0, 'Assistance gravitationnelle martienne'),
    ('Jupiter',  'Ganymede',  2600.00,    7.0, 'Capture orbitale autour de Ganymède'),
    ('Jupiter',  'Saturn',    4200.00, 1100.0, 'Assistance gravitationnelle jovienne'),
    ('Saturn',   'Uranus',    3900.00, 1800.0, 'Transfert système externe vers Uranus'),
    ('Uranus',   'Neptune',   3200.00, 1500.0, 'Transfert système externe vers Neptune'),
    ('Jupiter',  'Pluto',     5800.00, 2900.0, 'Trajectoire hyperbolique type New Horizons'),
    ('Earth',    'Asteroid', 12900.00,  450.0, 'Rendez-vous géocroiseur (Bennu / Ryugu)'),
    ('Earth',    'Comet',    14100.00, 3650.0, 'Assistance gravitationnelle cométaire')
) AS v(depart, arrivee, delta_v_ms, duree_jours, type_transfert)
INNER JOIN corps_celeste cd ON cd.nom = v.depart
INNER JOIN corps_celeste ca ON ca.nom = v.arrivee;

INSERT INTO mission (
    nom_mission, date_lancement, pays_operateur, type_mission,
    tentative, echec_lancement, lanceur, masse_kg, id_corps
)
SELECT
    v.nom_mission, v.date_lancement::DATE, v.pays_operateur, v.type_mission,
    v.tentative, v.echec_lancement, v.lanceur, v.masse_kg, c.id_corps
FROM (VALUES
    ('Sputnik 1', '1957-10-04', 'Soviet Union', 'Earth Orbiter', FALSE, FALSE, NULL, NULL, 'Earth'),
    ('Sputnik 2', '1957-11-03', 'Soviet Union', 'Earth Orbiter', FALSE, FALSE, NULL, NULL, 'Earth'),
    ('Vanguard TV3', '1957-12-06', 'United States', 'Attempted Earth Orbiter', TRUE, TRUE, NULL, NULL, 'Earth'),
    ('Explorer 1', '1958-02-01', 'United States', 'Earth Orbiter', FALSE, FALSE, NULL, NULL, 'Earth'),
    ('Vanguard 1', '1958-03-17', 'United States', 'Earth Orbiter', FALSE, FALSE, NULL, NULL, 'Earth'),
    ('Pioneer 0', '1958-08-17', 'United States', 'Attempted Lunar Orbit', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Luna 1958A', '1958-09-23', 'Soviet Union', 'Attempted Lunar Impact?', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Pioneer 1', '1958-10-11', 'United States', 'Attempted Lunar Orbit', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Luna 1958B', '1958-10-12', 'Soviet Union', 'Attempted Lunar Impact?', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Pioneer 2', '1958-11-08', 'United States', 'Attempted Lunar Orbit', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Luna 1958C', '1958-12-04', 'Soviet Union', 'Attempted Lunar Impact?', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Pioneer 3', '1958-12-06', 'United States', 'Attempted Lunar Flyby', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Luna 1', '1959-01-02', 'Soviet Union', 'Lunar Flyby (Attempted Lunar Impact?)', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Pioneer 4', '1959-03-03', 'United States', 'Lunar Flyby', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 1959A', '1959-06-16', 'Soviet Union', 'Attempted Lunar Impact?', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Luna 2', '1959-09-12', 'Soviet Union', 'Lunar Impact', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 3', '1959-10-04', 'Soviet Union', 'Lunar Flyby', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Pioneer P-3', '1959-11-26', 'United States', 'Attempted Lunar Orbiter', TRUE, TRUE, 'Atlas-Able', 168.7, 'Moon'),
    ('Luna 1960A', '1960-04-15', 'Soviet Union', 'Attempted Lunar Flyby', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Luna 1960B', '1960-04-18', 'Soviet Union', 'Attempted Lunar Flyby', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Mars 1960A', '1960-10-10', 'Soviet Union', 'Attempted Mars Flyby', TRUE, TRUE, NULL, NULL, 'Mars'),
    ('Mars 1960B', '1960-10-14', 'Soviet Union', 'Attempted Mars Flyby', TRUE, TRUE, NULL, NULL, 'Mars'),
    ('Pioneer P-31', '1960-12-15', 'United States', 'Attempted Lunar Orbiter', TRUE, TRUE, 'Atlas-Able', 175.0, 'Moon'),
    ('Sputnik 7', '1961-02-04', 'Soviet Union', 'Attempted Venus Impact', TRUE, FALSE, NULL, NULL, 'Venus'),
    ('Venera 1', '1961-02-12', 'Soviet Union', 'Venus Flyby (Contact Lost)', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Ranger 1', '1961-08-23', 'United States', 'Attempted Lunar Test Flight', TRUE, FALSE, 'Atlas-Agena B', 306.2, 'Moon'),
    ('Ranger 2', '1961-11-18', 'United States', 'Attempted Lunar Test Flight', TRUE, FALSE, 'Atlas-Agena B', 304.0, 'Moon'),
    ('Ranger 3', '1962-01-26', 'United States', 'Attempted Lunar Impact', TRUE, FALSE, 'Atlas-Agena B', 329.8, 'Moon'),
    ('Ranger 4', '1962-04-23', 'United States', 'Lunar Impact', FALSE, FALSE, 'Atlas-Agena B', 331.1, 'Moon'),
    ('Mariner 1', '1962-07-22', 'United States', 'Attempted Venus Flyby', TRUE, TRUE, 'Atlas-Agena B', 202.8, 'Venus'),
    ('Sputnik 19', '1962-08-25', 'Soviet Union', 'Attempted Venus Flyby', TRUE, FALSE, NULL, NULL, 'Venus'),
    ('Mariner 2', '1962-08-27', 'United States', 'Venus Flyby', FALSE, FALSE, 'Atlas-Agena B', 202.8, 'Venus'),
    ('Sputnik 20', '1962-09-01', 'Soviet Union', 'Attempted Venus Flyby', TRUE, FALSE, NULL, NULL, 'Venus'),
    ('Sputnik 21', '1962-09-12', 'Soviet Union', 'Attempted Venus Flyby', TRUE, FALSE, NULL, NULL, 'Venus'),
    ('Ranger 5', '1962-10-18', 'United States', 'Attempted Lunar Impact', TRUE, FALSE, 'Atlas-Agena B', 342.5, 'Moon'),
    ('Sputnik 22', '1962-10-24', 'Soviet Union', 'Attempted Mars Flyby', TRUE, FALSE, NULL, NULL, 'Mars'),
    ('Mars 1', '1962-11-01', 'Soviet Union', 'Mars Flyby (Contact Lost)', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('Sputnik 24', '1962-11-04', 'Soviet Union', 'Attempted Mars Lander', TRUE, FALSE, NULL, NULL, 'Mars'),
    ('Sputnik 25', '1963-01-04', 'Soviet Union', 'Attempted Lunar Lander', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 1963B', '1963-02-02', 'Soviet Union', 'Attempted Lunar Lander', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Luna 4', '1963-04-02', 'Soviet Union', 'Attempted Lunar Lander', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Cosmos 21', '1963-11-11', 'Soviet Union', 'Attempted Venera Test Flight?', TRUE, FALSE, NULL, NULL, 'Venus'),
    ('Ranger 6', '1964-01-30', 'United States', 'Lunar Impact (Cameras Failed)', FALSE, FALSE, 'Atlas-Agena B', 381.0, 'Moon'),
    ('Venera 1964A', '1964-02-19', 'Soviet Union', 'Attempted Venus Flyby', TRUE, TRUE, NULL, NULL, 'Venus'),
    ('Venera 1964B', '1964-03-01', 'Soviet Union', 'Attempted Venus Flyby', TRUE, TRUE, NULL, NULL, 'Venus'),
    ('Luna 1964A', '1964-03-21', 'Soviet Union', 'Attempted Lunar Lander', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Cosmos 27', '1964-03-27', 'Soviet Union', 'Attempted Venus Flyby', TRUE, FALSE, NULL, NULL, 'Venus'),
    ('Zond 1', '1964-04-02', 'Soviet Union', 'Venus Flyby (Contact Lost)', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Luna 1964B', '1964-04-20', 'Soviet Union', 'Attempted Lunar Lander', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Zond 1964A', '1964-06-04', 'Soviet Union', 'Attempted Lunar Lander', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Ranger 7', '1964-07-28', 'United States', 'Lunar Impact', FALSE, FALSE, 'Atlas-Agena B', 365.7, 'Moon'),
    ('Mariner 3', '1964-11-05', 'United States', 'Attempted Mars Flyby', TRUE, FALSE, 'Atlas-Agena D', 260.8, 'Mars'),
    ('Mariner 4', '1964-11-28', 'United States', 'Mars Flyby', FALSE, FALSE, 'Atlas-Agena D', 260.68, 'Mars'),
    ('Zond 2', '1964-11-30', 'Soviet Union', 'Mars Flyby (Contact Lost)', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('Ranger 8', '1965-02-17', 'United States', 'Lunar Impact', FALSE, FALSE, 'Atlas-Agena B', 367.0, 'Moon'),
    ('Cosmos 60', '1965-03-12', 'Soviet Union', 'Attempted Lunar Lander', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Ranger 9', '1965-03-21', 'United States', 'Lunar Impact', FALSE, FALSE, 'Atlas-Agena B', 367.0, 'Moon'),
    ('Luna 1965A', '1965-04-10', 'Soviet Union', 'Attempted Lunar Lander?', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Luna 5', '1965-05-09', 'Soviet Union', 'Lunar Impact (Attempted Soft Landing)', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 6', '1965-06-08', 'Soviet Union', 'Attempted Lunar Lander', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Zond 3', '1965-07-18', 'Soviet Union', 'Lunar Flyby', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 7', '1965-10-04', 'Soviet Union', 'Lunar Impact (Attempted Soft Landing)', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Venera 2', '1965-11-12', 'Soviet Union', 'Venus Flyby (Contact Lost)', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Venera 3', '1965-11-16', 'Soviet Union', 'Venus Lander (Contact Lost)', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Cosmos 96', '1965-11-23', 'Soviet Union', 'Attempted Venus Lander?', TRUE, FALSE, NULL, NULL, 'Venus'),
    ('Venera 1965A', '1965-11-23', 'Soviet Union', 'Attempted Venus Flyby', TRUE, TRUE, NULL, NULL, 'Venus'),
    ('Luna 8', '1965-12-03', 'Soviet Union', 'Lunar Impact (Attempted Soft Landing?)', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 9', '1966-01-31', 'Soviet Union', 'Lunar Lander', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Cosmos 111', '1966-03-01', 'Soviet Union', 'Attempted Lunar Orbiter?', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 10', '1966-03-31', 'Soviet Union', 'Lunar Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 1966A', '1966-04-30', 'Soviet Union', 'Attempted Lunar Orbiter?', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Surveyor 1', '1966-05-30', 'United States', 'Lunar Lander', FALSE, FALSE, 'Atlas-Centaur', 294.3, 'Moon'),
    ('Explorer 33', '1966-07-01', 'United States', 'Attempted Lunar Orbiter', TRUE, FALSE, 'Delta', 93.4, 'Moon'),
    ('Lunar Orbiter 1', '1966-08-10', 'United States', 'Lunar Orbiter', FALSE, FALSE, 'Atlas-Agena D', 385.6, 'Moon'),
    ('Luna 11', '1966-08-24', 'Soviet Union', 'Lunar Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Surveyor 2', '1966-09-20', 'United States', 'Attempted Lunar Lander', TRUE, FALSE, 'Atlas-Centaur', 292.0, 'Moon'),
    ('Luna 12', '1966-10-22', 'Soviet Union', 'Lunar Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Lunar Orbiter 2', '1966-11-06', 'United States', 'Lunar Orbiter', FALSE, FALSE, 'Atlas-Agena D', 385.6, 'Moon'),
    ('Luna 13', '1966-12-21', 'Soviet Union', 'Lunar Lander', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Lunar Orbiter 3', '1967-02-04', 'United States', 'Lunar Orbiter', FALSE, FALSE, 'Atlas-Agena D', 385.6, 'Moon'),
    ('Surveyor 3', '1967-04-17', 'United States', 'Lunar Lander', FALSE, FALSE, 'Atlas-Centaur', 296.0, 'Moon'),
    ('Lunar Orbiter 4', '1967-05-08', 'United States', 'Lunar Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Venera 4', '1967-06-12', 'Soviet Union', 'Venus Probe', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Mariner 5', '1967-06-14', 'United States', 'Venus Flyby', FALSE, FALSE, 'Atlas-Agena D', 244.9, 'Venus'),
    ('Cosmos 167', '1967-06-17', 'Soviet Union', 'Attempted Venus Probe', TRUE, FALSE, NULL, NULL, 'Venus'),
    ('Surveyor 4', '1967-07-14', 'United States', 'Attempted Lunar Lander', TRUE, FALSE, 'Atlas-Centaur', 283.0, 'Moon'),
    ('Explorer 35 (IMP-E)', '1967-07-19', 'United States', 'Lunar Orbiter', FALSE, FALSE, 'Thrust Augmented Delta', 93.5, 'Moon'),
    ('Lunar Orbiter 5', '1967-08-01', 'United States', 'Lunar Orbiter', FALSE, FALSE, 'Atlas-Agena D', 385.6, 'Moon'),
    ('Surveyor 5', '1967-09-08', 'United States', 'Lunar Lander', FALSE, FALSE, 'Atlas-Centaur', 303.0, 'Moon'),
    ('Zond 1967A', '1967-09-28', 'Soviet Union', 'Attempted Lunar Test Flight', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Surveyor 6', '1967-11-07', 'United States', 'Lunar Lander', FALSE, FALSE, 'Atlas-Centaur', 299.6, 'Moon'),
    ('Zond 1967B', '1967-11-22', 'Soviet Union', 'Attempted Lunar Test Flight', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Surveyor 7', '1968-01-07', 'United States', 'Lunar Lander', FALSE, FALSE, 'Atlas-Centaur', 305.7, 'Moon'),
    ('Luna 1968A', '1968-02-07', 'Soviet Union', 'Attempted Lunar Orbiter', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Zond 4', '1968-03-02', 'Soviet Union', 'Test Flight', FALSE, FALSE, NULL, NULL, NULL),
    ('Luna 14', '1968-04-07', 'Soviet Union', 'Lunar Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Zond 1968A', '1968-04-23', 'Soviet Union', 'Attempted Lunar Test Flight?', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Zond 5', '1968-09-15', 'Soviet Union', 'Lunar Flyby and Return to Earth', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Zond 6', '1968-11-10', 'Soviet Union', 'Lunar Flyby and Return to Earth', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Apollo 8', '1968-12-21', 'United States', 'Crewed Lunar Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Venera 5', '1969-01-05', 'Soviet Union', 'Venus Probe', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Venera 6', '1969-01-10', 'Soviet Union', 'Venus Probe', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Zond 1969A', '1969-01-20', 'Soviet Union', 'Attempted Lunar Flyby and Return', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Luna 1969A', '1969-02-19', 'Soviet Union', 'Attempted Lunar Rover?', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Zond L1S-1', '1969-02-21', 'Soviet Union', 'Attempted Lunar Orbiter', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Mariner 6', '1969-02-25', 'United States', 'Mars Flyby', FALSE, FALSE, 'Atlas-Centaur', 411.8, 'Mars'),
    ('Mariner 7', '1969-03-27', 'United States', 'Mars Flyby', FALSE, FALSE, 'Atlas-Centaur', 411.8, 'Mars'),
    ('Mars 1969A', '1969-03-27', 'Soviet Union', 'Attempted Mars Orbiter', TRUE, TRUE, NULL, NULL, 'Mars'),
    ('Mars 1969B', '1969-04-02', 'Soviet Union', 'Attempted Mars Orbiter', TRUE, TRUE, NULL, NULL, 'Mars'),
    ('Luna 1969B', '1969-04-15', 'Soviet Union', 'Attempted Lunar Sample Return?', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Apollo 10', '1969-05-18', 'United States', 'Crewed Lunar Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 1969C', '1969-06-14', 'Soviet Union', 'Attempted Lunar Sample Return?', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Zond L1S-2', '1969-07-03', 'Soviet Union', 'Attempted Lunar Orbiter', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Luna 15', '1969-07-13', 'Soviet Union', 'Lunar Orbiter (Attempted Lunar Lander?)', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Apollo 11', '1969-07-16', 'United States', 'Crewed Lunar Landing', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Zond 7', '1969-08-07', 'Soviet Union', 'Lunar Flyby and Return to Earth', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Cosmos 300', '1969-09-23', 'Soviet Union', 'Attempted Lunar Sample Return?', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Cosmos 305', '1969-10-22', 'Soviet Union', 'Attempted Lunar Sample Return?', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Apollo 12', '1969-11-14', 'United States', 'Crewed Lunar Landing', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 1970A', '1970-02-06', 'Soviet Union', 'Attempted Lunar Sample Return?', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Luna 1970B', '1970-02-19', 'Soviet Union', 'Attempted Lunar Orbiter?', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Apollo 13', '1970-04-11', 'United States', 'Crewed Lunar Mission (Landing Aborted)', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Venera 7', '1970-08-17', 'Soviet Union', 'Venus Lander', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Cosmos 359', '1970-08-22', 'Soviet Union', 'Attempted Venus Probe', TRUE, FALSE, NULL, NULL, 'Venus'),
    ('Luna 16', '1970-09-12', 'Soviet Union', 'Lunar Sample Return', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Zond 8', '1970-10-20', 'Soviet Union', 'Lunar Flyby and Return to Earth', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 17/Lunokhod 1', '1970-11-10', 'Soviet Union', 'Lunar Rover', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Apollo 14', '1971-01-31', 'United States', 'Crewed Lunar Landing', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Mariner 8', '1971-05-09', 'United States', 'Attempted Mars Flyby', TRUE, TRUE, 'Atlas-Centaur', 558.8, 'Mars'),
    ('Cosmos 419', '1971-05-10', 'Soviet Union', 'Attempted Mars Orbiter/Lander', TRUE, FALSE, NULL, NULL, 'Mars'),
    ('Mars 2', '1971-05-19', 'Soviet Union', 'Mars Orbiter/ Attempted Lander', TRUE, FALSE, NULL, NULL, 'Mars'),
    ('Mars 3', '1971-05-28', 'Soviet Union', 'Mars Orbiter/ Lander', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('Mariner 9', '1971-05-30', 'United States', 'Mars Orbiter', FALSE, FALSE, 'Atlas-Centaur', 558.8, 'Mars'),
    ('Apollo 15', '1971-07-26', 'United States', 'Crewed Lunar Landing', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 18', '1971-09-02', 'Soviet Union', 'Attempted Lunar Sample Return', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 19', '1971-09-28', 'Soviet Union', 'Lunar Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 20', '1972-02-14', 'Soviet Union', 'Lunar Sample Return', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Pioneer 10', '1972-03-03', 'United States', 'Jupiter Flyby', FALSE, FALSE, 'Atlas-Centaur', 258.0, 'Jupiter'),
    ('Venera 8', '1972-03-27', 'Soviet Union', 'Venus Probe', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Cosmos 482', '1972-03-31', 'Soviet Union', 'Attempted Venus Probe', TRUE, FALSE, NULL, NULL, 'Venus'),
    ('Apollo 16', '1972-04-16', 'United States', 'Crewed Lunar Landing', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Soyuz L3', '1972-11-23', 'Soviet Union', 'Attempted Lunar Orbiter', TRUE, TRUE, NULL, NULL, 'Moon'),
    ('Apollo 17', '1972-12-07', 'United States', 'Crewed Lunar Landing', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 21/Lunokhod 2', '1973-01-08', 'Soviet Union', 'Lunar Rover', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Pioneer 11', '1973-04-05', 'United States', 'Jupiter/Saturn Flyby', FALSE, FALSE, 'Atlas-Centaur', 259.0, 'Jupiter'),
    ('Skylab', '1973-05-14', 'United States', 'Crewed Earth Orbiter', FALSE, FALSE, 'Saturn 5', 90607.0, 'Earth'),
    ('Explorer 49 (RAE-B)', '1973-06-10', 'United States', 'Lunar Orbiter/Radio Astronomy', FALSE, FALSE, 'Delta', 328.0, 'Moon'),
    ('Mars 4', '1973-07-21', 'Soviet Union', 'Mars Flyby (Attempted Mars Orbiter)', TRUE, FALSE, NULL, NULL, 'Mars'),
    ('Mars 5', '1973-07-25', 'Soviet Union', 'Mars Orbiter', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('Mars 6', '1973-08-05', 'Soviet Union', 'Mars Lander (Contact Lost)', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('Mars 7', '1973-08-09', 'Soviet Union', 'Mars Flyby (Attempted Mars Lander)', TRUE, FALSE, NULL, NULL, 'Mars'),
    ('Mariner 10', '1973-11-04', 'United States', 'Venus/Mercury Flybys', FALSE, FALSE, 'Atlas-Centaur', 473.9, 'Venus'),
    ('Luna 22', '1974-06-02', 'Soviet Union', 'Lunar Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 23', '1974-10-28', 'Soviet Union', 'Attempted Lunar Sample Return', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Venera 9', '1975-06-08', 'Soviet Union', 'Venus Orbiter and Lander', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Venera 10', '1975-06-14', 'Soviet Union', 'Venus Orbiter and Lander', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Viking 1', '1975-08-20', 'United States', 'Mars Orbiter and Lander', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('Viking 2', '1975-09-09', 'United States', 'Mars Orbiter and Lander', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('Luna 1975A', '1975-10-16', 'Soviet Union', 'Attempted Lunar Sample Return?', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 24', '1976-08-09', 'Soviet Union', 'Lunar Sample Return', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Voyager 2', '1977-08-20', 'United States', 'Jupiter/Saturn/Uranus/Neptune Flyby', FALSE, FALSE, 'Titan IIIE-Centaur', 721.9, 'Jupiter'),
    ('Voyager 1', '1977-09-05', 'United States', 'Jupiter/Saturn Flyby', FALSE, FALSE, 'Titan IIIE-Centaur', 721.9, 'Jupiter'),
    ('Pioneer Venus 1', '1978-05-20', 'United States', 'Venus Orbiter', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Pioneer Venus 2', '1978-08-08', 'United States', 'Venus Probes', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('ISEE-3/ICE', '1978-08-12', 'United States', 'Comet Giacobini-Zinner and Halley Flybys', FALSE, FALSE, 'Delta', 390.0, 'Comet'),
    ('Venera 11', '1978-09-09', 'Soviet Union', 'Venus Orbiter and Lander', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Venera 12', '1978-09-14', 'Soviet Union', 'Venus Orbiter and Lander', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Venera 13', '1981-10-30', 'Soviet Union', 'Venus Orbiter and Lander', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Venera 14', '1981-11-04', 'Soviet Union', 'Venus Orbiter and Lander', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Venera 15', '1983-06-02', 'Soviet Union', 'Venus Orbiter', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Venera 16', '1983-06-07', 'Soviet Union', 'Venus Orbiter', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Vega 1', '1984-12-15', 'Soviet Union', 'Venus Lander and Balloon/Comet Halley Flyby', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Vega 2', '1984-12-21', 'Soviet Union', 'Venus Lander and Balloon/Comet Halley Flyby', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Sakigake', '1985-01-07', 'Japan', 'Comet Halley Flyby', FALSE, FALSE, NULL, NULL, 'Comet'),
    ('Giotto', '1985-07-02', 'European Space Agency', 'Comet Halley Flyby', FALSE, FALSE, NULL, NULL, 'Comet'),
    ('Suisei (Planet-A)', '1985-08-18', 'Japan', 'Comet Halley Flyby', FALSE, FALSE, NULL, NULL, 'Comet'),
    ('Phobos 1', '1988-07-07', 'Soviet Union', 'Attempted Mars Orbiter/Phobos Lander', TRUE, FALSE, NULL, NULL, 'Mars'),
    ('Phobos 2', '1988-07-12', 'Soviet Union', 'Mars Orbiter/Attempted Phobos Lander', TRUE, FALSE, NULL, NULL, 'Mars'),
    ('Magellan', '1989-05-04', 'United States', 'Venus Orbiter', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Galileo', '1989-10-18', 'United States', 'Jupiter Orbiter and Probe', FALSE, FALSE, NULL, NULL, 'Jupiter'),
    ('Hiten', '1990-01-24', 'Japan', 'Lunar Flyby and Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Hubble Space Telescope', '1990-04-25', 'United States', 'Earth Orbiting Observatory', FALSE, FALSE, NULL, NULL, 'Earth'),
    ('Ulysses', '1990-10-06', 'European Space Agency', 'Jupiter Flyby and Solar Polar Orbiter', FALSE, FALSE, NULL, NULL, 'Jupiter'),
    ('Mars Observer', '1992-09-25', 'United States', 'Attempted Mars Orbiter (Contact Lost)', TRUE, FALSE, NULL, NULL, 'Mars'),
    ('Clementine', '1994-01-25', 'United States', 'Lunar Orbiter/Attempted Asteroid Flyby', TRUE, FALSE, NULL, NULL, 'Moon'),
    ('NEAR', '1996-02-17', 'United States', 'Asteroid Eros Orbiter', FALSE, FALSE, 'Delta II 7925', 487.0, 'Asteroid'),
    ('Mars Global Surveyor', '1996-11-07', 'United States', 'Mars Orbiter', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('Mars 96', '1996-11-16', 'Russia', 'Attempted Mars Orbiter/Landers', TRUE, FALSE, NULL, NULL, 'Mars'),
    ('Mars Pathfinder', '1996-12-04', 'United States', 'Mars Lander and Rover', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('Cassini', '1997-10-15', 'United States', 'Saturn Orbiter', FALSE, FALSE, NULL, NULL, 'Saturn'),
    ('Huygens', '1997-10-15', 'European Space Agency', 'Titan Probe', FALSE, FALSE, NULL, NULL, 'Titan'),
    ('AsiaSat 3/HGS-1', '1997-12-24', 'United States', 'Lunar Flyby', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Lunar Prospector', '1998-01-07', 'United States', 'Lunar Orbiter', FALSE, FALSE, 'Athena 2', 158.7, 'Moon'),
    ('Nozomi (Planet-B)', '1998-07-03', 'Japan', 'Mars Orbiter', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('Deep Space 1 (DS1)', '1998-10-24', 'United States', 'Asteroid and Comet Flyby', FALSE, FALSE, 'Delta II 7326', 373.7, 'Asteroid'),
    ('Mars Climate Orbiter', '1998-12-11', 'United States', 'Attempted Mars Orbiter', TRUE, FALSE, 'Delta II 7425', 338.0, 'Mars'),
    ('Mars Polar Lander', '1999-01-03', 'United States', 'Attempted Mars Lander', TRUE, FALSE, 'Delta II 7425', 290.0, 'Mars'),
    ('Deep Space 2 (DS2)', '1999-01-03', 'United States', 'Attempted Mars Penetrators', TRUE, FALSE, 'Delta II 7425', 3.57, 'Mars'),
    ('Stardust', '1999-02-07', 'United States', 'Comet Coma Sample Return', FALSE, FALSE, 'Delta II 7426', 300.0, 'Comet'),
    ('2001 Mars Odyssey', '2001-04-07', 'United States', 'Mars Orbiter', FALSE, FALSE, 'Delta II 7425', 376.3, 'Mars'),
    ('Genesis', '2001-08-08', 'United States', 'Solar Wind Sample Return', FALSE, FALSE, 'Delta II 7326', 494.0, 'Sun'),
    ('CONTOUR', '2002-07-03', 'United States', 'Fly-by of three Comet Nuclei', FALSE, FALSE, 'Delta II 7425', 328.0, 'Comet'),
    ('Hayabusa (Muses-C)', '2003-05-09', 'Japan', 'Asteroid Orbiter and Sample Return', FALSE, FALSE, NULL, NULL, 'Asteroid'),
    ('Mars Express', '2003-06-02', 'European Space Agency', 'Mars Orbiter and Lander', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('Spirit (MER-A)', '2003-06-10', 'United States', 'Mars Rover', FALSE, FALSE, 'Delta II 7925', 185.0, 'Mars'),
    ('Opportunity (MER-B)', '2003-07-08', 'United States', 'Mars Rover', FALSE, FALSE, 'Delta II 7925', 185.0, 'Mars'),
    ('Rosetta', '2004-03-02', 'European Space Agency', 'Comet Orbiter and Lander', FALSE, FALSE, NULL, NULL, 'Comet'),
    ('MESSENGER', '2004-08-03', 'United States', 'Mercury Orbiter', FALSE, FALSE, 'Delta II 7925', 485.2, 'Mercury'),
    ('Deep Impact', '2005-01-12', 'United States', 'Comet Rendezvous and Impact', FALSE, FALSE, 'Delta II', 650.0, 'Comet'),
    ('Mars Reconnaisance Orbiter', '2005-08-12', 'United States', 'Mars Orbiter', FALSE, FALSE, 'Atlas V 401', 1031.0, 'Mars'),
    ('Venus Express', '2005-11-09', 'European Space Agency', 'ESA Venus Orbiter', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('New Horizons', '2006-01-19', 'United States', 'Pluto/Charon and Kuiper Belt Flyby', FALSE, FALSE, 'Atlas V', 385.0, 'Pluto'),
    ('Phoenix', '2007-08-04', 'United States', 'Small Mars Scout Lander', FALSE, FALSE, 'Delta II', NULL, 'Mars'),
    ('Kaguya (SELENE)', '2007-09-14', 'Japan', 'Lunar Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Dawn', '2007-09-27', 'United States', 'Asteroid Ceres and Vesta Orbiter', FALSE, FALSE, 'Delta II 7925', 725.0, 'Asteroid'),
    ('Chang''e 1', '2007-10-24', 'China', 'CAST (China) Lunar Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Chandrayaan-1', '2008-10-22', 'India', 'ISRO (India) Lunar Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Kepler', '2009-03-07', 'United States', 'Extrasolar Terrestrial Planet Detection Mission', FALSE, FALSE, NULL, NULL, NULL),
    ('Lunar Reconnaissance Orbiter', '2009-06-18', 'United States', 'Lunar Orbiter', FALSE, FALSE, 'Atlas V 401', 500.0, 'Moon'),
    ('LCROSS', '2009-06-18', 'United States', 'Lunar Impactor', FALSE, FALSE, 'Atlas V 401', 534.0, 'Moon'),
    ('Akatsuki/Planet-C', '2010-05-20', 'Japan', 'ISAS Venus Orbiter', FALSE, FALSE, NULL, NULL, 'Venus'),
    ('Chang''e 2', '2010-10-01', 'China', 'CAST (China) Lunar Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Juno', '2011-08-05', 'United States', 'Jupiter Orbiter', FALSE, FALSE, 'Atlas V', 1500.0, 'Jupiter'),
    ('GRAIL', '2011-09-10', 'United States', 'Lunar Orbiter', FALSE, FALSE, 'Delta II', 132.6, 'Moon'),
    ('Phobos-Grunt', '2011-11-08', 'Russia', 'Attempted Martian Moon Phobos Lander', TRUE, FALSE, NULL, NULL, 'Mars'),
    ('Yinghuo-1', '2011-11-08', 'China', 'Attempted Mars Orbiter', TRUE, FALSE, NULL, NULL, 'Mars'),
    ('Mars Science Laboratory', '2011-11-26', 'United States', 'Mars Rover', FALSE, FALSE, 'Atlas V', 750.0, 'Mars'),
    ('LADEE', '2013-09-06', 'United States', 'Lunar Orbiter', FALSE, FALSE, 'Minotaur 5', 248.2, 'Moon'),
    ('Mangalyaan', '2013-11-05', 'India', 'ISRO (India) Mars Orbiter', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('MAVEN', '2013-11-18', 'United States', 'Mars Scout Mission Orbiter', FALSE, FALSE, 'Atlas V 401', NULL, 'Mars'),
    ('Chang''e 3', '2013-12-01', 'China', 'Lunar Lander and Rover', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Chang''e 5 Test Vehicle', '2014-10-23', 'China', 'Lunar Flyby and Return', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Hayabusa 2', '2014-12-03', 'Japan', 'JAXA Asteroid Sample Return', FALSE, FALSE, NULL, NULL, 'Asteroid'),
    ('PROCYON', '2014-12-03', 'Japan', 'JAXA (Japan) Asteroid Flyby Mission', FALSE, FALSE, NULL, NULL, 'Asteroid'),
    ('ExoMars 2016', '2016-03-14', 'European Space Agency', 'ESA Mars Orbiter and Lander', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('OSIRIS-REx', '2016-09-08', 'United States', 'Sample Return Mission to Asteroid Bennu', FALSE, FALSE, 'Atlas V', 1528.0, 'Asteroid'),
    ('InSight', '2018-05-05', 'United States', 'Mars Lander', FALSE, FALSE, 'Atlas V 401', 360.0, 'Mars'),
    ('Queqiao', '2018-05-20', 'China', 'CNSA (China) Lunar Relay Satellite', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Parker Solar Probe', '2018-08-12', 'United States', 'Solar Orbiter - Venus Flybys', FALSE, FALSE, 'Delta IV', 685.0, 'Sun'),
    ('BepiColombo', '2018-10-19', 'European Space Agency', 'ESA and JAXA Mercury Orbiters', FALSE, FALSE, NULL, NULL, 'Mercury'),
    ('Chang''e 4', '2018-12-07', 'China', 'CNSA (China) Lunar Farside Lander and Rover', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Beresheet', '2019-02-22', 'Israel', 'SpaceIL and IAI (Israel) Lunar Lander', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Chandrayaan 2', '2019-07-22', 'India', 'ISRO (India) Moon Orbiter, Lander, and Rover', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Solar Orbiter', '2020-02-10', 'European Space Agency', 'ESA solar orbiting mission', FALSE, FALSE, NULL, NULL, 'Sun'),
    ('Hope', '2020-07-19', 'United Arab Emirates', 'United Arab Emirates Mars Orbiter', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('Tianwen 1', '2020-07-23', 'China', 'CNSA (China) Mars Orbiter and Rover', FALSE, FALSE, NULL, NULL, 'Mars'),
    ('Mars 2020', '2020-07-30', 'United States', 'Mars Rover and Rotorcraft', FALSE, FALSE, 'Atlas V', 1050.0, 'Mars'),
    ('Chang''e 5', '2020-11-23', 'China', 'CNSA (China) Lunar Sample Return Mission', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Q-PACE', '2021-01-17', 'United States', 'Microgravity Particle Collision Study CubeSat', FALSE, FALSE, 'LauncherOne', 3.0, NULL),
    ('Lucy', '2021-10-16', 'United States', 'Trojan Asteroid Flybys', FALSE, FALSE, 'Atlas V 401', 821.0, 'Asteroid'),
    ('Double Asteroid Redirection Test (DART)', '2021-11-24', 'United States', 'Asteroid Dimorphos Impactor', FALSE, FALSE, 'Falcon 9', 670.0, 'Asteroid'),
    ('LICIACube', '2021-11-24', 'Italy', 'Asteroid Dimorphos Imaging Cubesat', FALSE, FALSE, NULL, NULL, 'Asteroid'),
    ('James Webb Space Telescope', '2021-12-25', 'United States', 'L2 Orbiting Infrared Observatory', FALSE, FALSE, 'Ariane 5', 6500.0, 'Earth'),
    ('CAPSTONE', '2022-06-28', 'United States', 'Lunar Navigation Test Orbiter', FALSE, FALSE, 'Electron', 25.0, 'Moon'),
    ('Korea Pathfinder Lunar Orbiter (Danuri)', '2022-08-04', 'South Korea', 'KARI (South Korea) Lunar Orbiter', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('LunaH-Map', '2022-11-16', 'United States', 'Lunar Orbiting CubeSat', FALSE, FALSE, 'SLS Block 1 Crew', 14.0, 'Moon'),
    ('Lunar Ice Cube', '2022-11-16', 'United States', 'Lunar Orbiting CubeSat', FALSE, FALSE, 'SLS Block 1 Crew', 14.0, 'Moon'),
    ('NEA Scout', '2022-11-16', 'United States', 'Asteroid Flyby CubeSat', FALSE, FALSE, 'SLS Block 1 Crew', 14.0, 'Asteroid'),
    ('Lunar InfraRed imaging (LunIR)', '2022-11-16', 'United States', 'Lunar Flyby and Technology Test CubeSat', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('OMOTENASHI', '2022-11-16', 'Japan', 'JAXA (Japan) Lunar Lander CubeSat', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('EQUULEUS', '2022-11-16', 'Japan', 'JAXA (Japan) L2 Orbit Lunar CubeSat', FALSE, FALSE, NULL, NULL, 'Earth'),
    ('Artemis 1', '2022-11-16', 'United States', 'Lunar Test Flight', FALSE, FALSE, 'SLS Block 1 Crew', NULL, 'Moon'),
    ('Lunar Flashlight', '2022-12-11', 'United States', 'Lunar Orbiter CubeSat', FALSE, FALSE, 'Falcon 9 Full Thrust', 14.0, 'Moon'),
    ('Hakuto-R M1', '2022-12-11', 'Japan', 'Lunar Lander', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('JUpiter ICy moons Explorer (JUICE)', '2023-04-14', 'European Space Agency', 'ESA Ganymede-Callisto-Europa multiple flyby mission', FALSE, FALSE, NULL, NULL, 'Ganymede'),
    ('Chandrayaan 3', '2023-07-14', 'India', 'ISRO (India) Lunar Orbiter, Lander, and Rover', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Luna 25', '2023-08-10', 'Russia', 'Russian Lunar Lander', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('SLIM', '2023-09-06', 'Japan', 'JAXA (Japan) Lunar Lander', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Psyche', '2023-10-13', 'United States', 'Main Belt Asteroid Orbiter', FALSE, FALSE, 'Falcon 9 Heavy', 1400.0, 'Asteroid'),
    ('Peregrine Mission 1 (Astrobotic)', '2024-01-08', 'United States', 'Lunar Lander', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Intuitive Machines 1 (Odysseus)', '2024-02-15', 'United States', 'Lunar Lander', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Queqiao 2', '2024-03-20', 'China', 'CNSA (China) Lunar Relay Satellite', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Chang''e 6', '2024-05-03', 'China', 'CNSA (China) Lunar Sample Return Mission', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Hera', '2024-10-07', 'European Space Agency', 'ESA mission to asteroids Didymos and Dimorphos', FALSE, FALSE, NULL, NULL, 'Asteroid'),
    ('Europa Clipper', '2024-10-14', 'United States', 'Jupiter Orbiter - Multiple Europa Flybys', FALSE, FALSE, NULL, NULL, 'Jupiter'),
    ('M2/Resilience', '2025-01-15', 'Japan', 'JAXA (Japan) Lunar Lander and Rover', FALSE, FALSE, NULL, NULL, 'Moon'),
    ('Blue Ghost 1 (Firefly)', '2025-01-15', 'United States', 'Lunar Lander', FALSE, FALSE, 'Falcon 9', NULL, 'Moon'),
    ('Intuitive Machines 2 (PRIME-1)', '2025-02-26', 'United States', 'Lunar Lander', FALSE, FALSE, 'Falcon 9', NULL, 'Moon'),
    ('Lunar Trailblazer', '2025-02-26', 'United States', 'Lunar Orbiting Small Satellite', FALSE, FALSE, 'Falcon 9', 200.0, 'Moon')
) AS v(
    nom_mission, date_lancement, pays_operateur, type_mission,
    tentative, echec_lancement, lanceur, masse_kg, nom_corps_cible
)
LEFT JOIN corps_celeste c ON c.nom = v.nom_corps_cible;

UPDATE mission SET id_responsable = (SELECT id_utilisateur FROM utilisateur WHERE username = 's.curie')
WHERE nom_mission IN ('Mars 2020', 'Mars Science Laboratory', 'JUpiter ICy moons Explorer (JUICE)');
UPDATE mission SET id_responsable = (SELECT id_utilisateur FROM utilisateur WHERE username = 'tlenfant')
WHERE nom_mission IN ('Cassini', 'Rosetta', 'Voyager 1');
UPDATE mission SET id_responsable = (SELECT id_utilisateur FROM utilisateur WHERE username = 'admin')
WHERE nom_mission IN ('Artemis 1', 'Chang''e 5');

INSERT INTO instrument_scientifique (nom_instrument, type_mesure) VALUES
('SuperCam',      'Spectrométrie laser & Raman'),
('Mastcam-Z',     'Imagerie couleur stéréoscopique'),
('PIXL',          'Fluorescence X haute précision'),
('ChemCam',       'Spectroscopie laser LIBS'),
('ROLIS',         'Caméra de descente et surface'),
('JANUS',         'Caméra optique multispectrale'),
('Magnétomètre',  'Mesure des champs magnétiques planétaires');

INSERT INTO mission_instrument (id_mission, id_instrument, role)
SELECT m.id_mission, i.id_instrument, v.role
FROM (VALUES
    ('Mars 2020',                           'SuperCam',     'Minéralogie laser à distance'),
    ('Mars 2020',                           'Mastcam-Z',    'Stéréophotographie multispectrale'),
    ('Mars 2020',                           'PIXL',         'Analyse élémentaire microscopique'),
    ('Mars Science Laboratory',             'ChemCam',      'Composition chimique des roches'),
    ('Rosetta',                             'ROLIS',        'Imagerie in-situ du sol cométaire'),
    ('JUpiter ICy moons Explorer (JUICE)',  'JANUS',        'Cartographie optique globale de Ganymède'),
    ('JUpiter ICy moons Explorer (JUICE)',  'Magnétomètre', 'Champ magnétique jovien et de Ganymède'),
    ('Cassini',                             'Magnétomètre', 'Cartographie de la magnétosphère de Saturne'),
    ('Voyager 1',                           'Magnétomètre', 'Champs magnétiques planétaires et interstellaires')
) AS v(nom_mission, nom_instrument, role)
INNER JOIN mission m ON m.nom_mission = v.nom_mission
INNER JOIN instrument_scientifique i ON i.nom_instrument = v.nom_instrument;

INSERT INTO echantillon (code_tube, type_roche, masse_grammes, id_mission)
SELECT v.code_tube, v.type_roche, v.masse_grammes, m.id_mission
FROM (VALUES
    ('PER-01-ROU', 'Basalte magmatique martien (cratère Jezero)',   8.24, 'Mars 2020'),
    ('APO-11-MAR', 'Basalte lunaire (Mer de la Tranquillité)', 21550.00, 'Apollo 11'),
    ('OSR-01-BEN', 'Régolithe carboné (astéroïde Bennu)',       121.60, 'OSIRIS-REx'),
    ('HYB-02-RYU', 'Matériau primitif carboné (Ryugu)',           5.40, 'Hayabusa 2'),
    ('STD-01-WLD', 'Poussières cométaires (comète Wild 2)',       0.01, 'Stardust')
) AS v(code_tube, type_roche, masse_grammes, nom_mission)
INNER JOIN mission m ON m.nom_mission = v.nom_mission;
"""

if __name__ == "__main__":
    main()
