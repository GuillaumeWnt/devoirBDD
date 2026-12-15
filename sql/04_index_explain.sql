-- ====================================================================
-- PROJET : EXPLORATION SPATIALE & PLANÉTOLOGIE (3NF — 8 TABLES)
-- Fichier : 04_index_explain.sql
-- Description : Audit des index du schéma 'public' et démonstration
--   d'optimisation PostgreSQL avec EXPLAIN (ANALYZE, VERBOSE, BUFFERS) :
--     - Partie 1 : Inventaire des index implicites (PK/UNIQUE) et explicites
--       des 8 tables 3NF + plans EXPLAIN sur les vraies tables métier.
--     - Partie 2 : Comparaison Avant / Après CREATE INDEX sur 1 000 000
--       de paquets de télémétrie spatiale dans une table temporaire
--       (CREATE TEMP TABLE telemetrie_spatiale), sans créer de schéma
--       supplémentaire et sans modifier les 8 tables permanentes de public.
--
-- Exécution depuis la racine du dépôt :
--   psql -h localhost -U postgres -d exploration_spatiale -v ON_ERROR_STOP=1 -f ./sql/04_index_explain.sql
-- ====================================================================

-- ====================================================================
-- PARTIE 1 : AUDIT DES INDEX DES 8 TABLES MÉTIER (SCHÉMA public)
-- ====================================================================

-- 1A. Inventaire complet : index implicites (PK / UNIQUE) vs explicites
SELECT
    t.relname AS nom_table,
    i.relname AS nom_index,
    CASE
        WHEN ix.indisprimary THEN 'Implicite (PK)'
        WHEN ix.indisunique  THEN 'Implicite (UNIQUE)'
        ELSE 'Explicite (CREATE INDEX)'
    END AS origine,
    am.amname AS methode,
    pg_size_pretty(pg_relation_size(i.oid)) AS taille
FROM pg_index ix
INNER JOIN pg_class t ON t.oid = ix.indrelid
INNER JOIN pg_class i ON i.oid = ix.indexrelid
INNER JOIN pg_namespace n ON n.oid = t.relnamespace
INNER JOIN pg_am am ON am.oid = i.relam
WHERE n.nspname = 'public'
ORDER BY t.relname, ix.indisprimary DESC, ix.indisunique DESC, i.relname;

-- 1B. Plan d'exécution sur une vraie table métier (mission : 279 lignes)
--     Sur une petite table (~4 pages de 8 Ko), PostgreSQL peut préférer un
--     Seq Scan car lire 4 pages d'un coup est plus rapide que parcourir un arbre.
ANALYZE mission;

EXPLAIN (ANALYZE, VERBOSE, BUFFERS)
SELECT nom_mission, date_lancement, pays_operateur
FROM mission
WHERE pays_operateur = 'United States'
ORDER BY date_lancement DESC;

-- 1C. Taille individuelle + nombre d'utilisations (idx_scan) via pg_stat_user_indexes
--     Vue native pratique (sans jointure sur pg_class) exposant directement indexrelid.
SELECT
    relname                                      AS nom_table,
    indexrelname                                 AS nom_index,
    pg_size_pretty(pg_relation_size(indexrelid)) AS taille,
    idx_scan                                     AS nb_utilisations,
    idx_tup_read                                 AS entrees_lues
FROM pg_stat_user_indexes
WHERE schemaname = 'public'
ORDER BY pg_relation_size(indexrelid) DESC, relname, indexrelname;

-- ====================================================================
-- PARTIE 2 : IMPACT CHIFFRÉ D'UN INDEX SUR 1 000 000 DE LIGNES
--   Table temporaire de session (TEMP TABLE) :
--     - Aucun schéma supplémentaire à créer ni à nettoyer manuellement.
--     - Les 8 tables 3NF de 'public' restent strictement intactes.
--     - Supprimée automatiquement par PostgreSQL à la fin de la session.
-- ====================================================================

DROP TABLE IF EXISTS telemetrie_spatiale;

