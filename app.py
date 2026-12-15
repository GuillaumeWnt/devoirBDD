"""Projet BDD PostgreSQL — Exploration Spatiale (version simple pour débutant Python).

Lancement :
  uv run python app.py
  # ou avec venv + pip : python app.py
"""

import psycopg

# ====================================================================
# 1. PARAMÈTRES DE CONNEXION POSTGRESQL (à modifier selon votre PC)
# ====================================================================

HOST = "localhost"
PORT = 5432
DBNAME = "exploration_spatiale"
USER = "postgres"
PASSWORD = "EcranVoiture"  # Mot de passe local (pédagogique)


def connecter(nom_base=DBNAME, autocommit=False):
    return psycopg.connect(
        host=HOST,
        port=PORT,
        dbname=nom_base,
        user=USER,
        password=PASSWORD,
        autocommit=autocommit,
    )


def preparer_base():
    # Étape 1 : créer la base si elle n'existe pas encore
    conn_pg = connecter("postgres", autocommit=True)
    cur_pg = conn_pg.cursor()
    cur_pg.execute("SELECT 1 FROM pg_database WHERE datname = %s;", (DBNAME,))
    if cur_pg.fetchone() is None:
        cur_pg.execute("CREATE DATABASE exploration_spatiale;")
        print("Base 'exploration_spatiale' créée.")
    cur_pg.close()
    conn_pg.close()

    # Étape 2 : se connecter à la base et créer les tables + données si besoin
    conn = connecter()
    cur = conn.cursor()
    cur.execute("SELECT to_regclass('public.profil');")
    existe = cur.fetchone()[0] is not None

    if not existe or input("Base déjà prête. Tout réinitialiser ? (o/N) : ").lower() == "o":
        cur.execute(SQL_SCHEMA)
        cur.execute(SQL_SEED)
        conn.commit()
        print("Tables (8), index (2) et données (279 missions) chargés.")

    cur.close()
    return conn


def afficher(cur, titre):
    """Affiche simplement toutes les lignes renvoyées par un SELECT."""
    print("\n--- " + titre + " ---")
    # cur.execute("SELECT ...") prépare les résultats côté PostgreSQL sans encore les envoyer à Python.
    # cur.fetchall() ("fetch all" = tout récupérer) télécharge TOUTES les lignes dans une liste Python.
    # Chaque ligne de cette liste est un tuple de valeurs, ex. : ('Mars 2020', 'United States').
    lignes = cur.fetchall()
    if len(lignes) == 0:
        print("(Aucun résultat)")
        return
    for ligne in lignes:
        print(" | ".join(str(x) for x in ligne))


# ====================================================================
# 2. UTILISATEURS : CONNEXION, CRÉATION, MODIFICATION, SUPPRESSION (MD5)
#    (Centralisé ici, accessible depuis l'écran d'accueil uniquement)
# ====================================================================


def lister_utilisateurs(conn):
    cur = conn.cursor()
    # Les triples guillemets """ ... """ permettent en Python d'écrire une chaîne de texte
    # sur plusieurs lignes (pratique pour garder une requête SQL propre et lisible).
    cur.execute(
        """
        SELECT u.username, u.nom_complet, p.nom_profil, LEFT(u.password_hash, 10)
        FROM utilisateur u
        JOIN profil p ON u.id_profil = p.id_profil
        ORDER BY u.id_utilisateur;
        """
    )
    afficher(cur, "UTILISATEURS (username | nom | profil | début hash MD5)")
    cur.close()


def verifier_admin(cur):
    """Vérifie des identifiants administrateur et renvoie True si valides."""
    admin_u = input("Identifiant admin : ")
    admin_m = input("Mot de passe admin : ")
    cur.execute(
        """
        SELECT 1 FROM utilisateur u
        JOIN profil p ON u.id_profil = p.id_profil
        WHERE u.username = %s AND u.password_hash = md5(%s) AND p.peut_supprimer = TRUE;
        """,
        (admin_u, admin_m),
    )
    # Après un SELECT, on vérifie si une ligne a été trouvée avec cur.fetchone() is not None.
    return cur.fetchone() is not None


