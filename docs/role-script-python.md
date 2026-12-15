# À quoi sert la couche Python par rapport aux fichiers SQL ?

> Guide pédagogique pour comprendre le rôle concret du programme Python unique et autonome ([`app.py`](../app.py)) face aux scripts SQL statiques, suivi d'un décryptage simple des syntaxes Python et PostgreSQL utilisées.

---

## 1. La problématique initiale : pourquoi les fichiers SQL ne suffisent pas ?

Les fichiers `.sql` de référence sont parfaits pour **construire** et **interroger manuellement** la base de données dans `psql`, mais ils sont **statiques** : ils ne savent pas faire tourner une vraie application interactive.

| Besoin concret | Fichiers `.sql` seuls | Script Python unique ([`app.py`](../app.py)) |
| :--- | :--- | :--- |
| **Quand les lance-t-on ?** | À la main dans `psql` ou pgAdmin. | À tout moment : crée/initialise la base automatiquement et ouvre un menu interactif CLI. |
| **Autonomie** | Nécessite de lancer `01_schema.sql` puis `02_seed.sql` manuellement. | Embarque directement `SQL_SCHEMA` et `SQL_SEED` dans le code : **un seul fichier** suffit ! |
| **Sécurité des entrées** | Coller du texte brut dans du SQL expose aux injections SQL ou plante sur une apostrophe (`Chang'e 5`). | Utilise des **requêtes paramétrées (`%s`)** : sépare strictement le code SQL des valeurs. |
| **Authentification et profils** | Ne sait pas gérer une session utilisateur ni bloquer un menu. | Vérifie `username` + `md5(%s)` côté PostgreSQL, puis autorise ou refuse écritures/suppressions selon le profil. |
| **Algorithmes sur graphe** | Calculer un plus court chemin pondéré multi-critères est complexe en pur SQL. | Charge `trajectoire_orbitale` depuis PostgreSQL et exécute **Dijkstra** (`heapq`) sur les 15 astres. |
| **Transactions ACID & Index** | Exécution séquentielle statique. | Ouvre une **2e connexion** pour prouver l'Isolation ACID (option `13`) et calcule automatiquement le gain `EXPLAIN ANALYZE` (option `14`). |

### L'image simple pour retenir la différence

* **PostgreSQL + les fichiers `.sql` de référence**, c'est une **bibliothèque avec ses étagères et son règlement** (`01_schema.sql`, `02_seed.sql`, `03_queries.sql`, `04_index_explain.sql`).
* **[`app.py`](../app.py) (`psycopg`)**, c'est le **logiciel tout-en-un qui installe et fait vivre la bibliothèque** : il crée la base si besoin, construit les 8 tables + 6 index et les 279 missions en une transaction, authentifie les profils MD5, gère le CRUD vérifié, les 3 états, Dijkstra, ACID et le benchmark `EXPLAIN`.

---

## 2. Vue d'ensemble des échanges entre Python et PostgreSQL

```mermaid
flowchart LR
    USER["Utilisateur CLI<br/>(identifiants + choix menu)"] --> APP["app.py (autonome)<br/>DB_CONFIG + SQL embarqué<br/>Auth MD5, CRUD, 3 états, Dijkstra, ACID, EXPLAIN"]
    APP -->|"Requêtes paramétrées (%s)<br/>+ COMMIT / ROLLBACK"| PG[("Base PostgreSQL<br/>exploration_spatiale (8 tables + 6 index)")]
    PG -->|"Lignes SQL (RETURNING / SELECT)"| APP
    APP --> TERM["Affichage tabulaire<br/>dans le terminal"]
```

---

## 3. Décryptage des syntaxes Python & SQL importantes

### 3.1. La flèche `-> None` et les annotations de type

```python
def configurer_utf8() -> None:
def connecter(dbname: str | None = None, autocommit: bool = False) -> Conn:
```

* La flèche `->` placée avant `:` est une **annotation de type de retour** (*type hint*) : elle indique au lecteur et à l'IDE ce que la fonction renvoie avec `return`.
* `-> None` signifie que la fonction effectue une action sans renvoyer de valeur.
* Une notation comme `str | None` signifie : soit une chaîne de caractères (`str`), soit `None` (absent).

