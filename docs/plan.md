# Plan d'exécution — Refonte minimaliste & mise à jour Index/EXPLAIN

- [x] Mettre à jour `sql/01_schema.sql` (6 index secondaires) et ajouter `sql/04_index_explain.sql`
- [x] Retirer `db.py`, `import_csv.py`, `insertion_echantillon.py`, `.env.example` et `python-dotenv`, puis régénérer `requirements.txt`
- [x] Réécrire `app.py` en fichier unique minimaliste avec création/initialisation autonome de la BDD (schéma + 279 missions embarqués)
- [x] Mettre à jour les règles locales validées (`AGENTS.md`, `.agents/`) et la documentation (`README.md`, `DIAGRAMME.md`, `docs/`)
- [x] Valider la qualité (`uv run ruff check .`) et tester le fonctionnement de `app.py`