def se_connecter(conn):
    print("\nComptes démo : tlenfant/password (admin) | s.curie/science123 | invite/invite123")
    username = input("Identifiant : ")
    mdp = input("Mot de passe : ")

    cur = conn.cursor()
    # Chaque %s dans la requête SQL est un emplacement réservé (placeholder) rempli par le tuple
    # (username, mdp) passé en 2e argument : le 1er %s reçoit username, le 2e %s reçoit mdp.
    # psycopg échappe automatiquement les caractères spéciaux (ex. apostrophes) et bloque
    # les injections SQL (on n'écrit jamais de f-string directement dans du SQL).
    cur.execute(
        """
        SELECT u.id_utilisateur, u.username, u.nom_complet,
               p.nom_profil, p.peut_ecrire, p.peut_supprimer
        FROM utilisateur u
        JOIN profil p ON u.id_profil = p.id_profil
        WHERE u.username = %s AND u.password_hash = md5(%s);
        """,
        (username, mdp),
    )
    # cur.fetchone() ("fetch one") ne récupère qu'UNE SEULE ligne sous forme de tuple
    # (ici : (id, username, nom, profil, peut_ecrire, peut_supprimer)).
    # Si aucun utilisateur ne correspond, fetchone() renvoie None.
    row = cur.fetchone()
    # cur.close() ferme le curseur pour libérer la mémoire en Python et côté PostgreSQL
    # dès qu'on a fini d'utiliser cette requête (même principe que fermer un fichier).
    cur.close()

    if row is None:
        print("Identifiant ou mot de passe incorrect.")
        return None

    user = {
        "id": row[0],
        "username": row[1],
        "nom": row[2],
        "profil": row[3],
        "ecrire": row[4],
        "supprimer": row[5],
    }
    print("Connecté :", user["nom"], "(" + user["profil"] + ")")
    return user


def creer_utilisateur(conn):
    print("\nProfils : 1 = administrateur | 2 = scientifique | 3 = observateur")
    username = input("Nouvel identifiant : ")
    nom = input("Nom complet : ")
    mdp = input("Mot de passe : ")
    id_profil = int(input("Numéro du profil (1, 2 ou 3) : "))

    cur = conn.cursor()
    try:
        cur.execute(
            """
            INSERT INTO utilisateur (username, nom_complet, password_hash, id_profil)
            VALUES (%s, %s, md5(%s), %s);
            """,
            (username, nom, mdp, id_profil),
        )
        # Pourquoi n'y a-t-il pas de BEGIN ici contrairement à 01_schema.sql ?
        # Parce qu'avec autocommit=False (le défaut de psycopg), Python envoie AUTOMATIQUEMENT
        # un "BEGIN" caché dès la première requête cur.execute(...).
        # Il suffit donc d'appeler conn.commit() pour valider définitivement la transaction
        # (ou conn.rollback() dans le bloc except pour tout annuler en cas d'erreur).
        conn.commit()
        print("Utilisateur créé :", username)
    except psycopg.Error as err:
        conn.rollback()
        print("Erreur SQL :", err)
    cur.close()


def modifier_utilisateur(conn):
    """Modifie un compte (nom, mot de passe ou profil) avec MDP du compte ou en mode admin."""
    lister_utilisateurs(conn)
    cible = input("Identifiant à modifier : ")
    mode = input("1 = Mot de passe du compte | 2 = Compte admin (sans MDP du compte) : ")

    cur = conn.cursor()
    try:
        if mode == "1":
            mdp_actuel = input("Mot de passe actuel du compte : ")
            cur.execute(
                "SELECT 1 FROM utilisateur WHERE username = %s AND password_hash = md5(%s);",
                (cible, mdp_actuel),
            )
            if cur.fetchone() is None:
                print("Compte introuvable ou mot de passe incorrect.")
                cur.close()
                return
        elif mode == "2":
            if not verifier_admin(cur):
                print("Accès refusé : identifiants admin invalides.")
                cur.close()
                return
        else:
            cur.close()
            return

        nouveau_nom = input("Nouveau nom complet (Entrée pour ne pas changer) : ") or None
        nouveau_mdp = input("Nouveau mot de passe (Entrée pour ne pas changer) : ") or None
        profil_txt = input("Nouveau profil 1/2/3 (Entrée pour ne pas changer) : ")
        nouveau_profil = int(profil_txt) if profil_txt else None

        # COALESCE(a, b) garde a s'il n'est pas NULL, sinon conserve l'ancienne valeur b.
        # En PostgreSQL, md5(NULL) vaut NULL, donc le mot de passe reste inchangé si vide.
        cur.execute(
            """
            UPDATE utilisateur
            SET nom_complet = COALESCE(%s, nom_complet),
                password_hash = COALESCE(md5(%s), password_hash),
                id_profil = COALESCE(%s, id_profil)
            WHERE username = %s;
            """,
            (nouveau_nom, nouveau_mdp, nouveau_profil, cible),
        )
        conn.commit()
        if cur.rowcount > 0:
            print("Compte modifié :", cible)
        else:
            print("Compte introuvable.")
    except (ValueError, psycopg.Error) as err:
        conn.rollback()
        print("Erreur :", err)
    cur.close()


