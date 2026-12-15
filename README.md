# Projet BDD & Python : Exploration Spatiale & Planétologie (3NF — 8 tables)

Modélisation relationnelle complète en **3e Forme Normale (3NF)** d'un système d'information d'exploration spatiale alimenté par **deux vraies bases de données CSV** (**15 corps célestes** et **279 missions spatiales réelles** de 1957 à 2025), avec gestion des profils par mots de passe hachés (`md5`), **graphe orienté et pondéré à double sens** (`trajectoire_orbitale`), **2 index secondaires** + `EXPLAIN ANALYZE`, et **un seul script Python autonome et simple** ([`app.py`](app.py)).

---

## ✅ Conformité & fonctionnalités du projet

| Exigence | Implémentation dans le projet |
| :--- | :--- |
| **Modèle 3NF complet (8 tables)** | `profil`, `utilisateur`, `corps_celeste`, `trajectoire_orbitale`, `mission`, `instrument_scientifique`, `mission_instrument`, `echantillon`. |
| **Intégration des 2 CSV réels (`data/`)** | **100 % des 9 planètes** de `aidb-solar-system-planets.csv` + **6 cibles complémentaires** et **279 missions réelles** de `aidb-lunar-and-planetary-missions.csv` (zéro corps céleste ni mission inventé). |
| **Relations `1:N`, `M:N` et `1:1`** | `profil -> utilisateur`, `corps_celeste -> mission`, `utilisateur -> mission` (`1:N` / `0..1:N`) ; `mission_instrument` et `trajectoire_orbitale` (`M:N`) ; `mission <-> echantillon` (`1:1`). |
| **Profils & mots de passe hachés (`md5`)** | Tables `profil` + `utilisateur`, mots de passe jamais stockés en clair (`md5(...)`), contrôle strict des droits (`observateur`, `scientifique`, `administrateur`). |
| **Graphe orienté pondéré (double sens)** | Table `trajectoire_orbitale` (19 arêtes orientées dont 4 paires double sens asymétriques, poids `delta_v_ms` + `duree_jours`) et algorithme **Dijkstra** dans [`app.py`](app.py). |
| **Transactions SQL & garanties ACID** | `BEGIN` / `COMMIT` dans `01_schema.sql` et `02_seed.sql`, `conn.transaction()` à l'initialisation dans `app.py`, et gestion `commit()`/`rollback()` sur chaque écriture. |
| **Indexation & `EXPLAIN ANALYZE`** | **2 index secondaires** ciblés sur `mission` (`idx_mission_id_corps`, `idx_mission_pays_date`) + option `7` dans [`app.py`](app.py) (`EXPLAIN ANALYZE` simple) et script d'audit complet [`sql/04_index_explain.sql`](sql/04_index_explain.sql). |
| **Script Python unique & simple** | [`app.py`](app.py) crée automatiquement la base PostgreSQL, initialise les 8 tables, les 2 index et les 279 missions depuis le SQL embarqué, puis propose un menu simple en **7 options** (Saisir, Modifier, Supprimer, 3 états SQL, Dijkstra, Utilisateurs MD5, Index + `EXPLAIN ANALYZE`). |

---

## 📚 Sommaire de la documentation du projet

