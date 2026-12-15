# AGENTS.md — Directives Locales (`devoirBDD`)

> **Portée :** Ce fichier complète les directives globales (`GEMINI.md`) pour le projet collaboratif PostgreSQL **Exploration Spatiale & Planétologie (3NF)** (`devoirBDD`).

---

## 1. Vue d'ensemble & Règles Propres au Dépôt

1. **Modèle relationnel PostgreSQL (3NF — 8 tables) :**
   - Les 8 tables (`profil`, `utilisateur`, `corps_celeste`, `trajectoire_orbitale`, `mission`, `instrument_scientifique`, `mission_instrument`, `echantillon`) modélisent des relations `1:N`, `M:N`, `1:1` stricte (`UNIQUE` sur `echantillon.id_mission`), l'authentification par empreinte `md5()` et un graphe orienté pondéré (double sens autorisé).
   - Respecter l'ordre d'exécution : `sql/01_schema.sql` ➔ `sql/02_seed.sql` ➔ `sql/03_queries.sql` ➔ `sql/04_index_explain.sql` (le schéma et le jeu d'essai complets sont également embarqués dans `app.py` pour une initialisation 100 % autonome).
   - Toute modification de table ou contrainte doit être répercutée dans [`DIAGRAMME.md`](DIAGRAMME.md), [`README.md`](README.md) et [`docs/architecture-et-modele.md`](docs/architecture-et-modele.md).
2. **Collaboration Python hybride (`uv` + `venv`) :**
   - Environnement principal géré par `uv` (`pyproject.toml` + `uv.lock`, Python 3.11+ / `.python-version` `3.12`).
   - Après toute modification de dépendance (`uv add` / `uv remove`), régénérer **`requirements.txt`** via `uv export --format requirements.txt --no-hashes --no-dev --no-emit-project -o requirements.txt` pour les collaborateurs utilisant `python -m venv` + `pip`.
   - Ne jamais versionner `.venv/`.
3. **Configuration PostgreSQL pédagogique (autonome) :**
   - Contexte pédagogique : la configuration PostgreSQL (`host`, `port`, `dbname`, `user`, `password`) est centralisée dans le dictionnaire `DB_CONFIG` en tête de [`app.py`](app.py) avec une valeur par défaut pédagogique (`"postgres"`), sans dépendance à `.env` ni `python-dotenv`.
   - Ne jamais y inscrire un vrai mot de passe personnel ou de production avant un push GitHub.

---

## 2. Navigation dans `.agents/`

| Ressource | Déclenchement | Rôle |
| :--- | :--- | :--- |
| [`.agents/rules/sql-postgresql.md`](.agents/rules/sql-postgresql.md) | `glob` (`**/*.sql`) | Conventions DDL/DML PostgreSQL, 3NF et synchronisation des diagrammes |
| [`.agents/rules/python-environnement.md`](.agents/rules/python-environnement.md) | `glob` (`**/*.py`, `pyproject.toml`, `requirements.txt`) | Requêtes paramétrées `psycopg`, `DB_CONFIG` autonome, Ruff et sync `uv` ➔ `requirements.txt` |
| [`.agents/rules/securite-git.md`](.agents/rules/securite-git.md) | `model_decision` | Contrôle anti-secrets avant commit/push et hygiène Git |
| [`.agents/skills/deploy-et-test-bdd/`](.agents/skills/deploy-et-test-bdd/SKILL.md) | Skill à la demande | Procédure complète de déploiement et test PostgreSQL + Python |