def supprimer_utilisateur(conn):
    """Supprime un compte : mot de passe du compte requis, ou mode admin sans MDP du compte."""
    lister_utilisateurs(conn)
    cible = input("Identifiant à supprimer : ")
    mode = input("1 = Mot de passe du compte | 2 = Compte admin (sans MDP du compte) : ")
    cur = conn.cursor()

    try:
        if mode == "1":
            mdp = input("Mot de passe du compte à supprimer : ")
            cur.execute(
                "DELETE FROM utilisateur WHERE username = %s AND password_hash = md5(%s);",
                (cible, mdp),
            )
        elif mode == "2":
            # Différence entre "cur.fetchone() is None" et "cur.rowcount > 0" :
            # - cur.fetchone() is None s'utilise après un SELECT (ici dans verifier_admin) :
            #   on lit la ligne retournée par le SELECT ; s'il n'y a rien, fetchone() vaut None.
            # - cur.rowcount > 0 s'utilise après un DELETE / UPDATE / INSERT (qui ne renvoient
            #   pas de lignes) : rowcount indique combien de lignes PostgreSQL a modifiées/supprimées.
            if not verifier_admin(cur):
                print("Accès refusé : identifiants admin invalides.")
                cur.close()
                return
            cur.execute("DELETE FROM utilisateur WHERE username = %s;", (cible,))
        else:
            cur.close()
            return

        conn.commit()
        if cur.rowcount > 0:
            print("Compte supprimé :", cible)
        else:
            print("Aucun compte supprimé (introuvable ou mauvais mot de passe).")
    except psycopg.Error as err:
        conn.rollback()
        print("Erreur SQL :", err)
    cur.close()


def ecran_accueil(conn):
    """Seul endroit pour gérer les utilisateurs (créer, modifier, supprimer) et se connecter."""
    while True:
        print("\n=== ACCUEIL ===")
        print("1. Se connecter")
        print("2. Créer un utilisateur")
        print("3. Modifier un utilisateur")
        print("4. Supprimer un utilisateur")
        print("5. Lister les utilisateurs")
        print("0. Quitter")
        choix = input("Choix : ")

        if choix == "0":
            return None
        elif choix == "1":
            user = se_connecter(conn)
            if user is not None:
                return user
        elif choix == "2":
            creer_utilisateur(conn)
        elif choix == "3":
            modifier_utilisateur(conn)
        elif choix == "4":
            supprimer_utilisateur(conn)
        elif choix == "5":
            lister_utilisateurs(conn)


# ====================================================================
# 3. SAISIR, MODIFIER ET SUPPRIMER DES DONNÉES (CRUD)
# ====================================================================


def voir_dernieres_missions(conn):
    cur = conn.cursor()
    cur.execute(
        """
        SELECT m.id_mission, m.nom_mission, m.date_lancement, m.pays_operateur, m.type_mission
        FROM mission m
        ORDER BY m.id_mission DESC
        LIMIT 10;
        """
    )
    afficher(cur, "10 DERNIÈRES MISSIONS EN BASE")
    cur.close()