### 3.2. `sql.Identifier` pour créer une base dynamiquement

```python
cur.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(nom_base)))
```

* Les paramètres `%s` protègent les **valeurs** SQL (chaînes, nombres), mais ne peuvent pas être utilisés pour un **identifiant SQL** (nom de base ou de table). `psycopg.sql.Identifier(...)` échappe proprement le nom de base pour exécuter `CREATE DATABASE` sans risque d'injection.

### 3.4. `ON CONFLICT ... DO UPDATE`, `EXCLUDED` et `RETURNING`

```sql
ON CONFLICT (id_mission) DO UPDATE
    SET code_tube = EXCLUDED.code_tube,
        type_roche = EXCLUDED.type_roche,
        masse_grammes = EXCLUDED.masse_grammes
RETURNING id_echantillon;
```

1. **`ON CONFLICT (id_mission) DO UPDATE` (UPSERT)** : si la mission possède déjà un échantillon (contrainte `1:1` `UNIQUE (id_mission)`), PostgreSQL met à jour la ligne existante au lieu de lever une erreur de doublon.
2. **`EXCLUDED`** : désigne les nouvelles valeurs candidates rejetées par le conflit (`SET code_tube = EXCLUDED.code_tube` remplace l'ancienne valeur par la nouvelle).
3. **`RETURNING id_echantillon;`** : renvoie immédiatement à Python l'identifiant créé ou mis à jour.

### 3.5. `fetchone()`, `row_id[0]`, `fetchall()` et alignement `:<11` / `:>8`

* `row_id = cur.fetchone()` lit **1 seule ligne** (renvoyée sous forme de tuple à 1 élément, ex. `(6,)`, ou `None`). Après garde-fou `if row_id is None:`, `row_id[0]` extrait l'entier `6`.
* `rows = cur.fetchall()` lit **toutes les lignes** d'un `SELECT` dans une liste de tuples ; la boucle `for row in rows:` accède aux colonnes dans l'ordre du `SELECT` (`row[0]`, `row[1]`, ...).
* Dans une *f-string* (`f"..."`), `:<11` aligne à **gauche** sur au moins 11 caractères et `:>8` aligne à **droite** sur au moins 8 caractères pour garder un tableau bien aligné dans le terminal.

### 3.6. Types numériques (`DOUBLE PRECISION` vs `NUMERIC`) et contrainte `CHECK (a <> b)`

* **`DOUBLE PRECISION`** (`corps_celeste.masse_kg`) : nombre décimal en virgule flottante 64 bits (norme IEEE 754, équivalent du `float` Python), capable de stocker des ordres de grandeur astrophysiques en notation scientifique jusqu'à $10^{\pm 308}$ (ex. Jupiter : `1.898e+27` kg). Un `NUMERIC(10, 2)` plafonne à 99 millions et provoquerait un dépassement (`overflow`). À l'inverse, `NUMERIC(10, 2)` est parfait pour des masses exactes à l'échelle humaine (`echantillon.masse_grammes`, `mission.masse_kg`).
* **`CONSTRAINT chk_corps_differents CHECK (id_corps_depart <> id_corps_arrivee)`** : l'opérateur `<>` signifie **« différent de »** (`!=` en Python). Cette contrainte nommée interdit les boucles dans le graphe orbital (ex. `Mars -> Mars`).
* **Pourquoi `delta_v_ms` s'exprime en m/s et non en joules ?** Un $\Delta v$ est une **variation de vitesse** (budget de manœuvre orbital) et non une énergie : contrairement aux joules, il est indépendant de la masse du vaisseau (via l'équation de Tsiolkovski).

### 3.7. `INSERT INTO ... SELECT ... FROM (VALUES ...) AS v(...) INNER JOIN` (`02_seed.sql`)

Pour insérer des lignes dans une table qui attend des identifiants (`id_corps_depart`, `id_corps_arrivee`) **sans écrire de numéros en dur**, on écrit les noms lisibles et PostgreSQL retrouve les IDs automatiquement :

