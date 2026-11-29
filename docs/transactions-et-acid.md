# Transactions SQL (`BEGIN` / `COMMIT` / `ROLLBACK`) & Propriétés ACID

> Guide complet et accessible pour comprendre ce qu'est une transaction PostgreSQL, ce que recouvre l'acronyme **ACID**, où cela intervient concrètement dans **devoirBDD** et comment le démontrer en direct devant le professeur.

---

## 1. Qu'est-ce qu'une transaction SQL ?

Une **transaction** est un **bloc indivisible d'une ou plusieurs requêtes SQL** qui doit s'exécuter selon la règle du **« tout ou rien »**.

### L'analogie simple appliquée à notre projet spatial
Imagine que tu veuilles enregistrer une nouvelle mission scientifique complète qui comporte :
1. une ligne dans `mission`,
2. son instrument dans `mission_instrument`,
3. son échantillon dans `echantillon`.

Si l'étape 1 réussit mais que l'étape 3 échoue (par exemple à cause d'une masse négative ou d'un `code_tube` déjà existant), **sans transaction**, ta base se retrouve dans un **état bancal** avec une mission incomplète « orpheline ».  
**Avec une transaction**, si la moindre étape échoue, PostgreSQL **rembobine tout** (`ROLLBACK`) comme si rien ne s'était passé ; et si tout réussit, PostgreSQL **valide l'ensemble en une seule fois** (`COMMIT`).

---

## 2. Cycle de vie et commandes SQL (`BEGIN`, `COMMIT`, `ROLLBACK`, `SAVEPOINT`)

```mermaid
flowchart LR
    START["État cohérent initial"] -->|"BEGIN;"| TX["Transaction en cours<br/>(modifications privées,<br/>invisibles aux autres clients)"]
    TX -->|"Tout réussit -> COMMIT;"| OK["Nouvel état cohérent<br/>(durable dans le WAL,<br/>visible par tous)"]
    TX -->|"Erreur ou annulation -> ROLLBACK;"| KO["Retour exact à l'état initial<br/>(tout est annulé)"]
    TX -.->|"SAVEPOINT sp1;<br/>ROLLBACK TO sp1;"| TX
```

| Commande SQL | Rôle exact |
| :--- | :--- |
| **`BEGIN;`** | Démarre une nouvelle transaction. Les modifications effectuées ensuite sont provisoires. |
| **`COMMIT;`** | Valide définitivement toutes les opérations depuis le `BEGIN` et les rend visibles aux autres connexions. |
| **`ROLLBACK;`** | Annule intégralement toutes les opérations effectuées depuis le `BEGIN` et revient à l'état antérieur. |
| **`SAVEPOINT sp1;`** | Pose un point de sauvegarde intermédiaire à l'intérieur d'une transaction. |
| **`ROLLBACK TO SAVEPOINT sp1;`** | Annule **uniquement** ce qui a été fait après `sp1`, sans annuler le début de la transaction. |