def saisir_donnees(conn, user):
    if not user["ecrire"]:
        print("Accès refusé : votre profil est en lecture seule.")
        return

    choix = input("1 = Nouvelle mission | 2 = Nouvel échantillon (1:1) : ")
    cur = conn.cursor()

    try:
        if choix == "1":
            cur.execute("SELECT id_corps, nom FROM corps_celeste ORDER BY id_corps;")
            afficher(cur, "CORPS CÉLESTES")
            nom = input("Nom de la mission : ")
            date_l = input("Date (AAAA-MM-JJ, ou Entrée si vide) : ") or None
            pays = input("Pays / agence : ")
            type_m = input("Type de mission : ")
            corps_txt = input("ID du corps ciblé (ou Entrée si vide) : ")
            id_corps = int(corps_txt) if corps_txt else None

            cur.execute(
                """
                INSERT INTO mission (nom_mission, date_lancement, pays_operateur, type_mission, id_corps, id_responsable)
                VALUES (%s, %s, %s, %s, %s, %s);
                """,
                (nom, date_l, pays, type_m, id_corps, user["id"]),
            )
            conn.commit()
            print("Mission ajoutée !")
            voir_dernieres_missions(conn)

        elif choix == "2":
            voir_dernieres_missions(conn)
            id_m = int(input("ID de la mission : "))
            code = input("Code du tube (ex. CHG-05-OCE) : ")
            roche = input("Type de roche : ")
            masse = float(input("Masse en grammes : "))

            cur.execute(
                """
                INSERT INTO echantillon (code_tube, type_roche, masse_grammes, id_mission)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (id_mission) DO UPDATE
                    SET code_tube = EXCLUDED.code_tube,
                        type_roche = EXCLUDED.type_roche,
                        masse_grammes = EXCLUDED.masse_grammes;
                """,
                (code, roche, masse, id_m),
            )
            conn.commit()
            print("Échantillon enregistré !")
    except (ValueError, psycopg.Error) as err:
        conn.rollback()
        print("Erreur :", err)
    cur.close()


def modifier_donnees(conn, user):
    if not user["ecrire"]:
        print("Accès refusé : votre profil est en lecture seule.")
        return

    voir_dernieres_missions(conn)
    id_m = int(input("ID de la mission à modifier : "))
    nouveau_type = input("Nouveau type de mission : ")

    cur = conn.cursor()
    try:
        cur.execute("SELECT nom_mission, type_mission FROM mission WHERE id_mission = %s;", (id_m,))
        avant = cur.fetchone()
        if avant is None:
            print("Mission introuvable.")
        else:
            cur.execute("UPDATE mission SET type_mission = %s WHERE id_mission = %s;", (nouveau_type, id_m))
            conn.commit()
            print("Avant :", avant)
            print("Après :", (avant[0], nouveau_type))
    except psycopg.Error as err:
        conn.rollback()
        print("Erreur SQL :", err)
    cur.close()


def supprimer_donnees(conn, user):
    if not user["supprimer"]:
        print("Accès refusé : réservé aux administrateurs.")
        return

    voir_dernieres_missions(conn)
    id_m = int(input("ID de la mission à supprimer : "))

    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM mission WHERE id_mission = %s;", (id_m,))
        conn.commit()
        cur.execute("SELECT COUNT(*) FROM mission WHERE id_mission = %s;", (id_m,))
        restant = cur.fetchone()[0]
        print("Mission supprimée. Lignes restantes avec cet ID :", restant)
    except psycopg.Error as err:
        conn.rollback()
        print("Erreur SQL :", err)
    cur.close()


# ====================================================================
# 4. LES 3 ÉTATS SQL
# ====================================================================


def produire_etats(conn):
    cur = conn.cursor()

    # État 1 : INNER JOIN sur 5 tables
    cur.execute(
        """
        SELECT m.nom_mission, c.nom, COALESCE(u.nom_complet, 'Non assigné'), i.nom_instrument, mi.role
        FROM mission m
        INNER JOIN corps_celeste c ON m.id_corps = c.id_corps
        LEFT JOIN utilisateur u ON m.id_responsable = u.id_utilisateur
        INNER JOIN mission_instrument mi ON m.id_mission = mi.id_mission
        INNER JOIN instrument_scientifique i ON mi.id_instrument = i.id_instrument
        WHERE m.echec_lancement = FALSE
        ORDER BY m.date_lancement DESC;
        """
    )
    afficher(cur, "ÉTAT 1 (INNER JOIN) : Missions suivies et instruments")

    # État 2 : LEFT JOIN + GROUP BY (conserve Uranus et Neptune à 0)
    cur.execute(
        """
        SELECT c.nom, c.type_corps, COUNT(m.id_mission)
        FROM corps_celeste c
        LEFT JOIN mission m ON c.id_corps = m.id_corps
        GROUP BY c.nom, c.type_corps
        ORDER BY COUNT(m.id_mission) DESC;
        """
    )
    afficher(cur, "ÉTAT 2 (LEFT JOIN) : Nombre de missions par astre")

    # État 3 : GROUP BY + HAVING
    cur.execute(
        """
        SELECT c.nom, COUNT(e.id_echantillon), ROUND(SUM(e.masse_grammes), 2), ROUND(AVG(e.masse_grammes), 2)
        FROM corps_celeste c
        INNER JOIN mission m ON c.id_corps = m.id_corps
        INNER JOIN echantillon e ON m.id_mission = e.id_mission
        GROUP BY c.nom
        HAVING COUNT(e.id_echantillon) >= 1
        ORDER BY SUM(e.masse_grammes) DESC;
        """
    )
    afficher(cur, "ÉTAT 3 (GROUP BY + HAVING) : Bilan des échantillons (astre | nb | total g | moyenne g)")
    cur.close()


