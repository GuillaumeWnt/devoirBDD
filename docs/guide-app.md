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
| `tlenfant` | `password` | `administrateur` | Tout (`1` à `7`), supprimer des missions (`3`), modifier/supprimer des comptes sans leur mot de passe (à l'accueil) |
| `admin` | `admin123` | `administrateur` | Tout (`1` à `7`) |
| `s.curie` | `science123` | `scientifique` | Lecture + saisir (`1`) + modifier (`2`) ; **supprimer une mission (`3`) refusé** |
| `invite` | `invite123` | `observateur` | Lecture seule (`4`, `5`, `6`) ; **toute écriture/suppression refusée** |

---

## 3. Déroulement de l'application (graphe des menus)

```mermaid
flowchart TD
    START(["Lancement : app.py"]) --> PREP["preparer_base()<br/>Crée la base si absente<br/>+ charge 8 tables, 2 index, 279 missions"]
    PREP --> ACCUEIL{"ÉCRAN D'ACCUEIL (unique endroit comptes)<br/>1=Se connecter | 2=Créer | 3=Modifier<br/>4=Supprimer | 5=Lister | 0=Quitter"}

    ACCUEIL -- "0" --> EXIT(["Fin du programme"])
    ACCUEIL -- "2 / 3 / 4 / 5" --> GACC["Créer / Modifier / Supprimer / Lister<br/>(MDP du compte ou Admin sans MDP)"]
    GACC --> ACCUEIL
    ACCUEIL -- "1 : Auth MD5 OK" --> MENU{"MENU PRINCIPAL<br/>(boucle while True)"}

    MENU -- "0" --> EXIT
    MENU -- "7" --> ACCUEIL
    MENU -- "1" --> O1["1. Saisir des données<br/>(1=Mission + preuve | 2=Échantillon 1:1)"]
    MENU -- "2" --> O2["2. Modifier une mission<br/>(Avant / Après)"]
    MENU -- "3" --> O3["3. Supprimer une mission<br/>(Admin + vérif COUNT=0)"]
    MENU -- "4" --> O4["4. Produire les 3 états SQL<br/>(INNER JOIN, LEFT JOIN, GROUP BY+HAVING)"]
    MENU -- "5" --> O5["5. Plus court chemin : Dijkstra<br/>(1=Delta-v | 2=Durée)"]
    MENU -- "6" --> O6["6. Voir les 2 index<br/>et EXPLAIN ANALYZE"]

    O1 --> MENU
    O2 --> MENU
    O3 --> MENU
    O4 --> MENU
    O5 --> MENU
    O6 --> MENU
```

---

## 4. Structure de `app.py` : bloc par bloc et fonction par fonction

[`app.py`](../app.py) n'utilise qu'**un seul import (`import psycopg`)**, uniquement du Python de base (`if`, `for`, `while`, `dict`, `list`, `input`, `print`), et contient des commentaires pédagogiques directs sur chaque notion SQL/Python clé (`fetchall`, `fetchone`, `%s`, `"""`, `cur.close()`, `BEGIN`/`commit()`, `rowcount`, index et `EXPLAIN ANALYZE`).

### Carte des 8 blocs

| Bloc | Lignes | Rôle |
| :---: | :---: | :--- |
| **1** | [`L10-L71`](../app.py#L10-L71) | Paramètres PostgreSQL (`HOST`..`PASSWORD`), création/init de la base et fonction `afficher()` |
| **2** | [`L73-L305`](../app.py#L73-L305) | **Utilisateurs (MD5) centralisés à l'accueil :** lister, connexion, créer, modifier, supprimer |
| **3** | [`L307-L427`](../app.py#L307-L427) | CRUD : voir les 10 dernières missions, saisir, modifier, supprimer |
| **4** | [`L429-L478`](../app.py#L429-L478) | Les **3 états SQL** multi-tables (`INNER JOIN`, `LEFT JOIN`, `GROUP BY + HAVING`) |
| **5** | [`L480-L563`](../app.py#L480-L563) | **Algorithme de Dijkstra** simple sans `heapq` (`dijkstra()` + `lancer_dijkstra()`) |
| **6** | [`L565-L611`](../app.py#L565-L611) | Explication des index + affichage des **2 index secondaires** et `EXPLAIN ANALYZE` |
| **7** | [`L613-L659`](../app.py#L613-L659) | Fonction `main()` : prépare la base, ouvre l'accueil, puis boucle sur le menu |
| **8** | [`L661-L1157`](../app.py#L661-L1157) | SQL embarqué : `SQL_SCHEMA` (8 tables + 2 index) et `SQL_SEED` (15 astres + 279 missions) |

### Détail des 19 fonctions

| Bloc | Fonction | Lignes | Ce qu'elle fait |
| :---: | :--- | :---: | :--- |
| 1 | `connecter(nom_base, autocommit)` | [`L21-L29`](../app.py#L21-L29) | Ouvre une connexion PostgreSQL. |
| 1 | `preparer_base()` | [`L32-L56`](../app.py#L32-L56) | Crée la base si absente puis charge `SQL_SCHEMA` + `SQL_SEED` si vide (ou sur confirmation `o`). |
| 1 | `afficher(cur, titre)` | [`L59-L70`](../app.py#L59-L70) | Récupère toutes les lignes (`cur.fetchall()`) et les affiche séparées par `\|`. |
| 2 | `lister_utilisateurs(conn)` | [`L79-L92`](../app.py#L79-L92) | Affiche les comptes, leur profil et le début de leur hash MD5. |
| 2 | `verifier_admin(cur)` | [`L95-L108`](../app.py#L95-L108) | Vérifie un identifiant + mot de passe administrateur (`peut_supprimer = TRUE`). |
| 2 | `se_connecter(conn)` | [`L111-L152`](../app.py#L111-L152) | Vérifie `username` + `md5(%s)` avec `cur.fetchone()` et renvoie le dictionnaire `user`. |
| 2 | `creer_utilisateur(conn)` | [`L155-L181`](../app.py#L155-L181) | Ajoute un nouvel utilisateur avec son profil et son mot de passe haché `md5(%s)`. |
| 2 | `modifier_utilisateur(conn)` | [`L184-L236`](../app.py#L184-L236) | Modifie nom, mot de passe ou profil (MDP du compte requis, ou mode admin sans MDP du compte). |
| 2 | `supprimer_utilisateur(conn)` | [`L239-L276`](../app.py#L239-L276) | Supprime un compte (MDP du compte requis, ou mode admin sans MDP du compte). |
| 2 | `ecran_accueil(conn)` | [`L279-L304`](../app.py#L279-L304) | Unique écran de gestion des comptes (`1` Connexion, `2` Créer, `3` Modifier, `4` Supprimer, `5` Lister, `0` Quitter). |
| 3 | `voir_dernieres_missions(conn)` | [`L312-L323`](../app.py#L312-L323) | Affiche les 10 dernières missions enregistrées (`ORDER BY id_mission DESC`). |
| 3 | `saisir_donnees(conn, user)` | [`L326-L379`](../app.py#L326-L379) | **Option 1 :** ajoute une mission (+ affiche les 10 dernières) ou un échantillon `1:1`. |
| 3 | `modifier_donnees(conn, user)` | [`L382-L405`](../app.py#L382-L405) | **Option 2 :** modifie le type d'une mission et affiche Avant / Après. |
| 3 | `supprimer_donnees(conn, user)` | [`L408-L426`](../app.py#L408-L426) | **Option 3 (admin) :** supprime une mission puis vérifie `SELECT COUNT(*) = 0`. |
| 4 | `produire_etats(conn)` | [`L434-L477`](../app.py#L434-L477) | **Option 4 :** exécute et affiche d'un coup les **3 états SQL**. |
| 5 | `dijkstra(graphe, depart, arrivee, critere)` | [`L485-L521`](../app.py#L485-L521) | **Algorithme de Dijkstra** classique (une boucle `while`, zéro module externe). |
| 5 | `lancer_dijkstra(conn)` | [`L524-L562`](../app.py#L524-L562) | **Option 5 :** charge les astres/trajectoires depuis PostgreSQL et affiche le meilleur itinéraire. |
| 6 | `voir_index(conn)` | [`L584-L610`](../app.py#L584-L610) | **Option 6 :** affiche les 2 index sur `mission` puis un `EXPLAIN ANALYZE` simple. |
| 7 | `main()` | [`L618-L658`](../app.py#L618-L658) | Chef d'orchestre : lance la base, l'accueil, puis la boucle du menu (`1` à `7` + `0`). |

---

## 5. Comment lire ce code en 2 minutes

1. **Commencez par [`main()`](../app.py#L618-L658)** : en 40 lignes, vous voyez exactement quelle fonction correspond à chaque numéro (`1` à `7`).
2. **Retenez le motif répété partout avec `psycopg`** :
   ```python
   cur = conn.cursor()                                # 1. On ouvre un curseur SQL
   cur.execute("SELECT ... WHERE id = %s;", (id_m,))  # 2. On envoie la requête avec %s (BEGIN auto caché)
   conn.commit()                                      # 3. On valide (si INSERT/UPDATE/DELETE)
   cur.close()                                        # 4. On ferme le curseur (libère la mémoire)
   ```
3. **Ne lisez pas le Bloc 8 ([`L665-L1154`](../app.py#L665-L1154))** : ce n'est que le SQL brut embarqué (identique à [`sql/01_schema.sql`](../sql/01_schema.sql) et [`sql/02_seed.sql`](../sql/02_seed.sql)).