> 💡 **Spécificité forte de PostgreSQL (excellent point à l'oral) :** contrairement à certains SGBD (comme MySQL où un `CREATE TABLE` force un commit implicite), **PostgreSQL rend même le DDL (`DROP TABLE`, `CREATE TABLE`, `ALTER TABLE`) 100 % transactionnel** ! C'est pourquoi [`sql/01_schema.sql`](../sql/01_schema.sql) est encadré par `BEGIN; ... COMMIT;` : si la création d'une table échoue, la base revient exactement à son ancien schéma.

---

## 3. Les 4 propriétés ACID décryptées dans `devoirBDD`

**ACID** désigne les 4 garanties fondamentales d'un SGBD relationnel fiable comme PostgreSQL :

| Lettre | Propriété | Définition simple | Comment elle est mise en œuvre dans notre projet |
| :---: | :--- | :--- | :--- |
| **A** | **Atomicité** (*Atomicity*) | **Tout ou rien** : soit toutes les requêtes de la transaction réussissent (`COMMIT`), soit aucune n'est appliquée (`ROLLBACK`). | • [`sql/01_schema.sql`](../sql/01_schema.sql) et [`sql/02_seed.sql`](../sql/02_seed.sql) sont encadrés par `BEGIN; ... COMMIT;`.<br/>• [`import_csv.py`](../import_csv.py) synchronise les 15 corps et 279 missions dans un seul `with conn.transaction():`.<br/>• [`app.py`](../app.py) option **`13` (Mode 1)** prouve qu'un échec à l'étape 2 annule automatiquement la mission insérée à l'étape 1. |
| **C** | **Cohérence** (*Consistency*) | Une transaction fait toujours passer la base d'un état **valide** à un autre état **valide** : aucune règle d'intégrité ne peut être violée. | Toutes les contraintes de [`sql/01_schema.sql`](../sql/01_schema.sql) : `PRIMARY KEY`, `FOREIGN KEY` (`ON DELETE RESTRICT/CASCADE/SET NULL`), `UNIQUE` (relation `1:1` sur `echantillon.id_mission` et arêtes uniques `trajectoire_orbitale`), `NOT NULL`, `CHECK (masse_grammes > 0)`, `CHECK (id_corps_depart <> id_corps_arrivee)`. |
| **I** | **Isolation** (*Isolation*) | Deux transactions exécutées en parallèle ne se perturbent pas : personne ne voit les écritures provisoires d'une autre transaction non validée. | [`app.py`](../app.py) option **`13`** ouvre une **2e connexion PostgreSQL indépendante** pendant la transaction : elle voit **`0` ligne** avant `COMMIT` (pas de *dirty read*), puis **`1` ligne** juste après `COMMIT`. |
| **D** | **Durabilité** (*Durability*) | Dès que `COMMIT` est confirmé, les données sont **gravées sur disque** et survivent à une coupure de courant ou un arrêt brutal du serveur. | PostgreSQL écrit chaque validation dans son journal **WAL** (*Write-Ahead Log*) avant de confirmer `COMMIT`. Après fermeture/réouverture de connexion dans `app.py`, la donnée commitée est toujours présente. |

### Les niveaux d'isolation en PostgreSQL (pour approfondir à l'oral)

| Niveau d'isolation SQL | Lecture sale (*Dirty Read*) | Lecture non répétable | Lecture fantôme | Usage |
| :--- | :---: | :---: | :---: | :--- |
| **`READ COMMITTED`** *(défaut PostgreSQL)* | ❌ Impossible | Possible | Possible | Standard pour la majorité des applications : chaque requête ne voit que ce qui était déjà commité au moment où elle démarre. |
| **`REPEATABLE READ`** | ❌ Impossible | ❌ Impossible | ❌ Impossible *(en PG via MVCC)* | Utile pour un rapport statistique cohérent sur un instantané figé. |
| **`SERIALIZABLE`** | ❌ Impossible | ❌ Impossible | ❌ Impossible | Isolation maximale (équivalent à une exécution séquentielle stricte, mais peut demander de relancer une transaction en cas de conflit). |

*(Remarque : en PostgreSQL, même `READ UNCOMMITTED` se comporte en interne comme `READ COMMITTED` — PostgreSQL n'autorise donc **jamais** les lectures sales.)*

---

## 4. Comment Python (`psycopg` v3) gère les transactions

Dans [`db.py`](../db.py), `psycopg.connect(...)` ouvre la connexion avec **`autocommit = False` par défaut** (recommandé en production comme en cours). Il existe deux façons de piloter une transaction en Python :

### Méthode 1 — Gestion manuelle (`conn.commit()` / `conn.rollback()`)
Utilisée dans [`insertion_echantillon.py`](../insertion_echantillon.py) et les opérations CRUD simples de [`app.py`](../app.py) :

```python
try:
    with conn.cursor() as cur:
        cur.execute(query_insert, params)
    conn.commit()        # Valide définitivement (Durabilité)
except psycopg.Error as err:
    conn.rollback()      # Annule proprement en cas de contrainte violée
    print(f"Erreur SQL : {err}")
```

### Méthode 2 — Bloc transactionnel explicite `with conn.transaction():` (recommandée en multi-tables)
Utilisée dans [`import_csv.py`](../import_csv.py) et dans l'option **`13`** de [`app.py`](../app.py) :

```python
conn.rollback()  # Clôture un éventuel SELECT précédent pour démarrer un vrai BEGIN
with conn.transaction(), conn.cursor() as cur:
    # 1. Insertion dans mission
    # 2. Insertion dans mission_instrument
    # 3. Insertion dans echantillon
    # -> Si tout réussit : COMMIT automatique à la sortie du bloc with
    # -> Si une exception survient : ROLLBACK automatique !
```

> **Pourquoi ce `conn.rollback()` juste avant `with conn.transaction():` ?**  
> Avec `autocommit = False`, le moindre `SELECT` exécuté auparavant (ex. afficher le menu ou la liste des planètes) ouvre une transaction implicite côté `psycopg`. Si on appelait `conn.transaction()` dedans sans l'avoir refermée, `psycopg` créerait un simple `SAVEPOINT` au lieu d'un `BEGIN` de premier niveau. Appeler `conn.rollback()` sur une transaction de lecture seule garantit un vrai `BEGIN ... COMMIT / ROLLBACK` indépendant !

---

## 5. Exemples SQL purs (testables dans `psql` ou pgAdmin)

### Exemple 1 — Prouver Atomicité + Cohérence (`BEGIN ... ROLLBACK`)
```sql
BEGIN;

-- Étape 1 : réussit temporairement dans la transaction
INSERT INTO mission (nom_mission, date_lancement, pays_operateur, type_mission, id_corps)
VALUES (
    'Test Rollback SQL', '2026-12-07', 'European Space Agency', 'Test ACID',
    (SELECT id_corps FROM corps_celeste WHERE nom = 'Moon')
);

-- Étape 2 : échoue car masse_grammes <= 0 viole CHECK (masse_grammes > 0)
INSERT INTO echantillon (code_tube, type_roche, masse_grammes, id_mission)
VALUES (
    'ERR-01', 'Basalte', -10.00,
    (SELECT id_mission FROM mission WHERE nom_mission = 'Test Rollback SQL')
);

-- PostgreSQL place la transaction en état d'erreur : on annule tout
ROLLBACK;

-- Vérification : retourne 0 ligne (aucune mission orpheline)
SELECT COUNT(*) FROM mission WHERE nom_mission = 'Test Rollback SQL';
```

### Exemple 2 — Annulation partielle avec `SAVEPOINT`
```sql
BEGIN;

INSERT INTO instrument_scientifique (nom_instrument, type_mesure)
VALUES ('Spectromètre Alpha', 'Spectrométrie alpha');

SAVEPOINT avant_doublon;

-- Tentative fautive (doublon sur nom_instrument UNIQUE) :
-- si elle échoue, on revient uniquement au SAVEPOINT sans perdre l'instrument précédent
ROLLBACK TO SAVEPOINT avant_doublon;

-- On annule ici pour garder la base propre (ou COMMIT pour valider l'instrument)
ROLLBACK;
```

---

## 6. Utiliser la démonstration ACID en direct (option `13` de `app.py`)

Dans [`app.py`](../app.py) (connecté en `tlenfant` ou `s.curie`), l'option **`13`** propose deux démonstrations guidées :

1. **Choix `1` — Démo `ROLLBACK` automatique (sans aucune saisie, ne laisse aucune trace) :**
   * Démarre `BEGIN`, insère `TX-ACID-ROLLBACK-DEMO`, ouvre une **2e connexion** pour prouver que Connexion 1 voit `1` ligne et Connexion 2 voit `0` ligne (**Isolation**), tente un échantillon de `-5.00 g` rejeté par `CHECK` (**Cohérence**), déclenche le `ROLLBACK` automatique et prouve que la mission de l'étape 1 vaut `0` ligne (**Atomicité**).
2. **Choix `2` — Démo `COMMIT` multi-tables :**
   * Insère ensemble `mission` + `mission_instrument` + `echantillon` dans une seule transaction, prouve que la 2e connexion voit `0` ligne avant `COMMIT` (**Isolation**) puis `1` ligne immédiatement après `COMMIT` (**Durabilité**).