# ====================================================================
# 5. PLUS COURT CHEMIN : ALGORITHME DE DIJKSTRA SIMPLE (SANS HEAPQ)
# ====================================================================


def dijkstra(graphe, depart, arrivee, critere):
    """Trouve le plus court chemin selon le critère ('1' = delta_v, '2' = jours)."""
    distances = {depart: 0.0}
    precedents = {}
    non_visites = list(graphe.keys())

    while non_visites:
        # 1. Trouver l'astre non visité ayant la plus petite distance
        actuel = None
        for astre in non_visites:
            if astre in distances and (actuel is None or distances[astre] < distances[actuel]):
                actuel = astre

        if actuel is None or actuel == arrivee:
            break
        non_visites.remove(actuel)

        # 2. Regarder tous les voisins accessibles depuis cet astre
        for voisin, dv, jours in graphe[actuel]:
            poids = dv if critere == "1" else jours
            nouvelle_dist = distances[actuel] + poids
            if voisin not in distances or nouvelle_dist < distances[voisin]:
                distances[voisin] = nouvelle_dist
                precedents[voisin] = (actuel, dv, jours)

    if arrivee not in distances:
        return None

    # 3. Reconstruire le chemin de la fin vers le début
    chemin = []
    etape = arrivee
    while etape != depart:
        prec, dv, jours = precedents[etape]
        chemin.append((prec, etape, dv, jours))
        etape = prec
    chemin.reverse()
    return chemin


def lancer_dijkstra(conn):
    cur = conn.cursor()
    cur.execute("SELECT id_corps, nom FROM corps_celeste ORDER BY id_corps;")
    corps = {}
    graphe = {}
    for id_c, nom in cur.fetchall():
        corps[id_c] = nom
        graphe[nom] = []

    cur.execute(
        """
        SELECT cd.nom, ca.nom, t.delta_v_ms, t.duree_jours
        FROM trajectoire_orbitale t
        JOIN corps_celeste cd ON t.id_corps_depart = cd.id_corps
        JOIN corps_celeste ca ON t.id_corps_arrivee = ca.id_corps;
        """
    )
    for dep, arr, dv, jours in cur.fetchall():
        graphe[dep].append((arr, float(dv), float(jours)))
    cur.close()

    print("\nAstres :", corps)
    dep = corps[int(input("ID départ (ex. 3 pour Earth) : "))]
    arr = corps[int(input("ID arrivée (ex. 5 pour Jupiter) : "))]
    critere = input("Critère (1 = Delta-v | 2 = Durée en jours) : ")

    chemin = dijkstra(graphe, dep, arr, critere)
    if chemin is None:
        print("Aucun chemin trouvé.")
        return

    total_dv = 0
    total_jours = 0
    print(f"\nMeilleur chemin de {dep} vers {arr} :")
    for u, v, dv, jours in chemin:
        print(f"  {u} -> {v} ({dv} m/s, {jours} jours)")
        total_dv += dv
        total_jours += jours
    print(f"TOTAL : {total_dv} m/s | {total_jours} jours")


# ====================================================================
# 6. LES 2 INDEX ET EXPLAIN ANALYZE
# ====================================================================
# QU'EST-CE QU'UN INDEX SQL ? (explication simple)
#   Imaginez un gros livre de 1000 pages sans sommaire : pour trouver un mot,
#   vous devez lire toutes les pages une par une (en SQL = "Seq Scan", lecture séquentielle).
#   Un INDEX SQL est comme l'index alphabétique à la fin du livre : PostgreSQL range les
#   valeurs d'une colonne dans un arbre trié (B-Tree) pour sauter directement aux bonnes lignes
#   ("Index Scan") sans tout relire.
#
# POURQUOI SEULEMENT 2 INDEX CRÉÉS MANUELLEMENT ICI ?
#   - PostgreSQL crée DÉJÀ automatiquement un index pour chaque PRIMARY KEY et chaque UNIQUE.
#   - En revanche, il ne crée PAS d'index automatique pour les clés étrangères ni pour les
#     colonnes filtrées dans WHERE/ORDER BY.
#   - Dans SQL_SCHEMA (en bas du fichier), on a donc ajouté 2 index sur la table mission :
#       1) idx_mission_id_corps  : accélère les jointures mission <-> corps_celeste.
#       2) idx_mission_pays_date : accélère les recherches par pays triées par date récente.


