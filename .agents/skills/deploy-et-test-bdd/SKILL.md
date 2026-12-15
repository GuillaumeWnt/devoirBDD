---
name: deploy-et-test-bdd
description: >-
  Déploie la base PostgreSQL exploration_spatiale (8 tables 3NF + 6 index), exécute les scripts SQL
  (schéma, jeu d'essai, requêtes, audit index/EXPLAIN) et valide le script autonome app.py.
  Utiliser lors d'une mise en place locale, d'un reset complet ou d'une vérification BDD.
---

# Déploiement et Validation de la Base `exploration_spatiale`

Suivre ces étapes dans l'ordre pour initialiser, peupler et tester le projet sur PostgreSQL local.

## 1. Vérifier la configuration `DB_CONFIG` dans `app.py`

1. Vérifier les paramètres (`host`, `port`, `dbname`, `user`, `password`) dans le dictionnaire `DB_CONFIG` en tête de `app.py` (valeur pédagogique par défaut : `"postgres"`).
2. Ne jamais commiter un vrai mot de passe personnel dans `app.py`.

## 2. Déploiement 100 % autonome via `app.py` (recommandé)

`app.py` embarque directement le schéma (8 tables + 6 index) et le jeu d'essai complet (15 astres, 279 missions) et crée automatiquement la base `exploration_spatiale` si elle n'existe pas encore :

1. Avec `uv` (méthode moderne) :
   ```powershell
   uv sync
   uv run ruff check .
   uv run python app.py
   ```
2. Avec un `venv` classique (collaborateur sans `uv`) :
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   python app.py
   ```

## 3. Déploiement alternatif en pur SQL (`psql`)

Sous PowerShell (avec `psql` dans le `PATH`) :

```powershell
psql -h localhost -U postgres -c "CREATE DATABASE exploration_spatiale;"
psql -h localhost -U postgres -d exploration_spatiale -v ON_ERROR_STOP=1 -f ./sql/01_schema.sql
psql -h localhost -U postgres -d exploration_spatiale -v ON_ERROR_STOP=1 -f ./sql/02_seed.sql
psql -h localhost -U postgres -d exploration_spatiale -v ON_ERROR_STOP=1 -f ./sql/03_queries.sql
psql -h localhost -U postgres -d exploration_spatiale -v ON_ERROR_STOP=1 -f ./sql/04_index_explain.sql
```

## 4. Critères de réussite

- `app.py` crée/initialise la base de manière autonome, authentifie les 3 profils via `md5(%s)`, contrôle les droits, exécute CRUD + vérifications, les 3 états SQL, Dijkstra, la démo ACID et le benchmark `EXPLAIN ANALYZE`.
- `01_schema.sql` (8 tables + 6 index), `02_seed.sql` (15 corps célestes, 279 missions), `03_queries.sql` (6 requêtes) et `04_index_explain.sql` s'exécutent sans erreur SQL.
- `uv run ruff check .` retourne 0 erreur.