```sql
INSERT INTO trajectoire_orbitale (id_corps_depart, id_corps_arrivee, delta_v_ms, duree_jours, type_transfert)
SELECT cd.id_corps, ca.id_corps, v.delta_v_ms, v.duree_jours, v.type_transfert
FROM (VALUES
    ('Earth', 'Moon', 13200.00, 3.0, 'Injection translunaire et alunissage')
) AS v(depart, arrivee, delta_v_ms, duree_jours, type_transfert)
INNER JOIN corps_celeste cd ON cd.nom = v.depart
INNER JOIN corps_celeste ca ON ca.nom = v.arrivee;
```

* **`FROM (VALUES ...) AS v(depart, arrivee, ...)`** : crée une mini-table temporaire en mémoire et définit ici son alias **`v`** (*values*) ainsi que le nom de ses colonnes.
* **`INNER JOIN corps_celeste cd ON cd.nom = v.depart`** : définit ici l'alias **`cd`** (*corps départ*) pour `corps_celeste` et traduit `'Earth'` en son `cd.id_corps`.
* **`INNER JOIN corps_celeste ca ON ca.nom = v.arrivee`** : joint une 2e fois `corps_celeste` sous l'alias **`ca`** (*corps arrivée*) pour traduire `'Moon'` en `ca.id_corps`.
* **`INSERT INTO ... SELECT ...`** : insère directement le résultat produit par le `SELECT`.

### 3.8. `UPDATE ... SET col = (SELECT ...) WHERE ... IN (...)` (`02_seed.sql`)

```sql
UPDATE mission
SET id_responsable = (SELECT id_utilisateur FROM utilisateur WHERE username = 's.curie')
WHERE nom_mission IN ('Mars 2020', 'Mars Science Laboratory', 'JUpiter ICy moons Explorer (JUICE)');
```

* **`UPDATE mission`** : modifie des lignes existantes (les 279 missions venant du CSV démarrent avec `id_responsable = NULL`).
* **`SET id_responsable = (SELECT ...)`** : sous-requête scalaire qui renvoie **1 seule valeur** (l'ID de `'s.curie'`) pour éviter de coder un numéro en dur.
* **`WHERE nom_mission IN (...)`** : raccourci pour `nom_mission = '...' OR nom_mission = '...'` ; ne modifie que les missions listées. *(Dans `'Chang''e 5'`, l'apostrophe est doublée `''` car les chaînes SQL sont délimitées par `'...'`.)*

### 3.9. Clé étrangère : forme courte (`REFERENCES`) vs forme longue (`FOREIGN KEY`) et clés composites

En SQL standard et PostgreSQL, deux syntaxes strictement équivalentes créent exactement la même contrainte de clé étrangère sur **1 colonne** :

```sql
-- Forme courte (contrainte de colonne, utilisée dans sql/01_schema.sql)
id_profil INTEGER NOT NULL REFERENCES profil (id_profil) ON DELETE RESTRICT

-- Forme longue équivalente (contrainte de table)
id_profil INTEGER NOT NULL,
CONSTRAINT fk_utilisateur_profil
    FOREIGN KEY (id_profil) REFERENCES profil (id_profil) ON DELETE RESTRICT
```

* **Quand la forme longue devient-elle obligatoire ?** Uniquement lorsqu'une contrainte porte sur **2 colonnes ou plus à la fois** (*clé composite*) :
  * **Clé primaire composite** : dans `mission_instrument` ([`sql/01_schema.sql`](../sql/01_schema.sql)), `PRIMARY KEY (id_mission, id_instrument)` doit être écrite en contrainte de table en bas, mais ses deux clés étrangères (`id_mission` vers `mission` et `id_instrument` vers `instrument_scientifique`) sont des **FK simples séparées** et peuvent donc garder la forme courte `REFERENCES`.
  * **Clé étrangère composite** : uniquement si une *autre* table enfant voulait pointer vers la clé primaire composite de `mission_instrument`, elle devrait alors obligatoirement utiliser la forme longue :
    ```sql
    FOREIGN KEY (id_mission, id_instrument)
        REFERENCES mission_instrument (id_mission, id_instrument)
    ```
* **Choix sur 1 colonne :** la forme courte (`REFERENCES`) est privilégiée pour sa lisibilité ; la forme longue est surtout utile si l'on souhaite nommer explicitement chaque contrainte (`CONSTRAINT fk_...`) ou les regrouper en fin de `CREATE TABLE`.
