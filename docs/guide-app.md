# Guide Pratique & Lecture du Code : `app.py`

> **Objectif :** savoir lancer et utiliser [`app.py`](../app.py) en 1 minute, visualiser le déroulement des menus sur un graphe simple, puis comprendre son organisation **bloc par bloc** et **fonction par fonction**.  
> 👉 Pour des exemples concrets de saisie sur chaque bouton, voir [`docs/guide-options-app.md`](guide-options-app.md).

---

## 1. Comment lancer `app.py` ?

### Étape 1 — Vérifier la connexion PostgreSQL
1. Assurez-vous que **PostgreSQL** est démarré sur votre poste.
2. Ouvrez [`app.py`](../app.py#L26-L32) et vérifiez `DB_CONFIG["password"]` :

```python
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "exploration_spatiale",
    "user": "postgres",
    "password": "postgres",  # À adapter si votre mot de passe local diffère
}
```

### Étape 2 — Exécuter le script (2 méthodes au choix)

| Méthode | Commandes PowerShell (depuis `devoirBDD/`) |
| :--- | :--- |
| **Moderne (`uv`, recommandée)** | `uv sync`<br/>`uv run python app.py` |
| **Classique (`venv` + `pip`)** | `python -m venv .venv`<br/>`.\.venv\Scripts\Activate.ps1`<br/>`pip install -r requirements.txt`<br/>`python app.py` |

> **100 % autonome :** au premier lancement, `app.py` crée automatiquement la base `exploration_spatiale` (si absente) et charge les **8 tables**, les **2 index** et les **279 missions** depuis le SQL embarqué (aucun fichier externe lu).

---

## 2. Comptes de démonstration & droits

| Identifiant | Mot de passe | Profil | Ce qu'il peut faire |
| :--- | :--- | :--- | :--- |
| `tlenfant` | `password` | `administrateur` | Tout (`1` à `7`), suppression de missions (`3`) et suppression d'utilisateurs sans leur mot de passe (`6`) |
| `admin` | `admin123` | `administrateur` | Tout (`1` à `7`) |
| `s.curie` | `science123` | `scientifique` | Lecture + saisie (`1`) + modification (`2`) ; **suppression de mission (`3`) refusée** |
| `invite` | `invite123` | `observateur` | Lecture seule (`4`, `5`, `7`) ; **saisie (`1`), modification (`2`) et suppression (`3`) refusées** |

---

## 3. Déroulement de l'application (graphe des menus)

```mermaid
flowchart TD
    START(["Lancement : app.py"]) --> CHKDB{"Base 'exploration_spatiale'<br/>existe-t-elle ?"}
    CHKDB -- "Non" --> CRDB["CREATE DATABASE<br/>(via base 'postgres')"]
    CHKDB -- "Oui" --> CHKTBL{"Table 'profil'<br/>déjà créée ?"}
    CRDB --> INITS["Exécution atomique<br/>SQL_SCHEMA + SQL_SEED"]
    CHKTBL -- "Non" --> INITS
    CHKTBL -- "Oui" --> ASKRES{"Réinitialiser toutes<br/>les tables ? (o/N)"}
    ASKRES -- "o" --> INITS
    ASKRES -- "N (défaut)" --> ACCUEIL
    INITS --> ACCUEIL

    ACCUEIL{"ÉCRAN D'ACCUEIL<br/>1=Se connecter | 2=Créer utilisateur<br/>3=Supprimer utilisateur | 0=Quitter"}
    ACCUEIL -- "0" --> EXIT(["Fin du programme"])
    ACCUEIL -- "2 / 3" --> GACC["Créer / Supprimer compte<br/>(MDP du compte ou Admin)"]
    GACC --> ACCUEIL
    ACCUEIL -- "1 : Auth MD5 OK" --> MENU{"MENU PRINCIPAL<br/>(boucle while True)"}

    MENU -- "0" --> EXIT
    MENU -- "1" --> O1["1. Saisir des données<br/>(1=Mission + preuve | 2=Échantillon 1:1)"]
    MENU -- "2" --> O2["2. Modifier des données<br/>(Mission : Avant / Après)"]
    MENU -- "3" --> O3["3. Supprimer des données<br/>(Admin : Mission + COUNT=0)"]
    MENU -- "4" --> O4["4. Produire les 3 états SQL<br/>(INNER JOIN, LEFT JOIN, GROUP BY+HAVING)"]
    MENU -- "5" --> O5["5. Plus court chemin : Dijkstra<br/>(1=Delta-v | 2=Durée)"]
    MENU -- "6" --> O6["6. Gérer les utilisateurs<br/>(Lister | 1=Créer | 2=Supprimer)"]
    MENU -- "7" --> O7["7. Voir les 2 index<br/>et EXPLAIN ANALYZE"]

    O1 --> MENU
    O2 --> MENU
    O3 --> MENU
    O4 --> MENU
    O5 --> MENU
    O6 --> MENU
    O7 --> MENU
```

---

## 4. Structure de `app.py` : bloc par bloc et fonction par fonction

[`app.py`](../app.py) est volontairement écrit de manière **simple et directe** (style étudiant), découpé en **9 blocs** : 8 blocs Python (~700 lignes) et 1 bloc SQL embarqué à la fin.

### Carte rapide des 9 blocs

| Bloc | Lignes | Rôle |
| :---: | :---: | :--- |
| **1** | [`L22-L73`](../app.py#L22-L73) | Configuration `DB_CONFIG`, connexion, création auto de la base et initialisation SQL |
| **2** | [`L75-L115`](../app.py#L75-L115) | Outils simples : affichage tabulaire, vérification des droits, saisie masquée de mot de passe |
| **3** | [`L117-L287`](../app.py#L117-L287) | Écran d'accueil, authentification MD5, création et suppression d'utilisateurs |
| **4** | [`L289-L468`](../app.py#L289-L468) | CRUD : voir les dernières missions, saisir (mission / échantillon 1:1), modifier, supprimer |
| **5** | [`L470-L527`](../app.py#L470-L527) | Production des **3 états SQL** multi-tables (`INNER JOIN`, `LEFT JOIN`, `GROUP BY + HAVING`) |
| **6** | [`L529-L614`](../app.py#L529-L614) | Graphe orbital et **algorithme de Dijkstra** (`dijkstra()` + `calculer_itineraire()`) |
| **7** | [`L616-L647`](../app.py#L616-L647) | Inspection des **2 index secondaires** et exécution d'un `EXPLAIN ANALYZE` simple |
| **8** | [`L649-L705`](../app.py#L649-L705) | Point d'entrée `main()` : démarrage + boucle `while True` avec un simple `if / elif` |
| **9** | [`L707-L1203`](../app.py#L707-L1203) | Constantes SQL brutes : `SQL_SCHEMA` (8 tables + 2 index) et `SQL_SEED` (15 astres + 279 missions) |

### Détail fonction par fonction

| Bloc | Fonction | Lignes | Rôle |
| :---: | :--- | :---: | :--- |
| 1 | `connecter(dbname, autocommit)` | [`L35-L44`](../app.py#L35-L44) | Ouvre une connexion PostgreSQL à partir de `DB_CONFIG`. |
| 1 | `creer_base_si_absente()` | [`L47-L54`](../app.py#L47-L54) | Crée `exploration_spatiale` via la base système `postgres` si elle n'existe pas. |
| 1 | `initialiser_bdd(conn)` | [`L57-L72`](../app.py#L57-L72) | Exécute `SQL_SCHEMA` + `SQL_SEED` en une transaction (auto si vide, confirmation sinon). |
| 2 | `afficher_tableau(conn, titre, requete, params)` | [`L80-L99`](../app.py#L80-L99) | Exécute un `SELECT` et affiche les colonnes alignées dans le terminal. |
| 2 | `a_droit(user, droit)` | [`L102-L107`](../app.py#L102-L107) | Vérifie `user["ecrire"]` ou `user["supprimer"]`, sinon affiche `[ACCÈS REFUSÉ]`. |
| 2 | `lire_mdp(message)` | [`L110-L114`](../app.py#L110-L114) | Lit un mot de passe sans l'afficher à l'écran (`getpass`). |
| 3 | `lister_utilisateurs(conn)` | [`L122-L133`](../app.py#L122-L133) | Affiche les comptes, leur profil et un extrait du hash MD5. |
| 3 | `se_connecter(conn)` | [`L136-L167`](../app.py#L136-L167) | Vérifie `username` + `md5(%s)` et renvoie le dictionnaire `user`. |
| 3 | `creer_utilisateur(conn)` | [`L170-L201`](../app.py#L170-L201) | Affiche les 3 profils et insère un compte avec `md5(%s)`. |
| 3 | `supprimer_utilisateur(conn, user)` | [`L204-L261`](../app.py#L204-L261) | Supprime un compte : mot de passe du compte requis, ou sans mot de passe du compte en administrateur. |
| 3 | `menu_accueil(conn)` | [`L264-L286`](../app.py#L264-L286) | Menu au démarrage (`1` Connexion, `2` Créer, `3` Supprimer, `0` Quitter). |
| 4 | `voir_dernieres_missions(conn, limite)` | [`L294-L324`](../app.py#L294-L324) | Affiche les dernières missions ajoutées (`ORDER BY id_mission DESC`) ou filtre par mot-clé. |
| 4 | `saisir_donnees(conn, user)` | [`L327-L405`](../app.py#L327-L405) | **Option 1** : ajoute une mission (+ preuve immédiate des 5 dernières) ou un échantillon `1:1` (UPSERT). |
| 4 | `modifier_donnees(conn, user)` | [`L408-L438`](../app.py#L408-L438) | **Option 2** : modifie le type d'une mission et affiche **Avant** / **Après** (`RETURNING`). |
| 4 | `supprimer_donnees(conn, user)` | [`L441-L467`](../app.py#L441-L467) | **Option 3** (`admin`) : supprime une mission puis vérifie `SELECT COUNT(*) = 0`. |
| 5 | `produire_etats(conn)` | [`L475-L526`](../app.py#L475-L526) | **Option 4** : affiche État 1 (`INNER JOIN`), État 2 (`LEFT JOIN`), État 3 (`GROUP BY + HAVING`) ou les 3. |
| 6 | `dijkstra(graphe, depart, arrivee, critere)` | [`L534-L571`](../app.py#L534-L571) | **Algorithme de Dijkstra** avec tas binaire (`heapq`) et reconstruction du chemin minimal. |
| 6 | `calculer_itineraire(conn)` | [`L574-L613`](../app.py#L574-L613) | **Option 5** : charge le graphe depuis PostgreSQL, demande départ/arrivée/critère et appelle `dijkstra()`. |
| 7 | `voir_index_et_explain(conn)` | [`L621-L646`](../app.py#L621-L646) | **Option 7** : affiche les **2 index** créés sur `mission` et lance `EXPLAIN ANALYZE`. |
| 8 | `main()` | [`L654-L704`](../app.py#L654-L704) | Point d'entrée qui enchaîne init ➔ accueil ➔ boucle du menu (`1` à `7` + `0`). |

---

## 5. Comment lire ce code en 3 minutes

1. **Commencez par [`main()`](../app.py#L654-L704) :** en 45 lignes, vous voyez exactement quelle fonction est appelée par chaque numéro (`1` à `7`).
2. **Regardez les Blocs 1 et 2 ([`L22-L115`](../app.py#L22-L115)) :** `connecter()`, `initialiser_bdd()` et `afficher_tableau()` sont les seules briques techniques réutilisées partout.
3. **Lisez les Blocs 3 à 7 à la carte :** chaque fonction est courte et suit le même schéma simple (`vérif droit` ➔ `input()` ➔ `cur.execute(sql, (%s))` ➔ `conn.commit()` / `conn.rollback()`).
4. **Ne lisez pas le Bloc 9 ([`L711-L1200`](../app.py#L711-L1200)) en entier :** ce n'est que le texte SQL embarqué (identique à [`sql/01_schema.sql`](../sql/01_schema.sql) et [`sql/02_seed.sql`](../sql/02_seed.sql)).
