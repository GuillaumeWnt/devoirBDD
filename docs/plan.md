# Plan d'exécution — Commentaires pédagogiques & centralisation des comptes (`app.py`)

- [x] Ajouter dans `app.py` les 8 explications demandées en commentaires (`fetchall`, `"""`, `%s`, `fetchone`, `cur.close()`, `BEGIN`/`commit()`, `fetchone() is None` vs `rowcount > 0`, et explication complète des index + `EXPLAIN ANALYZE`)
- [x] Centraliser créer / modifier / supprimer un utilisateur à un seul endroit (`ecran_accueil`), retirer le doublon du menu principal (remplacé par retour accueil)
- [x] Mettre à jour `docs/guide-app.md`, `docs/guide-options-app.md` et `docs/historique.md`
- [x] Valider avec `uv run ruff check .`, vérifier le SQL embarqué et tester `dijkstra()`
