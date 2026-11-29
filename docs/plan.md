# Plan d'action — Intégration des transactions SQL (`BEGIN`/`COMMIT`/`ROLLBACK`) et démonstration ACID

- [x] Rendre `sql/01_schema.sql`, `sql/02_seed.sql` (via `import_csv.py --generate-seed`) et l'import direct dans `import_csv.py` explicitement transactionnels (`BEGIN` / `COMMIT` / `conn.transaction()`)
- [x] Ajouter dans `app.py` une démonstration interactive des transactions multi-tables et des 4 propriétés ACID (Atomicité via `ROLLBACK`, Cohérence via `CHECK`, Isolation prouvée par 2 connexions simultanées, Durabilité après `COMMIT`)
- [x] Créer le guide pédagogique complet `docs/transactions-et-acid.md` (A, C, I, D, `BEGIN`/`COMMIT`/`ROLLBACK`/`SAVEPOINT`, niveaux d'isolation PostgreSQL et exemples SQL/Python du projet)
- [x] Relier et synthétiser ACID / transactions dans `README.md`, `docs/architecture-et-modele.md`, `docs/guide-oral-et-demo.md`, `docs/role-script-python.md` et `docs/historique.md`
- [x] Valider sur PostgreSQL local (`ruff`, déploiement transactionnel `01_schema.sql` + `02_seed.sql`, `import_csv.py`, tests en direct des 2 scénarios ACID de `app.py`, reset propre de la base)