| Document | Contenu |
| :--- | :--- |
| [`DIAGRAMME.md`](DIAGRAMME.md) | Diagramme **ERD complet (8 tables)**, **graphe orbital Mermaid**, tableau des cardinalités, dictionnaire des données et **stratégie d'indexation**. |
| [`docs/architecture-et-modele.md`](docs/architecture-et-modele.md) | Architecture complète : intégration des 2 CSV sans sur-extension, justifications 3NF, **clauses `ON DELETE`**, mots-clés PostgreSQL, graphe pondéré, indexation et sécurité `md5()`. |
| [`docs/transactions-et-acid.md`](docs/transactions-et-acid.md) | Guide complet **Transactions (`BEGIN`/`COMMIT`/`ROLLBACK`/`SAVEPOINT`) & ACID** : théorie, niveaux d'isolation PostgreSQL, `conn.transaction()` en Python et scénarios de démo. |
| [`docs/guide-app.md`](docs/guide-app.md) | **Prise en main & lecture du code de `app.py`** : lancement, graphe complet des menus, anatomie bloc/fonction et méthode de lecture. |
| [`docs/guide-options-app.md`](docs/guide-options-app.md) | **Mode d'emploi bouton par bouton (`app.py`)** : rôle de chaque option (`1` à `7` + accueil), exemples de saisie, vérification des ajouts et zoom Dijkstra. |
| [`docs/explication-3-etats-sql.md`](docs/explication-3-etats-sql.md) | **Explication visuelle des 3 états SQL** : schémas d'assemblage des tables (`INNER JOIN` / `LEFT JOIN`), filtrage (`WHERE` / `HAVING`), regroupement (`GROUP BY`) et tri (`ORDER BY`) avec tableaux concrets. |
| [`docs/guide-oral-et-demo.md`](docs/guide-oral-et-demo.md) | Feuille de route prête pour les deux soutenances (**modèle ERD** et **démonstration live sur `app.py`**). |
| [`docs/role-script-python.md`](docs/role-script-python.md) | Explication pédagogique simple du rôle de `app.py` face aux fichiers SQL et décryptage des syntaxes Python/PostgreSQL. |
| [`docs/environnement-python.md`](docs/environnement-python.md) | Fonctionnement hybride `uv` (moderne) + `venv`/`pip` (classique) via `requirements.txt`. |
| [`docs/historique.md`](docs/historique.md) | Historique compact de l'évolution du projet. |

---

## 🗺️ Vue synthétique du schéma relationnel (8 tables)

```mermaid
erDiagram
    PROFIL ||--o{ UTILISATEUR : "id_profil"
    UTILISATEUR |o--o{ MISSION : "id_responsable"
    CORPS_CELESTE |o--o{ MISSION : "id_corps"
    CORPS_CELESTE ||--o{ TRAJECTOIRE_ORBITALE : "depart / arrivee"
    MISSION ||--o{ MISSION_INSTRUMENT : "id_mission"
    INSTRUMENT_SCIENTIFIQUE ||--o{ MISSION_INSTRUMENT : "id_instrument"
    MISSION ||--o| ECHANTILLON : "id_mission (1:1)"
```

> 👉 Voir le schéma complet avec tous les attributs, clés, graphe orbital et stratégie d'indexation dans [`DIAGRAMME.md`](DIAGRAMME.md).

---

## 📁 Organisation des fichiers

```text
devoirBDD/
├── README.md                                    # Porte d'entrée, sommaire et démarrage rapide
├── DIAGRAMME.md                                 # ERD 8 tables, graphe orbital, dictionnaire et indexation
├── app.py                                       # Application CLI unique & simple (init BDD embarquée, accueil comptes, CRUD, 3 états, Dijkstra, 2 index + EXPLAIN)
├── data/
│   ├── aidb-solar-system-planets.csv            # Dataset réel de référence : 9 planètes et propriétés physiques
│   └── aidb-lunar-and-planetary-missions.csv    # Dataset réel de référence : 279 missions spatiales (1957-2025)
├── sql/
│   ├── 01_schema.sql                            # Référence SQL : 8 tables 3NF, contraintes et 2 index secondaires
│   ├── 02_seed.sql                              # Référence SQL : 15 corps célestes, 279 missions + tables métiers
│   ├── 03_queries.sql                           # Référence SQL : 3 états multi-tables + graphe + MD5 + bilan par pays
│   └── 04_index_explain.sql                     # Audit des index + benchmark EXPLAIN (table temporaire 1 M lignes)
├── docs/
│   ├── architecture-et-modele.md                # Architecture, 3NF, ON DELETE, CSV, indexation et sécurité
│   ├── transactions-et-acid.md                  # Transactions (BEGIN/COMMIT/ROLLBACK) et ACID
│   ├── guide-app.md                             # Guide rapide : lancer/utiliser app.py, graphe menus et lecture du code
│   ├── guide-options-app.md                     # Mode d'emploi détaillé de chaque bouton (exemples + Dijkstra)
│   ├── explication-3-etats-sql.md               # Schémas visuels d'assemblage des 3 états SQL (JOIN, GROUP BY, ORDER BY)
│   ├── guide-oral-et-demo.md                    # Guide oral et scénario de démo live
│   ├── role-script-python.md                    # Guide pédagogique Python / SQL
│   ├── environnement-python.md                  # Guide collaboratif uv + venv/pip
│   ├── historique.md                            # Historique compact
│   └── plan.md                                  # Plan temps réel de la session courante
└── pyproject.toml / uv.lock / requirements.txt  # Dépendances Python synchronisées (psycopg uniquement : uv + venv)
```