def voir_index(conn):
    cur = conn.cursor()

    # 1) pg_indexes est une table système interne de PostgreSQL qui liste tous les index.
    #    WHERE indexname LIKE 'idx_%' permet d'afficher uniquement NOS 2 index créés à la main
    #    (sans afficher les index automatiques des PRIMARY KEY et UNIQUE).
    cur.execute("SELECT indexname, indexdef FROM pg_indexes WHERE indexname LIKE 'idx_%';")
    afficher(cur, "LES 2 INDEX CRÉÉS SUR MISSION")

    # 2) EXPLAIN ANALYZE ne renvoie pas les missions elles-mêmes :
    #    il exécute la requête SELECT et demande à PostgreSQL d'expliquer COMMENT il l'a exécutée :
    #      - la stratégie choisie : "Seq Scan" (lit toute la table) ou "Index Scan" (utilise l'index),
    #      - le nombre de lignes réellement parcourues,
    #      - le temps réel mesuré ("Execution Time" en millisecondes).
    #    Note : sur une petite table de 279 lignes, PostgreSQL peut choisir "Seq Scan" car lire
    #    toute la table en 1 fois va déjà très vite ; l'index devient crucial sur de gros volumes.
    # 2a) Plan normal (sur 279 lignes, PostgreSQL choisit souvent Seq Scan + Sort)
    requete_explain = """
        EXPLAIN ANALYZE
        SELECT nom_mission, date_lancement
        FROM mission
        WHERE pays_operateur = 'United States'
        ORDER BY date_lancement DESC;
    """
    cur.execute(requete_explain)
    afficher(cur, "EXPLAIN ANALYZE — Plan normal choisi par PostgreSQL")

    # 2b) Plan en forçant l'index (uniquement pour la démo pédagogique) :
    #     On sépare les 3 cur.execute() car si on les collait dans un seul cur.execute(),
    #     cur.fetchall() lirait le résultat du dernier "SET" (qui ne renvoie aucune ligne).
    cur.execute("SET enable_seqscan = off;")
    cur.execute(requete_explain)
    afficher(cur, "EXPLAIN ANALYZE — Avec Index Scan forcé (enable_seqscan = off)")
    cur.execute("SET enable_seqscan = on;")  # Toujours réactiver juste après !
    cur.close()


# ====================================================================
# 7. MENU PRINCIPAL
# ====================================================================


def main():
    conn = preparer_base()
    user = ecran_accueil(conn)
    if user is None:
        conn.close()
        return

    while True:
        print(f"\n=== MENU ({user['nom']} - {user['profil']}) ===")
        print("1. Saisir des données (mission ou échantillon)")
        print("2. Modifier une mission")
        print("3. Supprimer une mission")
        print("4. Produire les 3 états SQL")
        print("5. Plus court chemin (Dijkstra)")
        print("6. Voir les 2 index et EXPLAIN ANALYZE")
        print("7. Retour à l'accueil (changer ou gérer les utilisateurs)")
        print("0. Quitter")
        choix = input("Votre choix : ")

        if choix == "0":
            break
        elif choix == "1":
            saisir_donnees(conn, user)
        elif choix == "2":
            modifier_donnees(conn, user)
        elif choix == "3":
            supprimer_donnees(conn, user)
        elif choix == "4":
            produire_etats(conn)
        elif choix == "5":
            lancer_dijkstra(conn)
        elif choix == "6":
            voir_index(conn)
        elif choix == "7":
            # Retour à l'unique écran qui gère les comptes (connexion / créer / modifier / supprimer)
            user = ecran_accueil(conn)
            if user is None:
                break

    conn.close()
    print("Au revoir !")


# ====================================================================
# 8. SQL EMBARQUÉ (8 TABLES + 2 INDEX + 279 MISSIONS)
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

-- 2 index secondaires simples et utiles sur la table principale mission
CREATE INDEX idx_mission_id_corps ON mission (id_corps);
CREATE INDEX idx_mission_pays_date ON mission (pays_operateur, date_lancement DESC);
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
