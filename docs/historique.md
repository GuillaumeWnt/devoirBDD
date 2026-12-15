# Historique Synthétique du Projet (`devoirBDD`)

```mermaid
flowchart LR
    S1["Socle initial<br/>5 tables 3NF"] --> S2["Refonte 8 tables<br/>MD5, Graphe, 2 CSV"]
    S2 --> S3["Transactions ACID<br/>& 6 index + EXPLAIN"]
    S3 --> S4["Refonte minimaliste<br/>app.py unique autonome"]
```

## Socle Ancien *(compacté)*
* Création du dépôt `GuillaumeWnt/devoirBDD` (`uv` + `requirements.txt`), extension du modèle à **8 tables 3NF** (`profil`, `utilisateur` MD5, `trajectoire_orbitale` graphe pondéré double sens) et intégration directe des **2 CSV réels** (`15` corps célestes, `279` missions de 1957 à 2025, zéro donnée inventée).

## Évolution Récente *(synthétique)*
* Ajout des transactions SQL explicites (`BEGIN`/`COMMIT`), démonstration interactive ACID à 2 connexions (option `13`), documentation détaillée (`DIAGRAMME.md`, `architecture-et-modele.md`, `transactions-et-acid.md`, `guide-oral-et-demo.md`).

## Session Courante *(détaillée)*
* Rapatriement de toutes les fonctionnalités d'indexation depuis `exploration_spatiale` : **6 index secondaires B-Tree** dans [`sql/01_schema.sql`](../sql/01_schema.sql) (FK, partiel, composite, graphe et M:N inversés), ajout de [`sql/04_index_explain.sql`](../sql/04_index_explain.sql) (audit + benchmark `EXPLAIN (ANALYZE, VERBOSE, BUFFERS)` sur `TEMP TABLE` de 1 000 000 lignes) et option **`14`** dans [`app.py`](../app.py).
* Simplification radicale de la couche Python en **un seul fichier autonome [`app.py`](../app.py)** : retrait de `db.py`, `import_csv.py`, `insertion_echantillon.py`, `.env.example` et `python-dotenv`, configuration pédagogique `DB_CONFIG` directe en tête de fichier, création automatique de la base `exploration_spatiale` et embarquement complet de `SQL_SCHEMA` et `SQL_SEED` (les 279 missions + 6 index, sans lecture de fichier externe).
* Synchronisation `uv` ➔ [`requirements.txt`](../requirements.txt) (seule dépendance `psycopg[binary]`), et alignement validé des règles locales (`AGENTS.md`, `.agents/`) et de la documentation.
* Simplification finale de [`app.py`](../app.py) en Python débutant (1 seul `import psycopg`, Dijkstra sans `heapq`, commentaires pédagogiques détaillés sur `psycopg`/SQL/index, gestion unique des comptes créer/modifier/supprimer à l'écran d'accueil + menu sans redondance), réduction à **2 index secondaires** dans [`sql/01_schema.sql`](../sql/01_schema.sql) et `SQL_SCHEMA`, et mise à jour de [`docs/guide-app.md`](guide-app.md) et [`docs/guide-options-app.md`](guide-options-app.md).