---

## 📊 Les 3 états SQL (plus 3 requêtes bonus)

Dans [`sql/03_queries.sql`](sql/03_queries.sql) et directement dans [`app.py`](app.py) :

1. **État 1 (`INNER JOIN` sur 5 tables) :** Missions suivies sans échec au lancement, cible planétaire, responsable scientifique et instruments embarqués (`Mars 2020`, `Mars Science Laboratory`, `Cassini`, `Rosetta`, `JUICE`, `Voyager 1`).
2. **État 2 (`LEFT JOIN` + `GROUP BY`) :** Couverture des **15 corps célestes** par les 279 missions (nombre de tirs, échecs, date du dernier lancement) — met en évidence **`Uranus`** et **`Neptune`** (`0` mission cible dédiée).
3. **État 3 (`GROUP BY` + `HAVING`) :** Bilan géologique par corps céleste exploré (nombre d'échantillons `1:1`, masse totale et masse moyenne sur `Moon`, `Asteroid`, `Mars`, `Comet`).
4. **Requête 4 (Graphe) :** Réseau des 19 trajectoires orientées pondérées avec détection `Double sens` / `Sens unique`.
5. **Requête 5 (Sécurité MD5) :** Vérification `WHERE username = 'tlenfant' AND password_hash = md5('password')` avec jointure sur `profil`.
6. **Requête 6 (Analytique CSV) :** Classement des pays/agences par nombre de missions et taux de succès au lancement sur les 279 missions.

---

## 🚀 Mise en route rapide (PostgreSQL + Python)

### 1. Prérequis

* **PostgreSQL** (version 14+ recommandée) installé et démarré localement.
* **Python 3.11+** (3.12 recommandé).

### 2. Configuration PostgreSQL (pédagogique, directement dans `app.py`)

Ouvrir [`app.py`](app.py) et vérifier le dictionnaire `DB_CONFIG` tout en haut du fichier (aucun fichier `.env` requis pour le cours) :

```python
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "exploration_spatiale",
    "user": "postgres",
    "password": "postgres",  # À adapter si votre mot de passe PostgreSQL local diffère
}
```

> ⚠️ **Note pédagogique :** ce mot de passe en clair est volontairement laissé simple pour la démonstration en cours ; ne jamais inscrire un vrai mot de passe personnel ou de production avant un `git push`.

### 3. Lancement 100 % autonome (crée et remplit la base automatiquement)

Au premier lancement, [`app.py`](app.py) crée automatiquement la base `exploration_spatiale` si elle n'existe pas, puis exécute le schéma (8 tables + 2 index) et le jeu d'essai complet (15 astres, 279 missions) directement depuis le SQL embarqué.

#### Option A — Méthode moderne avec `uv` (recommandée)

```powershell
uv sync
uv run python app.py
```

#### Option B — Méthode classique avec `venv` + `pip` (sans `uv`)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

### 4. Exécution manuelle en pur SQL (`psql`, optionnel)

Les fichiers SQL de référence restent utilisables directement dans `psql` ou pgAdmin :

```powershell
psql -h localhost -U postgres -c "CREATE DATABASE exploration_spatiale;"
psql -h localhost -U postgres -d exploration_spatiale -v ON_ERROR_STOP=1 -f ./sql/01_schema.sql
psql -h localhost -U postgres -d exploration_spatiale -v ON_ERROR_STOP=1 -f ./sql/02_seed.sql
psql -h localhost -U postgres -d exploration_spatiale -v ON_ERROR_STOP=1 -f ./sql/03_queries.sql
psql -h localhost -U postgres -d exploration_spatiale -v ON_ERROR_STOP=1 -f ./sql/04_index_explain.sql
```

### 5. Comptes applicatifs de démonstration

| Identifiant (`username`) | Mot de passe (démo) | Profil | Permissions |
| :--- | :--- | :--- | :--- |
| `tlenfant` | `password` | `administrateur` | Lecture + Écriture + Suppression + Gestion comptes + Reset BDD |
| `admin` | `admin123` | `administrateur` | Lecture + Écriture + Suppression + Gestion comptes + Reset BDD |
| `s.curie` | `science123` | `scientifique` | Lecture + Écriture (suppression refusée) |
| `invite` | `invite123` | `observateur` | Lecture seule (états + graphe + inventaire index) |