CREATE TEMP TABLE telemetrie_spatiale (
    id_telemetrie          BIGSERIAL PRIMARY KEY,
    code_paquet            VARCHAR(30) NOT NULL,
    id_mission             INTEGER NOT NULL,
    id_capteur             INTEGER NOT NULL,
    date_reception         TIMESTAMP NOT NULL,
    nb_echantillons_signal INTEGER NOT NULL,
    debit_kbps             NUMERIC(6, 2),
    bande_frequence        VARCHAR(20)
);

-- Peuplement massif : 1 000 000 de paquets générés via generate_series()
--   - code_paquet     : 'TEL-1' .. 'TEL-1000000' (non indexé au départ)
--   - id_mission      : 1..279 (cardinalité moyenne : les 279 missions)
--   - id_capteur      : 1..10000 (cardinalité élevée : capteurs embarqués)
--   - date_reception  : horodatage réparti sur toute l'année 2025
--   - debit_kbps      : 3.00 à 10.00 kbps (débit typique en espace profond)
--   - bande_frequence : 3 bandes radio DSN (faible sélectivité ~33 %)
INSERT INTO telemetrie_spatiale (
    code_paquet,
    id_mission,
    id_capteur,
    date_reception,
    nb_echantillons_signal,
    debit_kbps,
    bande_frequence
)
SELECT
    'TEL-' || i,
    floor(random() * 279)::int + 1,
    floor(random() * 10000)::int + 1,
    TIMESTAMP '2025-01-01'
        + random() * INTERVAL '365 days',
    floor(random() * 10)::int + 1,
    ROUND((3 + random() * 7)::numeric, 2),
    (ARRAY['BANDE_S', 'BANDE_X', 'BANDE_KA'])
        [1 + floor(random() * 3)::int]
FROM generate_series(1, 1000000) AS g(i);

-- Rafraîchit immédiatement les statistiques du planificateur
ANALYZE telemetrie_spatiale;

-- --------------------------------------------------------------------
-- 2A. DIAGNOSTIC AVANT INDEX (SEQ SCAN COMPLET)
-- --------------------------------------------------------------------

-- Plan ESTIMÉ uniquement (n'exécute PAS la requête ; sans ANALYZE,
-- BUFFERS n'affiche pas les blocs lus lors de l'exécution réelle).
EXPLAIN (VERBOSE, BUFFERS)
SELECT *
FROM telemetrie_spatiale
WHERE code_paquet = 'TEL-3';

-- Plan RÉEL mesuré (Seq Scan, ~999 999 lignes filtrées et rejetées,
-- ~10 000 blocs de 8 Ko lus, plusieurs dizaines de millisecondes).
EXPLAIN (ANALYZE, VERBOSE, BUFFERS)
SELECT *
FROM telemetrie_spatiale
WHERE code_paquet = 'TEL-3';

-- --------------------------------------------------------------------
-- 2B. CRÉATION DE L'INDEX B-TREE & DIAGNOSTIC APRÈS INDEX (INDEX SCAN)
-- --------------------------------------------------------------------
CREATE INDEX idx_telemetrie_code_paquet
    ON telemetrie_spatiale (code_paquet);

ANALYZE telemetrie_spatiale;

-- Transformation : Index Scan, ~4 blocs de 8 Ko lus (32 Ko vs ~80 Mo),
-- Execution Time < 0.2 ms (gain x100 à x1000).
EXPLAIN (ANALYZE, VERBOSE, BUFFERS)
SELECT *
FROM telemetrie_spatiale
WHERE code_paquet = 'TEL-3';

-- --------------------------------------------------------------------
-- 2C. EXPÉRIENCES COMPLÉMENTAIRES : COUVRANT, COMPOSITE, PARTIEL & PIÈGES
-- --------------------------------------------------------------------

-- 1. Index COUVRANT (INCLUDE) -> débloque 'Index Only Scan' (0 accès table)
CREATE INDEX idx_telemetrie_paquet_couvrant
    ON telemetrie_spatiale (code_paquet)
    INCLUDE (id_mission, date_reception, debit_kbps);

