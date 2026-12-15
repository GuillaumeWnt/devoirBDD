# Guide Pratique & Lecture du Code : `app.py`

> **Objectif :** savoir lancer et utiliser [`app.py`](../app.py) en 1 minute, voir le déroulement des menus sur un graphe simple, et lire le code facilement même en étant **débutant en Python**.  
> 👉 Pour des exemples concrets de saisie sur chaque bouton, voir [`docs/guide-options-app.md`](guide-options-app.md).

---

## 1. Comment lancer `app.py` ?

### Étape 1 — Vérifier le mot de passe PostgreSQL
1. Démarrez **PostgreSQL** sur votre PC.
2. Ouvrez [`app.py`](../app.py#L14-L18) et adaptez `PASSWORD` si besoin :

```python
HOST = "localhost"
PORT = 5432
DBNAME = "exploration_spatiale"
USER = "postgres"
PASSWORD = "postgres"  # Mot de passe local (pédagogique)
```

### Étape 2 — Exécuter le script (2 méthodes au choix)

| Méthode | Commandes PowerShell (depuis `devoirBDD/`) |
| :--- | :--- |
| **Moderne (`uv`, recommandée)** | `uv sync`<br/>`uv run python app.py` |
| **Classique (`venv` + `pip`)** | `python -m venv .venv`<br/>`.\.venv\Scripts\Activate.ps1`<br/>`pip install -r requirements.txt`<br/>`python app.py` |

> **100 % autonome :** au premier lancement, `app.py` crée la base `exploration_spatiale` si elle n'existe pas et charge les **8 tables**, **2 index** et **279 missions** depuis le SQL embarqué.

---

## 2. Comptes de démonstration & droits

| Identifiant | Mot de passe | Profil | Ce qu'il peut faire |
| :--- | :--- | :--- | :--- |
| `tlenfant` | `password` | `administrateur` | Tout (`1` à `7`), supprimer des missions (`3`), supprimer des comptes sans leur mot de passe (`6`) |
| `admin` | `admin123` | `administrateur` | Tout (`1` à `7`) |
| `s.curie` | `science123` | `scientifique` | Lecture + saisir (`1`) + modifier (`2`) ; **supprimer une mission (`3`) refusé** |
| `invite` | `invite123` | `observateur` | Lecture seule (`4`, `5`, `7`) ; **toute écriture/suppression refusée** |

---

## 3. Déroulement de l'application (graphe des menus)

```mermaid
flowchart TD
    START(["Lancement : app.py"]) --> PREP["preparer_base()<br/>Crée la base si absente<br/>+ charge 8 tables, 2 index, 279 missions"]
    PREP --> ACCUEIL{"ÉCRAN D'ACCUEIL<br/>1=Se connecter | 2=Créer utilisateur<br/>3=Supprimer utilisateur | 0=Quitter"}

    ACCUEIL -- "0" --> EXIT(["Fin du programme"])
    ACCUEIL -- "2 / 3" --> GACC["Créer / Supprimer compte<br/>(MDP du compte ou Admin)"]
    GACC --> ACCUEIL
    ACCUEIL -- "1 : Auth MD5 OK" --> MENU{"MENU PRINCIPAL<br/>(boucle while True)"}

    MENU -- "0" --> EXIT
    MENU -- "1" --> O1["1. Saisir des données<br/>(1=Mission + preuve | 2=Échantillon 1:1)"]
    MENU -- "2" --> O2["2. Modifier une mission<br/>(Avant / Après)"]
    MENU -- "3" --> O3["3. Supprimer une mission<br/>(Admin + vérif COUNT=0)"]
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

[`app.py`](../app.py) n'utilise qu'**un seul import (`import psycopg`)** et uniquement du Python de base (`if`, `for`, `while`, `dict`, `list`, `input`, `print`). Il est découpé en **8 blocs** (543 lignes de Python + SQL embarqué en fin de fichier).

### Carte des 8 blocs

| Bloc | Lignes | Rôle |
| :---: | :---: | :--- |
| **1** | [`L10-L68`](../app.py#L10-L68) | Paramètres PostgreSQL (`HOST`..`PASSWORD`), création/init de la base et fonction `afficher()` |
| **2** | [`L70-L212`](../app.py#L70-L212) | Utilisateurs (MD5) : liste, connexion, création, suppression et écran d'accueil |
| **3** | [`L214-L334`](../app.py#L214-L334) | CRUD : voir les 10 dernières missions, saisir, modifier, supprimer |
| **4** | [`L336-L385`](../app.py#L336-L385) | Les **3 états SQL** multi-tables (`INNER JOIN`, `LEFT JOIN`, `GROUP BY + HAVING`) |
| **5** | [`L387-L470`](../app.py#L387-L470) | **Algorithme de Dijkstra** simple sans `heapq` (`dijkstra()` + `lancer_dijkstra()`) |
| **6** | [`L472-L493`](../app.py#L472-L493) | Affichage des **2 index secondaires** et `EXPLAIN ANALYZE` simple |
| **7** | [`L495-L543`](../app.py#L495-L543) | Fonction `main()` : prépare la base, ouvre l'accueil, puis boucle sur les 7 choix |
| **8** | [`L545-L1041`](../app.py#L545-L1041) | SQL embarqué : `SQL_SCHEMA` (8 tables + 2 index) et `SQL_SEED` (15 astres + 279 missions) |

### Détail des 17 fonctions

| Bloc | Fonction | Lignes | Ce qu'elle fait |
| :---: | :--- | :---: | :--- |
| 1 | `connecter(nom_base, autocommit)` | [`L21-L29`](../app.py#L21-L29) | Ouvre une connexion PostgreSQL. |
| 1 | `preparer_base()` | [`L32-L56`](../app.py#L32-L56) | Crée la base si absente puis charge `SQL_SCHEMA` + `SQL_SEED` si vide (ou sur confirmation `o`). |
| 1 | `afficher(cur, titre)` | [`L59-L67`](../app.py#L59-L67) | Affiche ligne par ligne le résultat d'un `SELECT` séparé par `\|`. |
| 2 | `lister_utilisateurs(conn)` | [`L75-L86`](../app.py#L75-L86) | Affiche les comptes, leur profil et le début de leur hash MD5. |
| 2 | `se_connecter(conn)` | [`L89-L121`](../app.py#L89-L121) | Vérifie `username` + `md5(%s)` et renvoie le dictionnaire `user`. |
| 2 | `creer_utilisateur(conn)` | [`L124-L145`](../app.py#L124-L145) | Ajoute un nouvel utilisateur avec son profil et son mot de passe haché `md5(%s)`. |
| 2 | `supprimer_utilisateur(conn, user)` | [`L148-L190`](../app.py#L148-L190) | Supprime un compte : sans mot de passe si connecté en admin, sinon mot de passe du compte ou mode admin. |
| 2 | `ecran_accueil(conn)` | [`L193-L211`](../app.py#L193-L211) | Menu affiché au démarrage (`1` Connexion, `2` Créer, `3` Supprimer, `0` Quitter). |
| 3 | `voir_dernieres_missions(conn)` | [`L219-L230`](../app.py#L219-L230) | Affiche les 10 dernières missions enregistrées (`ORDER BY id_mission DESC`). |
| 3 | `saisir_donnees(conn, user)` | [`L233-L286`](../app.py#L233-L286) | **Option 1 :** ajoute une mission (+ affiche les 10 dernières) ou un échantillon `1:1`. |
| 3 | `modifier_donnees(conn, user)` | [`L289-L312`](../app.py#L289-L312) | **Option 2 :** modifie le type d'une mission et affiche Avant / Après. |
| 3 | `supprimer_donnees(conn, user)` | [`L315-L333`](../app.py#L315-L333) | **Option 3 (admin) :** supprime une mission puis vérifie `SELECT COUNT(*) = 0`. |
| 4 | `produire_etats(conn)` | [`L341-L384`](../app.py#L341-L384) | **Option 4 :** exécute et affiche d'un coup les **3 états SQL**. |
| 5 | `dijkstra(graphe, depart, arrivee, critere)` | [`L392-L428`](../app.py#L392-L428) | **Algorithme de Dijkstra** classique (une boucle `while`, zéro module externe). |
| 5 | `lancer_dijkstra(conn)` | [`L431-L469`](../app.py#L431-L469) | **Option 5 :** charge les astres/trajectoires depuis PostgreSQL et affiche le meilleur itinéraire. |
| 6 | `voir_index(conn)` | [`L477-L492`](../app.py#L477-L492) | **Option 7 :** affiche les 2 index sur `mission` puis un `EXPLAIN ANALYZE` simple. |
| 7 | `main()` | [`L500-L542`](../app.py#L500-L542) | Chef d'orchestre : lance la base, l'accueil, puis la boucle du menu (`1` à `7` + `0`). |

---

## 5. Comment lire ce code en 2 minutes

1. **Commencez par [`main()`](../app.py#L500-L542)** : en 40 lignes, vous voyez exactement quelle fonction correspond à chaque numéro (`1` à `7`).
2. **Retenez le motif répété partout avec `psycopg`** :
   ```python
   cur = conn.cursor()                          # 1. On ouvre un curseur SQL
   cur.execute("SELECT ... WHERE id = %s;", (id_m,))  # 2. On envoie la requête avec %s
   conn.commit()                                # 3. On valide (si INSERT/UPDATE/DELETE)
   cur.close()                                  # 4. On ferme le curseur
   ```
3. **Ne lisez pas le Bloc 8 ([`L549-L1038`](../app.py#L549-L1038))** : ce n'est que le SQL brut embarqué (identique à [`sql/01_schema.sql`](../sql/01_schema.sql) et [`sql/02_seed.sql`](../sql/02_seed.sql)).
