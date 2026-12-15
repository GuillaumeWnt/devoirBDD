# Plan d'exécution — Simplification étudiante de `app.py` (6 fonctionnalités + 2 index)

- [x] Réécrire `app.py` en version étudiante ultra-simple (~320 lignes de Python + SQL embarqué) : accueil comptes, CRUD (saisir/modifier/supprimer), 3 états SQL, Dijkstra, gestion utilisateurs, et 2 index + `EXPLAIN ANALYZE` simple
- [x] Aligner `sql/01_schema.sql` sur les 2 index secondaires (`idx_mission_id_corps` et `idx_mission_pays_date`)
- [x] Mettre à jour `docs/guide-app.md`, `docs/guide-options-app.md`, `DIAGRAMME.md`, `README.md`, `docs/architecture-et-modele.md` et `docs/historique.md`
- [x] Valider avec `uv run ruff check .`, tester `dijkstra()` et vérifier la cohérence du SQL embarqué