VACUUM ANALYZE telemetrie_spatiale;

EXPLAIN (ANALYZE, VERBOSE, BUFFERS)
SELECT code_paquet, id_mission, date_reception, debit_kbps
FROM telemetrie_spatiale
WHERE code_paquet = 'TEL-3';

-- 2. Index COMPOSITE (id_mission, date_reception DESC) — preuve en 3 requêtes
--    de la règle du préfixe gauche (Leftmost Prefix) :
CREATE INDEX idx_telemetrie_mission_date
    ON telemetrie_spatiale (id_mission, date_reception DESC);

-- 2a. Préfixe gauche seul (id_mission = 42) -> ✅ index composite UTILISÉ
--     (inutile donc de créer un index séparé sur id_mission seul !)
EXPLAIN (ANALYZE, BUFFERS)
SELECT *
FROM telemetrie_spatiale
WHERE id_mission = 42;

-- 2b. Préfixe gauche + plage sur la 2e colonne -> ✅ les 2 colonnes de l'index sont UTILISÉES
--     (encore moins de lignes et de buffers lus que la requête 2a !)
EXPLAIN (ANALYZE, BUFFERS)
SELECT id_telemetrie, code_paquet, date_reception, debit_kbps
FROM telemetrie_spatiale
WHERE id_mission = 42
  AND date_reception >= TIMESTAMP '2025-06-01'
ORDER BY date_reception DESC
LIMIT 10;

-- 2c. 2e colonne seule (sans id_mission) -> ❌ index composite NON utilisé (Seq Scan)
EXPLAIN (ANALYZE, BUFFERS)
SELECT COUNT(*)
FROM telemetrie_spatiale
WHERE date_reception >= TIMESTAMP '2025-06-01';

-- 3. Index PARTIEL (WHERE) : n'indexe que les signaux faibles (< 3.50 kbps)
CREATE INDEX idx_telemetrie_signal_faible
    ON telemetrie_spatiale (id_mission, debit_kbps)
    WHERE debit_kbps < 3.50;

EXPLAIN (ANALYZE, BUFFERS)
SELECT id_telemetrie, code_paquet, debit_kbps
FROM telemetrie_spatiale
WHERE id_mission = 42
  AND debit_kbps < 3.50;

-- 4. Piège 1 — Faible sélectivité (~33 % des lignes -> Seq Scan plus rentable)
EXPLAIN (ANALYZE, BUFFERS)
SELECT COUNT(*)
FROM telemetrie_spatiale
WHERE bande_frequence = 'BANDE_X';

-- 5. Piège 2 — Fonction sur colonne indexée (casse le B-Tree standard)
EXPLAIN (ANALYZE, BUFFERS)
SELECT *
FROM telemetrie_spatiale
WHERE LOWER(code_paquet) = 'tel-3';

-- --------------------------------------------------------------------
-- 2D. POIDS DISQUE : TABLE COMPLÈTE (pg_table_size) VS SES INDEX
--     Rappel : pg_table_size() inclut Heap + TOAST + FSM/VM (hors index),
--     de sorte que taille_table + taille_tous_les_index = taille_totale.
-- --------------------------------------------------------------------
SELECT
    'telemetrie_spatiale (TEMP)' AS objet,
    pg_size_pretty(pg_table_size('telemetrie_spatiale'))          AS taille_table,
    pg_size_pretty(pg_indexes_size('telemetrie_spatiale'))        AS taille_tous_les_index,
    pg_size_pretty(pg_total_relation_size('telemetrie_spatiale')) AS taille_totale;

SELECT
    i.relname AS nom_index,
    pg_size_pretty(pg_relation_size(i.oid)) AS taille,
    pg_get_indexdef(i.oid) AS definition_sql
FROM pg_index ix
INNER JOIN pg_class i ON i.oid = ix.indexrelid
WHERE ix.indrelid = 'telemetrie_spatiale'::regclass
ORDER BY pg_relation_size(i.oid) DESC;
