# 📚 Guide de Référence Complet : Théorie, Modélisation & Pratique des Bases de Données Relationnelles

> **Fiche de Synthèse Théorique & Pratique**  
> *Auteur : Paire de programmation Antigravity*  
> *SGBD Cible : PostgreSQL / Modèle Relationnel de Codd & Intégration Python (`psycopg`)*  
> *Scripts SQL associés : [`sql/01_schema.sql`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/sql/01_schema.sql) & [`sql/02_data.sql`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/sql/02_data.sql) · Cas pratique complet : [`tp_complet/`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/tp_complet/)*

Ce manuel de référence s'articule en **4 grandes parties** construites autour des **5 piliers de la norme SQL** (**DDL**, **DML**, **DQL**, **TCL**, **DCL**) :
- **Partie I (Chapitres 1 à 3)** : Fondations du modèle relationnel de Codd, écosystème SQL/SGBD, normalisation (1NF–3NF), études de cas de modélisation et cartographie des 5 familles SQL.
- **Partie II (Chapitres 4 à 8)** : Maîtrise approfondie des **5 piliers du langage SQL** — **DDL** (structure, types et contraintes), **DML** (manipulation et pièges), **DQL** (interrogation, jointures et agrégats), **TCL** (transactions ACID et MVCC) et **DCL** (rôles, privilèges et sécurité).
- **Partie III (Chapitres 9 à 12)** : Sujets transverses et mise en œuvre industrielle — indexation et plans `EXPLAIN`, arbres et graphes en SQL, architecture applicative Python (`psycopg`, CSV, `uv`) et grand cas pratique d'intégration (`tp_complet`).
- **Partie IV (Chapitres 13 et 14)** : Annexes de référence rapide — schémas relationnels globaux (Mermaid ERD), checklist méthodologique et anti-sèche complète des commandes SQL.

---

## 📑 Sommaire

**🏛️ Partie I — Fondations du Modèle Relationnel & Cartographie SQL**

1. [Introduction : Pourquoi Modéliser & Comprendre l'Écosystème SQL / SGBD](#1-introduction--pourquoi-modéliser--comprendre-lécosystème-sql--sgbd)
   - 1.1 [Les Objectifs Fondamentaux du Modèle Relationnel](#11-les-objectifs-fondamentaux-du-modèle-relationnel)
   - 1.2 [Démystifier la Jungle des Noms : SQL vs SGBD (PostgreSQL, MySQL, SQLite, Oracle...)](#12-démystifier-la-jungle-des-noms--sql-vs-sgbd-postgresql-mysql-sqlite-oracle)
2. [Théorie Relationnelle, Normalisation (1NF, 2NF, 3NF) & Études de Cas de Modélisation](#2-théorie-relationnelle-normalisation-1nf-2nf-3nf--études-de-cas-de-modélisation)
   - 2.1 [Vocabulaire Fondamental du Modèle Relationnel](#21-vocabulaire-fondamental-du-modèle-relationnel)
   - 2.2 [Théorie des Clés & Hiérarchie des Clés](#22-théorie-des-clés--hiérarchie-des-clés)
   - 2.3 [Débat d'Architecture : Faut-il toujours mettre un `id` comme Clé Primaire ?](#23-débat-darchitecture--faut-il-toujours-mettre-un-id-comme-clé-primaire-)
   - 2.4 [Dépendances Fonctionnelles (DF), Axiomes d'Armstrong & Algorithme de Clôture](#24-dépendances-fonctionnelles-df-axiomes-darmstrong--algorithme-de-clôture)
   - 2.5 [Anomalies de Conception & Les 3 Formes Normales (1NF, 2NF, 3NF)](#25-anomalies-de-conception--les-3-formes-normales-1nf-2nf-3nf)
   - 2.6 [Étude de Cas de Modélisation 1 : Gestion de Formations](#26-étude-de-cas-de-modélisation-1--gestion-de-formations)
   - 2.7 [Étude de Cas de Modélisation 2 : Affectations Salariés en Entreprise](#27-étude-de-cas-de-modélisation-2--affectations-salariés-en-entreprise)
3. [Cartographie du Langage SQL : Les 5 Familles de la Norme](#3-cartographie-du-langage-sql--les-5-familles-de-la-norme)
   - 3.1 [L'Analogie Fondamentale : Le Meuble de Rangement (DDL) vs Les Dossiers (DML)](#31-lanalogie-fondamentale--le-meuble-de-rangement-ddl-vs-les-dossiers-dml)
   - 3.2 [Panorama Global : Les 5 Familles de la Norme SQL (DDL, DML, DQL, TCL, DCL)](#32-panorama-global--les-5-familles-de-la-norme-sql-ddl-dml-dql-tcl-dcl)

**⚙️ Partie II — Les 5 Piliers du Langage SQL (DDL · DML · DQL · TCL · DCL)**

4. [DDL (*Data Definition Language*) — Forger la Structure, les Types & les Contraintes](#4-ddl-data-definition-language--forger-la-structure-les-types--les-contraintes)
   - 4.1 [Le DDL : Catalogue des Commandes, `TRUNCATE` & Mots-Clés PostgreSQL](#41-le-ddl--catalogue-des-commandes-truncate--mots-clés-postgresql)
   - 4.2 [Le Guide Complet des Types de Données SQL & PostgreSQL](#42-le-guide-complet-des-types-de-données-sql--postgresql)
   - 4.3 [Qu'est-ce qu'une Contrainte d'Intégrité SQL ? (Focus sur `UNIQUE NOT NULL` vs `PRIMARY KEY`)](#43-quest-ce-quune-contrainte-dintégrité-sql--focus-sur-unique-not-null-vs-primary-key)
   - 4.4 [Anatomie & Syntaxe : Comment se Formule une Contrainte ?](#44-anatomie--syntaxe--comment-se-formule-une-contrainte-)
   - 4.5 [Le Panorama Complet des Contraintes SQL & Clauses `ON DELETE`](#45-le-panorama-complet-des-contraintes-sql--clauses-on-delete)
   - 4.6 [Parentalité, Notation Crow's Foot & Combinatoire des Cardinalités ERD vs SQL](#46-parentalité-notation-crows-foot--combinatoire-des-cardinalités-erd-vs-sql)
   - 4.7 [Contraintes SQL vs Règles Métier : La Distinction Clé](#47-contraintes-sql-vs-règles-métier--la-distinction-clé)
5. [DML (*Data Manipulation Language*) — Peupler et Modifier les Données](#5-dml-data-manipulation-language--peupler-et-modifier-les-données)
   - 5.1 [Le DML : Catalogue des Commandes & Motifs Avancés en PostgreSQL](#51-le-dml--catalogue-des-commandes--motifs-avancés-en-postgresql)
   - 5.2 [Le Duel Capital (DDL vs DML) : `ALTER TABLE` vs `UPDATE`](#52-le-duel-capital-ddl-vs-dml--alter-table-vs-update)
   - 5.3 [Le Grand Piège du Nettoyage : `DROP TABLE` vs `TRUNCATE TABLE` vs `DELETE FROM`](#53-le-grand-piège-du-nettoyage--drop-table-vs-truncate-table-vs-delete-from)
6. [DQL (*Data Query Language*) — Interroger, Joindre et Analyser les Données](#6-dql-data-query-language--interroger-joindre-et-analyser-les-données)
   - 6.1 [La Règle d'Or du DQL : La Lecture Pure (*Read-Only*)](#61-la-règle-dor-du-dql--la-lecture-pure-read-only)
   - 6.2 [Les Fondations du DQL : `SELECT`, `FROM`, `WHERE`, `JOIN`, Alias & Ordre Logique d'Exécution](#62-les-fondations-du-dql--select-from-where-join-alias--ordre-logique-dexécution)
   - 6.3 [Les Clauses « Quelque chose BY » : `ORDER BY`, `GROUP BY`, `HAVING`, `LIMIT` & Expressions Analytiques](#63-les-clauses--quelque-chose-by---order-by-group-by-having-limit--expressions-analytiques)
   - 6.4 [Analyse Critique d'un Script SQL Imparfait : Erreurs Courantes & Corrections](#64-analyse-critique-dun-script-sql-imparfait--erreurs-courantes--corrections)
   - 6.5 [Le Duel des Requêtes : Syntaxe SQL-89 vs Syntaxe Moderne SQL-92](#65-le-duel-des-requêtes--syntaxe-sql-89-vs-syntaxe-moderne-sql-92)
   - 6.6 [Exemple de Multi-Jointure Analytique (3 Tables)](#66-exemple-de-multi-jointure-analytique-3-tables)
7. [TCL (*Transaction Control Language*) — Transactions, Garanties ACID & Concurrence en PostgreSQL](#7-tcl-transaction-control-language--transactions-garanties-acid--concurrence-en-postgresql)
   - 7.1 [Qu'est-ce qu'une Transaction SQL ? Cycle de Vie, Commandes & DDL Transactionnel](#71-quest-ce-quune-transaction-sql--cycle-de-vie-commandes--ddl-transactionnel)
   - 7.2 [Les 4 Propriétés ACID en Profondeur (avec Exemples SQL)](#72-les-4-propriétés-acid-en-profondeur-avec-exemples-sql)
   - 7.3 [Concurrence, MVCC & Niveaux d'Isolation PostgreSQL](#73-concurrence-mvcc--niveaux-disolation-postgresql)
8. [DCL (*Data Control Language*) — Rôles, Privilèges & Sécurité des Accès](#8-dcl-data-control-language--rôles-privilèges--sécurité-des-accès)
   - 8.1 [Principes et Commandes Fondamentales du DCL (`CREATE ROLE`, `GRANT`, `REVOKE`)](#81-principes-et-commandes-fondamentales-du-dcl-create-role-grant-revoke)
   - 8.2 [Sécurité Applicative : Profils (RBAC 3NF), Hachage de Mots de Passe & Articulation DCL](#82-sécurité-applicative--profils-rbac-3nf-hachage-de-mots-de-passe--articulation-dcl)

**🚀 Partie III — Sujets Transverses, Performance & Intégration Applicative**

9. [Indexation, Plans d'Exécution (`EXPLAIN`) & Optimisation des Performances PostgreSQL](#9-indexation-plans-dexécution-explain--optimisation-des-performances-postgresql)
   - 9.1 [À quoi sert un index ? L'analogie du livre et le stockage physique (Heap & B-Tree)](#91-à-quoi-sert-un-index--lanalogie-du-livre-et-le-stockage-physique-heap--b-tree)
   - 9.2 [Décryptage pas-à-pas : génération de volume (generate_series) et commande EXPLAIN](#92-décryptage-pas-à-pas--génération-de-volume-generate_series-et-commande-explain)
   - 9.3 [Lire un plan d'exécution (EXPLAIN) : Le duel Avant vs Après Index](#93-lire-un-plan-dexécution-explain--le-duel-avant-vs-après-index)
   - 9.4 [Types d'index PostgreSQL & stratégies avancées (Composite, Couvrant INCLUDE, Partiel, Expression)](#94-types-dindex-postgresql--stratégies-avancées-composite-couvrant-include-partiel-expression)
   - 9.5 [Les 5 pièges classiques & quand NE PAS créer d'index](#95-les-5-pièges-classiques--quand-ne-pas-créer-dindex)
   - 9.6 [Introspection PostgreSQL & mise en pratique (Chapitre 12 et Exploration Spatiale)](#96-introspection-postgresql--mise-en-pratique-chapitre-12-et-exploration-spatiale)
10. [Structures Hiérarchiques & Réseaux en SQL : Modéliser et Requêter les Arbres et les Graphes](#10-structures-hiérarchiques--réseaux-en-sql--modéliser-et-requêter-les-arbres-et-les-graphes)
   - 10.1 [Le Défi des Données Non-Plates en SQL (Arbres vs Graphes vs Tables)](#101-le-défi-des-données-non-plates-en-sql-arbres-vs-graphes-vs-tables)
   - 10.2 [Modéliser et Requêter les Arbres en SQL (Les 4 Grandes Méthodes)](#102-modéliser-et-requêter-les-arbres-en-sql-les-4-grandes-méthodes)
     - [10.2.1 Méthode 1 : La Liste d'Adjacence (*Adjacency List*) & les Requêtes Récursives (`WITH RECURSIVE`)](#1021-méthode-1--la-liste-dadjacence-adjacency-list--les-requêtes-récursives-with-recursive)
     - [10.2.2 Méthode 2 : Le Chemin Matérialisé (*Materialized Path*) & PostgreSQL `ltree`](#1022-méthode-2--le-chemin-matérialisé-materialized-path--postgresql-ltree)
     - [10.2.3 Méthode 3 : La Table de Fermeture (*Closure Table*)](#1023-méthode-3--la-table-de-fermeture-closure-table)
     - [10.2.4 Méthode 4 : Les Intervalles Imbriqués (*Nested Sets* de Joe Celko)](#1024-méthode-4--les-intervalles-imbriqués-nested-sets-de-joe-celko)
     - [10.2.5 Matrice de Comparaison & Guide de Choix pour les Arbres](#1025-matrice-de-comparaison--guide-de-choix-pour-les-arbres)
   - 10.3 [Modéliser et Requêter les Graphes en SQL (Réseaux, Multi-Parents & Cycles)](#103-modéliser-et-requêter-les-graphes-en-sql-réseaux-multi-parents--cycles)
     - [10.3.1 Structure DDL : Nœuds (`nodes`) et Arêtes (`edges`)](#1031-structure-ddl--nœuds-nodes-et-arêtes-edges)
     - [10.3.2 Requêter le Graphe : Voisins Directs vs Correspondances](#1032-requêter-le-graphe--voisins-directs-vs-correspondances)
     - [10.3.3 Le Piège Mortel des Cycles & Comment les Détecter](#1033-le-piège-mortel-des-cycles--comment-les-détecter)
     - [10.3.4 Recherche du Plus Court Chemin (Dijkstra simplifié en SQL)](#1034-recherche-du-plus-court-chemin-dijkstra-simplifié-en-sql)
   - 10.4 [L'Avenir du Graphe en SQL : La Norme SQL:2023 (SQL/PGQ) & Apache AGE](#104-lavenir-du-graphe-en-sql--la-norme-sql2023-sqlpgq--apache-age)
   - 10.5 [Duel d'Architecture : Base Relationnelle (PostgreSQL) vs Base Graphe Dédiée (Neo4j, Memgraph)](#105-duel-darchitecture--base-relationnelle-postgresql-vs-base-graphe-dédiée-neo4j-memgraph)
11. [Architecture Applicative : Piloter PostgreSQL avec Python (`psycopg`), Ingestion & Environnement `uv`](#11-architecture-applicative--piloter-postgresql-avec-python-psycopg-ingestion--environnement-uv)
   - 11.1 [Séparation des Responsabilités : Fichiers SQL Statiques vs Couche Python](#111-séparation-des-responsabilités--fichiers-sql-statiques-vs-couche-python)
   - 11.2 [Connexion Sécurisée (`psycopg` v3), Gestion des Secrets (`.env`) & Typage Propre](#112-connexion-sécurisée-psycopg-v3-gestion-des-secrets-env--typage-propre)
   - 11.3 [Requêtes Paramétrées (`%s`), Prévention des Injections SQL & Lecture des Résultats](#113-requêtes-paramétrées-s-prévention-des-injections-sql--lecture-des-résultats)
   - 11.4 [Pilotage des Transactions côté Python (`commit`, `rollback`, `conn.transaction()`)](#114-pilotage-des-transactions-côté-python-commit-rollback-conntransaction)
   - 11.5 [Ingestion de Données Externes (CSV) : `COPY` vs `\copy` vs ETL Python Idempotent](#115-ingestion-de-données-externes-csv--copy-vs-copy-vs-etl-python-idempotent)
   - 11.6 [Gestion d'Environnement Python Reproductible (`uv` + Compatibilité `venv`/`pip`)](#116-gestion-denvironnement-python-reproductible-uv--compatibilité-venvpip)
12. [Le Grand Cas Pratique d'Intégration : L'Architecture Complète Pas-à-Pas (De A à Z)](#12-le-grand-cas-pratique-dintégration--larchitecture-complète-pas-à-pas-de-a-à-z)
   - 12.1 [Le Scénario Métier & Les 3 Relations Cardinales (1:1, 1:N, M:N)](#121-le-scénario-métier--les-3-relations-cardinales-11-1n-mn)
   - 12.2 [Phase 1 — DDL : Structure des Tables, Contraintes & Vues](#122-phase-1--ddl--structure-des-tables-contraintes--vues)
   - 12.3 [Phase 2 — DML : Peuplement, Mises à Jour & Politiques ON DELETE](#123-phase-2--dml--peuplement-mises-à-jour--politiques-on-delete)
   - 12.4 [Phase 3 — DQL : La Symphonie Complète des Requêtes](#124-phase-3--dql--la-symphonie-complète-des-requêtes)
   - 12.5 [Phase 4 — TCL & DCL : Transactions ACID & Privilèges](#125-phase-4--tcl--dcl--transactions-acid--privilèges)
   - 12.6 [Comment exécuter ce projet en local (Scripts SQL fournis)](#126-comment-exécuter-ce-projet-en-local-scripts-sql-fournis)

**📚 Partie IV — Annexes & Références Rapides**

13. [Schémas Relationnels Globaux (Mermaid ERD)](#13-schémas-relationnels-globaux-mermaid-erd)
   - [Schéma `public`](#schéma-public)
   - [Schéma `tp_complet`](#schéma-tp_complet)
14. [Aide-Mémoire, Checklist Méthodologique & Anti-Sèche SQL](#14-aide-mémoire-checklist-méthodologique--anti-sèche-sql)
   - 14.1 [Checklist Méthodologique : Le Cycle de Vie d'un Projet SQL](#141-checklist-méthodologique--le-cycle-de-vie-dun-projet-sql)
   - 14.2 [L'Anti-Sèche Complète des Commandes SQL (Cheat Sheet)](#142-lanti-sèche-complète-des-commandes-sql-cheat-sheet)

---

> ## 🏛️ PARTIE I — Fondations du Modèle Relationnel & Cartographie SQL

## 1. Introduction : Pourquoi Modéliser & Comprendre l'Écosystème SQL / SGBD

### 1.1 Les Objectifs Fondamentaux du Modèle Relationnel

Une base de données n'est pas une simple feuille Excel où l'on entasse des colonnes.  
En 1970, **Edgar F. Codd** a inventé le **modèle relationnel** basé sur la théorie mathématique des ensembles et la logique des prédicats du premier ordre.

L'objectif premier de la modélisation relationnelle est d'assurer :
- **L'intégrité des données** (aucune contradiction, aucune donnée orpheline).
- **L'absence de redondance inutile** (une information ne doit être stockée qu'à un seul endroit).
- **L'évolutivité et la performance** (mises à jour instantanées sans risques d'effets de bord).

```mermaid
flowchart LR
    A["Règles Métier<br/>(Monde réel)"] --> B["Modèle Conceptuel (MCD)<br/>Entités & Associations"]
    B --> C["Modèle Logique/Relationnel (MLD)<br/>Tables, PK, FK, DF, 3NF"]
    C --> D["Modèle Physique (MPD / SQL)<br/>PostgreSQL (CREATE TABLE)"]
```

---

### 1.2 Démystifier la Jungle des Noms : SQL vs SGBD (PostgreSQL, MySQL, SQLite, Oracle...)

Lorsqu'on débute, on entend parler de *SQL, MySQL, Postgres, PostgreSQL, Oracle, SQLite, SQL Server*... et tout se mélange. Mettons de l'ordre une bonne fois pour toutes dans cette nomenclature.

```mermaid
flowchart TD
    subgraph LANG["📜 LE LANGAGE DE COMMUNICATION (Norme Internationale)"]
        SQL["<b>SQL (Structured Query Language)</b><br/>La langue universelle : SELECT, INSERT, UPDATE, JOIN..."]
    end

    subgraph SGBD["💻 LES MOTEURS LOGICIELS (SGBD / RDBMS)"]
        direction TB
        PG["🐘 <b>PostgreSQL</b> (ou <i>Postgres</i>)<br/>Open-source • Rigueur mathématique • Extensible"]
        MY["🐬 <b>MySQL</b> (et <i>MariaDB</i>)<br/>Open-source • Historique du Web LAMP • Détenu par Oracle"]
        LITE["🪶 <b>SQLite</b><br/>Fichier unique autonome • Pas de serveur • Embarqué partout"]
        MSSQL["🪟 <b>Microsoft SQL Server</b><br/>Commercial • Standard écosystème Windows / .NET"]
        ORA["🏢 <b>Oracle Database</b><br/>Commercial • Géant des banques et grandes entreprises"]
    end

    LANG -->|"Est parlé et exécuté par"| SGBD
```

#### 🗣️ 1. L'Analogie Fondamentale : La Langue vs Les Logiciels
- **SQL** (*Structured Query Language*) est une **langue** (comme le français ou l'anglais). C'est une norme internationale rédigée sur papier (normes ANSI / ISO). Elle définit la grammaire : comment demander des données (`SELECT`), comment insérer (`INSERT`), comment relier des tables (`JOIN`).
- Un **SGBD** (*Système de Gestion de Base de Données* / en anglais *RDBMS*) est un **programme informatique / moteur** installé sur un ordinateur ou un serveur. Il reçoit des ordres écrits en SQL, va chercher les octets sur le disque dur, gère la mémoire vive (RAM), applique les règles de sécurité et vous renvoie le résultat.

> [!TIP]
> **Analogie parlante avec le Web :**  
> - **SQL** est l'équivalent du standard **HTML / JavaScript** (la spécification du langage).  
> - **PostgreSQL, MySQL, SQLite** sont l'équivalent des **navigateurs Chrome, Firefox, Safari** : des logiciels distincts développés par des équipes différentes, mais qui lisent et exécutent tous la même langue standard !

---

#### 🐘 2. "Postgre", "Postgres", "PostgreSQL" : Quelle est la différence ?
**Ce sont des déclinaisons du MÊME logiciel !**  
Il n'y a aucune différence technique, mais voici pourquoi plusieurs appellations coexistent :
1. **PostgreSQL** : C'est le **nom officiel complet** du logiciel aujourd'hui.
2. **Postgres** : C'est son **nom historique et officiel d'origine**. En 1986, le professeur Michael Stonebraker à l'université de Berkeley développe un successeur à un ancien SGBD nommé *Ingres*. Il l'appelle logiquement *Post-Ingres*, contracté en **Postgres**. En 1996, lorsqu'ils lui ajoutent le support complet du langage standard SQL, le projet est officiellement rebaptisé **PostgreSQL** (fusion de *Postgres* + *SQL*).
3. **"postgre"** : Ce mot n'existe pas officiellement ! C'est simplement une **abréviation orale informelle** ou une petite faute courante chez les francophones (comme dire *« la fac »* pour l'université). Les développeurs anglophones disent familièrement *Postgres* (prononcé *"post-gress"*).

---

#### 🐬 3. Et MySQL alors ?
**MySQL est un AUTRE logiciel SGBD**, entièrement différent sous le capot !
- Créé en 1995 en Suède par Michael "Monty" Widenius, il a été baptisé d'après le prénom de sa première fille, **My**.
- MySQL est devenu mondialement célèbre dans les années 2000 grâce à la pile web **LAMP** (*Linux, Apache, MySQL, PHP*). Il a propulsé l'essor de WordPress, Wikipedia et les débuts de Facebook.
- En 2008, MySQL a été racheté par Sun Microsystems, puis en 2010 par le géant commercial **Oracle Corporation**.
- Craignant que MySQL ne devienne propriétaire, son créateur d'origine a quitté le projet et créé un clone 100% libre et communautaire appelé **MariaDB** (nommé d'après sa seconde fille, Maria).

---

#### ⚔️ 4. Duel amical : Pourquoi choisir PostgreSQL plutôt que MySQL ?

| Caractéristique | 🐘 PostgreSQL (Notre choix) | 🐬 MySQL |
| :--- | :--- | :--- |
| **Philosophie** | **Rigueur mathématique absolue** et conformité la plus stricte aux standards SQL (norme SQL:2016). | Pragmatisme historique orienté Web, simple à déployer pour des blogs/sites vitrines. |
| **Contrôle des contraintes** | Intransigeant : si une contrainte `CHECK` ou un type ne correspond pas, la transaction est rejetée immédiatement. | Historiquement plus permissif (valeurs tronquées ou coercitions automatiques silencieuses). |
| **Fonctionnalités avancées** | Support natif ultra-puissant du JSON binaire (`JSONB`), types énumérés personnalisés, extension spatiale référence mondiale (`PostGIS`), requêtes récursives performantes. | Support JSON plus basique, écosystème d'extensions moins modulaire. |
| **Gouvernance** | **100% Indépendant et Open-Source** (géré par une fondation à but non lucratif, aucune entreprise ne peut l'acheter). | Détenu et maintenu par une multinationale commerciale (**Oracle Corporation**). |
| **Réputation en ingénierie** | Surnommé *« The World's Most Advanced Open Source Relational Database »*, le choix de référence pour les architectures exigeantes. | Le choix historique des hébergements mutualisés et des CMS PHP. |

---

#### 🗺️ 5. Le Tour d'Horizon des autres SGBD majeurs

1. **🪶 SQLite (Le couteau suisse embarqué) :**  
   - C'est le SGBD **le plus utilisé au monde** !  
   - Contrairement à Postgres ou MySQL, il ne nécessite **aucun serveur ni installation**. Toute la base de données réside dans un **seul et unique fichier** sur votre disque (ex: `ma_base.db`).
   - Il est embarqué à l'intérieur de **chaque smartphone iOS et Android**, dans chaque navigateur web (Chrome, Firefox), dans des logiciels comme WhatsApp, Spotify, etc.  
   - *Idéal pour :* Les applications mobiles, les scripts légers, les tests unitaires. *Inadapté pour :* Des sites web recevant des centaines d'écritures simultanées par seconde.

2. **🪟 Microsoft SQL Server (MS SQL) :**  
   - Le moteur commercial propriétaire édité par Microsoft.  
   - Très présent dans les grandes banques, assurances et entreprises utilisant l'écosystème Windows, Azure et le langage C# / .NET.

3. **🏢 Oracle Database :**  
   - Le mastodonte commercial historique des très grandes entreprises mondiales.  
   - Extrêmement cher (licences pouvant atteindre des dizaines de milliers d'euros par cœur processeur), surpuissant pour les charges extrêmes, mais d'une complexité d'administration monumentale.

---

#### 🗣️ 6. Pourquoi parle-t-on de "Dialectes SQL" ?

Puisque SQL est une norme internationale (ANSI/ISO), le code SQL de base fonctionne **partout à l'identique** :
```sql
-- Ce code fonctionne de façon 100% identique sous PostgreSQL, MySQL, SQLite, Oracle et SQL Server :
SELECT nom, email FROM etudiant WHERE num_etudiant = 1;
```

Cependant, chaque moteur a développé de petites variantes de syntaxe appelées **dialectes SQL** (comme l'anglais américain vs l'anglais britannique).  
Par exemple, pour définir un identifiant entier auto-incrémenté :
- Sous **PostgreSQL** : `id SERIAL PRIMARY KEY` *(ou la norme moderne `GENERATED ALWAYS AS IDENTITY`)*.
- Sous **MySQL** : `id INT AUTO_INCREMENT PRIMARY KEY`.
- Sous **SQLite** : `id INTEGER PRIMARY KEY AUTOINCREMENT`.
- Sous **SQL Server** : `id INT IDENTITY(1,1) PRIMARY KEY`.

---

#### 💡 7. Tableau Récapitulatif : Qui est Qui ?

| Nom complet | Diminutifs fréquents | Nature | Licence / Propriétaire | Cas d'usage typique |
| :--- | :--- | :--- | :--- | :--- |
| **PostgreSQL** | *Postgres*, *(fam. "postgre")* | Moteur SGBD Relationnel | Open-source libre (PostgreSQL License) | Systèmes robustes, ingénierie de pointe, data science |
| **MySQL** | *(aucun)* | Moteur SGBD Relationnel | Open-source (GPL) / Détenu par **Oracle** | Applications Web classiques, CMS (WordPress, Prestashop) |
| **MariaDB** | *(aucun)* | Moteur SGBD Relationnel | Open-source libre (GPL / Communauté) | Remplacement direct 100% libre de MySQL |
| **SQLite** | *(aucun)* | Moteur SGBD fichier sans serveur | Domaine public (Libre à 100%) | Applications mobiles (iOS, Android), logiciels locaux |
| **Microsoft SQL Server** | *SQL Server*, *MSSQL* | Moteur SGBD Relationnel | Propriétaire commercial (**Microsoft**) | Entreprises sous environnement Windows & .NET |
| **Oracle Database** | *Oracle* | Moteur SGBD Relationnel | Propriétaire commercial (**Oracle**) | Banques, télécoms, multinationales |
| **SQL** | *(aucun)* | **Le Langage Standardisé** | Norme internationale ANSI / ISO | La langue parlée par TOUS les moteurs ci-dessus ! |

> [!NOTE]
> **Et "NoSQL" dans tout ça ?**  
> Tous les SGBD présentés ci-dessus sont des moteurs **relationnels (SQL)** : les données sont découpées en tables, colonnes et contraintes reliées par des clés.  
> La famille **NoSQL** (*Not Only SQL* : MongoDB, Redis, Cassandra, Neo4j) regroupe des bases qui ont fait le choix d'abandonner les tables classiques pour stocker des documents JSON bruts, des paires clé-valeur en mémoire vive ou des réseaux de graphes. Elles répondent à des problématiques différentes et complémentaires.

---

## 2. Théorie Relationnelle, Normalisation (1NF, 2NF, 3NF) & Études de Cas de Modélisation

### 2.1 Vocabulaire Fondamental du Modèle Relationnel

| Terme Formel (Codd) | Terme Pratique (SQL) | Définition & Règle Mathématique |
| :--- | :--- | :--- |
| **Relation** | **Table** | Un ensemble non ordonné de tuples. Deux lignes identiques sont strictement interdites. |
| **Attribut** | **Colonne / Champ** | Une propriété nommée de la relation (ex: `nom`, `email`). L'ordre des colonnes n'a aucune importance théorique. |
| **Domaine** | **Type de données** | L'ensemble des valeurs scalaires admissibles pour un attribut (ex: `INTEGER`, `VARCHAR(100)`, `DATE`). |
| **Tuple / N-uplet** | **Ligne / Enregistrement** | Un élément de la relation, représentant une occurrence concrète d'une entité. |
| **Schéma** | **Structure DDL** | La description formelle : `NOM_TABLE(Attribut1, Attribut2, ...)`. |

---

### 2.2 Théorie des Clés & Hiérarchie des Clés

#### 🔑 Propriétés Fondamentales d'une Clé

Considérons la relation `ETUDIANT(IdEtudiant, Nom, Prenom, Email)`. Pour que `IdEtudiant` soit une clé, il doit **être unique pour chaque étudiant**.

Plus généralement, une clé d'une relation doit satisfaire deux propriétés mathématiques fondamentales :
1. **L'Unicité :** Il ne peut exister deux tuples distincts dans la table partageant la même valeur pour cette clé.
2. **La Minimalité :** Aucun sous-ensemble strict de la clé ne permet d'assurer cette unicité.

**Idées reçues courantes à éviter sur les clés :**
- **Être un entier :** Faux. Une clé peut être textuelle (ex: un numéro de sécurité sociale `VARCHAR(15)`, un code ISO `CHAR(2)`, une adresse email `VARCHAR(100)`, un `UUID`). Le type technique ne définit pas le concept de clé.
- **Être toujours croissant :** Faux. L'auto-incrémentation (`SERIAL` ou `GENERATED ALWAYS AS IDENTITY`) est une facilité technique d'implémentation, pas une exigence relationnelle.
- **Être le premier attribut de la relation :** Faux. Dans la théorie des ensembles, une relation est un ensemble non ordonné d'attributs. Qu'une colonne soit déclarée en 1ère ou en 4ème position ne change rien à sa nature de clé.

#### 🏛️ Multiplicité des Clés Candidates & Hiérarchie des Clés

Une même relation peut tout à fait posséder **plusieurs clés candidates** distinctes. Elles s'organisent selon la hiérarchie suivante :

```mermaid
flowchart TD
    SK["Super-Clés<br/>(Ensemble d'attributs garantissant l'unicité)"]
    CK["Clés Candidates<br/>(Super-clés minimales : aucun attribut superflu)"]
    PK["Clé Primaire (Primary Key - PK)<br/>L'unique clé candidate élue par le concepteur"]
    AK["Clés Alternatives (Alternate Keys)<br/>Autres clés candidates contraintes par UNIQUE NOT NULL"]

    SK --> CK
    CK --> PK
    CK --> AK
```

1. **Clé Candidate :** Tout attribut (ou groupe minimal d'attributs) capable d'identifier de manière unique chaque tuple de la relation.
2. **Clé Primaire (PK) :** C'est **la** clé candidate choisie par le concepteur pour servir d'identifiant principal et de cible aux clés étrangères. Une table n'a **qu'une seule** clé primaire.
3. **Clés Alternatives / Secondaires :** Ce sont toutes les autres clés candidates non retenues comme clé primaire. Dans le SGBD, on leur applique une contrainte `UNIQUE NOT NULL`.

##### 💡 Exemple concret :
Considérons la table : `ETUDIANT(id_interne, num_etudiant, email, numero_secu, nom, prenom)`
- `id_interne` est unique $\to$ Clé candidate 1
- `num_etudiant` est unique $\to$ Clé candidate 2
- `email` est unique $\to$ Clé candidate 3
- `numero_secu` est unique $\to$ Clé candidate 4

**Choix de conception :**
- On élit `id_interne` (ou `num_etudiant`) comme **Clé Primaire (PK)**.
- Les attributs `email` et `numero_secu` deviennent des **Clés Alternatives** avec une contrainte SQL `UNIQUE NOT NULL`.

> [!NOTE]
> Pour comprendre le fonctionnement détaillé de **`UNIQUE NOT NULL`**, découvrir toutes les autres contraintes SQL (`CHECK`, `FOREIGN KEY`...) et voir comment elles s'articulent avec les **règles métier**, rendez-vous au [Chapitre 4 (sections 4.3 à 4.7) : DDL (*Data Definition Language*) — Forger la Structure, les Types & les Contraintes](#4-ddl-data-definition-language--forger-la-structure-les-types--les-contraintes).

---

### 2.3 Débat d'Architecture : Faut-il toujours mettre un `id` comme Clé Primaire ?

Une question fondamentale se pose très souvent aux concepteurs de bases de données :  
> *« Est-il de bonne pratique de toujours ajouter un identifiant artificiel comme `id` (ou `num_etudiant`) comme clé primaire, plutôt que d'utiliser une clé primaire composite ou basée sur des mots du métier (ex: nom, code, immatriculation) ? »*

Pour trancher ce débat de manière professionnelle, distinguons deux concepts :
1. **La Clé Naturelle / Métier (*Natural Key*) :** Un attribut préexistant dans le monde réel (ex: un numéro de sécurité sociale, un code postal, un couple `(id_etudiant, id_cours)`).
2. **La Clé Artificielle / Substitut (*Surrogate Key*) :** Un identifiant purement technique créé artificiellement pour la base (un entier auto-incrémenté `INT GENERATED ALWAYS AS IDENTITY` ou un `UUID`).

---

#### 🌟 1. Pour les Tables d'Entités Majeures (Clients, Salariés, Produits, Cours...) : OUI, l'identifiant `id` est la règle d'or !

Dans 99% des applications d'entreprise modernes, créer un `id` artificiel comme Clé Primaire pour une entité autonome est la **meilleure pratique universelle**.

*Pourquoi ? Voici les 4 raisons majeures :*
1. **L'Immutabilité absolue (La règle de non-mutation) :**  
   Les données du monde réel changent ou font l'objet d'erreurs humaines.  
   - Si vous utilisez l'adresse email ou le code produit `'MACBOOK-PRO-2024'` comme clé primaire et qu'un utilisateur fait une faute de frappe, corriger cette valeur oblige à modifier **toutes les tables enfants** qui y font référence via clé étrangère (cascades lourdes, risques de verrouillage et de ralentissement).  
   - Un `id` numérique technique, lui, **ne change absolument JAMAIS** pendant toute la durée de vie de la base.
2. **Performance et Compacité des Index :**  
   - Un entier `INT` (4 octets) ou `BIGINT` (8 octets) est l'unité de calcul native des microprocesseurs. Les jointures (`JOIN`) et les index B-Tree sur des entiers sont infiniment plus rapides et légers en mémoire vive (RAM) que des jointures sur de longues chaînes de texte (`VARCHAR(50)`).
   - Comme la clé primaire est recopiée dans chaque table enfant comme clé étrangère, un `id` court évite d'alourdir inutilement toutes les tables dépendantes.
3. **Compatibilité avec l'Écosystème Logiciel (ORMs & APIs) :**  
   - Presque tous les frameworks modernes (Django, Prisma, Hibernate, Spring Data, Laravel, SQLAlchemy) s'attendent par défaut à ce que chaque table possède une colonne `id`.
   - Côté API REST, les URLs deviennent simples et prévisibles : `GET /api/cours/101` plutôt que des URLs avec des chaînes de caractères encodées contenant des espaces ou des caractères spéciaux.
4. **Sécurité & Confidentialité :**  
   Exposer des données métier sensibles (comme un numéro de sécurité sociale ou un email) dans les clés étrangères et les URLs d'API pose d'évidents problèmes de conformité et de vie privée (RGPD).

---

#### ⚠️ 2. Le piège mortel de "l'id partout" : L'oubli de la contrainte UNIQUE métier !

Mettre un `id` est une excellente pratique, **À UNE CONDITION ABSOLUE** :  
> [!CAUTION]
> **Avoir un `id` ne vous dispense JAMAIS de protéger la clé naturelle avec une contrainte `UNIQUE` !**

*Exemple d'erreur classique en entreprise :*
```sql
-- ❌ MAUVAISE CONCEPTION (Piège de l'id aveugle) :
CREATE TABLE etudiant (
    id    INTEGER PRIMARY KEY,
    email VARCHAR(150),  -- Pas de contrainte UNIQUE !
    nom   VARCHAR(100)
);
```
Comme `id` est la clé primaire, la base acceptera d'insérer 10 fois le même étudiant avec 10 `id` différents (`1`, `2`, `3`...) ayant tous le même email !  
👉 **La bonne pratique obligatoire :**
```sql
-- ✅ BONNE CONCEPTION :
CREATE TABLE etudiant (
    id    INTEGER PRIMARY KEY,
    email VARCHAR(150) NOT NULL UNIQUE, -- La règle métier d'unicité est protégée !
    nom   VARCHAR(100) NOT NULL
);
```

---

#### 🤝 3. Et pour les Tables d'Associations N:M ? La Clé Composite reste reine !

Dans une table d'association pure (qui ne fait que relier deux entités existantes sans avoir de cycle de vie propre), par exemple `INSCRIPTION` ou `AFFECTATION` :

```sql
-- ✅ Clé composite naturelle (Recommandée pour une table N:M pure) :
CREATE TABLE affectation (
    matricule   INTEGER REFERENCES employe(matricule),
    code_projet INTEGER REFERENCES projet(code_projet),
    nb_heures   INTEGER NOT NULL,
    PRIMARY KEY (matricule, code_projet) -- Clé composite
);
```

*Pourquoi la clé composite est excellente ici ?*
1. **Elle empêche intrinsèquement les doublons :** Il est physiquement impossible d'affecter deux fois le même employé au même projet.
2. **Pas de colonne superflue :** Ajouter une colonne `id_affectation` alourdirait la table pour rien, car aucune autre table dans le système n'a besoin de faire référence à une ligne d'affectation individuelle.

> **Exception :** Si l'association a elle-même des entités "enfants" (par exemple si une `inscription` donne lieu à des `paiements_scolaires` échelonnés), alors lui donner un `id_inscription` devient pertinent pour simplifier la clé étrangère dans la table des paiements.

---

#### 🧭 Guide de Décision Rapide :

| Type de Table | Choix Recommandé pour la Clé Primaire | Exemple |
| :--- | :--- | :--- |
| **Entité Principale Autonome** (Étudiant, Client, Projet) | **Clé Artificielle (`id INT` ou `UUID`)** + `UNIQUE` sur la clé naturelle | `id PRIMARY KEY, email UNIQUE` |
| **Association N:M Pure** (Inscription, Participation) | **Clé Composite `(id_table1, id_table2)`** | `PRIMARY KEY (num_etudiant, code_cours)` |
| **Association N:M avec Enfants** (Ligne de Commande) | **Clé Artificielle (`id`)** + `UNIQUE (id_table1, id_table2)` | `id_ligne PRIMARY KEY, UNIQUE (id_cmd, id_prod)` |

---

### 2.4 Dépendances Fonctionnelles (DF), Axiomes d'Armstrong & Algorithme de Clôture

#### 📐 Définition formelle d'une Dépendance Fonctionnelle ($X \to Y$)

Prenons l'exemple de la dépendance fonctionnelle `IdClient → NomClient` :

> **Définition formelle :** `IdClient` détermine fonctionnellement `NomClient`.  
> Deux tuples de la relation ayant la même valeur pour `IdClient` ont **obligatoirement la même valeur** pour `NomClient`.  
> Autrement dit : à une valeur donnée de `IdClient`, il correspond **au plus une valeur** de `NomClient`.

**Théorie & piège classique :**
- $X \to Y$ est une **contrainte d'intégrité sémantique** imposée par les règles du métier.
- ⚠️ **Attention à la non-réciprocité :** `IdClient → NomClient` **n'implique pas** que `NomClient → IdClient`.  
  *Exemple :* Deux clients distincts (`IdClient = 1` et `IdClient = 2`) peuvent tous les deux s'appeler `"Dupont"`. En revanche, le client `1` ne peut pas s'appeler à la fois `"Dupont"` et `"Durand"`.

#### 🧮 Les 3 Axiomes d'Armstrong (règles de dérivation des DF)
1. **Réflexivité :** Si $Y \subseteq X$, alors $X \to Y$ *(ex: `(Id, Nom) → Nom`)*.
2. **Augmentation :** Si $X \to Y$, alors pour tout $Z$, $XZ \to YZ$.
3. **Transitivité :** Si $X \to Y$ et $Y \to Z$, alors $X \to Z$.
4. **Union (règle dérivée) :** Si $X \to Y$ et $X \to Z$, alors $X \to YZ$.
5. **Décomposition (règle dérivée) :** Si $X \to YZ$, alors $X \to Y$ et $X \to Z$.

#### 🔬 Exemple d'application : Calcul d'une Clé Naturelle par l'Algorithme de Clôture

Considérons la relation `INSCRIPTION(IdEtudiant, IdCours, NomEtudiant, NomCours, Note)` avec les dépendances fonctionnelles suivantes :
1. `IdEtudiant → NomEtudiant`
2. `IdCours → NomCours`
3. `(IdEtudiant, IdCours) → Note`

Pour déterminer la clé naturelle de cette relation — ici **`(IdEtudiant, IdCours)`** (clé composite / composée) — et vérifier qu'un ensemble d'attributs $X$ est une clé, on calcule sa **fermeture transitive** notée $X^+$ (l'ensemble de tous les attributs que $X$ permet de déterminer) :

1. Initialisation : $X = \{IdEtudiant, IdCours\}$
2. Par réflexivité : $X^+ = \{IdEtudiant, IdCours\}$
3. On applique la DF 1 (`IdEtudiant → NomEtudiant`) :  
   Comme $IdEtudiant \in X^+$, on ajoute $NomEtudiant$ $\to$ $X^+ = \{IdEtudiant, IdCours, NomEtudiant\}$
4. On applique la DF 2 (`IdCours → NomCours`) :  
   Comme $IdCours \in X^+$, on ajoute $NomCours$ $\to$ $X^+ = \{IdEtudiant, IdCours, NomEtudiant, NomCours\}$
5. On applique la DF 3 (`(IdEtudiant, IdCours) → Note`) :  
   Comme $(IdEtudiant, IdCours) \subseteq X^+$, on ajoute $Note$ $\to$ $X^+ = \{IdEtudiant, IdCours, NomEtudiant, NomCours, Note\}$

**Résultat :** $X^+$ contient **tous les attributs de la relation**.  
De plus, aucun sous-ensemble strict ($\{IdEtudiant\}$ seul ou $\{IdCours\}$ seul) ne détermine l'intégralité des attributs.  
Par conséquent, **`(IdEtudiant, IdCours)` est la clé candidate unique (et naturelle)**.

---

### 2.5 Anomalies de Conception & Les 3 Formes Normales (1NF, 2NF, 3NF)

#### 🔍 Diagnostic d'un Anti-Pattern : Pourquoi la relation `INSCRIPTION(...)` est-elle problématique ?

Reprenons la relation `INSCRIPTION(IdEtudiant, IdCours, NomEtudiant, NomCours, Note)` analysée précédemment.

Cette relation est un exemple typique d'**anti-pattern** appelé « table fourre-tout » (*God Table*).  
Elle mélange **trois concepts indépendants** du monde réel au sein d'une seule et même relation :
1. L'entité autonome **Étudiant** (`IdEtudiant`, `NomEtudiant`).
2. L'entité autonome **Cours** (`IdCours`, `NomCours`).
3. L'association **Inscription** (`IdEtudiant`, `IdCours`, `Note`).

Sur le plan de la théorie relationnelle, la clé primaire candidate naturelle est composite : **`(IdEtudiant, IdCours)`**. Or, les dépendances fonctionnelles montrent des **dépendances partielles** :
- `IdEtudiant → NomEtudiant` : le nom de l'étudiant ne dépend que de son numéro, pas du cours suivi.
- `IdCours → NomCours` : le nom du cours ne dépend que du code du cours, pas de l'étudiant inscrit.

👉 **Conclusion :** Elle viole immédiatement la **Deuxième Forme Normale (2NF)**, ce qui engendre des duplications massives et d'inévitables anomalies de gestion.

---

#### 🛠️ Solution Propre : La Décomposition Normalisée en 3NF

Pour corriger cette mauvaise conception, on applique le principe de **décomposition sans perte d'information** (*Lossless-Join Decomposition*).  
On scinde la relation unique en **3 tables élémentaires**, chacune dédiée à une seule responsabilité et respectant strictement la 3NF :

```text
ETUDIANT    (id_etudiant PK, nom_etudiant)
COURS       (id_cours PK, nom_cours)
INSCRIPTION (#id_etudiant PK/FK, #id_cours PK/FK, note)
```

```mermaid
erDiagram
    ETUDIANT ||--o{ INSCRIPTION : "id_etudiant"
    COURS ||--o{ INSCRIPTION : "id_cours"

    ETUDIANT {
        int id_etudiant PK
        varchar nom_etudiant
    }

    COURS {
        int id_cours PK
        varchar nom_cours
    }

    INSCRIPTION {
        int id_etudiant PK, FK
        int id_cours PK, FK
        numeric note
    }
```

##### 💻 Traduction DDL PostgreSQL Propre :
```sql
-- 1. Table des Étudiants (3NF)
CREATE TABLE etudiant (
    id_etudiant  INTEGER PRIMARY KEY,
    nom_etudiant VARCHAR(100) NOT NULL
);

-- 2. Table des Cours (3NF)
CREATE TABLE cours (
    id_cours  INTEGER PRIMARY KEY,
    nom_cours VARCHAR(100) NOT NULL
);

-- 3. Table associative des Inscriptions (3NF)
CREATE TABLE inscription (
    id_etudiant INTEGER NOT NULL,
    id_cours    INTEGER NOT NULL,
    note        NUMERIC(4,2) CHECK (note IS NULL OR (note >= 0 AND note <= 20)),
    CONSTRAINT pk_inscription 
        PRIMARY KEY (id_etudiant, id_cours),
    CONSTRAINT fk_inscription_etudiant 
        FOREIGN KEY (id_etudiant) REFERENCES etudiant(id_etudiant) ON DELETE CASCADE,
    CONSTRAINT fk_inscription_cours 
        FOREIGN KEY (id_cours) REFERENCES cours(id_cours) ON DELETE CASCADE
);
```

##### 🎯 Pourquoi cette solution résout-elle le problème ?
1. **Zéro redondance :** Si un cours compte 500 inscrits, son intitulé n'est stocké qu'**une seule fois** dans la table `cours`.
2. **Préservation totale de l'information :** Grâce aux clés primaires et étrangères, une simple jointure (`INNER JOIN`) permet de reconstituer la vue d'origine sans perte de données :
   ```sql
   SELECT e.id_etudiant, c.id_cours, e.nom_etudiant, c.nom_cours, i.note
   FROM inscription i
   INNER JOIN etudiant e ON i.id_etudiant = e.id_etudiant
   INNER JOIN cours    c ON i.id_cours = c.id_cours;
   ```

   > [!NOTE]
   > Vous découvrez SQL et vous vous demandez ce que signifient **SELECT**, **FROM**, **INNER JOIN** ou les lettres **e, c, i** ? Rendez-vous à la [Section 6.2 : Les Fondations du DQL (`SELECT`, `FROM`, `WHERE`, `JOIN`, Alias & Ordre Logique d'Exécution)](#62-les-fondations-du-dql--select-from-where-join-alias--ordre-logique-dexécution) pour une explication pas-à-pas et visuelle !

---

#### 💡 Focus : Où est stocké le « nombre d'inscrits » s'il n'y a pas de variable "nombre" ?

Une question très légitime se pose souvent :  
> *« Si un cours compte 500 inscrits, où est stocké ce nombre dans la base ? Pourquoi n'y a-t-il pas de colonne `nb_inscrits` dans la table `cours` ? »*

##### 1. Règle d'or en base de données : Jamais de données calculées / dérivées
Ajouter une colonne `nb_inscrits INTEGER` dans la table `cours` serait une grave erreur de modélisation appelée **redondance calculée** :
- À chaque nouvelle inscription ou désistement d'un étudiant dans la table `inscription`, il faudrait penser à exécuter un `UPDATE cours SET nb_inscrits = nb_inscrits + 1`.
- En cas de bug applicatif, d'oubli ou de plantage de script, la colonne afficherait par exemple 500 alors qu'il n'y a en réalité que 498 lignes réelles ! La base deviendrait incohérente.

##### 2. Le nombre d'inscrits correspond physiquement au NOMBRE DE LIGNES dans la table `inscription`
Dans le modèle relationnel, le nombre d'inscrits n'est pas un nombre écrit dans une case : **c'est le nombre de lignes (tuples) existant dans la table associative `inscription` pour ce cours !**

Visualisons concrètement les données stockées :
- **Table `cours` (1 seule ligne pour ce cours) :**
  | id_cours | nom_cours |
  | :--- | :--- |
  | 101 | Bases de Données |

- **Table `etudiant` (500 lignes distinctes, une par étudiant) :**
  | id_etudiant | nom_etudiant |
  | :--- | :--- |
  | 1 | Alice |
  | 2 | Bob |
  | ... | ... |
  | 500 | Zoé |

- **Table `inscription` (500 lignes d'associations légères) :**
  | id_etudiant | id_cours | note |
  | :--- | :--- | :--- |
  | 1 | 101 | 16.5 |
  | 2 | 101 | 14.0 |
  | ... | 101 | ... |
  | 500 | 101 | 18.0 |

👉 Il y a **500 lignes physiques** dans la table `inscription` ayant `id_cours = 101`. C'est l'existence de ces 500 lignes qui matérialise le fait qu'il y a 500 inscrits.

##### 3. Comment récupérer ce nombre en SQL ? Avec la fonction d'agrégation `COUNT()`
Pour connaître le nombre d'étudiants inscrits, on ne lit pas une variable, on demande au moteur SGBD de **compter les lignes à la volée** :

```sql
-- Nombre d'inscrits au cours 101 :
SELECT COUNT(*) AS nb_inscrits
FROM inscription
WHERE id_cours = 101;
-- Résultat retourné : 500
```
Comme le SGBD recompte les lignes réelles à chaque requête, ce chiffre est **garanti 100% exact et temps réel**, sans aucun risque de désynchronisation.

##### 4. Pourquoi la normalisation supprime la redondance du libellé ?
- **Dans la mauvaise table plate d'origine `INSCRIPTION(id_etudiant, id_cours, nom_etudiant, nom_cours, note)` :**
  Il y avait 500 lignes, et sur **chacune des 500 lignes**, la colonne `nom_cours` recopiait le texte `'Bases de Données'`. Le texte était donc dupliqué 500 fois sur le disque dur !
- **Dans la solution 3NF :**
  Le texte `'Bases de Données'` n'est stocké qu'**une seule fois** (dans la table `cours`). La table `inscription` ne stocke que deux entiers légers (`id_etudiant = 1`, `id_cours = 101`), divisant drastiquement le volume de stockage et supprimant toute anomalie de modification.

---

#### 🧠 Théorie Fondamentale : Comprendre les 3 Formes Normales (1NF, 2NF, 3NF)

La **normalisation** est le processus formel inventé par Edgar F. Codd permettant de concevoir des bases de données relationnelles optimales en éliminant la redondance et les risques d'incohérence.

Les formes normales sont cumulatives (chacune exige le respect absolu de la précédente) :

```mermaid
flowchart TD
    subgraph NF["Hiérarchie d'Emboîtement des Formes Normales"]
        N1["1NF : Première Forme Normale<br/>Valeurs atomiques & Clé primaire définie"]
        N2["2NF : Deuxième Forme Normale<br/>1NF + Élimination des dépendances partielles de la clé"]
        N3["3NF : Troisième Forme Normale<br/>2NF + Élimination des dépendances transitives (non-clé -> non-clé)"]
        BCNF["BCNF : Forme Normale de Boyce-Codd<br/>Toute source de dépendance fonctionnelle est une super-clé"]
        
        N1 --> N2
        N2 --> N3
        N3 --> BCNF
    end
```

---

##### 1. Première Forme Normale (1NF) : L'Atomicité des Attributs
> **Règle formelle :**  
> Une relation est en 1NF si et seulement si :
> 1. Chaque case (intersection ligne/colonne) contient **une et une seule valeur atomique** (indivisible). Pas de listes, pas de tableaux, pas de valeurs séparées par des virgules.
> 2. Tous les tuples sont distincts (présence obligatoire d'une **clé primaire**).
> 3. Il n'existe pas de colonnes répétitives (ex: `telephone_1`, `telephone_2`, `telephone_3`).

*❌ Violation courante de la 1NF :*
| id_etudiant | nom | cours_suivis |
| :--- | :--- | :--- |
| 1 | Alice | BDD, Maths, Python | *(colonne non atomique : liste multiple)*

*✅ Mise en 1NF :*  
Chaque cours devient une ligne distincte, ou mieux, est déporté dans une table d'association `inscription`.

---

##### 2. Deuxième Forme Normale (2NF) : Dépendance Totale de la Clé
> **Règle formelle :**  
> Une relation est en 2NF si et seulement si :
> 1. Elle est déjà en **1NF**.
> 2. Tout attribut non-clé dépend de **la totalité de la clé primaire** et non d'une sous-partie de celle-ci.  
> *(Élimination de toute dépendance fonctionnelle partielle).*

*Quand ce problème survient-il ?*  
Uniquement lorsque la clé primaire est **composite** (composée de 2 attributs ou plus). Si la clé primaire est simple (1 seul attribut), la relation est **automatiquement en 2NF** dès lors qu'elle est en 1NF.

*❌ Violation courante (cas de la table `INSCRIPTION` ci-dessus) :*  
`INSCRIPTION(IdEtudiant, IdCours, NomEtudiant, NomCours, Note)`  
- Clé : `(IdEtudiant, IdCours)`
- `NomEtudiant` dépend uniquement de `IdEtudiant` $\to$ **Dépendance partielle ❌**
- `NomCours` dépend uniquement de `IdCours` $\to$ **Dépendance partielle ❌**

*✅ Mise en 2NF :*  
On extrait les attributs dépendant d'une sous-clé dans des tables dédiées (`ETUDIANT` et `COURS`).

---

##### 3. Troisième Forme Normale (3NF) : Absence de Dépendance Transitive
> **Règle formelle :**  
> Une relation est en 3NF si et seulement si :
> 1. Elle est déjà en **2NF**.
> 2. Tout attribut non-clé ne dépend **d'aucun autre attribut non-clé**.  
> *(Élimination de toute dépendance fonctionnelle transitive $A \to B \to C$).*

*❌ Violation courante de la 3NF :*  
Considérons la table : `COMMANDE(id_commande PK, date_commande, code_client, nom_client, ville_client)`
- Clé primaire : `id_commande`
- Dépendances : `id_commande → code_client` et `code_client → nom_client, ville_client`.
- Ici, `nom_client` dépend de `code_client`, qui n'est **pas** la clé primaire ! C'est une dépendance transitive ($id\_commande \to code\_client \to nom\_client$) ❌. Si un client déménage, il faudrait mettre à jour toutes ses commandes passées.

*✅ Mise en 3NF :*  
On scinde en deux tables reliées par une clé étrangère :
- `CLIENT(code_client PK, nom_client, ville_client)`
- `COMMANDE(id_commande PK, date_commande, #code_client FK)`

---

##### 💡 Le Moyen Mnémotechnique Célèbre (Bill Kent) :
> *« Tout attribut non-clé doit dépendre :*  
> 1. *De la clé (**1NF**),*  
> 2. *De toute la clé (**2NF**),*  
> 3. *Et de rien d'autre que la clé (**3NF**),*  
> *que Codd me vienne en aide ! »*

> [!TIP]
> **Critère de sobriété en 3NF — Quand NE PAS créer une table supplémentaire :**  
> Normaliser en 3NF ne signifie pas découper chaque colonne textuelle en une table de référence ! Si un attribut (ex. `pays_operateur` ou `lanceur` dans une table `mission`) ne possède **aucun attribut secondaire qui dépend de lui** (ni capitale, ni indicatif, ni coût associé), il n'existe aucune dépendance transitive : le conserver directement dans la table respecte déjà pleinement la **3NF** tout en gardant un schéma compact et lisible. On n'extrait une nouvelle table que lorsqu'un attribut porte ses propres propriétés dépendantes (comme `profil` qui regroupe `peut_ecrire`, `peut_supprimer`, `description` afin d'éviter la dépendance transitive `id_utilisateur → nom_profil → droits`).

---

#### ⚠️ Les 3 Anomalies Majeures de Gestion (Avant vs Après)

Lorsqu'une relation viole les formes normales, elle génère systématiquement **trois types d'anomalies majeures**.  
Voici la comparaison concrète entre la relation non normalisée et la solution propre 3NF :

| Type d'Anomalie | Dans la table plate non normalisée ❌ | Dans la solution propre 3NF ✅ |
| :--- | :--- | :--- |
| **1. Anomalie de Mise à Jour (*Update Anomaly*)** | Si le cours `101` change d'intitulé de `"BDD"` à `"Bases de Données"`, et que 500 étudiants sont inscrits, il faut modifier 500 lignes. Si l'opération échoue en cours de route, la base devient incohérente. | On modifie **une seule ligne** dans la table `cours` : `UPDATE cours SET nom_cours = 'Bases de Données' WHERE id_cours = 101;`. Les 500 inscriptions restent instantanément et parfaitement synchronisées. |
| **2. Anomalie d'Insertion (*Insertion Anomaly*)** | Impossible de créer un nouveau cours qui n'a pas encore d'étudiants inscrits, car `IdEtudiant` fait partie de la clé composite (qui interdit formellement `NULL`). | On insère librement le cours dans la table `cours` : `INSERT INTO cours VALUES (205, 'IA');`, même s'il n'y a encore aucun inscrit. |
| **3. Anomalie de Suppression (*Deletion Anomaly*)** | Si un cours n'a qu'un seul étudiant inscrit et que celui-ci se désiste, supprimer son inscription supprime également le cours de la base de données ! | On supprime la ligne d'inscription dans `inscription`. Le cours continue d'exister intact dans la table `cours`. |

---

### 2.6 Étude de Cas de Modélisation 1 : Gestion de Formations

#### 📋 Contexte & Règles de Gestion
Une école souhaite gérer ses formations :
1. Chaque **étudiant** possède un numéro étudiant, un nom et une adresse e-mail.
2. Chaque **enseignant** possède un numéro enseignant, un nom et un bureau.
3. Chaque **cours** possède un code, un titre et un nombre de crédits.
4. Un enseignant peut assurer plusieurs cours ; un cours est assuré par **un seul enseignant**.
5. Un étudiant peut suivre plusieurs cours ; un cours peut être suivi par plusieurs étudiants.
6. Pour chaque inscription, on conserve éventuellement une note.

---

#### 🛠️ Résolution Méthodique en 5 Étapes

##### Étape 1 — Identifier les entités principales
Les entités du monde réel sont des objets ou personnes ayant une existence propre :
1. **ÉTUDIANT** : caractéristiques `(num_etudiant, nom, email)`
2. **ENSEIGNANT** : caractéristiques `(num_enseignant, nom, bureau)`
3. **COURS** : caractéristiques `(code_cours, titre, credits)`
4. **INSCRIPTION** : entité associative (relation $N:M$ porteuse de données) reliant Étudiant et Cours, porteuse de la `note`.

##### Étape 2 — Proposer les relations (Modèle Relationnel / MLD)
En appliquant les règles de dérivation relationnelle :
- **Association 1 à N entre Enseignant et Cours :** La clé de l'entité côté 1 (`Enseignant`) migre comme **clé étrangère (FK)** dans la table côté N (`Cours`).
- **Association N à M entre Étudiant et Cours :** Donne naissance à une **table de liaison intermédiaire** (`Inscription`) dont la clé est composée des clés étrangères des deux tables associées.

```text
ENSEIGNANT (num_enseignant, nom, bureau)
ETUDIANT   (num_etudiant, nom, email)
COURS      (code_cours, titre, credits, #num_enseignant)
INSCRIPTION(#num_etudiant, #code_cours, note)
```
*(Le symbole `#` indique conventionnellement une clé étrangère).*

##### Étape 3 — Identifier les clés primaires (PK)
- `ENSEIGNANT` $\to$ **`num_enseignant`**
- `ETUDIANT` $\to$ **`num_etudiant`**
- `COURS` $\to$ **`code_cours`**
- `INSCRIPTION` $\to$ Clé composite **`(num_etudiant, code_cours)`**

##### Étape 4 — Identifier les clés étrangères (FK)
- Dans `COURS` : **`num_enseignant`** référence `ENSEIGNANT(num_enseignant)`.
- Dans `INSCRIPTION` : 
  - **`num_etudiant`** référence `ETUDIANT(num_etudiant)`.
  - **`code_cours`** référence `COURS(code_cours)`.

##### Étape 5 — Pourquoi ne pas écrire une seule relation plate `FORMATION(...)` ?
```text
FORMATION(IdEtudiant, NomEtudiant, Email, CodeCours, TitreCours, Credits, 
          IdEnseignant, NomEnseignant, Bureau, Note)
```
**Analyse critique :**
1. **Redondance colossale :** Si un cours a 80 étudiants, le nom de l'enseignant, son bureau, le titre du cours et ses crédits sont dupliqués 80 fois !
2. **Violations de formes normales :**
   - Viole la 2NF : `TitreCours` dépend de `CodeCours`, pas de `(IdEtudiant, CodeCours)`.
   - Viole la 3NF : Présence de dépendances transitives.
3. **Anomalies d'insertion et suppression :**
   - Impossible de recruter un enseignant s'il n'a pas encore de cours attribué.
   - Si tous les étudiants d'un cours partent, l'enseignant et le cours sont supprimés de la base de données.

---

### 2.7 Étude de Cas de Modélisation 2 : Affectations Salariés en Entreprise

#### 📋 Contexte & Règles de Gestion
Une entreprise gère les affectations de ses salariés sur des projets clients :
- Relation non normalisée :  
  `AFFECTATION(Matricule, NomEmploye, CodeProjet, NomProjet, CodeClient, NomClient, NbHeures)`
- Règles :
  1. Un matricule identifie un salarié de manière unique.
  2. Un projet possède un nom unique pour son code.
  3. Chaque projet appartient à un seul client.
  4. Un code client identifie un client de manière unique.
  5. Un salarié peut participer à plusieurs projets.
  6. Plusieurs salariés peuvent participer au même projet.
  7. `NbHeures` représente le nombre d'heures effectuées par un salarié sur un projet.

---

#### 🛠️ Résolution Pas-à-Pas

##### Étape 1 — Identifier les Dépendances Fonctionnelles (DF)
À partir de la lecture rigoureuse des règles de gestion :
1. `Matricule → NomEmploye` *(Règle 1)*
2. `CodeProjet → NomProjet, CodeClient` *(Règles 2 & 3)*
3. `CodeClient → NomClient` *(Règle 4)*
4. `(Matricule, CodeProjet) → NbHeures` *(Règles 5, 6 & 7)*
5. **Par transitivité (Axiome d'Armstrong) :**  
   Comme `CodeProjet → CodeClient` et `CodeClient → NomClient`, on déduit :  
   $$\mathbf{CodeProjet \to NomClient}$$

##### Étape 2 — Déterminer la clé candidate
Calculons la fermeture de `(Matricule, CodeProjet)` :
- $(Matricule, CodeProjet)^+$
- $+ NomEmploye$ *(via Matricule)*
- $+ NomProjet, CodeClient$ *(via CodeProjet)*
- $+ NomClient$ *(via CodeClient)*
- $+ NbHeures$ *(via le couple)*
- $= \{Matricule, CodeProjet, NomEmploye, NomProjet, CodeClient, NomClient, NbHeures\}$

Aucun sous-ensemble strict ne permet de déterminer l'ensemble des colonnes.  
👉 **La clé primaire candidate unique est `(Matricule, CodeProjet)`.**

##### Étape 3 — Identifier les redondances
1. `NomEmploye` est répété pour chaque projet auquel le salarié participe.
2. `NomProjet`, `CodeClient` et `NomClient` sont répétés pour chaque salarié travaillant sur le projet.
3. `NomClient` est répété pour chaque projet commandé par ce client.

##### Étape 4 — Analyser les anomalies concrètes
- **Mise à jour :** Si un client change de nom social (ex: fusion d'entreprise), il faut modifier des dizaines ou centaines de lignes d'affectations.
- **Insertion :** On ne peut pas enregistrer un nouveau salarié qui vient d'arriver (car pas encore de `CodeProjet`), ni un nouveau projet sans salarié affecté, ni un nouveau client sans projet !
- **Suppression :** Si un projet se termine et qu'on supprime les lignes d'affectations, on perd les informations du client s'il n'avait que ce projet.

---

#### 📐 Décomposition en 3ème Forme Normale (3NF / BCNF)

Pour éliminer toutes les anomalies et redondances, on décompose la table plate en 4 tables élémentaires correspondant aux dépendances fonctionnelles :

```text
CLIENT      (code_client PK, nom)
EMPLOYE     (matricule PK, nom)
PROJET      (code_projet PK, nom, #code_client FK)
AFFECTATION (#matricule PK/FK, #code_projet PK/FK, nb_heures)
```

---

## 3. Cartographie du Langage SQL : Les 5 Familles de la Norme

Une incompréhension fréquente chez les développeurs débutant en SQL consiste à mélanger **la structure du tableau** (le moule, le contenant) et **les données stockées à l'intérieur** (le contenu).

Le SQL n'est pas un bloc monolithique mais un écosystème composé de **sous-langages spécialisés**. Les deux piliers fondamentaux sont le **DDL** et le **DML**.

```mermaid
flowchart TD
    subgraph SGBD["🏛️ SYSTÈME DE GESTION DE BASE DE DONNÉES (SGBD)"]
        direction TB
        subgraph DDL_BOX["🏗️ DDL (Data Definition Language)"]
            direction TB
            D1["<b>Agit sur la STRUCTURE (Métadonnées)</b><br/>Tables, Colonnes, Types, Contraintes, Index"]
            D2["<b>Commandes piliers :</b><br/>CREATE TABLE, ALTER TABLE, DROP TABLE, TRUNCATE"]
        end
        
        subgraph DML_BOX["📝 DML (Data Manipulation Language)"]
            direction TB
            M1["<b>Agit sur le CONTENU (Données / Lignes)</b><br/>Tuples, Enregistrements, Valeurs des cellules"]
            M2["<b>Commandes piliers :</b><br/>INSERT INTO, UPDATE, DELETE FROM, MERGE"]
        end
    end
    
    DDL_BOX -->|"Définit le moule qui accueille"| DML_BOX
```

---

### 3.1 L'Analogie Fondamentale : Le Meuble de Rangement (DDL) vs Les Dossiers (DML)

Pour ne plus jamais hésiter, visualisez une armoire de classement physique :

| Action dans le monde réel | Famille SQL | Commande SQL correspondante | Ce qui est réellement modifié |
| :--- | :---: | :--- | :--- |
| **Fabriquer un meuble** avec 3 tiroirs : *« Nom »*, *« Email »*, *« Téléphone »* | **DDL** | `CREATE TABLE client (...)` | **La structure physique** (le meuble existe désormais). |
| **Ajouter un 4ème tiroir** nommé *« Date de naissance »* | **DDL** | `ALTER TABLE client ADD COLUMN date_naissance DATE;` | **La structure physique** (le meuble a désormais 4 tiroirs). |
| **Démonter et détruire le meuble** | **DDL** | `DROP TABLE client;` | **La structure et le contenu** (plus de meuble, plus de dossiers). |
| **Déposer une nouvelle fiche cartonnée** avec les coordonnées d'Alice | **DML** | `INSERT INTO client VALUES (1, 'Alice', ...);` | **Les données** (un dossier de plus posé dans le tiroir). |
| **Prendre la fiche d'Alice**, corriger son numéro au blanco et la ranger | **DML** | `UPDATE client SET telephone = '0601020304' WHERE id = 1;` | **Les données** (le meuble ne bouge pas, seule la valeur écrite change). |
| **Déchirer et jeter la fiche cartonnée** de Bob | **DML** | `DELETE FROM client WHERE id = 2;` | **Les données** (un dossier de moins, le meuble reste intact). |

> [!NOTE]
> **Mise en pratique dans les scripts SQL associés :**  
> - Le script [`sql/01_schema.sql`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/sql/01_schema.sql) est **100% DDL** : il contient exclusivement des `DROP TABLE` et des `CREATE TABLE` avec contraintes. Il définit l'architecture.  
> - Le script [`sql/02_data.sql`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/sql/02_data.sql) est **DML + DQL** : il remplit les tables avec `INSERT INTO`, manipule les enregistrements et les interroge via `SELECT`.

---

### 3.2 Panorama Global : Les 5 Familles de la Norme SQL (DDL, DML, DQL, TCL, DCL)

Pour posséder une vision d'ensemble complète et professionnelle, sachez que la norme internationale SQL (ISO/IEC 9075) découpe le langage en **5 sous-langages spécialisés** :

| Sous-Langage | Signification | Rôle Fondamental | Instructions Emblématiques |
| :--- | :--- | :--- | :--- |
| **DDL** (*LDD*) | *Data Definition Language* | Créer, modifier et détruire **l'architecture et les contenants** | `CREATE`, `ALTER`, `DROP`, `TRUNCATE`, `RENAME` |
| **DML** (*LMD*) | *Data Manipulation Language* | Insérer, modifier et effacer **les données / tuples** | `INSERT`, `UPDATE`, `DELETE`, `MERGE` |
| **DQL** (*LRD*) | *Data Query Language* | **Interroger, projeter et croiser** les données sans les modifier | `SELECT` |
| **TCL** | *Transaction Control Language* | **Valider ou annuler** des blocs d'opérations (Garantie ACID) | `BEGIN`, `COMMIT`, `ROLLBACK`, `SAVEPOINT` |
| **DCL** (*LCI*) | *Data Control Language* | Gérer **les permissions, la sécurité et les accès utilisateurs** | `GRANT`, `REVOKE` |

> [!TIP]
> **Pourquoi le `SELECT` a-t-il sa propre famille (DQL) ?**  
> Historiquement, certains ouvrages classent le `SELECT` dans le DML. Cependant, la théorie relationnelle et les architectures modernes distinguent rigoureusement le **DQL** :  
> - Le **DML** effectue des **écritures** qui altèrent l'état de la base (`INSERT`, `UPDATE`, `DELETE`).  
> - Le **DQL** effectue des **lectures pures** qui ne modifient jamais les données stockées (`SELECT`).  
> Cette séparation est essentielle dans les entreprises modernes pour répartir la charge (ex: diriger les lectures lourdes vers des réplicas en lecture seule sans jamais saturer le serveur d'écriture principal).  
> 👉 Pour approfondir le **TCL**, les garanties **ACID** et les niveaux d'isolation PostgreSQL, rendez-vous au [Chapitre 7 : TCL (*Transaction Control Language*) — Transactions, Garanties ACID & Concurrence en PostgreSQL](#7-tcl-transaction-control-language--transactions-garanties-acid--concurrence-en-postgresql). Plus largement, la **Partie II** explore en détail chacun des 5 piliers : **DDL** ([Chapitre 4](#4-ddl-data-definition-language--forger-la-structure-les-types--les-contraintes)), **DML** ([Chapitre 5](#5-dml-data-manipulation-language--peupler-et-modifier-les-données)), **DQL** ([Chapitre 6](#6-dql-data-query-language--interroger-joindre-et-analyser-les-données)), **TCL** ([Chapitre 7](#7-tcl-transaction-control-language--transactions-garanties-acid--concurrence-en-postgresql)) et **DCL** ([Chapitre 8](#8-dcl-data-control-language--rôles-privilèges--sécurité-des-accès)).

---

> ## ⚙️ PARTIE II — Les 5 Piliers du Langage SQL (DDL · DML · DQL · TCL · DCL)

## 4. DDL (*Data Definition Language*) — Forger la Structure, les Types & les Contraintes

### 4.1 Le DDL : Catalogue des Commandes, `TRUNCATE` & Mots-Clés PostgreSQL

Le **DDL** (en français *LDD : Langage de Définition des Données*) regroupe l'ensemble des instructions qui manipulent le **schéma**, le **dictionnaire de données** et les métadonnées du SGBD.

> [!IMPORTANT]
> **🌟 Règle d'or absolue :**  
> **Tout ordre qui commence par `CREATE`, `ALTER` ou `DROP` (que ce soit une `TABLE`, un `INDEX`, une `VIEW` ou un `TRIGGER`) est par définition du DDL (*Data Definition Language*).**  
> Même si un ordre comme `CREATE VIEW` embarque une requête `SELECT ... JOIN` (qui relève du DQL), la commande globale reste du DDL car son but est d'enregistrer un **nouvel objet permanent dans le dictionnaire du SGBD** (la vue), et non d'afficher des données immédiatement à l'utilisateur.

#### Le Catalogue Complet des Commandes DDL

| Commande DDL | Rôle & Action concrète | Exemple type (PostgreSQL) |
| :--- | :--- | :--- |
| **`CREATE TABLE`** | Crée une table neuve avec ses attributs, types de données et contraintes. | `CREATE TABLE etudiant (num_etudiant INT PRIMARY KEY, nom VARCHAR(50) NOT NULL);` |
| **`ALTER TABLE`** | Modifie la structure interne d'une table existante sans la recréer. | `ALTER TABLE etudiant ADD COLUMN date_inscription DATE DEFAULT CURRENT_DATE;` |
| **`DROP TABLE`** | Détruit définitivement une table, ses colonnes, ses index et toutes ses données. | `DROP TABLE IF EXISTS etudiant CASCADE;` |
| **`TRUNCATE TABLE`** | *(Attention piège !)* Supprime instantanément **toutes** les données d'une table en conservant la structure vide intacte. | `TRUNCATE TABLE inscription RESTART IDENTITY;` |
| **`CREATE INDEX`** | Construit un index (ex: B-Tree) pour accélérer la recherche sur une colonne. | `CREATE INDEX idx_etudiant_nom ON etudiant(nom);` |
| **`DROP INDEX`** | Supprime un index existant sans toucher aux données de la table. | `DROP INDEX idx_etudiant_nom;` |
| **`CREATE VIEW`** | Enregistre une requête `SELECT` complexe sous forme de table virtuelle. | `CREATE VIEW v_inscrits AS SELECT ...;` |

> [!TIP]
> Pour découvrir **à quoi sert réellement un index**, comment fonctionne un arbre **B-Tree** sur le disque, comment lire **`EXPLAIN (ANALYZE, VERBOSE, BUFFERS)`** et optimiser nos tables (`etudiant`, `cours`, `inscription`, `evaluation`), rendez-vous au [Chapitre 9 : Indexation, Plans d'Exécution (`EXPLAIN`) & Optimisation des Performances PostgreSQL](#9-indexation-plans-dexécution-explain--optimisation-des-performances-postgresql).

#### 💡 Pourquoi `TRUNCATE TABLE` est-il classé en DDL et non en DML ?
Bien que son effet visible soit de vider des données, PostgreSQL, Oracle et SQL Server classent `TRUNCATE` en **DDL** pour 3 raisons techniques majeures :
1. **Désallocation physique des blocs mémoire :** Contrairement à un effacement ordinaire, le moteur ne scanne pas les lignes une à une. Il libère directement les pages disques allouées à la table.
2. **Réinitialisation des compteurs structurels :** Avec l'option `RESTART IDENTITY`, il remet à zéro la séquence d'auto-incrémentation de la clé primaire.
3. **Court-circuit des déclencheurs :** Il ne déclenche pas les triggers de niveau ligne (`ON DELETE FOR EACH ROW`), car aucune ligne individuelle n'est inspectée.

#### 🏷️ Mots-clés SQL en PostgreSQL : Réservés vs Non Réservés (`pg_get_keywords()`)
Lorsqu'on nomme ses tables et colonnes en DDL, la coloration syntaxique d'un IDE peut tromper (car elle repose sur une grammaire SQL générique). La seule source de vérité est le catalogue interne de PostgreSQL (`SELECT word, catcode, catdesc FROM pg_get_keywords() WHERE word IN ('user', 'role', 'description');`) :

| Identifiant | Statut PostgreSQL (`pg_get_keywords()`) | Conséquence pratique |
| :--- | :--- | :--- |
| **`user`** | **Mot-clé réservé (`R`)** | Interdit sans guillemets doubles (conflit avec la fonction SQL `USER` / `CURRENT_USER`). Bonne pratique : nommer la table **`utilisateur`** (ou `compte`). |
| **`role`** | **Mot-clé non réservé (`U`)** | Parfaitement utilisable sans guillemets comme nom de colonne dans PostgreSQL. |
| **`description`** | **Absent du catalogue** *(pas un mot-clé PG)* | Aucun conflit ni ambiguïté, même si certains éditeurs le colorent. |

---

### 4.2 Le Guide Complet des Types de Données SQL & PostgreSQL

Lorsqu'on crée une table en DDL (`CREATE TABLE`), chaque colonne doit obligatoirement être associée à un **type de données** (*Domaine* dans le vocabulaire de Codd).

En SQL, le typage est **statique et intransigeant** : si vous déclarez une colonne en `INTEGER`, le SGBD rejettera immédiatement toute tentative d'insérer du texte ou une date.  
Le choix d'un type de données a un impact direct sur :
- **L'intégrité de vos données** (empêche les saisies aberrantes).
- **L'espace de stockage sur le disque** (optimisation des blocs mémoire).
- **La vitesse des index et des requêtes** (trier des entiers est 10 fois plus rapide que trier du texte).

Voici le panorama complet des grandes familles de types de données et les règles pour bien les choisir.

```mermaid
flowchart TD
    T["🏷️ LES GRANDES FAMILLES DE TYPES SQL"]
    
    T --> N["🔢 NOMBRES"]
    T --> C["🔤 TEXTE"]
    T --> D["📅 TEMPOREL"]
    T --> B["🔘 BOOLÉEN"]
    T --> S["🚀 SPÉCIALISÉS"]

    N --> N1["<b>Entiers :</b> SMALLINT, INTEGER, BIGINT"]
    N --> N2["<b>Décimaux exacts :</b> NUMERIC(p,s) / DECIMAL"]
    N --> N3["<b>Flottants scientifiques :</b> REAL, DOUBLE PRECISION"]

    C --> C1["<b>Fixe :</b> CHAR(n)"]
    C --> C2["<b>Variable borné :</b> VARCHAR(n)"]
    C --> C3["<b>Illimité :</b> TEXT"]

    D --> D1["<b>Date pure :</b> DATE"]
    D --> D2["<b>Heure pure :</b> TIME"]
    D --> D3["<b>Date + Heure + Fuseau :</b> TIMESTAMPTZ"]
    D --> D4["<b>Durée :</b> INTERVAL"]

    B --> B1["<b>3 états :</b> TRUE, FALSE, NULL"]
    S --> S1["UUID, JSONB, ENUM, BYTEA"]
```

---

#### 1. La Famille des Nombres Entiers : Compteurs, Identifiants et Quantités

Les entiers stockent des nombres sans aucune virgule. Le choix dépend de la valeur maximale que la colonne pourra atteindre :

| Type SQL | Taille en mémoire | Plage de valeurs admissibles | Exemple d'utilisation typique |
| :--- | :---: | :--- | :--- |
| **`SMALLINT`** | 2 octets | De **$-32\,768$** à **$+32\,767$** | Âge d'une personne, mois de l'année (1-12), crédits ECTS d'un cours. |
| **`INTEGER`** *(ou `INT`)* | 4 octets | De **$-2{,}14$ milliards** à **$+2{,}14$ milliards** | **Le choix par défaut universel** : `id_etudiant`, stocks, effectifs, scores. |
| **`BIGINT`** | 8 octets | De **$-9 \times 10^{18}$** à **$+9 \times 10^{18}$** | Compteurs géants : vues YouTube, clics publicitaires, transactions financières mondiales. |

##### 🔑 Les Clés Primaires Auto-incrémentées : `SERIAL` vs `IDENTITY`
Pour que la base de données génère automatiquement un nouvel identifiant unique ($1, 2, 3...$) à chaque insertion :
```sql
-- 1. Syntaxe historique PostgreSQL (très courante) :
CREATE TABLE etudiant (
    id_etudiant SERIAL PRIMARY KEY -- Crée un INTEGER auto-incrémenté
);

-- 2. Syntaxe standard SQL moderne (Norme SQL:2008 - Recommandée en entreprise) :
CREATE TABLE etudiant (
    id_etudiant INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY
);
```

---

#### 2. La Famille des Nombres Décimaux : Nombres Exacts vs Nombres Approchés

> [!CAUTION]
> **Le Piège Mortel de l'Arrondi Binaire : `NUMERIC` vs `FLOAT` !**  
> Ne stockez **JAMAIS** d'argent, de prix, de salaires ou de notes scolaires dans un type `FLOAT`, `REAL` ou `DOUBLE PRECISION` !  
> Les types flottants utilisent la norme binaire IEEE 754 qui ne peut pas représenter exactement certaines fractions décimales (ex: $0.1 + 0.2 = 0.30000000000000004$).  
> En comptabilité, cela génère des centimes fantômes ou des totaux de factures faux !

##### A. Le Type Exact à Virgule Fixe : `NUMERIC(precision, echelle)` ou `DECIMAL(p, s)`
C'est le type obligatoire pour **l'argent, les salaires et les notes d'examens** :
- **`precision`** : Nombre total de chiffres significatifs (avant + après la virgule).
- **`echelle`** : Nombre de chiffres après la virgule.

```sql
-- Exemple 1 : Une note scolaire sur 20 avec 2 décimales (max 99.99) :
note NUMERIC(4, 2) -- 4 chiffres au total, dont 2 après la virgule (ex: 18.75)

-- Exemple 2 : Un prix ou salaire jusqu'à 99 millions d'euros avec les centimes :
salaire NUMERIC(10, 2) -- 10 chiffres au total, 2 après la virgule (ex: 4500000.50 €)
```

##### B. Les Types Flottants Scientifiques : `REAL` et `DOUBLE PRECISION`
- **`REAL`** (4 octets, précision d'environ 6 décimales).
- **`DOUBLE PRECISION`** (8 octets, norme IEEE 754 64 bits, précision d'environ 15 décimales, équivalent du `float` Python), capable de stocker des grandeurs en notation scientifique jusqu'à **$10^{\pm 308}$**.
- *Quand les utiliser plutôt que `NUMERIC` ?* Pour les mesures scientifiques, physiques, météorologiques ou astrophysiques à très large dynamique (ex. masse d'une planète : `1.898e+27` kg). Un `NUMERIC(10, 2)` plafonne à $99\,999\,999{,}99$ et provoquerait un dépassement (`numeric field overflow`), tandis que `NUMERIC(p, s)` reste indispensable pour les mesures exactes à l'échelle humaine (prix, salaires, masses d'échantillons, notes).

---

#### 3. La Famille du Texte : Chaînes Courtes, Variables et Illimitées

SQL propose trois manières de stocker du texte selon la prévisibilité de la longueur :

| Type SQL | Comportement physique | Consommation disque | Cas d'usage idéal |
| :--- | :--- | :--- | :--- |
| **`CHAR(n)`** *(Longueur fixe)* | Réserve **toujours exactement $n$ caractères**. Si le texte est plus court, le SGBD complète avec des espaces à droite ! | Fixe ($n$ octets) | Codes normalisés de taille invariable : Code pays ISO (`CHAR(2)` : `'FR'`), Devise (`CHAR(3)` : `'EUR'`), Code postal fixe. |
| **`VARCHAR(n)`** *(Variable borné)* | Accepte jusqu'à $n$ caractères. Ne stocke que ce qui est réellement écrit. Rejette toute saisie $> n$. | Taille réelle + 1 octet d'en-tête | Noms (`VARCHAR(100)`), Prénoms (`VARCHAR(100)`), Emails (`VARCHAR(150)`), Mots de passe chiffrés (`VARCHAR(255)`). |
| **`TEXT`** *(Illimité)* | Aucune limite de longueur (jusqu'à 1 Go par cellule sous PostgreSQL). | Taille réelle + en-tête | Descriptions de cours, commentaires, articles de blog, messages, logs techniques. |

> [!TIP]
> **Le Mythe de la Performance sous PostgreSQL :**  
> Dans certains vieux moteurs comme MySQL (moteur MyISAM), `TEXT` était plus lent que `VARCHAR`.  
> Sous **PostgreSQL, `VARCHAR(n)` et `TEXT` ont exactement la même vitesse et le même moteur de stockage interne** (*mécanisme TOAST*).  
> Utiliser `VARCHAR(100)` sert principalement de **règle de validation** pour empêcher un utilisateur d'écrire un roman dans le champ "Prénom" !

---

#### 4. La Famille Temporelle : Dates, Heures et Fuseaux Horaires

Gérer le temps est l'un des aspects les plus critiques d'une base de données :

```mermaid
flowchart LR
    A["DATE<br/>'2026-09-01'"] --- B["TIME<br/>'14:30:00'"]
    A & B --> C["TIMESTAMP<br/>'2026-09-01 14:30:00'"]
    C --> D["TIMESTAMPTZ (Recommandé)<br/>'2026-09-01 14:30:00+02'"]
```

| Type SQL | Que contient-il ? | Exemple de format | Quand l'utiliser ? |
| :--- | :--- | :--- | :--- |
| **`DATE`** | Jour, mois, année | `'2026-09-01'` | Date de naissance, date d'embauche, jour d'examen. |
| **`TIME`** | Heures, minutes, secondes | `'08:30:00'` | Heure de début d'un cours, horaire d'ouverture d'un magasin. |
| **`TIMESTAMP`** | Date + Heure (sans fuseau) | `'2026-09-01 14:30:00'` | Horodatages locaux sans ambiguïté géographique. |
| **`TIMESTAMPTZ`** | Date + Heure **avec fuseau horaire** | `'2026-09-01 14:30:00+02'` | **La norme absolue en production.** Stocke en UTC et convertit automatiquement selon le fuseau de l'utilisateur. |
| **`INTERVAL`** | Une durée relative | `'3 days'`, `'2 hours 15 mins'` | Calculs d'échéances ou de durées de location. |

##### 🕒 L'arithmétique des dates en SQL :
Le SGBD sait faire des mathématiques sur le temps de façon très élégante :
```sql
-- Calculer la date d'échéance à +6 mois :
SELECT CURRENT_DATE + INTERVAL '6 months';

-- Trouver les étudiants majeurs (nés il y a plus de 18 ans) :
SELECT nom, date_naissance 
FROM etudiant 
WHERE date_naissance <= CURRENT_DATE - INTERVAL '18 years';
```

---

#### 5. La Famille Booléenne : Vrai, Faux et l'Inconnu

Le type **`BOOLEAN`** (ou `BOOL`) stocke un état de vérité :
- **Valeurs acceptées :** `TRUE` (ou `'t'`, `'true'`, `'1'`, `'yes'`) et `FALSE` (ou `'f'`, `'false'`, `'0'`, `'no'`).

##### ⚠️ La Logique Ternaire de SQL (Logique à 3 États) :
En SQL, une colonne booléenne ne possède pas 2 états, mais **3 états possibles** :
1. `TRUE` (Vrai)
2. `FALSE` (Faux)
3. **`NULL`** (Inconnu / Non renseigné)

```sql
-- Exemple : Statut d'un boursier
bourse_accordee BOOLEAN DEFAULT FALSE
```
> Si vous voulez forcer un booléen à n'être que `TRUE` ou `FALSE` sans jamais tolérer l'inconnu, ajoutez impérativement la contrainte **`NOT NULL`** :  
> `est_actif BOOLEAN NOT NULL DEFAULT TRUE`

---

#### 6. Les Types Spécialisés & Modernes de PostgreSQL

PostgreSQL doit sa renommée mondiale à ses types de données avancés :

1. **`UUID` (Universally Unique Identifier) :**  
   Un identifiant unique aléatoire de 128 bits (ex: `a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11`).  
   - *Pourquoi l'utiliser à la place de `SERIAL` ?* Impossible à deviner pour un pirate (contrairement à `id=1, id=2`), idéal pour les URLs d'API publiques et les systèmes décentralisés (microservices).
2. **`JSONB` (JSON Binaire indexable) :**  
   Permet de stocker un objet JSON complet dans une seule cellule, tout en permettant des requêtes SQL ultra-rapides et des indexations sur ses sous-propriétés :
   ```sql
   ALTER TABLE etudiant ADD COLUMN preferences JSONB;
   -- Permet de stocker : {"langues": ["fr", "en"], "theme": "sombre"}
   ```
3. **`ENUM` (Type Énuméré Personnalisé) :**  
   Définit une liste fermée de valeurs admises directement dans le dictionnaire du SGBD :
   ```sql
   CREATE TYPE statut_scolaire AS ENUM ('actif', 'diplome', 'suspendu');
   CREATE TABLE etudiant (
       id_etudiant INT PRIMARY KEY,
       statut statut_scolaire DEFAULT 'actif'
   );
   ```

---

#### 🧭 7. Guide Décisionnel & Tableau Récapitulatif : "Quel type choisir ?"

| Type de donnée métier | Mauvais réflexe ❌ | Type recommandé ✅ | Pourquoi ? |
| :--- | :---: | :---: | :--- |
| **Numéro de téléphone** | `INTEGER` | **`VARCHAR(20)`** | **Piège majeur :** `0612345678` perd son `0` initial en entier (`612345678`), dépasse la taille max de `INT` (2,14 milliards) et interdit les préfixes `+33` ou espaces. |
| **Code postal** | `INTEGER` | **`VARCHAR(10)`** | Le code de Nice `'06000'` deviendrait `6000`, et les codes postaux étrangers contiennent des lettres (Londres `'SW1A 1AA'`). |
| **Prix / Salaire / Monnaie** | `FLOAT` / `REAL` | **`NUMERIC(10,2)`** | Évite les erreurs d'arrondi binaire et les centimes perdus. |
| **Note d'examen sur 20** | `FLOAT` | **`NUMERIC(4,2)`** | Précision exacte au centième (ex: `14.25`). |
| **Email d'un utilisateur** | `TEXT` | **`VARCHAR(150)`** | Bloque les adresses trop longues dès le niveau de la base. |
| **Date d'un événement** | `VARCHAR` | **`TIMESTAMPTZ`** | Permet les tris chronologiques, l'arithmétique de dates et gère les fuseaux horaires. |
| **Clé primaire d'un cours** | `VARCHAR(100)` | **`VARCHAR(10)`** | Un code de cours est court et calibré (ex: `'BDD101'`). |

Une fois la structure des tables et le typage exact de chaque colonne définis, le DDL offre un second levier indispensable pour verrouiller la cohérence des données directement dans le schéma : les **contraintes d'intégrité**.

---

### 4.3 Qu'est-ce qu'une Contrainte d'Intégrité SQL ? (Focus sur `UNIQUE NOT NULL` vs `PRIMARY KEY`)

Une **contrainte SQL** (*Integrity Constraint*) est une règle déclarative définie au niveau du schéma de données (`CREATE TABLE` ou `ALTER TABLE`). Elle est appliquée directement par le moteur SGBD (PostgreSQL) et vérifiée à chaque opération d'écriture (`INSERT`, `UPDATE`, `DELETE`).  
Si une requête tente d'insérer ou de modifier des données de manière à violer une contrainte, le SGBD **bloque immédiatement la transaction** avec une erreur explicite.

#### 🔎 Décorticage de `UNIQUE NOT NULL` :
L'association `UNIQUE NOT NULL` est la composition de deux contraintes distinctes :

1. **`NOT NULL` (Contrainte de présence) :**
   - Interdit la valeur absente (`NULL`). L'attribut est strictement obligatoire pour chaque ligne.
   - En SQL, `NULL` ne signifie pas zéro ni chaîne vide, mais *« valeur inconnue ou inexistante »*.

2. **`UNIQUE` (Contrainte d'unicité) :**
   - Interdit que deux lignes possèdent la même valeur pour cette colonne.
   - ⚠️ **Le piège SQL de `UNIQUE` seul :** Selon la norme SQL standard et dans PostgreSQL, la contrainte `UNIQUE` autorise **plusieurs valeurs `NULL`** dans la même colonne !  
     *Pourquoi ?* Car en logique ternaire SQL, deux `NULL` ne sont pas considérés comme égaux (`NULL = NULL` vaut `UNKNOWN`, et non `TRUE`).
   - C'est pourquoi, pour implémenter une **vraie clé alternative** (ex: `email`, `numero_secu`), il est impératif de combiner les deux : `VARCHAR(150) NOT NULL UNIQUE`.

#### 🆚 `PRIMARY KEY` vs `UNIQUE NOT NULL` : Quelle différence ?
On entend souvent dire qu'une clé primaire n'est qu'un `UNIQUE NOT NULL`. C'est vrai sur le plan de la validation logique, mais il existe des différences majeures en pratique :

| Critère | Clé Primaire (`PRIMARY KEY`) | Clé Alternative (`UNIQUE NOT NULL`) |
| :--- | :--- | :--- |
| **Nombre par table** | **Exactement 1** par table | **Illimité** (autant que nécessaire) |
| **Rôle conceptuel** | Identifiant universel officiel de l'entité | Identifiant secondaire ou contrainte d'unicité |
| **Cible des Clés Étrangères** | Cible par défaut des clauses `REFERENCES` | Possible, mais moins fréquent et déconseillé |
| **Index physique SGBD** | Crée automatiquement l'index physique principal (index B-Tree primaire) | Crée un index B-Tree unique secondaire |

---

### 4.4 Anatomie & Syntaxe : Comment se Formule une Contrainte ?

#### 🧩 1. L'ordre syntaxique classique : `Nom -> Type -> [DEFAULT] -> [Contraintes]`
Lorsque l'on déclare une colonne dans une table, la grammaire SQL suit en effet un schéma très ordonné et logique :

```sql
nom_colonne   TYPE_DE_DONNEES   [DEFAULT valeur]   [CONTRAINTE_1]   [CONTRAINTE_2] ...
```

*Décorticage pas-à-pas de l'ordre :*
1. **Nom de la colonne** (`matricule`, `note`, `statut`) : c'est l'identifiant / étiquette de l'attribut.
2. **Type de données (Obligatoire)** (`INTEGER`, `VARCHAR(100)`, `NUMERIC(4,2)`) : le SGBD a besoin de savoir immédiatement quel espace allouer en mémoire et quelles opérations autoriser (calcul mathématique, comparaison textuelle, etc.).
3. **Valeur par défaut (Optionnelle)** (`DEFAULT 0`, `DEFAULT 'actif'`) : si l'instruction `INSERT` ne fournit aucune valeur pour cette colonne, le SGBD applique cette valeur de secours.
4. **Contraintes en ligne (Optionnelles)** (`NOT NULL`, `CHECK (...)`, `UNIQUE`) : les règles de validation appliquées sur la donnée.

**Exemple concret complet :**
```sql
note  NUMERIC(4,2)  DEFAULT 0.0  NOT NULL  CHECK (note BETWEEN 0 AND 20)
-- 1.  2.            3.           4.        5.
-- Nom Type         Default      Présence  Condition de borne
```

---

#### ⚖️ 2. Les deux modes d'écriture : Contrainte de Colonne (*In-line*) vs Contrainte de Table (*Out-of-line*)

Pourquoi cet ordre semble-t-il parfois ne pas être respecté ? Parce qu'en SQL, il existe **deux manières fondamentales d'écrire une contrainte** :

```mermaid
flowchart TD
    A["Déclaration des Contraintes dans CREATE TABLE"]
    A --> B["1. Contrainte de COLONNE (In-line)<br/>Écrite sur la ligne de la colonne<br/>(Réservée à une seule colonne)"]
    A --> C["2. Contrainte de TABLE (Out-of-line)<br/>Écrite en bas de table, séparée par des virgules<br/>(Obligatoire pour les contraintes multi-colonnes / composites)"]
```

| Type de contrainte | Où l'écrit-on ? | Quand l'utilise-t-on ? | Exemple de syntaxe |
| :--- | :--- | :--- | :--- |
| **Contrainte de COLONNE** *(In-line)* | Directement à la suite du type de la colonne | Quand la règle ne concerne **qu'une seule colonne isolée** | `email VARCHAR(150) NOT NULL UNIQUE` |
| **Contrainte de TABLE** *(Out-of-line)* | Tout en bas du `CREATE TABLE`, après la liste de toutes les colonnes | **Obligatoire** dès qu'une contrainte concerne **plusieurs colonnes à la fois** (composite) | `CONSTRAINT uq_session UNIQUE (num_etudiant, code_cours)` |

---

#### ❓ 3. Pourquoi écrit-on `CONSTRAINT nom ...` pour certaines et pas pour d'autres ?

La question se pose souvent :  
> *« Pourquoi écrit-on simplement `nom VARCHAR(100) NOT NULL` d'un côté, et `CONSTRAINT uq_etudiant_cours_session UNIQUE (...)` de l'autre ? »*

##### A. Toute contrainte possède TOUJOURS un nom dans le SGBD (sans exception)
- Si vous n'écrivez **pas** le mot-clé `CONSTRAINT <nom>`, la contrainte est dite **anonyme**. PostgreSQL lui invente automatiquement un nom système en arrière-plan (ex: `etudiant_email_key`, `affectation_pkey` ou `2200_16482_1_not_null`).
- Si vous écrivez `CONSTRAINT mon_nom ...`, la contrainte est dite **nommée**. C'est vous qui déterminez son nom officiel.

##### B. On peut nommer une contrainte de colonne AUSSI !
Le mot `CONSTRAINT` n'est pas du tout réservé aux contraintes de fin de table. Vous pouvez parfaitement nommer une contrainte sur une seule colonne :
```sql
-- Version anonyme (courante, rapide) :
email VARCHAR(150) NOT NULL UNIQUE

-- Version explicitement nommée (recommandée en entreprise) :
email VARCHAR(150) NOT NULL CONSTRAINT uq_etudiant_email UNIQUE
```

##### C. En fin de table (contrainte composite), la syntaxe annonce la règle
Regardons cette déclaration en fin de table :
```sql
CREATE TABLE inscription (
    num_etudiant INTEGER NOT NULL,
    code_cours   VARCHAR(20) NOT NULL,
    note         NUMERIC(4,2),

    -- ICI : Contrainte de TABLE composite
    CONSTRAINT uq_etudiant_cours_session UNIQUE (num_etudiant, code_cours)
);
```
Comme cette ligne n'est plus rattachée à une colonne précise, la grammaire SQL a besoin de mots-clés explicites pour structurer la phrase :
1. **`CONSTRAINT`** : mot-clé SQL annonçant : *« Attention SGBD, je crée une nouvelle règle »*.
2. **`uq_etudiant_cours_session`** : le nom arbitraire et clair que nous donnons à cette règle.
3. **`UNIQUE`** : le type de contrainte (cela pourrait être `PRIMARY KEY`, `FOREIGN KEY` ou `CHECK`).
4. **`(num_etudiant, code_cours)`** : la liste des colonnes sur lesquelles porte la contrainte composite.

*(Note : SQL autorise même d'omettre `CONSTRAINT nom` en fin de table et d'écrire directement `UNIQUE (num_etudiant, code_cours)`, mais la contrainte redevient alors anonyme).*

---

#### 🏆 4. Pourquoi nommer ses contraintes est une Bonne Pratique majeure ?

Nommer explicitement ses contraintes (`CONSTRAINT pk_...`, `CONSTRAINT fk_...`, `CONSTRAINT uq_...`, `CONSTRAINT chk_...`) offre 3 avantages immenses :

1. **Des messages d'erreur limpides lors d'un crash :**  
   Si un utilisateur insère un doublon, PostgreSQL renvoie une erreur dans les logs :  
   - ❌ *Contrainte anonyme :* `ERROR: duplicate key value violates unique constraint "inscription_num_etudiant_code_cours_key"` *(difficile à lire)*
   - ✅ *Contrainte nommée :* `ERROR: duplicate key value violates unique constraint "uq_etudiant_cours_session"` *(on comprend instantanément quelle règle métier a sauté)*.
2. **Maintenance et migrations simples (`ALTER TABLE`) :**  
   Pour modifier ou supprimer une contrainte plus tard, il faut obligatoirement son nom :  
   ```sql
   ALTER TABLE inscription DROP CONSTRAINT uq_etudiant_cours_session;
   ```
   Si la contrainte est anonyme, son nom généré par PostgreSQL est imprévisible et changera d'un environnement (dev) à un autre (production) !
3. **Conventions de préfixes standard de l'industrie :**
   - `pk_<table>` $\to$ Clé primaire (ex: `pk_employe`)
   - `fk_<table>_<cible>` $\to$ Clé étrangère (ex: `fk_projet_client`)
   - `uq_<table>_<colonnes>` $\to$ Unicité composite (ex: `uq_inscription_etu_cours`)
   - `chk_<table>_<regle>` $\to$ Validation personnalisée (ex: `chk_cours_credits_positifs`)

---

#### 🔗 5. Clé étrangère : Forme courte (`REFERENCES`) vs Forme longue (`FOREIGN KEY`) et Clés Composites

En SQL standard et PostgreSQL, deux syntaxes strictement équivalentes créent exactement la même contrainte de clé étrangère sur **une seule colonne** :

```sql
-- Forme courte (contrainte de colonne, très lisible) :
id_profil INTEGER NOT NULL REFERENCES profil (id_profil) ON DELETE RESTRICT

-- Forme longue équivalente (contrainte de table, explicitement nommée) :
id_profil INTEGER NOT NULL,
CONSTRAINT fk_utilisateur_profil
    FOREIGN KEY (id_profil) REFERENCES profil (id_profil) ON DELETE RESTRICT
```

* **Quand la forme longue devient-elle obligatoire ?** Uniquement lorsqu'une contrainte porte sur **2 colonnes ou plus à la fois** (*clé composite*) :
  * **Clé primaire composite :** dans une table de liaison (ex. `inscription`), `PRIMARY KEY (id_etudiant, id_cours)` s'écrit obligatoirement en contrainte de table en bas du `CREATE TABLE`. En revanche, ses deux clés étrangères (`id_etudiant` vers `etudiant` et `id_cours` vers `cours`) restent des **FK simples séparées** et peuvent donc utiliser librement la forme courte `REFERENCES`.
  * **Clé étrangère composite :** si une *autre* table enfant (ex. `rattrapage_examen`) doit pointer vers la clé primaire composite `(id_etudiant, id_cours)` de `inscription`, la forme longue en contrainte de table devient **impérative** :
    ```sql
    CONSTRAINT fk_rattrapage_inscription
        FOREIGN KEY (id_etudiant, id_cours)
        REFERENCES inscription (id_etudiant, id_cours) ON DELETE CASCADE
    ```

---

### 4.5 Le Panorama Complet des Contraintes SQL & Clauses `ON DELETE`

Il existe **6 grandes catégories de contraintes standard** en SQL :

```mermaid
flowchart TD
    C["Contraintes d'Intégrité SQL"]
    C --> C1["1. NOT NULL<br/>Obligation de présence"]
    C --> C2["2. UNIQUE<br/>Unicité des valeurs"]
    C --> C3["3. PRIMARY KEY<br/>Identification d'entité (UNIQUE + NOT NULL)"]
    C --> C4["4. FOREIGN KEY (REFERENCES)<br/>Intégrité référentielle inter-tables"]
    C --> C5["5. CHECK<br/>Condition logique booléenne sur mesure"]
    C --> C6["6. DEFAULT<br/>Attribution automatique d'une valeur"]
```

#### 1. `NOT NULL`
Garantit qu'une colonne ne contient jamais de valeur nulle.
```sql
nom VARCHAR(100) NOT NULL
```

#### 2. `UNIQUE`
Garantit l'absence de doublons parmi les valeurs non nulles.
Peut s'appliquer à une colonne ou à un groupe de colonnes (contrainte composite).
```sql
-- Contrainte composite : un étudiant ne peut avoir qu'une seule note par session d'examen
CONSTRAINT uq_etudiant_cours_session UNIQUE (num_etudiant, code_cours, num_session)
```

#### 3. `PRIMARY KEY`
Identifie de façon unique chaque ligne de la table.
```sql
matricule INTEGER PRIMARY KEY
-- Ou clé composite :
PRIMARY KEY (matricule, code_projet)
```

#### 4. `FOREIGN KEY` (`REFERENCES`) & Les 5 Clauses `ON DELETE`
Garantit **l'intégrité référentielle** : une ligne enfant ne peut pas pointer vers un identifiant inexistant dans la table parente.
Lorsque l'on tente de supprimer une ligne parente référencée par des enfants, PostgreSQL propose **5 politiques `ON DELETE`** (les mêmes options existent pour `ON UPDATE`) :

| Clause `ON DELETE` | Comportement lors d'un `DELETE` sur le parent | Différence clé & usage typique |
| :--- | :--- | :--- |
| **`NO ACTION`** *(comportement par défaut si omis)* | **Refuse** la suppression s'il reste des lignes enfants référençant le parent. | La vérification peut être **différée à la fin de la transaction** (`DEFERRABLE INITIALLY DEFERRED`), ce qui permet des réarrangements intermédiaires avant le `COMMIT`. |
| **`RESTRICT`** | **Refuse immédiatement** la suppression s'il existe au moins une ligne enfant. | **Non différable** (contrôle immédiat garanti) et **documente explicitement l'intention métier** dans le DDL (prouve qu'on a choisi d'interdire la suppression au lieu d'oublier la clause). |
| **`CASCADE`** | **Supprime automatiquement** toutes les lignes enfants rattachées au parent supprimé. | Idéal pour les entités faibles (`dossier_administratif`, `echantillon`) et les tables de liaison `M:N` qui n'ont aucun sens sans leur parent. |
| **`SET NULL`** | Met la clé étrangère des enfants à **`NULL`** et conserve les lignes enfants. | Pertinent pour les liens **optionnels** (colonne FK nullable) : ex. un enseignant ou responsable qui quitte l'organisation sans supprimer ses cours ou missions historiques. |
| **`SET DEFAULT`** | Remplace la clé étrangère des enfants par sa valeur **`DEFAULT`**. | Rare ; exige que la valeur par défaut corresponde à un identifiant parent existant (ex. un profil ou dossier générique par défaut). |

```sql
code_client INTEGER NOT NULL REFERENCES client(code_client) ON DELETE RESTRICT
```

#### 5. `CHECK` (Le couteau suisse des contraintes de domaine)
Permet de spécifier n'importe quelle expression booléenne que chaque ligne doit impérativement respecter. Si l'expression s'évalue à `FALSE`, l'écriture est rejetée.

*Exemples courants :*
```sql
-- 1. Contrôle d'intervalle numérique (bornes)
nb_heures INTEGER CHECK (nb_heures >= 0)
note NUMERIC(4,2) CHECK (note >= 0 AND note <= 20)

-- 2. Énumération de statuts autorisés
statut VARCHAR(20) CHECK (statut IN ('en_attente', 'valide', 'rejete'))

-- 3. Comparaison entre deux colonnes de la même ligne
date_fin DATE,
date_debut DATE,
CONSTRAINT chk_dates CHECK (date_fin >= date_debut)

-- 4. Validation de format via Expression Régulière (Regex PostgreSQL)
email VARCHAR(150) CHECK (email ~* '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$')
```

#### 6. `DEFAULT`
Bien que souvent classé avec les options de colonne, `DEFAULT` garantit la cohérence en fournissant une valeur par défaut lorsque l'utilisateur ne la spécifie pas.
```sql
date_inscription TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
est_actif BOOLEAN DEFAULT TRUE
```

#### 🚀 Contraintes Avancées spécifiques à PostgreSQL :
- **`EXCLUDE USING gist (...)` :** Permet d'interdire les chevauchements temporels ou spatiaux (ex: empêcher la réservation d'une même salle de réunion sur deux créneaux horaires qui se croisent).
- **Déclencheurs d'intégrité (`TRIGGERS`) :** Nécessaires lorsque la validation dépend d'autres tables (ex: « Un client ne peut pas commander si le stock total d'un autre entrepôt est nul »).

---

### 4.6 Parentalité, Notation Crow's Foot & Combinatoire des Cardinalités ERD vs SQL

Comprendre **qui est parent, qui est enfant** et **comment les contraintes DDL se traduisent en symboles de diagramme ERD** évite les erreurs de modélisation les plus fréquentes.

#### 1. Table Parente vs Table Enfant : Asymétrie au Stockage, Symétrie en Lecture

En SQL relationnel, les notions de **table parente** et de **table enfant** sont définies uniquement par **l'emplacement de la clé étrangère (`FOREIGN KEY`)** :
* **Table enfant :** celle qui **porte la colonne `FK`** (`REFERENCES ...`) et pointe vers le parent.
* **Table parente :** celle dont la clé primaire (`PK`) est pointée par l'enfant.

Une même table (ex. `cours` ou `mission`) peut parfaitement être **enfant** de certaines tables et **parent** d'autres tables en même temps :

```mermaid
flowchart LR
    ENS["enseignant (Parent de cours)"]
    COURS["cours (porte id_enseignant)"]
    INSC["inscription (Enfant, porte id_cours)"]

    COURS -->|"FK id_enseignant"| ENS
    INSC -->|"FK id_cours"| COURS
```

1. **Asymétrie au stockage (`CREATE TABLE`, `INSERT`, `DELETE`) :**  
   La table `cours` stocke physiquement la clé de son parent (`id_enseignant`), mais ne contient **aucune colonne** listant ses enfants (`inscription`). Pourquoi ? À cause de la **1NF** (une cellule = une valeur atomique, jamais une liste d'IDs) : en relation `1:N`, la `FK` vit donc **toujours du côté enfant (`N`)**, jamais du côté parent (`1`).
2. **Symétrie en lecture (`SELECT ... JOIN`) :**  
   Même si le parent ne porte aucune colonne pointant vers ses enfants, une jointure SQL lit le lien indifféremment dans **les deux sens** (du parent vers les enfants ou des enfants vers le parent).

#### 2. Règle d'Or de la Relation `1:1` Optionnelle (`1` ➔ `0..1`) : Où Placer la Clé Étrangère ?

Contrairement à une `1:N` (non inversible), une relation `1:1` optionnelle (ex. `etudiant` $\leftrightarrow$ `dossier_administratif`, ou `mission` $\leftrightarrow$ `echantillon`) pourrait techniquement placer `id_dossier UNIQUE` dans `etudiant` au lieu de `id_etudiant NOT NULL UNIQUE` dans `dossier_administratif`. Pourtant, garder **l'entité principale comme parent et l'entité dépendante/optionnelle comme enfant** est nettement supérieur sur 5 critères :

| Critère | `FK NOT NULL UNIQUE` dans la table enfant *(recommandé)* | Inversé : `FK UNIQUE` dans la table parente |
| :--- | :--- | :--- |
| **Colonnes `NULL`** | **0 `NULL`** : seules les entités possédant un élément dépendant ont une ligne dans la table enfant. | Colonne majoritairement **`NULL`** dans la table parente si l'élément est facultatif ou rare. |
| **Existence métier** | `NOT NULL` interdit directement en SQL tout enregistrement enfant **orphelin**. | On pourrait insérer un dossier/échantillon seul sans jamais le rattacher à un parent. |
| **Ordre de vie** | Naturel : on crée le parent d'abord, puis l'enfant plus tard sans modifier la ligne parente. | Impose de créer le parent (`NULL`), créer l'enfant, puis lancer un `UPDATE` sur le parent. |
| **Suppression (`ON DELETE`)** | `ON DELETE CASCADE` nettoie automatiquement l'enfant quand on supprime le parent. | Supprimer le parent laisserait un enregistrement enfant orphelin en base. |
| **Évolutivité (`1:1` ➔ `1:N`)** | Retirer une seule contrainte `UNIQUE` suffit si le métier autorise finalement plusieurs enfants. | Migration structurelle lourde (déplacement complet de la colonne `FK`). |

> [!IMPORTANT]
> **Règle d'or pour une relation `1:1` optionnelle (`1` ➔ `0..1`) :** toujours placer la clé étrangère **`NOT NULL UNIQUE`** **du côté optionnel / dépendant** (celui qui ne peut pas exister sans son parent).

---

#### 3. Lire la Notation *Crow's Foot* (Patte d'Oie) dans un Diagramme ERD

Dans un diagramme Mermaid `erDiagram`, chaque extrémité d'un lien combine **2 symboles** : le plus éloigné de la table donne le **minimum**, le plus proche de la table donne le **maximum**.
* **Cercle (`o`)** = **`0`** *(optionnel : peut être absent)*
* **Trait perpendiculaire (`|`)** = **`1`** *(exactement un)*
* **Patte d'oie à 3 branches (`{`)** = **`N`** *(plusieurs)*

| Symbole collé à la table | Lecture | Sens concret |
| :---: | :---: | :--- |
| `\|\|` *(2 traits)* | **`1..1`** | Obligatoire et unique (`NOT NULL` côté parent) |
| `o\|` *(cercle + 1 trait)* | **`0..1`** | Optionnel, au maximum 1 |
| `o{` *(cercle + patte d'oie)* | **`0..N`** | Aucun ou plusieurs |
| `\|{` *(1 trait + patte d'oie)* | **`1..N`** | Au moins 1, jusqu'à plusieurs |

#### 4. Combinatoire des Cardinalités ERD et Limites des Mots-Clés SQL

##### Pourquoi n'existe-t-il que 4 extrémités valides (et non $3^2 = 9$) ?
Les deux positions d'une extrémité n'ont pas le même rôle :
* **Position 1 (Minimum)** : ne peut valoir que **`0` (`o`)** ou **`1` (`|`)** *(un minimum ne vaut jamais `N`)*.
* **Position 2 (Maximum)** : ne peut valoir que **`1` (`|`)** ou **`N` (`{`)** *(un maximum ne vaut jamais `0`, sinon aucun lien n'existerait)*.

Chaque extrémité admet donc exactement **$2 \times 2 = 4$ formes valides** (`0..1`, `1..1`, `0..N`, `1..N`), soit **$4 \times 4 = 16$ combinaisons théoriques** pour un lien complet.

##### Les 4 seules liaisons exprimables par des mots-clés DDL simples dans `CREATE TABLE`
Avec **une seule colonne `FK`** dans la table enfant, la liaison de base est **`|o--o{`**. Seuls deux mots-clés SQL (`NOT NULL` et `UNIQUE`) la modifient directement :

| Déclaration de la `FK` dans la table `enfant` | Liaison ERD | Effet exact |
| :--- | :---: | :--- |
| `id_parent INTEGER REFERENCES parent(id)` | **`\|o--o{`** | Liaison de base : parent optionnel (`0..1`), `0..N` enfants |
| `id_parent INTEGER NOT NULL REFERENCES parent(id)` | **`\|\|--o{`** | `NOT NULL` transforme `\|o` ➔ **`\|\|`** (parent obligatoire) |
| `id_parent INTEGER UNIQUE REFERENCES parent(id)` | **`\|o--o\|`** | `UNIQUE` transforme `o{` ➔ **`o\|`** (au plus 1 enfant par parent) |
| `id_parent INTEGER NOT NULL UNIQUE REFERENCES parent(id)` | **`\|\|--o\|`** | Les deux combinés : relation `1:1` optionnelle côté enfant (ex. `ETUDIANT \|\|--o\| DOSSIER_ADMINISTRATIF`) |

##### Que deviennent les 12 autres combinaisons mathématiques ?
Aucun mot-clé DDL simple sur une colonne `FK` ne permet de les obtenir directement — elles se répartissent en **deux cas** :
1. **Obtenir `N` des deux côtés (`M:N`, ex. `}o--o{`) :**  
   Impossible avec une seule colonne `FK` (violation de la **1NF**). **Solution relationnelle :** introduire une **table d'association** qui décompose la `M:N` en deux liens `||--o{` et `}o--||`.
2. **Passer le minimum côté enfant de `0` à `1` (`o{` ➔ `|{` ou `o|` ➔ `||`, soit « au moins 1 enfant obligatoire par parent ») :**  
   **Aucun mot-clé simple n'existe dans `CREATE TABLE`** en PostgreSQL à cause du **problème de l'œuf et de la poule** : impossible d'insérer le parent avant son premier enfant, et impossible d'insérer l'enfant avant que son parent n'existe !
   * **Pour une `1:N` avec au moins 1 enfant (`||--|{`) :** utiliser un **`CONSTRAINT TRIGGER ... DEFERRABLE INITIALLY DEFERRED`** vérifié uniquement au moment du **`COMMIT`** d'une transaction (`BEGIN; INSERT parent; INSERT enfant; COMMIT;`), ou imposer l'insertion groupée côté application dans une transaction atomique (`with conn.transaction():`).
   * **Pour une `1:1` strictement obligatoire des deux côtés (`||--||`) :** en modélisation 3NF, **fusionner les deux tables en une seule** (sauf motif précis de sécurité, confidentialité ou partitionnement vertical).

---

### 4.7 Contraintes SQL vs Règles Métier : La Distinction Clé

Une confusion fréquente en modélisation consiste à assimiler **Règle Métier** et **Contrainte SQL**.

```mermaid
flowchart LR
    RM["💼 RÈGLE MÉTIER<br/>(Besoin fonctionnel / Monde réel)"]
    
    RM -->|"Traduisible à 100% au niveau base"| CS["🔒 CONTRAINTE SQL<br/>PK, FK, UNIQUE, CHECK, NOT NULL<br/>(Vérifié nativement par PostgreSQL)"]
    RM -->|"Trop complexe pour un simple CHECK"| TG["⚡ DÉCLENCHEURS / TRIGGERS<br/>Procédure stockée SQL (PL/pgSQL)<br/>(Vérifié au sein du SGBD)"]
    RM -->|"Non gérable par la base de données"| AP["💻 LOGIQUE APPLICATIVE (Backend)<br/>Python, Java, Node.js, Services Externes<br/>(APIs, emails, workflows)"]
```

#### 1. Qu'est-ce qu'une Règle Métier (*Business Rule*) ?
Une règle métier est une **définition, une restriction ou un processus imposé par le domaine métier** de l'organisation. Elle exprime comment l'entreprise fonctionne, ses politiques commerciales, ses lois juridiques et ses objectifs.
- Elle est formulée en langage naturel, compréhensible par un directeur d'école, un banquier ou un responsable logistique.
- *Exemples :*
  - « Chaque étudiant a un email unique dans l'école. »
  - « Un enseignant ne peut pas donner plus de 192 heures de cours par an. »
  - « Une note d'examen est comprise entre 0 et 20. »
  - « Un client VIP bénéficie de 15% de remise si son panier dépasse 100 €. »
  - « Si un paiement échoue trois fois, le compte est temporairement bloqué et un SMS d'alerte est envoyé. »

#### 2. Qu'est-ce qu'une Contrainte SQL (*Database Constraint*) ?
Une contrainte SQL est un **mécanisme technique et formel** implémenté dans le moteur du SGBD pour forcer la validité structurelle des données stockées.
- Elle ne "comprend" pas le métier de l'entreprise ; elle applique des règles mathématiques strictes (égalité, non-nullité, appartenance à un intervalle, existence d'une clé).

#### 3. Tableau de Comparaison Approfondi

| Dimension | Règle Métier (Business Rule) | Contrainte SQL (Database Constraint) |
| :--- | :--- | :--- |
| **Origine** | La direction métier, la législation, les utilisateurs | Le concepteur de base de données / DBA |
| **Périmètre** | Global (processus, écrans UI, envois de mails, calculs) | Local au schéma relationnel (tables, colonnes) |
| **Expression** | En langage naturel ou spécification fonctionnelle | En syntaxe DDL SQL (`CHECK`, `REFERENCES`, `UNIQUE`...) |
| **Lieu d'exécution** | Multi-niveaux : Frontend, Backend, Base de données | **Exclusivement dans le moteur du SGBD** |
| **Flexibilité** | Évolue souvent (ex: promotions, seuils saisonniers) | Stable et rigide (modifier une contrainte requiert un `ALTER TABLE`) |

#### 4. Comment traduire une règle métier en contrainte SQL ? (Cas pratiques)

| Règle Métier | Traduction SQL possible ? | Mécanisme recommandé |
| :--- | :---: | :--- |
| *"Deux étudiants ne peuvent pas avoir la même adresse email."* | ✅ **OUI (100% natif)** | `email VARCHAR(150) NOT NULL UNIQUE` |
| *"Une note d'examen est comprise entre 0 et 20."* | ✅ **OUI (100% natif)** | `note NUMERIC(4,2) CHECK (note BETWEEN 0 AND 20)` |
| *"Un cours est obligatoirement rattaché à un enseignant existant."* | ✅ **OUI (100% natif)** | `FOREIGN KEY (num_ens) REFERENCES enseignant(num_ens) NOT NULL` |
| *"Un étudiant ne peut pas s'inscrire à deux cours programmés sur le même créneau horaire."* | ⚠️ **PARTIELLE** | PostgreSQL `EXCLUDE USING gist` ou Contrainte de table |
| *"Un enseignant ne peut pas dépasser 192 heures annuelles."* | ❌ **NON en CHECK simple** | **Trigger SQL** ou couche Backend (car nécessite une somme dynamique `SUM(heures)` sur plusieurs tables) |
| *"Si un client commande plus de 3 fois dans le mois, lui envoyer un code promo par email."* | ❌ **NON (Hors SGBD)** | **Couche Applicative (Backend)** : le SGBD stocke les données mais n'orchestre pas d'envoi d'emails ni d'appels à des API externes. |

#### 5. Pourquoi placer le maximum de règles sous forme de contraintes SQL ? (Le principe du Dernier Rempart)
> [!IMPORTANT]
> **Le SGBD est la Source Unique de Vérité (*Single Source of Truth*).**  
> Même si vos développeurs écrivent des validations dans leur application web (en Python, JavaScript, Java...), un bug applicatif, un script de migration manuel ou un accès direct à la base via pgAdmin peut contourner l'application.  
> **Les contraintes SQL sont le dernier rempart infranchissable** garantissant qu'aucune donnée corrompue n'entrera jamais dans votre système.

---

## 5. DML (*Data Manipulation Language*) — Peupler et Modifier les Données

Une fois la structure des tables, leurs types et leurs contraintes d'intégrité bâtis en **DDL** (Chapitre 4), le **DML** prend le relais pour alimenter les tables en lignes, actualiser les valeurs métier et nettoyer les enregistrements.

### 5.1 Le DML : Catalogue des Commandes & Motifs Avancés en PostgreSQL

Le **DML** (en français *LMD : Langage de Manipulation des Données*) regroupe les ordres qui permettent d'écrire, modifier et effacer les **lignes (tuples)** dans les tables sans toucher à leur schéma structurel.

#### Le Catalogue des Commandes DML

| Commande DML | Rôle & Action concrète | Exemple type |
| :--- | :--- | :--- |
| **`INSERT INTO`** | Insère un ou plusieurs nouveaux tuples dans une table existante. | `INSERT INTO etudiant (num_etudiant, nom) VALUES (1, 'Alice');` |
| **`UPDATE`** | Modifie la valeur d'une ou plusieurs colonnes pour les lignes sélectionnées. | `UPDATE etudiant SET nom = 'Alice Dupont' WHERE num_etudiant = 1;` |
| **`DELETE FROM`** | Supprime des lignes spécifiques répondant à un prédicat de filtrage. | `DELETE FROM etudiant WHERE num_etudiant = 1;` |
| **`MERGE`** / **`UPSERT`** | Met à jour une ligne si elle existe déjà, ou l'insère sinon (`ON CONFLICT` sous PostgreSQL — [détaillé juste ci-dessous](#1-lupsert-on-conflict--do-update-la-pseudo-table-excluded-et-la-clause-returning)). | `INSERT INTO ... ON CONFLICT (id) DO UPDATE SET nom = EXCLUDED.nom;` |

> [!WARNING]
> **Le drame universel du `WHERE` oublié en DML :**  
> Si vous exécutez un `UPDATE` ou un `DELETE` sans clause `WHERE` :  
> ```sql
> UPDATE etudiant SET nom = 'Dupont'; -- Pas de WHERE !
> ```
> **Tous les étudiants de votre université s'appellent désormais Dupont !**  
> Le SGBD ne demande pas de confirmation : il applique l'ordre scrupuleusement sur l'ensemble de la table.

#### 🚀 Motifs DML Avancés Indispensables en PostgreSQL

##### 1. L'UPSERT (`ON CONFLICT ... DO UPDATE`), la pseudo-table `EXCLUDED` et la clause `RETURNING`
En PostgreSQL, on peut rendre une insertion **idempotente** (rejouable sans erreur de doublon) et récupérer immédiatement l'identifiant généré ou modifié en un seul aller-retour :

```sql
INSERT INTO inscription (id_etudiant, id_cours, note)
VALUES (1, 201, 18.50)
ON CONFLICT (id_etudiant, id_cours) DO UPDATE
    SET note = EXCLUDED.note
RETURNING id_etudiant, id_cours, note;
```

* **`ON CONFLICT (...) DO UPDATE` (ou `DO NOTHING`) :** intercepte une violation de contrainte `PRIMARY KEY` ou `UNIQUE` et met à jour la ligne existante au lieu de faire échouer la requête.
* **`EXCLUDED` :** pseudo-table virtuelle contenant les **nouvelles valeurs candidates** que l'`INSERT` venait de proposer et qui ont déclenché le conflit (`SET note = EXCLUDED.note` remplace l'ancienne note par la nouvelle).
* **`RETURNING ...` :** clause propre à PostgreSQL (utilisable sur `INSERT`, `UPDATE` et `DELETE`) qui renvoie directement au client (ex. Python `psycopg`) les colonnes créées, modifiées ou supprimées — idéal pour récupérer un `SERIAL`/`IDENTITY` fraîchement généré ou afficher une preuve avant/après sans exécuter un `SELECT` supplémentaire.

##### 2. Insérer et mettre à jour sans coder d'identifiants numériques en dur
Dans un script de peuplement (`seed`), écrire des clés étrangères numériques en dur (`VALUES (1, 3, ...)`) est fragile dès que les séquences changent. Deux motifs SQL permettent de résoudre les IDs automatiquement par leurs noms lisibles :

###### Motif A — Insertion multi-lignes par table virtuelle `VALUES` + `JOIN`

```sql
INSERT INTO cours (code_cours, titre, credits, num_enseignant)
SELECT v.code, v.titre, v.credits, ens.num_enseignant
FROM (VALUES
    ('BDD101', 'Bases de Données', 6, 'Dr. Alan Turing'),
    ('IA202',  'Apprentissage Automatique', 6, 'Dr. Ada Lovelace')
) AS v(code, titre, credits, nom_prof)
INNER JOIN enseignant ens ON ens.nom = v.nom_prof;
```

`FROM (VALUES ...) AS v(...)` fabrique une mini-table temporaire en mémoire ; la jointure traduit chaque nom lisible en clé étrangère réelle avant l'`INSERT INTO ... SELECT`.

> [!NOTE]
> **Pourquoi écrit-on `ens.num_enseignant` et non `v.num_enseignant` ?**
> * **`v`** est la **table virtuelle** saisie à la main dans `VALUES (...) AS v(code, titre, credits, nom_prof)`. Elle ne contient que 4 colonnes (`code`, `titre`, `credits`, `nom_prof`) et **aucune colonne `num_enseignant`** — écrire `v.num_enseignant` déclencherait immédiatement une erreur PostgreSQL (`column v.num_enseignant does not exist`).
> * **`ens`** est l'alias de la **table réelle `enseignant`** déjà présente en base : c'est **elle seule** qui stocke la vraie clé primaire numérique `num_enseignant` générée par PostgreSQL (`42`, `43`, `44`).
> * L'`INNER JOIN` utilise le nom lisible (`v.nom_prof = ens.nom`) comme **pont de correspondance** pour venir récupérer `ens.num_enseignant` côté base tout en conservant `v.code`, `v.titre` et `v.credits` saisis côté `VALUES`.

**Vue schématique du pipeline d'exécution :**

```mermaid
flowchart TD
    TV["1a. Table virtuelle v (VALUES en mémoire) : code, titre, credits, nom_prof"]
    TENS["1b. Table réelle enseignant (ens en base) : num_enseignant, nom"]
    JSTEP["2. INNER JOIN ON ens.nom = v.nom_prof : collage des lignes appariées"]
    SSTEP["3. SELECT : garde v.code, v.titre, v.credits et prend ens.num_enseignant"]
    ISTEP["4. INSERT INTO cours (code_cours, titre, credits, num_enseignant)"]

    TV -->|"v.nom_prof"| JSTEP
    TENS -->|"ens.nom"| JSTEP
    JSTEP -->|"2 lignes appariées"| SSTEP
    SSTEP -->|"4 colonnes alignées"| ISTEP
```

**Construction physique pas à pas :**

**Étape 1 (`FROM`) — Les deux tables en entrée :**  
PostgreSQL matérialise en mémoire la table virtuelle `v`, et lit la table réelle `enseignant` (`ens`) déjà stockée en base.

*Table virtuelle `v` (en mémoire — aucun `num_enseignant`) :*

| `v.code` | `v.titre` | `v.credits` | `v.nom_prof` |
| :--- | :--- | :---: | :--- |
| `'BDD101'` | `'Bases de Données'` | `6` | `'Dr. Alan Turing'` |
| `'IA202'` | `'Apprentissage Automatique'` | `6` | `'Dr. Ada Lovelace'` |

*Table réelle `enseignant` (alias `ens`, déjà en base — porte les vrais IDs) :*

| `ens.num_enseignant` (PK) | `ens.nom` |
| :---: | :--- |
| **`42`** | `'Dr. Alan Turing'` |
| **`43`** | `'Dr. Ada Lovelace'` |
| `44` | `'Dr. Edsger Dijkstra'` |

**Étape 2 (`INNER JOIN enseignant ens ON ens.nom = v.nom_prof`) — La grande table intermédiaire :**  
PostgreSQL rapproche chaque ligne de `v` et chaque ligne de `ens` dès que les noms coïncident exactement, en collant leurs 6 colonnes côte à côte.

| `v.code` | `v.titre` | `v.credits` | `v.nom_prof` | `ens.num_enseignant` | `ens.nom` | Statut `INNER JOIN` |
| :--- | :--- | :---: | :--- | :---: | :--- | :--- |
| `'BDD101'` | `'Bases de Données'` | `6` | `'Dr. Alan Turing'` | **`42`** | `'Dr. Alan Turing'` | ✅ Retenue (noms égaux) |
| `'IA202'` | `'Apprentissage Automatique'` | `6` | `'Dr. Ada Lovelace'` | **`43`** | `'Dr. Ada Lovelace'` | ✅ Retenue (noms égaux) |
| *—* | *—* | *—* | *—* | `44` | `'Dr. Edsger Dijkstra'` | ❌ Écartée (aucun cours associé dans `v`) |

*(La ligne `44 | 'Dr. Edsger Dijkstra'` n'est pas retenue faute de correspondance dans `v`. Attention : une faute de frappe dans `v.nom_prof` ferait aussi écarter silencieusement le cours !)*

**Étape 3 (`SELECT v.code, v.titre, v.credits, ens.num_enseignant`) — La projection :**  
Le `SELECT` ne conserve que les **3 colonnes métier de `v`** + la **clé primaire réelle de `ens`**, et écarte les deux colonnes texte de correspondance (`v.nom_prof` et `ens.nom`).

| 1. `v.code` *(de `v`)* | 2. `v.titre` *(de `v`)* | 3. `v.credits` *(de `v`)* | 4. `ens.num_enseignant` *(de `ens`)* |
| :--- | :--- | :---: | :---: |
| `'BDD101'` | `'Bases de Données'` | `6` | **`42`** |
| `'IA202'` | `'Apprentissage Automatique'` | `6` | **`43`** |

**Étape 4 (`INSERT INTO cours (code_cours, titre, credits, num_enseignant)`) — Écriture finale :**  
PostgreSQL fait correspondre chaque colonne du `SELECT` **par position** (`1 -> code_cours`, `2 -> titre`, `3 -> credits`, `4 -> num_enseignant`) et insère les lignes finales dans `cours`.

| `code_cours` (PK) | `titre` | `credits` | `num_enseignant` (FK) |
| :--- | :--- | :---: | :---: |
| `'BDD101'` | `'Bases de Données'` | `6` | **`42`** |
| `'IA202'` | `'Apprentissage Automatique'` | `6` | **`43`** |

###### Motif B — Mise à jour ciblée avec sous-requête scalaire et opérateur `IN`

```sql
UPDATE cours
SET num_enseignant = (
    SELECT num_enseignant FROM enseignant WHERE nom = 'Dr. Alan Turing'
)
WHERE code_cours IN ('BDD101', 'SYS103');
```

La sous-requête scalaire `(SELECT ...)` renvoie **exactement une valeur**, et `IN (...)` évite une chaîne de `OR` (`code_cours = 'BDD101' OR code_cours = 'SYS103'`). *(Rappel syntaxique : pour écrire une apostrophe dans une chaîne SQL délimitée par `'...'`, on la double : `'Chang''e 5'`, `'L''école'`.)*

**Vue schématique du flux d'exécution :**

```mermaid
flowchart TD
    SUB["1. Sous-requête scalaire sur enseignant : nom = 'Dr. Alan Turing'"]
    VAL["Valeur unique produite : 42"]
    TBL["Table cours (état initial) : BDD101, IA202, SYS103"]
    FLT["2. Filtre WHERE code_cours IN ('BDD101', 'SYS103')"]
    UPD["3. SET num_enseignant = 42 sur les lignes retenues"]
    RES["Table cours finale : BDD101 = 42, IA202 = 43 (inchangé), SYS103 = 42"]

    SUB -->|"1 ligne, 1 colonne"| VAL
    TBL --> FLT
    VAL -->|"nouvelle valeur : 42"| UPD
    FLT -->|"BDD101 et SYS103 retenus"| UPD
    UPD --> RES
```

**Trace physique pas à pas** *(en gardant la même table `enseignant` : `42 = Dr. Alan Turing`, `43 = Dr. Ada Lovelace`, `44 = Dr. Edsger Dijkstra`)* :

**État initial de la table `cours` (avant l'`UPDATE`) :**

| `code_cours` (PK) | `titre` | `credits` | `num_enseignant` (FK) |
| :--- | :--- | :---: | :---: |
| `'BDD101'` | `'Bases de Données'` | `6` | `43` *(Dr. Ada Lovelace)* |
| `'IA202'` | `'Apprentissage Automatique'` | `6` | `43` *(Dr. Ada Lovelace)* |
| `'SYS103'` | `'Systèmes Répartis'` | `6` | `NULL` *(non affecté)* |

**Étape 1 (Sous-requête scalaire) — Résolution de l'identifiant unique :**  
PostgreSQL exécute `(SELECT num_enseignant FROM enseignant WHERE nom = 'Dr. Alan Turing')` sur `enseignant` :

| `num_enseignant` | `nom` | Filtre `nom = 'Dr. Alan Turing'` |
| :---: | :--- | :--- |
| **`42`** | `'Dr. Alan Turing'` | ✅ Retenu ➔ produit la **valeur scalaire unique `42`** |
| `43` | `'Dr. Ada Lovelace'` | ❌ Écarté |
| `44` | `'Dr. Edsger Dijkstra'` | ❌ Écarté |

*Cas limites à connaître sur une sous-requête scalaire :*
* **Si 0 ligne correspond** (nom inexistant ou faute de frappe) : la sous-requête renvoie **`NULL`** (elle écrase `num_enseignant` par `NULL` si la colonne l'autorise, ou échoue si la colonne est `NOT NULL`).
* **Si plus d'1 ligne correspond** (ex. deux enseignants homonymes) : PostgreSQL lève immédiatement une erreur (`more than one row returned by a subquery used as an expression`) et **annule la mise à jour**.

**Étape 2 (`WHERE code_cours IN ('BDD101', 'SYS103')`) — Filtrage ligne par ligne de `cours` :**  
PostgreSQL teste chaque ligne de `cours` pour décider lesquelles recevront la nouvelle valeur `42`.

| `code_cours` | `titre` | `credits` | `num_enseignant` (avant) | Test `IN ('BDD101', 'SYS103')` | Décision |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `'BDD101'` | `'Bases de Données'` | `6` | `43` | ✅ Vrai | Sélectionnée pour modification |
| `'IA202'` | `'Apprentissage Automatique'` | `6` | `43` | ❌ Faux | **Intouchée** (ignorée par le `SET`) |
| `'SYS103'` | `'Systèmes Répartis'` | `6` | `NULL` | ✅ Vrai | Sélectionnée pour modification |

**Étape 3 (`SET num_enseignant = 42`) — État final de la table `cours` :**  
Seule la colonne `num_enseignant` des lignes cochées à l'étape 2 est remplacée par `42` ; la ligne `'IA202'` reste strictement intacte.

| `code_cours` (PK) | `titre` | `credits` | `num_enseignant` (après) | Évolution |
| :--- | :--- | :---: | :---: | :--- |
| `'BDD101'` | `'Bases de Données'` | `6` | **`42`** | Modifié (`43` ➔ `42`) |
| `'IA202'` | `'Apprentissage Automatique'` | `6` | `43` | **Inchangé** (hors `WHERE`) |
| `'SYS103'` | `'Systèmes Répartis'` | `6` | **`42`** | Modifié (`NULL` ➔ `42`) |

---

### 5.2 Le Duel Capital (DDL vs DML) : `ALTER TABLE` vs `UPDATE`

C'est une des questions les plus fréquemment posées par les étudiants :  
> *« Comment modifie-t-on une table ? Est-ce qu'on fait un update table ? »*

#### 🛑 Règle d'or : L'expression `UPDATE TABLE` N'EXISTE PAS en SQL !
- En SQL standard, taper `UPDATE TABLE etudiant ...` déclenche **immédiatement une erreur de syntaxe** (`syntax error at or near "TABLE"`).
- On écrit :
  - Soit `ALTER TABLE ...` (DDL : on modifie le **moule / la structure**).
  - Soit `UPDATE ... SET ...` (DML : on modifie les **valeurs dans les lignes**).

#### 📊 Tableau Comparatif Détaillé : `ALTER TABLE` vs `UPDATE`

| Critère d'analyse | 🏗️ `ALTER TABLE` | 📝 `UPDATE` |
| :--- | :--- | :--- |
| **Famille SQL** | **DDL** (*Data Definition Language*) | **DML** (*Data Manipulation Language*) |
| **Ce qui est ciblé** | **La structure** (colonnes, types, contraintes d'intégrité) | **Le contenu** (valeurs stockées dans les cellules des lignes) |
| **Verbe d'intention** | *« Restructurer »*, *« Ajouter une colonne »*, *« Changer un type »* | *« Corriger une valeur »*, *« Changer un statut »*, *« Actualiser un prix »* |
| **Présence du mot `TABLE` ?** | **OUI, obligatoire** (`ALTER TABLE client ...`) | **NON, formellement interdit** (`UPDATE client SET ...`) |
| **Clauses associées** | `ADD COLUMN`, `DROP COLUMN`, `ALTER COLUMN TYPE`, `ADD CONSTRAINT` | `SET colonne = valeur WHERE condition` |
| **Périmètre temporel** | Définitif pour le schéma ; s'applique à **toutes les lignes existantes et futures** | Ponctuel ; ne modifie **que les lignes filtrées par le `WHERE`** |
| **Fréquence en production** | **Très rare** (déploiements planifiés, migrations de base de données) | **Permanente** (des milliers de fois par seconde par les applications) |
| **Qui l'exécute ?** | Le DBA, le Lead Dev via un outil de migration (*Liquibase, Flyway, Prisma*) | Le serveur backend en réponse aux clics et formulaires des utilisateurs |
| **Danger majeur** | Bloque la table en lecture/écriture (`ACCESS EXCLUSIVE LOCK`), migration lourde | Oubli du `WHERE` qui écrase la valeur sur 100% des enregistrements |

#### 🧪 Cas Pratiques Comparatifs

##### Cas 1 : L'école décide de stocker le numéro de téléphone des étudiants
- ❓ **Est-ce une valeur d'une personne ou un nouvel attribut pour tous ?** C'est un nouvel attribut structurel.
- ⚙️ **Commande requise (DDL) :**
  ```sql
  ALTER TABLE etudiant ADD COLUMN telephone VARCHAR(20);
  ```
  *(La colonne existe désormais dans le schéma, valant `NULL` pour tous les étudiants déjà enregistrés).*

##### Cas 2 : L'étudiant Alexandre (id=202401) communique son numéro de portable
- ❓ **Est-ce une modification de la structure ?** Non ! La colonne `telephone` existe déjà dans l'armoire. On veut simplement écrire une valeur dans la fiche d'Alexandre.
- ⚙️ **Commande requise (DML) :**
  ```sql
  UPDATE etudiant 
  SET telephone = '06 12 34 56 78' 
  WHERE num_etudiant = 202401;
  ```

##### Cas 3 : On veut interdire les notes supérieures à 20
- ❓ **Structure ou Données ?** C'est une règle de contrôle d'intégrité qui modifie la définition de la table.
- ⚙️ **Commande requise (DDL) :**
  ```sql
  ALTER TABLE inscription 
  ADD CONSTRAINT chk_note_max CHECK (note <= 20);
  ```

##### Cas 4 : L'enseignant a fait une erreur de barème et augmente la note de tout le monde de 1 point
- ❓ **Structure ou Données ?** La structure ne change pas. On incrémente la valeur des enregistrements existants.
- ⚙️ **Commande requise (DML) :**
  ```sql
  UPDATE inscription 
  SET note = note + 1 
  WHERE code_cours = 'BDD101';
  ```

---

### 5.3 Le Grand Piège du Nettoyage : `DROP TABLE` vs `TRUNCATE TABLE` vs `DELETE FROM`

En français, le verbe *« supprimer »* est ambigu. En SQL, choisir la mauvaise commande peut anéantir une base de données en production :

```mermaid
flowchart TD
    Q{"Que voulez-vous supprimer ?"}
    
    Q -->|"Tout le meuble<br/>(Structure + Données)"| DROP["💣 DROP TABLE client<br/><b>DDL</b><br/>• Détruit la table et ses colonnes<br/>• La table n'existe plus du tout<br/>• Vitesse : Instantané"]
    
    Q -->|"Toutes les fiches d'un coup<br/>(Vider la table entièrement)"| TRUNC["⚡ TRUNCATE TABLE client<br/><b>DDL</b><br/>• Vide toutes les lignes instantanément<br/>• Conserve la structure vide<br/>• Réinitialise l'auto-incrément (RESTART IDENTITY)<br/>• Pas de triggers ligne par ligne"]
    
    Q -->|"Des fiches ciblées<br/>(Ou avec possibilité de WHERE)"| DEL["🎯 DELETE FROM client WHERE ...<br/><b>DML</b><br/>• Supprime ligne par ligne<br/>• Déclenche les triggers ON DELETE<br/>• Enregistre chaque ligne dans le journal (WAL)<br/>• Plus lent sur des millions de lignes"]
```

| Propriété | `DROP TABLE` | `TRUNCATE TABLE` | `DELETE FROM` |
| :--- | :---: | :---: | :---: |
| **Famille SQL** | **DDL** | **DDL** | **DML** |
| **La table existe-t-elle après ?** | ❌ **Non** (effacée du dictionnaire) | ✅ **Oui** (table vide prête à recevoir) | ✅ **Oui** (table vide ou filtrée) |
| **Support de la clause `WHERE` ?** | ❌ Non | ❌ Non (vide toujours 100% de la table) | ✅ **Oui** (cible des lignes précises) |
| **Vitesse d'exécution** | ⚡ Instantané | ⚡ Ultra-rapide (désallocation physique) | 🐢 Lente (parcours et effacement ligne par ligne) |
| **Déclenchement des Triggers `ROW`** | ❌ Non | ❌ Non | ✅ **Oui** (`FOR EACH ROW`) |
| **Compteur auto-incrément (`SERIAL` / `IDENTITY`)** | Détruit | Réinitialisable (`RESTART IDENTITY`) | ⚠️ Inchangé (le prochain ID continue d'incrémenter) |
| **Risque d'erreur humaine** | Perte irréversible de la structure | Vidage accidentel instantané | Oubli du `WHERE` |

> [!IMPORTANT]
> **Ordre des `DROP TABLE` et distinction `DROP TABLE ... CASCADE` vs `ON DELETE CASCADE` :**
> * **Ordre propre de suppression :** on supprime toujours les tables **enfants avant les parents** (ordre strictement inverse de `CREATE TABLE`), des **feuilles** (tables vers lesquelles aucune `FK` ne pointe : tables de liaison `M:N`, entités dépendantes `1:1`) vers les **intermédiaires**, puis les **fondations** (tables sans `FK`).
> * **Pourquoi ajouter `CASCADE` malgré le bon ordre ?** `DROP TABLE IF EXISTS ma_table CASCADE;` sert de filet de sécurité lors d'une réinitialisation si une vue (`CREATE VIEW`), un trigger ou une contrainte externe référence encore la table.
> * **Ne jamais confondre :** **`DROP TABLE ... CASCADE`** (DDL) détruit des **objets dépendants du schéma** (vues, contraintes `FK`), tandis que **`ON DELETE CASCADE`** (règle d'intégrité déclenchée par un `DELETE` DML) supprime des **lignes de données** dans les tables enfants.

---

## 6. DQL (*Data Query Language*) — Interroger, Joindre et Analyser les Données

Après avoir bâti la structure des tables (**DDL**, Chapitre 4) puis inséré, modifié ou supprimé des lignes (**DML**, Chapitre 5), comment **consulter, filtrer et croiser** les données sans rien altérer ? C'est le rôle exclusif du **DQL** (*Data Query Language* / Langage d'Interrogation des Données) !

### 6.1 La Règle d'Or du DQL : La Lecture Pure (*Read-Only*)

#### 🔎 Est-ce que `SELECT`, `FROM`, `WHERE`, `JOIN`, `ORDER BY` ne sont que du DQL ?
**OUI, absolument !**  
Tous ces mots-clés que vous rencontrez couramment ne sont pas des commandes isolées, mais les **différentes briques qui composent une seule et même instruction : le `SELECT`** :

- **`SELECT`** : Quelles colonnes veut-on extraire et afficher ? *(La projection)*
- **`FROM`** & **`JOIN ... ON`** : De quelles tables proviennent les données et selon quelle clé les relier ?
- **`WHERE`** : Quels critères de filtrage individuel appliquer sur les lignes ?
- **`GROUP BY`** & **`HAVING`** : Comment regrouper les données par paquet et filtrer sur des moyennes ou totaux ?
- **`ORDER BY`** & **`LIMIT`** : Dans quel ordre trier le tableau et combien de résultats afficher ?

#### 🛡️ Un Langage Strictement en Lecture Seule (*Read-Only*)
Contrairement au DDL et au DML qui modifient l'état de votre disque dur :
- **Le DQL ne modifie JAMAIS la base de données.**  
- Une requête `SELECT` se contente d'extraire des informations en mémoire vive (RAM) pour générer un tableau virtuel éphémère. Même si vous écrivez une requête gigantesque avec 8 jointures et 50 calculs, votre base reste 100% intacte.

> [!TIP]
> **De la Structure à l'Interrogation :**  
> Maintenant que les frontières entre la structure (`DDL`), l'écriture (`DML`) et la lecture (`DQL`) sont parfaitement claires, voyons comment imbriquer concrètement toutes les clauses du `SELECT` pour formuler pas-à-pas des requêtes professionnelles et extraire exactement l'information voulue.

---

### 6.2 Les Fondations du DQL : `SELECT`, `FROM`, `WHERE`, `JOIN`, Alias & Ordre Logique d'Exécution

Après avoir étudié le **DDL** (*Data Definition Language*) pour créer la structure des tables (`CREATE TABLE`) et le **DML** (*Data Manipulation Language*) pour animer leurs lignes, l'interrogation des données repose sur le **DQL** (*Data Query Language*), dont l'instruction reine est le **`SELECT`**.

---

#### 🧱 1. Les 4 Briques Fondamentales d'une Requête SQL

Une requête de sélection se lit presque comme une phrase en langage naturel :

```sql
SELECT colonnes_a_afficher
FROM table_source
[INNER JOIN autre_table ON condition_de_lien]
[WHERE conditions_de_filtrage];
```

| Mot-clé SQL | Question à laquelle il répond | Rôle mathématique |
| :--- | :--- | :--- |
| **`SELECT`** | *« Quelles informations / colonnes veux-je afficher dans mon tableau résultat ? »* | **Projection** : on découpe verticalement les colonnes utiles. |
| **`FROM`** | *« De quelle table principale proviennent les données ? »* | **Origine** : indique la table source des données. |
| **`WHERE`** | *« Quelles lignes précises veux-je garder ? »* | **Sélection / Filtrage** : on filtre horizontalement les lignes (ex: `WHERE note >= 10`). |
| **`JOIN` ... `ON`** | *« Comment rattacher deux tables ensemble ? »* | **Jointure** : fusionne les lignes de deux tables en faisant correspondre leurs clés. |

---

#### 🕵️ 2. Décorticage pas-à-pas d'une Requête Multi-Tables : Que sont `e`, `c`, `i` ?

Reprenons exactement la requête de jointure 3NF vue à la [Section 2.5 : Anomalies de Conception & Les 3 Formes Normales (1NF, 2NF, 3NF)](#25-anomalies-de-conception--les-3-formes-normales-1nf-2nf-3nf) :

```sql
SELECT e.id_etudiant, c.id_cours, e.nom_etudiant, c.nom_cours, i.note
FROM inscription i
INNER JOIN etudiant e ON i.id_etudiant = e.id_etudiant
INNER JOIN cours    c ON i.id_cours = c.id_cours;
```

##### 🏷️ Que signifient les lettres `e`, `c`, `i` ? Ce sont des ALIAS de table !
En SQL, écrire :
```sql
FROM inscription i
```
est l'abréviation officielle de :
```sql
FROM inscription AS i
```
Le mot-clé `AS` (souvent omis par habitude) crée un **alias**, c'est-à-dire un **surnom court** donné à la table pour la durée de la requête :
- **`i`** est l'alias de la table **`inscription`**
- **`e`** est l'alias de la table **`etudiant`**
- **`c`** est l'alias de la table **`cours`**

##### Pourquoi utilise-t-on des alias ? (Les 2 raisons capitales)
1. **Éviter de taper des noms à rallonge :**  
   Sans alias, il faudrait écrire à chaque fois :  
   `inscription.id_etudiant = etudiant.id_etudiant`  
   Avec les alias, cela devient simplement :  
   `i.id_etudiant = e.id_etudiant`
2. **Lever l'ambiguïté des colonnes homonymes (Le piège d'ambiguïté) :**  
   Imaginez que la table `etudiant` ait une colonne `nom` et que la table `cours` ait également une colonne `nom`.  
   Si vous écrivez `SELECT nom`, PostgreSQL plantera immédiatement avec le message :  
   `ERROR: column reference "nom" is ambiguous`.  
   En écrivant `SELECT e.nom, c.nom`, vous indiquez explicitement au moteur : *« Je veux le nom de l'étudiant (`e.nom`) et le nom du cours (`c.nom`) »*.

##### ❓ À quoi sert alors le `FROM` si on a déjà mis `e` ou `c` dans le `SELECT` ?
Une question très naturelle se pose souvent :  
> *« Si j'écris déjà `SELECT e.nom, c.titre`, pourquoi la base a-t-elle encore besoin du `FROM` ? Ne sait-elle pas déjà que je veux les tables `e` et `c` ? »*

**Non, et voici pourquoi :**
1. **L'alias `e` n'existe nulle part sur votre disque dur !**  
   Dans votre base PostgreSQL, il n'existe aucune table physique qui s'appelle `e` ou `c`. Les vraies tables enregistrées sur le disque s'appellent `etudiant` et `cours`.  
   Si vous écriviez seulement `SELECT e.nom`, la base n'aurait aucun moyen de deviner si `e` correspond à la table `etudiant`, `employe`, `entreprise` ou `evaluation` !
2. **Le `FROM` est l'instruction de chargement physique des données :**  
   C'est la clause `FROM etudiant AS e` qui donne l'ordre matériel au moteur :  
   *« Va lire la table réelle `etudiant` sur le disque, charge ses lignes en mémoire, et pour la suite de cette requête, je l'appellerai `e` »*.
3. **Et si j'écris le nom complet de la table (`SELECT etudiant.nom`), a-t-on encore besoin du `FROM` ?**  
   **OUI, impérativement !** Même si vous écrivez `SELECT etudiant.nom_etudiant`, le `FROM etudiant` reste obligatoire :  
   - Le mot `etudiant.` dans le `SELECT` n'est qu'une **étiquette de qualification** (comme un prénom pour distinguer deux homonymes). Ce n'est **pas** une commande d'ouverture de fichier.
   - `SELECT` répond uniquement à la question : *« Quelles colonnes afficher à l'écran ? »*.  
   - `FROM` répond à la question : *« Dans quelle table sur le disque dur faut-il lire les données ? »*.  
   - Une base de données contient souvent des dizaines ou des centaines de tables. Sans le `FROM`, le moteur refuse de deviner et ne lit rien.
4. **Analogie avec Python (Instanciation vs Lecture) :**  
   En Python, utiliser un alias dans le `SELECT` sans mettre de `FROM` équivaudrait à écrire :
   ```python
   # ❌ En Python, ceci plante immédiatement :
   afficher(e.nom)  # NameError: 'e' n'a jamais été défini !
   ```
   Vous devez d'abord charger l'objet avant d'en lire les attributs :
   ```python
   e = charger_table("etudiant")  # <-- C'est le rôle exact du FROM !
   afficher(e.nom)                # <-- C'est le rôle du SELECT !
   ```
5. **La même table peut être appelée deux fois avec deux alias différents (Auto-jointure) :**  
   Considérons une table `employe` où chaque salarié a un `id_manager` (qui est lui-même un employé). Pour afficher chaque employé avec le nom de son supérieur, on écrit :
   ```sql
   SELECT emp.nom AS nom_employe, mgr.nom AS nom_manager
   FROM employe emp
   JOIN employe mgr ON emp.id_manager = mgr.id;
   ```
   Ici, la même table physique `employe` est chargée **deux fois** avec deux rôles distincts (`emp` et `mgr`). Sans les clauses `FROM` et `JOIN`, il serait impossible de savoir d'où proviennent `emp` et `mgr`.

   > [!TIP]
   > **🌱 Passerelle vers les Arbres et Hiérarchies :**  
   > Cette clé étrangère pointant sur la clé primaire de sa propre table (*clé réflexive*) est la brique de fondation universelle pour représenter des **arbres**, des **organigrammes**, des **catégories e-commerce** ou des **fils de discussion**.  
   > 👉 Pour découvrir en détail comment parcourir des arbres entiers sur $N$ niveaux avec `WITH RECURSIVE` ou avec des tables de fermeture, consultez le [Chapitre 10 : Structures Hiérarchiques & Réseaux en SQL (Arbres et Graphes)](#10-structures-hiérarchiques--réseaux-en-sql--modéliser-et-requêter-les-arbres-et-les-graphes).

---

#### 🔄 3. Comment fonctionne une Jointure (`INNER JOIN ... ON`) ?

Dans une base normalisée en 3NF, les données sont découpées dans des tables séparées pour éliminer toute redondance. Mais l'utilisateur final veut voir un tableau complet consolidé !  
La **jointure** est l'opération qui recolle les morceaux en suivant le fil rouge des **clés étrangères**.

##### 🎯 Que fait le mot "INNER" (Interne) dans INNER JOIN ? (L'Intersection Stricte)
Le mot **`INNER`** (qui signifie *« interne »* en anglais) indique une règle mathématique d'**intersection stricte ($A \cap B$)** :  
> **Règle d'or de l'`INNER JOIN` :**  
> Une ligne n'apparaît dans le résultat final **QUE SI la condition de liaison (`ON`) est vérifiée des deux côtés à la fois** !  
> S'il n'y a pas de correspondance exacte entre les deux tables, la ligne est purement et simplement **éliminée du résultat**.

*Exemples concrets avec notre école :*
- Si un étudiant vient de s'inscrire administrativement mais n'a **encore choisi aucun cours** $\to$ l'`INNER JOIN` l'ignore (il n'apparaît pas dans la liste des notes).
- Si un professeur crée un nouveau cours mais qu'il n'a **aucun étudiant inscrit** $\to$ l'`INNER JOIN` l'ignore (il n'apparaît pas).
- Seules les inscriptions effectives reliant un étudiant existant à un cours existant sont affichées.

##### 🆚 Par opposition à quoi ? La famille des Jointures Externes (`OUTER JOIN`)
Pour bien comprendre `INNER`, il suffit de regarder son contraire : les jointures **externes** (`OUTER`) !

```mermaid
flowchart TD
    subgraph JOINS["Les 4 Grands Types de Jointures SQL"]
        J_INNER["1. INNER JOIN (Interne)<br/>Intersection stricte (A ∩ B)<br/>Ne garde que les paires qui matchent des deux côtés"]
        J_LEFT["2. LEFT JOIN (Externe gauche)<br/>Garde TOUTES les lignes de gauche (A)<br/>Même sans correspondance à droite (remplit de NULL)"]
        J_RIGHT["3. RIGHT JOIN (Externe droite)<br/>Garde TOUTES les lignes de droite (B)<br/>Même sans correspondance à gauche (remplit de NULL)"]
        J_FULL["4. FULL OUTER JOIN (Externe totale)<br/>Garde TOUT le monde des deux côtés (A ∪ B)"]
    end
```

| Type de Jointure | Ce qui est conservé dans le résultat | Exemple d'usage métier |
| :--- | :--- | :--- |
| **`INNER JOIN`** | **Uniquement les lignes avec correspondance mutuelle** | *« Lister les étudiants et les cours auxquels ils sont inscrits. »* |
| **`LEFT JOIN`** | **Toutes les lignes de la table de gauche**, avec les données de droite si elles existent (sinon affiche `NULL`) | *« Lister **tous** les étudiants de l'école, y compris ceux qui ne suivent aucun cours (la note affichera `NULL`). »* |
| **`RIGHT JOIN`** | **Toutes les lignes de la table de droite**, même sans correspondance à gauche | *« Lister **tous** les cours du catalogue, y compris ceux sans aucun étudiant inscrit. »* |
| **`FULL JOIN`** | **Toutes les lignes des deux tables**, avec ou sans correspondance | *« Audit global : afficher tous les étudiants et tous les cours sans exclusion. »* |

*(Remarque : en SQL, le mot `INNER` est le comportement par défaut. Écrire `FROM a JOIN b ON ...` est strictement équivalent à `FROM a INNER JOIN b ON ...`).*

###### 🧭 Qu'est-ce qui est « à Gauche » et « à Droite » dans un JOIN ?

C'est une convention **purement textuelle et visuelle**, basée sur la position du nom de la table par rapport au mot `JOIN` dans votre code SQL :

$$\text{\Large\textbf{[ Table\_A ]}} \quad \xrightarrow{\text{se trouve À GAUCHE}} \quad \textbf{JOIN} \quad \xleftarrow{\text{se trouve À DROITE}} \quad \text{\Large\textbf{[ Table\_B ]}}$$

```sql
FROM Table_A             -- <-- Table de GAUCHE (placée AVANT le JOIN)
LEFT JOIN Table_B        -- <-- Table de DROITE (placée APRÈS le JOIN)
    ON Table_A.id = Table_B.id;
```

> [!NOTE]
> **Et dans le cas de jointures en chaîne (plusieurs `JOIN` successifs) ?**  
> Lorsqu'on enchaîne 3 ou 4 tables, la « table de gauche » est en réalité **le bloc intermédiaire déjà assemblé** par les jointures précédentes :
> ```sql
> FROM inscription i
> INNER JOIN etudiant   e   ON i.id_etudiant = e.id_etudiant
> INNER JOIN cours      c   ON i.id_cours = c.id_cours
> LEFT  JOIN enseignant ens ON c.id_enseignant = ens.id_enseignant;
> ```
> Ici, pour le `LEFT JOIN enseignant`, la table de gauche est l'ensemble consolidé `[inscription + etudiant + cours]`. Si un cours n'a pas d'enseignant assigné, le `LEFT JOIN` évite d'éliminer la note de l'étudiant du relevé !

---

###### 🧩 Illustration Concrète : Le Comparatif des 4 Jointures en Action

Prenons deux tables de démonstration très simples :
- **Table `client` (à Gauche)** : Alice (id 1), Bob (id 2), Charlie (id 3 - *aucun achat*).
- **Table `commande` (à Droite)** : Commande 101 (client 1), Commande 102 (client 2), Commande 103 (client 99 - *client fantôme*).

```text
   TABLE GAUCHE (client)              TABLE DROITE (commande)
   +----+---------+                   +--------+-----------+
   | id | nom     |                   | num    | id_client |
   +----+---------+                   +--------+-----------+
   | 1  | Alice   |  <--- match --->  | 101    | 1         |
   | 2  | Bob     |  <--- match --->  | 102    | 2         |
   | 3  | Charlie | (pas de commande) |        |           |
   |    |         | (pas de client)   | 103    | 99        |
   +----+---------+                   +--------+-----------+
```

Voyons le résultat précis selon la jointure utilisée :

**1. `INNER JOIN` (Intersection stricte) :**  
Seules les lignes ayant une correspondance exacte des deux côtés sont retenues.
```sql
SELECT c.nom, cmd.num 
FROM client c 
INNER JOIN commande cmd ON c.id = cmd.id_client;
```
| nom | num | Explication |
| :--- | :--- | :--- |
| Alice | 101 | Correspondance trouvée |
| Bob | 102 | Correspondance trouvée |
*(Charlie et la commande 103 sont éliminés car sans correspondance mutuelle).*

**2. `LEFT JOIN` (Priorité absolue à la table de GAUCHE) :**  
Toutes les lignes de `client` sont conservées. Si un client n'a pas de commande, ses colonnes de commande sont remplies de `NULL`.
```sql
SELECT c.nom, cmd.num 
FROM client c 
LEFT JOIN commande cmd ON c.id = cmd.id_client;
```
| nom | num | Explication |
| :--- | :--- | :--- |
| Alice | 101 | Correspondance trouvée |
| Bob | 102 | Correspondance trouvée |
| **Charlie** | **NULL** | **Conservé ! Pas de commande, donc num = NULL** |

**3. `RIGHT JOIN` (Priorité absolue à la table de DROITE) :**  
Toutes les commandes sont conservées. Si une commande pointe vers un client inexistant, ses colonnes client sont remplies de `NULL`.
```sql
SELECT c.nom, cmd.num 
FROM client c 
RIGHT JOIN commande cmd ON c.id = cmd.id_client;
```
| nom | num | Explication |
| :--- | :--- | :--- |
| Alice | 101 | Correspondance trouvée |
| Bob | 102 | Correspondance trouvée |
| **NULL** | **103** | **Conservé ! Pas de client, donc nom = NULL** |

> [!TIP]
> **Astuce de Pro — Pourquoi n'utilise-t-on presque jamais `RIGHT JOIN` ?**  
> Dans le monde professionnel, 99% des requêtes utilisent `LEFT JOIN` plutôt que `RIGHT JOIN`. En effet, notre système d'écriture occidental se lit naturellement de gauche à droite. Pour obtenir le comportement d'un `RIGHT JOIN`, il suffit d'inverser l'ordre des tables dans la clause `FROM` et d'écrire un `LEFT JOIN` :
> ```sql
> -- Au lieu de : FROM client RIGHT JOIN commande ...
> -- On préfère : FROM commande LEFT JOIN client ... (plus lisible et intuitif)
> ```

**4. `FULL OUTER JOIN` (Union complète) :**  
Aucune donnée n'est jetée. Tout le monde apparaît, et les manques sont comblés par `NULL`.
```sql
SELECT c.nom, cmd.num 
FROM client c 
FULL OUTER JOIN commande cmd ON c.id = cmd.id_client;
```
| nom | num | Explication |
| :--- | :--- | :--- |
| Alice | 101 | Correspondance trouvée |
| Bob | 102 | Correspondance trouvée |
| **Charlie** | **NULL** | Conservé côté gauche |
| **NULL** | **103** | Conservé côté droit |

---

###### 🧠 Le Paradoxe du LEFT JOIN Déchiffré : À quoi sert `ON c.id = cmd.id_client` si l'on prend de toute façon toutes les lignes ?

Une question extrêmement intuitive et légitime se pose souvent :
> *« Si dans un `LEFT JOIN`, Charlie est conservé alors qu'il n'a AUCUNE commande, l'égalité `c.id = cmd.id_client` est FAUSSE pour lui ! Alors pourquoi continue-t-on d'écrire cette condition d'égalité ? À quoi sert-elle s'il n'y a pas besoin qu'elle soit vraie ? »*

Pour comprendre, il faut distinguer les **deux missions distinctes** de la clause `ON` :

**1. La Mission Fondamentale de `ON` : C'est un GPS d'Appariement (« Qui va avec qui ? »)**  
La condition `ON c.id = cmd.id_client` n'a **pas** pour but premier d'autoriser ou d'interdire une ligne. Son rôle premier est de dire au moteur :  
> **« Quand tu affiches un client précis, quelle commande parmi les milliers d'enregistrements du magasin dois-tu poser à côté de lui sur la même ligne ? »**

- Pour **Alice (id 1)** : La base compare `1` avec tous les `id_client` des commandes. Elle trouve la commande `101`. Le test est **VRAI (`TRUE`)** $\to$ elle accole les colonnes de la commande 101 à Alice.
- Pour **Bob (id 2)** : Le test trouve la commande `102` **(`TRUE`)** $\to$ elle accole la commande 102 à Bob.
- Pour **Charlie (id 3)** : La base teste toutes les commandes... aucune n'a `id_client = 3`. Le test est **FAUX (`FALSE`)** partout !

C'est là qu'intervient la différence majeure entre `INNER` et `LEFT` :
- **Dans un `INNER JOIN` (Règle stricte) :**  
  *« Le test d'égalité a échoué pour Charlie ? Alors jette purement et simplement Charlie du résultat ! »*
- **Dans un `LEFT JOIN` (Règle de repêchage) :**  
  *« Le test d'égalité a échoué pour Charlie ? Pas grave, Charlie doit rester car il est à gauche ! Mais comme AUCUNE commande ne lui correspond selon la règle `c.id = cmd.id_client`, affiche `NULL` pour les colonnes de la commande. »*

**2. L'Analogie de la Distribution des Casiers d'École**  
Imaginez une classe d'élèves (**Table Gauche**) et des clés de casiers numérotées (**Table Droite**) :
- **La règle `ON` :** *« Chaque élève reçoit le casier qui porte son numéro d'étudiant (`eleve.id = casier.id_eleve`). »*
- Alice (1) reçoit la clé 101.
- Bob (2) reçoit la clé 102.
- Charlie (3) se présente au guichet : aucun casier ne porte le numéro 3.

Que se passe-t-il selon le type de jointure ?
- **Comportement `INNER JOIN` (Le surveillant impitoyable) :**  
  *« Tu n'as pas de casier ? Tu n'as rien à faire ici, sors de la classe ! »* $\to$ Charlie est expulsé de la liste.
- **Comportement `LEFT JOIN` (L'appel bienveillant de la classe entière) :**  
  *« Charlie reste assis en classe avec tout le monde ! Mais quand on regarde son bureau, il n'y a pas de clé de casier (`NULL`). »*

👉 **L'égalité `ON eleve.id = casier.id_eleve` reste indispensable :**  
C'est précisément parce que le surveillant a vérifié la condition et constaté son échec qu'il sait qu'il doit laisser le bureau de Charlie **vide (`NULL`)**, plutôt que de lui donner par erreur la clé d'Alice ou celle de Bob !

**3. La Preuve par l'Absurde : Que se passerait-il si on retirait l'égalité du `LEFT JOIN` ?**  
Si on n'exigeait plus l'égalité `c.id = cmd.id_client`, comment la base saurait-elle quelle commande associer à quel client ?  
Si on écrivait par exemple une jointure sans condition d'égalité :
```sql
-- ❌ SANS condition d'égalité sur les IDs :
SELECT c.nom, cmd.num 
FROM client c 
LEFT JOIN commande cmd ON TRUE; -- (Aucune égalité testée !)
```
PostgreSQL n'aurait aucun critère d'appariement. Il associerait donc **chaque client avec TOUTES les commandes existantes** (un produit cartésien) :
- Alice se verrait attribuer la commande 101, la commande 102 ET la commande 103 !
- Bob se verrait attribuer la commande 101, la commande 102 ET la commande 103 !
- Charlie se verrait attribuer la commande 101, la commande 102 ET la commande 103 !

> [!TIP]
> **En synthèse :**  
> - **Sans la condition `ON` :** C'est le chaos total (produit cartésien), chaque client hérite des commandes de tous les autres.  
> - **Dans un `INNER JOIN` :** La condition `ON` sert d'**aimant** (pour coller la bonne commande au bon client) ET de **vigile** (pour expulser ceux qui n'ont pas de match).  
> - **Dans un `LEFT JOIN` :** La condition `ON` sert toujours d'**aimant** (pour coller la bonne commande à Alice et Bob). Mais le vigile est désactivé : ceux qui n'ont rien (Charlie) restent présents, simplement avec les mains vides (`NULL`).

---

##### 🎬 Visualisation et Exécution pas-à-pas :

```mermaid
flowchart LR
    subgraph ETUDIANT["Table etudiant (e)"]
        E1["id_etudiant: 1<br/>nom: Alice"]
    end

    subgraph INSCRIPTION["Table inscription (i)"]
        I1["id_etudiant: 1<br/>id_cours: 101<br/>note: 17.5"]
    end

    subgraph COURS["Table cours (c)"]
        C1["id_cours: 101<br/>nom: Bases de Données"]
    end

    I1 -.->|"ON i.id_etudiant = e.id_etudiant"| E1
    I1 -.->|"ON i.id_cours = c.id_cours"| C1
```

*Exécution pas-à-pas de la requête par PostgreSQL :*
1. **`FROM inscription i` :** PostgreSQL prend chaque ligne de la table `inscription`.  
   *Exemple :* `(id_etudiant = 1, id_cours = 101, note = 17.5)`.
2. **`INNER JOIN etudiant e ON i.id_etudiant = e.id_etudiant` :** Le moteur cherche dans la table `etudiant` la ligne où `e.id_etudiant = 1`. Il trouve `Alice` et associe les informations sur la même ligne mémoire.
3. **`INNER JOIN cours c ON i.id_cours = c.id_cours` :** Le moteur cherche dans la table `cours` la ligne où `c.id_cours = 101`. Il trouve `'Bases de Données'`.
4. **`SELECT e.id_etudiant, c.id_cours, e.nom_etudiant, c.nom_cours, i.note` :** Le moteur ne garde que les 5 colonnes demandées et produit la ligne de résultat finale :
   | id_etudiant | id_cours | nom_etudiant | nom_cours | note |
   | :--- | :--- | :--- | :--- | :--- |
   | 1 | 101 | Alice | Bases de Données | 17.5 |

##### 🔍 Focus Approfondi : Que fait exactement la ligne `ON i.id_etudiant = e.id_etudiant` ?

Cette ligne suscite plusieurs interrogations fondamentales :

###### 1. Que fait concrètement cette ligne en coulisses ?
La clause **`ON`** est le **critère de correspondance booléen** (VRAI ou FAUX).  
Le moteur PostgreSQL prend chaque ligne de la table `inscription` et compare sa valeur `id_etudiant` avec les lignes de la table `etudiant` :
- Si `i.id_etudiant = e.id_etudiant` est **VRAI (`TRUE`)** $\to$ les deux lignes sont fusionnées horizontalement pour former une seule grande ligne enrichie.
- Si le test est **FAUX (`FALSE`)** $\to$ les lignes ne sont pas associées.

###### 2. Faut-il y mettre UNIQUEMENT des Clés Primaires ?
**NON, absolument pas !**
En pratique, dans 95% des cas, on compare :
$$\mathbf{Clé\ Étrangère\ (FK) = Clé\ Primaire\ (PK)}$$
- Dans notre exemple : `e.id_etudiant` est la **clé primaire (PK)** de la table `etudiant`.  
  Mais `i.id_etudiant` n'est PAS la clé primaire de la table `inscription` : c'est une **clé étrangère (FK)** qui pointe vers l'étudiant !
- De plus, la clause `ON` accepte **n'importe quelle condition logique valide** en SQL :
  - On peut joindre sur des colonnes sans contrainte de clé (ex: `ON commande.ville_livraison = entrepot.ville`).
  - On peut faire des comparaisons avec des opérateurs différents de l'égalité (`<`, `>`, `<=`, `BETWEEN`) :
    ```sql
    -- Exemple de non-équi-jointure sur un barème de prix :
    ON produit.prix BETWEEN grille_remise.prix_min AND grille_remise.prix_max
    ```

###### 3. Comment faire s'il y a plusieurs IDs dans les tables ?
Deux cas de figure classiques se présentent :
- **Cas A : La relation repose sur une clé composite (plusieurs colonnes nécessaires) :**  
  On relie simplement les conditions avec l'opérateur logique **`AND`** :
  ```sql
  ON a.id_etudiant = b.id_etudiant 
  AND a.annee_scolaire = b.annee_scolaire
  ```
- **Cas B : Une table contient plusieurs colonnes ID pointant vers des rôles différents :**  
  Imaginons une table `trajet (id_trajet, ville_depart_id, ville_arrivee_id)`.  
  Ici, `ville_depart_id` et `ville_arrivee_id` pointent toutes les deux vers la table `ville` !  
  👉 On effectue alors **deux jointures distinctes avec deux alias différents** :
  ```sql
  SELECT t.id_trajet, v_dep.nom AS depart, v_arr.nom AS arrivee
  FROM trajet t
  INNER JOIN ville v_dep ON t.ville_depart_id = v_dep.id_ville
  INNER JOIN ville v_arr ON t.ville_arrivee_id = v_arr.id_ville;
  ```

###### 4. Est-il possible que dès cette étape, l'entièreté d'une table ne soit PAS jointe ?
**OUI, ABSOLUMENT ! C'est même le fonctionnement normal et intentionnel d'un `INNER JOIN` !**

Visualisons pas-à-pas avec un exemple chiffré :
- Imaginons la table **`etudiant`** avec 4 étudiants :
  | `id_etudiant` | `nom_etudiant` |
  | :--- | :--- |
  | **1** | Alice |
  | **2** | Bob |
  | **3** | Charlie *(nouveau, n'a choisi aucun cours)* |
  | **4** | Diane *(n'a choisi aucun cours non plus)* |

- Et la table **`inscription`** avec 2 inscriptions au cours de BDD (`101`) :
  | `id_etudiant` | `id_cours` | `note` |
  | :--- | :--- | :--- |
  | **1** | 101 | 17.5 |
  | **2** | 101 | 15.0 |

**Que fait le moteur lors de `FROM inscription i INNER JOIN etudiant e ON i.id_etudiant = e.id_etudiant` ?**
1. Il prend la ligne d'Alice (`id_etudiant = 1`) $\to$ cherche dans `etudiant` $\to$ trouve Alice (`1 = 1`) $\to$ **Match ✅ (Ligne gardée)**.
2. Il prend la ligne de Bob (`id_etudiant = 2`) $\to$ cherche dans `etudiant` $\to$ trouve Bob (`2 = 2`) $\to$ **Match ✅ (Ligne gardée)**.
3. La table `inscription` n'a plus de lignes. L'opération de jointure s'arrête !

**Qu'est-il arrivé à Charlie (id=3) et Diane (id=4) ?**  
Aucune ligne de la table `inscription` ne contenait `id_etudiant = 3` ou `4`. Comme le test `ON` n'a jamais été vrai pour eux, **Charlie et Diane sont ÉLIMINÉS dès cette étape !**  
La table `etudiant` n'a donc été jointe que pour 50% de ses lignes (2 sur 4). Les deux autres ont été filtrées par l'intersection stricte de l'`INNER JOIN`.

###### 5. Le sens de l'égalité a-t-il une importance ? (`i.id = e.id` vs `e.id = i.id`)
**NON, absolument aucune !**  
L'égalité mathématique est strictement **symétrique** ($A = B \iff B = A$).  
Écrire :
```sql
ON i.id_etudiant = e.id_etudiant
-- est strictement équivalent à :
ON e.id_etudiant = i.id_etudiant
```
L'optimiseur de requêtes PostgreSQL traite les deux écritures à l'identique. Par convention humaine de lecture, on a tendance à placer à gauche la table issue du `FROM` ou du `JOIN` précédent, mais techniquement, inverser l'ordre ne change ni le résultat ni les performances.

###### 6. Peut-on faire une jointure sans condition en écrivant juste `ON e.id_etudiant` ? Et quelle différence avec un OUTER JOIN ?
- **Pourquoi `ON e.id_etudiant` provoque une erreur immédiate :**  
  La clause `ON` attend obligatoirement une **condition booléenne** qui s'évalue à `TRUE` ou `FALSE`. Or, `e.id_etudiant` est un nombre entier (`INTEGER`), pas un booléen.  
  PostgreSQL rejettera la requête avec l'erreur :  
  `ERROR: argument of ON must be type boolean, not type integer`.
- **La vraie jointure sans condition : Le Produit Cartésien (`CROSS JOIN`) :**  
  Si vous souhaitez associer deux tables sans aucune condition de filtre (ou avec `ON TRUE`), vous effectuez un **produit cartésien** :
  ```sql
  SELECT * FROM etudiant CROSS JOIN cours;
  -- ou : FROM etudiant JOIN cours ON TRUE;
  ```
  Chaque étudiant sera alors combiné avec **l'intégralité des cours** du catalogue (multiplication pure $N \times M$). S'il y a 100 étudiants et 50 cours, cela produit $100 \times 50 = 5000$ lignes !
- **Quelle différence avec un `OUTER JOIN` ?**  
  Elle est monumentale :
  - Un **`OUTER JOIN`** (`LEFT JOIN`, `RIGHT JOIN`) **POSSÈDE une condition de liaison** (`ON i.id = e.id`) ! Il cherche les vraies correspondances logiques. Sa seule différence avec `INNER JOIN`, c'est que s'il y a un étudiant sans cours, au lieu de l'éliminer, il le conserve en remplissant les colonnes manquantes du cours avec des `NULL`.
  - Le **`CROSS JOIN`** (sans condition), lui, ne cherche aucune correspondance : il accouple aveuglément chaque ligne de gauche avec toutes les lignes de droite.

###### 7. Peut-on ajouter des conditions supplémentaires dans le `ON` ? (ex: filtrer les IDs entre 3 et 7)
**OUI, tout à fait !** Vous pouvez combiner autant de conditions que vous le souhaitez grâce aux opérateurs logiques comme **`AND`**, **`OR`** et **`BETWEEN`** :

```sql
SELECT e.nom_etudiant, c.nom_cours, i.note
FROM inscription i
INNER JOIN etudiant e 
    ON i.id_etudiant = e.id_etudiant 
   AND e.id_etudiant BETWEEN 3 AND 7 -- Condition supplémentaire sur l'intervalle !
INNER JOIN cours c 
    ON i.id_cours = c.id_cours;
```
*(On peut aussi écrire avec des comparateurs classiques : `AND e.id_etudiant >= 3 AND e.id_etudiant <= 7`).*

> [!TIP]
> **Règle de clarté : `ON` vs `WHERE` pour les filtres supplémentaires**  
> Dans un `INNER JOIN`, filtrer dans le `ON` ou dans le `WHERE` donne **exactement le même résultat final**.  
> Cependant, la bonne pratique de lisibilité en entreprise est :  
> - Réserver le **`ON`** pour les critères d'association entre les tables (`clé = clé`).  
> - Réserver le **`WHERE`** pour les filtres métier sur les données (`WHERE e.id_etudiant BETWEEN 3 AND 7`).  
> *(Attention : cette équivalence n'est vraie que pour `INNER JOIN`. Avec un `LEFT JOIN`, filtrer dans le `ON` ou dans le `WHERE` change radicalement le résultat !)*

---

##### 🚂 Pourquoi n'y a-t-il qu'un seul FROM alors qu'on utilise 3 tables ? (Pourquoi pas 3 FROM ?)
On pourrait se demander :  
> *« Si la requête utilise les 3 tables `inscription`, `etudiant` et `cours`, pourquoi n'écrit-on qu'un seul `FROM inscription` et pas trois `FROM` ? »*

1. **Le `FROM` est la locomotive de départ (La table pivot d'ancrage) :**  
   Dans la grammaire SQL, chaque requête de sélection ne possède **qu'une et une seule clause `FROM`**. Ce `FROM` désigne la table de base à partir de laquelle l'exploration commence (ici `inscription`, car c'est la table centrale qui porte les notes et les identifiants à relier).
2. **Les `JOIN` sont les wagons qui s'accrochent à la locomotive :**  
   Pour ajouter d'autres tables, on ne réécrit pas `FROM`. On utilise **`INNER JOIN ... ON`** pour accrocher chaque table supplémentaire en précisant sa règle de raccordement (`ON`) :

```mermaid
flowchart LR
    F["🚂 TABLE DE DÉPART<br/><b>FROM inscription i</b>"]
    
    J1["🚃 WAGON 1<br/><b>INNER JOIN etudiant e</b><br/>ON i.id_etudiant = e.id_etudiant"]
    J2["🚃 WAGON 2<br/><b>INNER JOIN cours c</b><br/>ON i.id_cours = c.id_cours"]

    F --> J1
    J1 --> J2
```

Toute cette chaîne (`FROM inscription i JOIN etudiant e ... JOIN cours c ...`) forme **un seul et unique grand ensemble de données combinées**.

3. **L'analogie historique (l'ancien SQL-89) :**  
   Dans l'ancien SQL des années 1980, on mettait d'ailleurs toutes les tables dans le `FROM`, séparées par des virgules :  
   `FROM inscription i, etudiant e, cours c`  
   Mais cette syntaxe était dangereuse (en cas d'oubli de la condition dans le `WHERE`, elle générait un produit cartésien $N \times M \times P$). Le standard moderne SQL-92 a donc imposé un seul `FROM` de départ suivi de `INNER JOIN ... ON` explicites.

---

#### 🧠 4. Le Paradoxe SQL : Pourquoi peut-on utiliser les alias dans `SELECT` alors qu'ils sont définis plus bas dans `FROM` ?

En Python ou dans la plupart des langages de programmation, le code est **impératif** et s'exécute séquentiellement de haut en bas :
```python
# ❌ En Python, ceci plante avec : NameError: name 'e' is not defined
print(e.nom)
e = Etudiant("Alice")
```
Alors pourquoi en SQL, écrire `SELECT e.nom ... FROM etudiant e` ne provoque-t-il aucune erreur ?

##### La Réponse : Ordre d'Écriture vs Ordre d'Exécution Réel !
Le langage SQL est un langage **déclaratif** : vous décrivez au SGBD *le résultat attendu*, pas la suite d'instructions matérielles pas-à-pas.  
Le moteur PostgreSQL analyse la requête dans sa globalité, puis l'exécute dans un **ordre logique interne très différent de l'ordre d'écriture** :

```mermaid
flowchart TD
    subgraph ORDRE["Ordre d'Exécution Réel par le Moteur SQL"]
        E1["1. FROM & JOIN<br/>Le moteur charge les tables et DÉFINIT les alias (i, e, c)"]
        E2["2. WHERE<br/>Filtrage des lignes"]
        E3["3. GROUP BY<br/>Regroupement des données"]
        E4["4. HAVING<br/>Filtrage des groupes calculés"]
        E5["5. SELECT<br/>C'est SEULEMENT ici que SELECT extrait et affiche les colonnes !"]
        E6["6. DISTINCT<br/>Élimination des doublons de lignes"]
        E7["7. ORDER BY<br/>Tri des lignes finales"]
        E8["8. LIMIT / OFFSET<br/>Pagination du résultat"]

        E1 --> E2
        E2 --> E3
        E3 --> E4
        E4 --> E5
        E5 --> E6
        E6 --> E7
        E7 --> E8
    end
```

##### 💡 Démystification :
1. La toute première étape exécutée par le moteur SQL est **`FROM & JOIN`** (Étape 1). C'est à ce moment précis que les tables sont inspectées et que les alias **`i`**, **`e`** et **`c`** sont créés et enregistrés dans la table des symboles du SGBD.
2. Lorsque le moteur arrive enfin à l'instruction **`SELECT`** (Étape 5), les alias **`e`**, **`c`** et **`i`** existent déjà depuis longtemps dans sa mémoire de travail !
3. Voilà pourquoi `SELECT e.nom_etudiant` fonctionne parfaitement sans la moindre erreur.

##### ⚠️ Conséquence capitale (Le piège classique du `WHERE`) :
Cette chronologie explique pourquoi vous **ne pouvez PAS** utiliser un alias créé dans le `SELECT` à l'intérieur de la clause `WHERE` :

```sql
-- ❌ ERREUR SQL courante :
-- Note : 'note' est la colonne de la table (notée sur 20).
-- '*' est l'opérateur arithmétique de multiplication : on multiplie par 5 pour obtenir une note sur 100.
SELECT note * 5 AS note_sur_100
FROM inscription
WHERE note_sur_100 >= 50;
-- 💥 Erreur : column "note_sur_100" does not exist !
```
*Pourquoi cette erreur ?*  
Parce que la clause `WHERE` est exécutée à l'**Étape 2**, alors que la colonne alias `note_sur_100` n'est créée qu'à l'**Étape 5** dans le `SELECT` ! À l'étape 2, le moteur ne connaît pas encore ce nom (il faudrait écrire `WHERE (note * 5) >= 50` ou simplement `WHERE note >= 10`).

En revanche, vous pouvez l'utiliser dans le `ORDER BY` car celui-ci s'exécute à l'**Étape 7**, bien après le `SELECT` :
```sql
-- ✅ VALIDE :
SELECT note * 5 AS note_sur_100
FROM inscription
ORDER BY note_sur_100 DESC; -- Fonctionne parfaitement !
```

---

### 6.3 Les Clauses « Quelque chose BY » : `ORDER BY`, `GROUP BY`, `HAVING`, `LIMIT` & Expressions Analytiques

Dans une requête SQL, on ne se contente pas de lister des lignes brutes. On a très souvent besoin de **trier** les résultats (*« les meilleures notes d'abord »*), de **regrouper** les données (*« quelle est la moyenne par cours ? »*) ou de **limiter** l'affichage (*« afficher seulement les 3 premiers »*).

Voici l'anatomie complète d'une requête SQL professionnelle avec toutes ses clauses dans l'ordre où elles doivent être écrites :

```sql
SELECT colonnes, FONCTION_AGREGAT(...)
FROM table_source
[INNER JOIN autre_table ON regle_de_liaison]
[WHERE filtre_sur_lignes_individuelles]
[GROUP BY colonnes_de_regroupement]
[HAVING filtre_sur_groupes_calcules]
[ORDER BY colonne_de_tri [ASC | DESC]]
[LIMIT nombre_de_lignes OFFSET nombre_a_sauter];
```

---

#### 1. La Clause `ORDER BY` : Trier le tableau résultat

Par défaut, une base de données relationnelle renvoie les lignes dans un ordre **imprévisible et non garanti** (principe mathématique des ensembles non ordonnés).  
Pour imposer un ordre d'affichage, on utilise **`ORDER BY`**.

##### Syntaxe & Options :
- **`ASC` (Ascendant / Croissant)** : Valeur par défaut. De $0 \to 9$ et de $A \to Z$.
- **`DESC` (Descendant / Décroissant)** : Du plus grand au plus petit ($9 \to 0$, $Z \to A$).
- **Tri multi-colonnes** : On sépare les critères par une virgule. Le SGBD applique le 2e tri en cas d'égalité sur le 1er.
- **Gestion des valeurs nulles** : `NULLS FIRST` ou `NULLS LAST` (très utile pour que les valeurs manquantes ne viennent pas polluer le haut du classement).

##### Exemples concrets :
```sql
-- 1. Afficher les étudiants par ordre alphabétique de leur nom :
SELECT nom_etudiant, email 
FROM etudiant 
ORDER BY nom_etudiant ASC;

-- 2. Afficher le classement des notes du cours de BDD de la meilleure à la moins bonne :
SELECT e.nom_etudiant, i.note
FROM inscription i
INNER JOIN etudiant e ON i.id_etudiant = e.id_etudiant
WHERE i.id_cours = 101
ORDER BY i.note DESC;

-- 3. Tri combiné : par note décroissante, puis par nom alphabétique en cas d'ex æquo :
SELECT e.nom_etudiant, i.note
FROM inscription i
INNER JOIN etudiant e ON i.id_etudiant = e.id_etudiant
ORDER BY i.note DESC, e.nom_etudiant ASC;
```

---

#### 2. La Clause `GROUP BY` : Regrouper et Calculer des Statistiques par Paquet

La clause **`GROUP BY`** permet de fusionner plusieurs lignes partageant une même valeur pour former des **groupes** et exécuter des calculs synthétiques sur chaque groupe.

##### 🧮 Les 5 Grandes Fonctions d'Agrégation :
Lorsqu'on regroupe des lignes, on applique des fonctions mathématiques sur les paquets formés :

| Fonction | Rôle | Exemple d'utilisation |
| :--- | :--- | :--- |
| **`COUNT(*)`** ou **`COUNT(colonne)`** | Compte le nombre de lignes dans le groupe. | `COUNT(id_etudiant)` $\to$ Nombre d'inscrits. |
| **`AVG(colonne)`** | Calcule la moyenne arithmétique (*Average*). | `AVG(note)` $\to$ Moyenne de la classe. |
| **`SUM(colonne)`** | Fait la somme totale des valeurs numériques. | `SUM(nb_heures)` $\to$ Total des heures travaillées. |
| **`MIN(colonne)`** | Retourne la plus petite valeur du groupe. | `MIN(note)` $\to$ La note la plus basse. |
| **`MAX(colonne)`** | Retourne la plus grande valeur du groupe. | `MAX(note)` $\to$ La note la plus haute. |

##### ⚠️ La Règle d'Or Absolue du `GROUP BY` (Le Piège n°1 des débutants) :
> [!CAUTION]
> **Toute colonne présente dans le `SELECT` qui N'EST PAS enfermée dans une fonction d'agrégation DOIT obligatoirement figurer dans la clause `GROUP BY` !**

*Pourquoi cette règle ?*  
Imaginons un cours de BDD avec 30 étudiants. Si vous demandez au moteur :
```sql
-- ❌ ERREUR SQL IMMÉDIATE :
SELECT c.nom_cours, e.nom_etudiant, AVG(i.note)
FROM inscription i
INNER JOIN cours c ON i.id_cours = c.id_cours
INNER JOIN etudiant e ON i.id_etudiant = e.id_etudiant
GROUP BY c.nom_cours;
```
Le SGBD va créer **une seule ligne pour le cours de BDD**.  
Il sait calculer la moyenne (`AVG(i.note)`). Mais que doit-il mettre dans la case `e.nom_etudiant` sur cette unique ligne ? Le nom d'Alice ? De Bob ? De Charlie ? **C'est impossible à trancher.**  
PostgreSQL plantera immédiatement : `ERROR: column "e.nom_etudiant" must appear in the GROUP BY clause or be used in an aggregate function`.

##### ✅ Exemple correct : Tableau de bord statistique par cours
```sql
SELECT 
    c.titre               AS nom_cours,
    COUNT(i.id_etudiant)  AS nb_etudiants,
    ROUND(AVG(i.note), 2) AS moyenne_promo,
    MIN(i.note)           AS note_min,
    MAX(i.note)           AS note_max
FROM cours c
INNER JOIN inscription i ON c.id_cours = i.id_cours
GROUP BY c.titre
ORDER BY moyenne_promo DESC;
```

###### 🔍 Décomposition Visuelle : Comment le moteur exécute ce `GROUP BY` pas à pas

Pour comprendre la magie du `GROUP BY`, imaginez l'action du moteur comme un tri de copies d'examen dans des boîtes en carton :

**1. Étape `FROM & INNER JOIN` : La table brute intermédiaire**  
Le moteur associe les cours et les inscriptions. On obtient une liste plate de 9 lignes individuelles :

| `c.titre` | `i.id_etudiant` | `i.note` |
| :--- | :---: | :---: |
| Bases de Données & Modélisation | 1 (Alice) | 18.50 |
| Bases de Données & Modélisation | 2 (Bob) | 12.00 |
| Bases de Données & Modélisation | 3 (Charlie) | 09.00 |
| Bases de Données & Modélisation | 4 (Diane) | 19.00 |
| Algorithmes & Structures | 1 (Alice) | 16.00 |
| Algorithmes & Structures | 3 (Charlie) | 11.00 |
| Mécanique des Fluides | 2 (Bob) | 15.50 |
| Algèbre Linéaire Avancée | 1 (Alice) | 14.00 |
| Algèbre Linéaire Avancée | 4 (Diane) | 17.50 |

**2. Étape `GROUP BY c.titre` : La mise en boîtes (L'effondrement des lignes)**  
Le moteur prend 4 boîtes en carton étiquetées avec le nom de chaque cours, et y jette les copies correspondantes :
- 📦 **Boîte "Algèbre Linéaire Avancée"** $\to$ Contient 2 copies : `[14.00, 17.50]`
- 📦 **Boîte "Mécanique des Fluides"** $\to$ Contient 1 copie : `[15.50]`
- 📦 **Boîte "Bases de Données & Modélisation"** $\to$ Contient 4 copies : `[18.50, 12.00, 09.00, 19.00]`
- 📦 **Boîte "Algorithmes & Structures"** $\to$ Contient 2 copies : `[16.00, 11.00]`

**3. Étape `SELECT` : Le calcul d'agrégation sur chaque boîte**  
Pour **chaque boîte**, le moteur produit **une seule ligne de résultat** en ouvrant la boîte et en appliquant les calculs :
- `c.titre` : L'étiquette écrite sur la boîte (valeur commune à tout le paquet).
- `COUNT(i.id_etudiant)` : Il compte le nombre de copies dans la boîte.
- `ROUND(AVG(i.note), 2)` : Il additionne les notes de la boîte, divise par le nombre de copies, et arrondit à 2 décimales.
- `MIN(i.note)` : Il extrait la note la plus basse de la boîte.
- `MAX(i.note)` : Il extrait la note la plus haute de la boîte.

**4. Étape `ORDER BY moyenne_promo DESC` : Le classement final**  
Les 4 lignes synthétiques obtenues sont classées de la plus forte moyenne à la plus faible :

| `nom_cours` | `nb_etudiants` | `moyenne_promo` | `note_min` | `note_max` |
| :--- | :---: | :---: | :---: | :---: |
| **Algèbre Linéaire Avancée** | 2 | **15.75** | 14.00 | 17.50 |
| **Mécanique des Fluides** | 1 | **15.50** | 15.50 | 15.50 |
| **Bases de Données & Modélisation** | 4 | **14.63** | 09.00 | 19.00 |
| **Algorithmes & Structures** | 2 | **13.50** | 11.00 | 16.00 |

##### 🧩 Peut-on grouper par PLUSIEURS colonnes ? (`GROUP BY col1, col2`)

> [!TIP]
> **OUI, absolument !** On peut grouper par 2, 3 ou autant de colonnes que nécessaire en les séparant par des virgules :
> ```sql
> GROUP BY colonne_1, colonne_2
> ```

###### Comment ça marche ?
En reprenant l'analogie des cartons : au lieu d'écrire un seul critère sur le carton, on écrit **la combinaison unique** des deux critères. Deux lignes ne finissent dans le même carton que si **les deux valeurs sont identiques à la fois**.

Par exemple, si on veut connaître le nombre d'inscriptions et la moyenne **par département ET par statut d'étudiant** :
```sql
SELECT 
    d.nom_dept,
    e.statut,
    COUNT(i.id_etudiant)  AS nb_inscrits,
    ROUND(AVG(i.note), 2) AS moyenne_note
FROM inscription i
INNER JOIN cours c ON i.id_cours = c.id_cours
INNER JOIN enseignant ens ON c.id_enseignant = ens.id_enseignant
INNER JOIN departement d ON ens.id_dept = d.id_dept
INNER JOIN etudiant e ON i.id_etudiant = e.id_etudiant
GROUP BY d.nom_dept, e.statut
ORDER BY d.nom_dept, e.statut;
```

Résultat : Le moteur crée un sous-groupe pour chaque croisement `(nom_dept, statut)` :
| `nom_dept` | `statut` | `nb_inscrits` | `moyenne_note` |
| :--- | :--- | :---: | :---: |
| Génie Mécanique | actif | 1 | 15.50 |
| Informatique | actif | 6 | 14.42 |
| Mathématiques | actif | 2 | 15.75 |

###### Cas d'usage n°1 en entreprise : Le motif `GROUP BY id, nom`
Pourquoi voit-on très souvent dans les projets professionnels :
```sql
SELECT c.id_cours, c.titre, COUNT(i.id_etudiant)
FROM cours c
INNER JOIN inscription i ON c.id_cours = i.id_cours
GROUP BY c.id_cours, c.titre; -- 👈 Deux colonnes ici !
```
1. **Sécurité anti-doublons (homonymes) :** Deux cours différents pourraient avoir le même titre (ex: deux cours intitulés *"Séminaire"* au semestre 1 et semestre 2 avec deux IDs distincts 205 et 206). Si on groupait uniquement par `c.titre`, le moteur fusionnerait ces deux cours par erreur ! En groupant par `c.id_cours, c.titre`, chaque cours physique reste bien séparé.
2. **Respect de la règle du `SELECT` :** Comme on a affiché à la fois `c.id_cours` et `c.titre` dans le `SELECT` (sans fonction d'agrégation), les deux colonnes doivent obligatoirement figurer dans le `GROUP BY`.

---

#### 3. 🥊 Le Duel : `WHERE` vs `HAVING` (Deux manières de filtrer)

C'est une question classique : *« Pourquoi existe-t-il `HAVING` si on a déjà `WHERE` ? »*

| Clause | Quand s'exécute-t-elle ? | Sur quoi porte le filtre ? | Peut-elle contenir un `AVG`, `SUM`, `COUNT` ? |
| :--- | :--- | :--- | :---: |
| **`WHERE`** | **AVANT** le regroupement | Filtre les **lignes individuelles** de la table | ❌ **NON, strictement interdit** |
| **`HAVING`** | **APRÈS** le regroupement | Filtre les **groupes synthétiques calculés** | ✅ **OUI, c'est son rôle !** |

##### Illustration du piège :
```sql
-- ❌ ERREUR : Le WHERE s'exécute avant que la moyenne n'existe !
SELECT c.nom_cours, AVG(i.note)
FROM inscription i
INNER JOIN cours c ON i.id_cours = c.id_cours
WHERE AVG(i.note) >= 12 -- 💥 Erreur : aggregate functions are not allowed in WHERE
GROUP BY c.nom_cours;

-- ✅ VALIDE : On filtre les groupes formés avec HAVING !
SELECT c.nom_cours, AVG(i.note) AS moyenne
FROM inscription i
INNER JOIN cours c ON i.id_cours = c.id_cours
GROUP BY c.nom_cours
HAVING AVG(i.note) >= 12; -- Filtre seulement les cours dont la moyenne calculée est >= 12
```

---

#### 4. `LIMIT` et `OFFSET` : Découpage et Pagination

Ces deux mots-clés s'exécutent en toute fin de requête (Étape 8) :
- **`LIMIT n`** : Restreint le résultat aux $n$ premières lignes (ex: Top 3 des meilleures notes).
- **`OFFSET s`** : Saute les $s$ premières lignes avant de commencer à afficher (très utilisé dans les applications web pour gérer les pages : page 1 = `LIMIT 20 OFFSET 0`, page 2 = `LIMIT 20 OFFSET 20`...).

```sql
-- Afficher le Top 3 (Podium) des meilleures notes de l'école :
SELECT e.nom_etudiant, c.nom_cours, i.note
FROM inscription i
INNER JOIN etudiant e ON i.id_etudiant = e.id_etudiant
INNER JOIN cours c ON i.id_cours = c.id_cours
ORDER BY i.note DESC
LIMIT 3;
```

---

#### 5. Expressions Analytiques Incontournables : `COALESCE`, `CASE WHEN` et `TO_CHAR`

Dans les requêtes de reporting (`LEFT JOIN` + `GROUP BY`), trois expressions complètent la boîte à outils DQL :
* **`COALESCE(expr1, expr2, ...)` :** renvoie la première valeur non `NULL` de la liste — indispensable pour remplacer un `NULL` issu d'un `LEFT JOIN` par un libellé propre (ex. `COALESCE(ens.nom, 'Non assigné')`).
* **`CASE WHEN ... THEN ... ELSE ... END` :** exprime une logique conditionnelle directement en SQL, notamment pour l'**agrégation conditionnelle** (`SUM(CASE WHEN ... THEN 1 ELSE 0 END)`) permettant de compter un sous-ensemble sans multiplier les requêtes.
* **`TO_CHAR(date, 'YYYY-MM-DD')` :** formate proprement une date ou un nombre en texte (ex. combiné avec `COALESCE(TO_CHAR(MAX(date_inscription), 'YYYY-MM-DD'), 'Aucune')`).

```sql
SELECT
    c.titre,
    COALESCE(ens.nom, 'Non assigné') AS responsable,
    COUNT(i.id_etudiant) AS total_inscrits,
    SUM(CASE WHEN i.note >= 10 THEN 1 ELSE 0 END) AS nb_admis,
    COALESCE(TO_CHAR(MAX(i.date_inscription), 'YYYY-MM-DD'), 'Aucune') AS derniere_inscription
FROM cours c
LEFT JOIN enseignant ens ON c.id_enseignant = ens.id_enseignant
LEFT JOIN inscription i  ON c.id_cours = i.id_cours
GROUP BY c.id_cours, c.titre, ens.nom
ORDER BY total_inscrits DESC;
```

---

#### 🧭 6. La Boîte à Outils DQL Récapitulative

| Mot-clé SQL | Rôle en 1 phrase | Ordre d'écriture | Ordre réel d'exécution |
| :--- | :--- | :---: | :---: |
| **`FROM` & `JOIN ... ON`** | Charge les tables sources et tisse les liaisons de clés | 2 | **1er (en premier)** |
| **`WHERE`** | Élimine les lignes individuelles hors critères | 4 | **2e** |
| **`GROUP BY`** | Rassemble les lignes en paquets selon des valeurs communes | 5 | **3e** |
| **`HAVING`** | Élimine les paquets dont les agrégats ne satisfont pas le seuil | 6 | **4e** |
| **`SELECT`** | Extrait les colonnes et calcule les expressions / alias | **1er** | **5e** |
| **`DISTINCT`** | Supprime les doublons éventuels du résultat | 1 | **6e** |
| **`ORDER BY`** | Trie les lignes finales par ordre croissant ou décroissant | 7 | **7e** |
| **`LIMIT` / `OFFSET`** | Conserve uniquement une fenêtre de lignes pour l'affichage | 8 | **8e (en dernier)** |

---

### 6.4 Analyse Critique d'un Script SQL Imparfait : Erreurs Courantes & Corrections

Lorsqu'on écrit ou reprend un script SQL issu d'un brouillon de travail, plusieurs défauts classiques (copier-coller hâtifs, nommages incohérents, contraintes manquantes) se glissent fréquemment dans le schéma. Voici l'analyse détaillée de trois erreurs typiques rencontrées sur un modèle `client` / `projet` / `affectation`, accompagnées de leurs corrections.

#### ⚠️ Erreurs identifiées et corrections :

1. **Erreur de copier-coller de documentation externe :**
   ```sql
   -- Ligne parasite issue d'un copier-coller hâtif :
   city varchar(80) references cities(name),
   ```
   *Explication :* Ligne résiduelle collée par inadvertance depuis la documentation officielle PostgreSQL ! Elle n'a aucun rapport avec le sujet et provoque une erreur de syntaxe ou de référence inexistante. Elle doit être éliminée.

2. **Incohérence des noms de colonnes :**
   Dans un script mal harmonisé, `client` déclare par exemple la colonne `code`, tandis que `projet` déclare `codeClient` et `affectation` déclare `codeProjet`.  
   *Bonne pratique :* Adopter le standard **`snake_case`** uniforme :
   - `client(code_client, nom)`
   - `projet(code_projet, nom, code_client)`
   - `affectation(matricule, code_projet, nb_heures)`

3. **Absence de contraintes d'intégrité :**
   - Un nom d'employé ne doit jamais être `NULL` (`NOT NULL`).
   - Un nombre d'heures ne peut pas être négatif : ajout de `CHECK (nb_heures >= 0)`.

---

### 6.5 Le Duel des Requêtes : Syntaxe SQL-89 vs Syntaxe Moderne SQL-92

#### ❌ Syntaxe SQL-89 (Jointure implicite dans le WHERE) — Déconseillée :
```sql
SELECT projet.nom, client.nom 
FROM client, projet 
WHERE client.code = projet.codeclient;
```
> **Pourquoi c'est une mauvaise pratique :**
> 1. **Risque critique d'oubli :** Si le développeur oublie la clause `WHERE`, le SGBD exécute un **produit cartésien** géant ($N \times M$ lignes), saturant le serveur et la mémoire.
> 2. **Mélange des responsabilités :** Le `WHERE` mélange les jointures physiques et les filtres métier (ex: `WHERE client.code = projet.codeclient AND client.nom = 'Intamin'`).

#### ✅ Syntaxe SQL-92 (Jointure explicite `INNER JOIN ... ON`) — Standard Professionnel :
```sql
SELECT 
    p.nom AS nom_projet,
    c.nom AS nom_client
FROM projet p
INNER JOIN client c ON p.code_client = c.code_client;
```
> **Pourquoi c'est la norme moderne :**
> - La relation de liaison est isolée dans la clause `ON`.
> - La clause `WHERE` est réservée exclusivement aux filtres métier.
> - Lisibilité immédiate pour les requêtes complexes à 4 ou 5 tables.

---

### 6.6 Exemple de Multi-Jointure Analytique (3 Tables)
Retrouver le temps total passé par chaque salarié sur chaque projet et pour quel client :

```sql
SELECT 
    e.nom AS employe,
    p.nom AS projet,
    c.nom AS client,
    a.nb_heures
FROM affectation a
INNER JOIN employe e ON a.matricule = e.matricule
INNER JOIN projet  p ON a.code_projet = p.code_projet
INNER JOIN client  c ON p.code_client = c.code_client
ORDER BY e.nom, a.nb_heures DESC;
```

---

## 7. TCL (*Transaction Control Language*) — Transactions, Garanties ACID & Concurrence en PostgreSQL

Lorsqu'une application ou un script exécute plusieurs écritures liées entre elles (créer une entité parente puis ses lignes enfants, transférer un budget entre deux comptes, synchroniser un lot CSV), un plantage au milieu ne doit jamais laisser la base dans un état bancal. C'est le rôle du **TCL** (*Transaction Control Language*) et du modèle **ACID**.

---

### 7.1 Qu'est-ce qu'une Transaction SQL ? Cycle de Vie, Commandes & DDL Transactionnel

Une **transaction** est un **bloc indivisible d'une ou plusieurs requêtes SQL** exécuté selon la règle du **« tout ou rien »**.

* **Illustration concrète :** imaginez l'enregistrement d'une opération complète touchant trois tables (`mission`, `mission_instrument`, `echantillon` — ou `etudiant`, `dossier_administratif`, `inscription`). Si l'étape 1 réussit mais que l'étape 3 échoue à cause d'une contrainte `CHECK` ou d'un doublon `UNIQUE` :
  * **Sans transaction :** la base reste dans un état incohérent avec une ligne parente incomplète.
  * **Avec transaction :** PostgreSQL **rembobine intégralement** (`ROLLBACK`) comme si rien n'avait été exécuté ; si tout réussit, il **valide l'ensemble en une seule fois** (`COMMIT`).

```mermaid
flowchart LR
    START["État cohérent initial"] -->|"BEGIN;"| TX["Transaction en cours (modifications provisoires, invisibles aux autres clients)"]
    TX -->|"Tout réussit -> COMMIT;"| OK["Nouvel état cohérent (durable dans le WAL, visible par tous)"]
    TX -->|"Erreur ou annulation -> ROLLBACK;"| KO["Retour exact à l'état initial (tout est annulé)"]
    TX -.->|"SAVEPOINT sp1 / ROLLBACK TO sp1"| TX
```

| Commande TCL | Rôle exact |
| :--- | :--- |
| **`BEGIN;`** *(ou `START TRANSACTION;`)* | Démarre une nouvelle transaction. Toutes les modifications suivantes sont provisoires et isolées. |
| **`COMMIT;`** | Valide définitivement toutes les opérations depuis `BEGIN` et les rend visibles aux autres connexions. |
| **`ROLLBACK;`** | Annule intégralement toutes les opérations depuis `BEGIN` et rétablit l'état antérieur. |
| **`SAVEPOINT sp1;`** | Pose un jalon de sauvegarde intermédiaire à l'intérieur d'une transaction active. |
| **`ROLLBACK TO SAVEPOINT sp1;`** | Annule **uniquement** les opérations effectuées après `sp1`, sans perdre le début de la transaction (qui reste active). |
| **`RELEASE SAVEPOINT sp1;`** | Supprime un jalon devenu inutile (ses effets restent dans la transaction en cours). |

> [!IMPORTANT]
> **Spécificité majeure de PostgreSQL : le DDL est 100 % transactionnel !**  
> Contrairement à d'autres SGBD (comme MySQL ou Oracle, où un `CREATE TABLE` ou `ALTER TABLE` force un commit implicite), **PostgreSQL permet d'encadrer même le DDL (`DROP TABLE`, `CREATE TABLE`, `ALTER TABLE`, `CREATE INDEX`) dans `BEGIN; ... COMMIT;`** ! Si une migration de schéma échoue à la 5e table, un `ROLLBACK` restaure l'ancien schéma intact sans aucun résidu.

---

### 7.2 Les 4 Propriétés ACID en Profondeur (avec Exemples SQL)

L'acronyme **ACID** regroupe les quatre garanties fondamentales d'un SGBD relationnel fiable :

| Lettre | Propriété | Définition formelle | Mécanisme concret dans PostgreSQL |
| :---: | :--- | :--- | :--- |
| **A** | **Atomicité** (*Atomicity*) | **Tout ou rien** : soit 100 % des requêtes de la transaction sont appliquées (`COMMIT`), soit 0 % (`ROLLBACK`). | Journaux d'annulation et validation atomique (`BEGIN` / `COMMIT` / `ROLLBACK` sur DML comme sur DDL). |
| **C** | **Cohérence** (*Consistency*) | Une transaction fait toujours passer la base d'un état **valide** à un autre état **valide** : aucune règle d'intégrité ne peut être violée à l'issue du `COMMIT`. | Vérification systématique de toutes les contraintes (`PK`, `FK`, `ON DELETE`, `UNIQUE`, `NOT NULL`, `CHECK`, triggers). |
| **I** | **Isolation** (*Isolation*) | Les transactions concurrentes ne se perturbent pas : aucun client ne voit les écritures provisoires non validées d'un autre client. | Architecture **MVCC** (*Multi-Version Concurrency Control*) : chaque transaction lit un instantané cohérent sans bloquer les lecteurs. |
| **D** | **Durabilité** (*Durability*) | Dès que `COMMIT` est confirmé au client, les données sont **persistées de façon permanente**, même en cas de panne électrique ou d'arrêt brutal du serveur. | Écriture synchrone dans le journal **WAL** (*Write-Ahead Log*) sur disque avant de retourner la confirmation du `COMMIT`. |

#### 🧪 Exemple SQL 1 — Atomicité + Cohérence (`ROLLBACK` sur violation `CHECK`)
```sql
BEGIN;

-- Étape 1 : réussit temporairement dans la transaction
INSERT INTO etudiant (id_etudiant, nom, prenom, email, date_naissance)
VALUES (99, 'Test', 'Atomicite', 'test.acid@etu.fr', '2003-01-01');

-- Étape 2 : échoue car bourse_echelon = -5 viole CHECK (bourse_echelon BETWEEN 0 AND 7)
INSERT INTO dossier_administratif (id_dossier, id_etudiant, num_secu, bourse_echelon, contact_urgence)
VALUES (999, 99, '999999999999999', -5, 'Contact Test');

-- PostgreSQL place la transaction en état d'erreur ("current transaction is aborted") :
-- on annule tout proprement
ROLLBACK;

-- Vérification : retourne 0 ligne (aucun étudiant orphelin laissé en base)
SELECT COUNT(*) FROM etudiant WHERE id_etudiant = 99;
```

#### 🧪 Exemple SQL 2 — Récupération partielle avec `SAVEPOINT`
```sql
BEGIN;

INSERT INTO departement (id_dept, nom, batiment, budget)
VALUES (10, 'Robotique', 'Bâtiment Turing', 80000.00);

SAVEPOINT apres_creation_dept;

-- Tentative risquée (ex. doublon ou contrainte violée) :
-- en cas d'erreur, on revient uniquement au jalon sans perdre le département 10
ROLLBACK TO SAVEPOINT apres_creation_dept;

COMMIT; -- Le département 10 est validé durablement
```

---

### 7.3 Concurrence, MVCC & Niveaux d'Isolation PostgreSQL

En production, des dizaines ou milliers de connexions lisent et écrivent simultanément. La norme SQL définit **3 anomalies de lecture concurrente** :
1. **Lecture sale (*Dirty Read*) :** lire des données modifiées par une autre transaction **non encore commitée** (qui pourrait ensuite faire un `ROLLBACK`).
2. **Lecture non répétable (*Non-Repeatable Read*) :** relire une même ligne deux fois dans la même transaction et obtenir deux valeurs différentes parce qu'une autre transaction l'a modifiée et commitée entre-temps.
3. **Lecture fantôme (*Phantom Read*) :** réexécuter la même requête filtrée (`WHERE ...`) dans une transaction et voir apparaître ou disparaître des lignes insérées/supprimées et commitées par une autre transaction entre-temps.

#### Tableau des Niveaux d'Isolation dans PostgreSQL (`SET TRANSACTION ISOLATION LEVEL ...`)

| Niveau d'isolation SQL | Lecture sale (*Dirty Read*) | Lecture non répétable | Lecture fantôme | Usage recommandé |
| :--- | :---: | :---: | :---: | :--- |
| **`READ UNCOMMITTED`** | ❌ Impossible *(PG applique `READ COMMITTED`)* | Possible | Possible | Non distinct de `READ COMMITTED` en PostgreSQL : les lectures sales n'y existent **jamais**. |
| **`READ COMMITTED`** *(défaut PostgreSQL)* | ❌ Impossible | Possible | Possible | Standard pour la grande majorité des applications : chaque requête ne voit que les données déjà commitées au moment où elle démarre. |
| **`REPEATABLE READ`** | ❌ Impossible | ❌ Impossible | ❌ Impossible *(en PG grâce au MVCC)* | Idéal pour générer un rapport statistique cohérent sur un instantané figé de la base au début de la transaction. |
| **`SERIALIZABLE`** | ❌ Impossible | ❌ Impossible | ❌ Impossible | Isolation maximale (équivalente à une exécution séquentielle stricte). L'application doit prévoir de **relancer la transaction** si PostgreSQL détecte un conflit de sérialisation (`SQLSTATE 40001`). |

> [!TIP]
> **Comment prouver concrètement l'Isolation en 2 connexions ?**  
> Ouvrez deux sessions indépendantes (**Connexion 1** et **Connexion 2**) sur la même base PostgreSQL :
> 1. **Connexion 1** lance `BEGIN;` puis `INSERT INTO ...` (sans `COMMIT`). Elle voit **`1` ligne** dans sa propre transaction.
> 2. **Connexion 2** exécute simultanément `SELECT COUNT(*) ...` : elle voit **`0` ligne** (aucune *dirty read*).
> 3. Dès que **Connexion 1** exécute `COMMIT;`, **Connexion 2** relance le `SELECT` et voit immédiatement **`1` ligne** (visibilité atomique + durabilité WAL).

---

## 8. DCL (*Data Control Language*) — Rôles, Privilèges & Sécurité des Accès

Cinquième et dernier pilier du langage SQL, le **DCL** (*Data Control Language* / Langage de Contrôle des Données) gouverne **qui a le droit d'accéder à quels objets** (bases, schémas, tables, vues, séquences) et **quelles opérations** chaque compte est autorisé à exécuter (`SELECT`, `INSERT`, `UPDATE`, `DELETE`, `USAGE`, etc.).

---

### 8.1 Principes et Commandes Fondamentales du DCL (`CREATE ROLE`, `GRANT`, `REVOKE`)

#### 1. Le Modèle de Rôles PostgreSQL et le Principe du Moindre Privilège
Contrairement à certains SGBD qui séparent strictement « utilisateurs » et « groupes », PostgreSQL unifie les deux notions sous le concept de **`ROLE`** :
- Un **rôle de connexion** (*utilisateur*) possède l'attribut **`LOGIN`** (et généralement un mot de passe) : c'est un compte applicatif ou humain qui peut ouvrir une session.
- Un **rôle de groupe** (*sans `LOGIN`*) rassemble un ensemble de privilèges cohérents (ex. `lecteur_pedagogique`, `editeur_scolarite`) que l'on attribue ensuite par héritage à plusieurs rôles de connexion.

> [!IMPORTANT]
> **Règle d'or — Le Principe du Moindre Privilège (*Least Privilege*) :**  
> Une application ou un analyste ne doit **jamais** se connecter en production avec le compte super-utilisateur `postgres`. Chaque rôle ne reçoit que les privilèges **strictement indispensables** à sa mission (par exemple `SELECT` uniquement sur une vue métier dédiée pour un outil de reporting, plutôt qu'un accès complet aux tables brutes).

#### 2. Catalogue des Commandes DCL Essentielles

| Commande DCL | Rôle exact |
| :--- | :--- |
| **`CREATE ROLE nom WITH LOGIN PASSWORD '...';`** | Crée un rôle de connexion (sans `LOGIN`, crée un rôle de groupe). |
| **`GRANT privilège ON objet TO rôle;`** | Accorde un ou plusieurs droits (`SELECT`, `INSERT`, `UPDATE`, `DELETE`, `USAGE`, ou `ALL PRIVILEGES`) sur une table, une vue, une séquence ou un schéma. |
| **`GRANT role_groupe TO role_membre;`** | Fait hériter un rôle utilisateur de l'ensemble des privilèges d'un rôle de groupe. |
| **`REVOKE privilège ON objet FROM rôle;`** | Retire un ou plusieurs privilèges ciblés sans supprimer le rôle. |
| **`REVOKE ALL ON objet FROM rôle;`** | Révoque **l'intégralité** des privilèges détenus par le rôle (ou par le pseudo-rôle `PUBLIC`) sur l'objet visé. |

#### 3. Exemple Concis en PostgreSQL (Rôle de Lecture Seule & Révocation)
```sql
-- 1. Créer un rôle de groupe en lecture seule et un rôle de connexion applicatif
CREATE ROLE lecteur_pedagogique;
CREATE ROLE enseignant_lecteur WITH LOGIN PASSWORD 'mot_de_passe_robuste';

-- 2. Accorder uniquement les privilèges nécessaires (principe du moindre privilège)
GRANT USAGE ON SCHEMA public TO lecteur_pedagogique;
GRANT SELECT ON vue_bulletin_notes TO lecteur_pedagogique;
GRANT lecteur_pedagogique TO enseignant_lecteur;

-- 3. Retirer un privilège ciblé ou révoquer tous les droits sur un schéma
REVOKE SELECT ON vue_bulletin_notes FROM lecteur_pedagogique;
REVOKE ALL ON ALL TABLES IN SCHEMA public FROM enseignant_lecteur;
```

> [!TIP]
> **Mise en pratique complète :**  
> Pour exécuter ce cycle complet (`CREATE ROLE`, `GRANT SELECT` sur une vue, `REVOKE SELECT`) sur un schéma universitaire réel avec vérification via script Python, consultez le [Chapitre 12 : Le Grand Cas Pratique d'Intégration](#12-le-grand-cas-pratique-dintégration--larchitecture-complète-pas-à-pas-de-a-à-z).

---

### 8.2 Sécurité Applicative : Profils (RBAC 3NF), Hachage de Mots de Passe & Articulation DCL

Une application multi-utilisateurs distingue deux niveaux de sécurité complémentaires :
1. **Niveau SGBD (DCL : `CREATE ROLE`, `GRANT`, `REVOKE`) :** contrôle ce que le **compte technique** (ou un analyste connecté à `psql`) a le droit de faire sur les tables, schémas et vues (principe du moindre privilège).
2. **Niveau Applicatif (RBAC en 3NF : tables `profil` + `utilisateur`) :** gère les comptes des utilisateurs finaux et leurs permissions métier (`peut_ecrire`, `peut_supprimer`) sans multiplier les rôles PostgreSQL.
   * **Respect 3NF :** isoler les permissions dans `profil` (`id_profil PK`) évite de dupliquer les droits sur chaque ligne de `utilisateur` (élimine la dépendance transitive `id_utilisateur → nom_profil → droits`).
   * **Mots de passe jamais stockés en clair :** seule une **empreinte cryptographique** (`password_hash`) est enregistrée en base.

```sql
-- Vérification pédagogique en SQL natif PostgreSQL (sans extension) :
SELECT u.id_utilisateur, u.username, p.nom_profil, p.peut_ecrire, p.peut_supprimer
FROM utilisateur u
INNER JOIN profil p ON u.id_profil = p.id_profil
WHERE u.username = %s
  AND u.password_hash = md5(%s);
```

> [!WARNING]
> **Note critique de sécurité pour la production (`md5` vs `Argon2id` / `bcrypt`) :**  
> La fonction native `md5()` est pratique dans un cadre pédagogique pour illustrer le principe du non-stockage en clair sans installer d'extension. En **production réelle**, `MD5` (et même `SHA-256` nu) est **strictement insuffisant** pour les mots de passe : il est trop rapide et non salé, donc vulnérable aux attaques par force brute sur GPU et aux tables arc-en-ciel. On utilise toujours un algorithme **lent, adaptatif et salé individuellement** : **`Argon2id`** (recommandation OWASP actuelle) ou **`bcrypt`** (côté Python via `argon2-cffi` / `bcrypt`, ou extension PostgreSQL `pgcrypto`).

👉 **Implémentation applicative côté Python (`psycopg`) :** pour mettre en œuvre la connexion sécurisée via `.env`, les requêtes paramétrées `%s` (prévention des injections SQL) et le pilotage des transactions en Python, rendez-vous au [Chapitre 11 : Architecture Applicative — Piloter PostgreSQL avec Python (`psycopg`), Ingestion & Environnement `uv`](#11-architecture-applicative--piloter-postgresql-avec-python-psycopg-ingestion--environnement-uv).

---

> ## 🚀 PARTIE III — Sujets Transverses, Performance & Intégration Applicative
>
> *Cette partie mobilise conjointement les cinq piliers du langage SQL (DDL, DML, DQL, TCL et DCL) pour aborder l'optimisation des performances, la modélisation des structures hiérarchiques et en réseau, l'intégration applicative avec Python ainsi que le grand cas pratique complet.*

## 9. Indexation, Plans d'Exécution (`EXPLAIN`) & Optimisation des Performances PostgreSQL

Jusqu'ici, nous avons modélisé nos tables universitaires en **3NF** (`departement`, `enseignant`, `cours`, `etudiant`, `dossier_administratif`, `inscription`), garanti leur intégrité par des contraintes et sécurisé les écritures par des transactions ACID. Mais que se passe-t-il lorsque le volume de données grandit — par exemple lorsque l'établissement accumule des centaines de milliers ou **1 000 000** d'étudiants, d'inscriptions ou de copies d'examens ? Sans **index**, une simple recherche `SELECT ... WHERE` qui semblait instantanée sur 5 lignes peut soudainement lire des dizaines de mégaoctets et ralentir toute l'application.

Ce chapitre part de **zéro** et reste dans la continuité exacte de notre schéma universitaire : comprendre à quoi sert un index, comment il fonctionne physiquement dans PostgreSQL, puis utiliser la commande **`EXPLAIN`** *(de l'anglais « expliquer » — un mot-clé SQL placé devant une requête `SELECT` pour demander à PostgreSQL de dévoiler sa stratégie d'exécution : scan complet ou index, nombre de pages lues, temps réel, au lieu d'afficher uniquement les résultats)*.

---

### 9.1 À quoi sert un index ? L'analogie du livre et le stockage physique (Heap & B-Tree)

#### 📖 1. L'analogie du livre de 1 000 pages
Imaginez le registre papier de l'université : un livre de **1 000 pages** où chaque copie d'examen ou chaque fiche étudiant a été ajoutée au fil de l'eau (sans aucun ordre alphabétique). Vous cherchez la fiche portant la référence **`'COPY-3'`** (ou l'étudiant nommé **`'Dupont'`**) :

* **Sans index (`Seq Scan` — balayage séquentiel) :** vous n'avez aucun moyen de deviner où se trouve `'COPY-3'`. Vous êtes obligé de tourner **toutes les pages, de la page 1 à la page 1 000**, en vérifiant chaque ligne une par une. Le travail est proportionnel au nombre total de lignes : $O(N)$.
* **Avec un index (`Index Scan`) :** vous ouvrez l'**index alphabétique** en fin d'ouvrage. Comme il est **trié**, vous ouvrez au milieu, puis au quart, etc. En **3 ou 4 coups d'œil**, vous lisez : *`'COPY-3' -> Page 412, ligne 8`*. Vous sautez directement à la page 412 ! Le coût devient logarithmique : $O(\log N)$.

> [!IMPORTANT]
> **Définition précise :** Un **index** est une **structure de données auxiliaire**, maintenue séparément de la table principale par PostgreSQL, qui stocke une **copie triée** d'une ou plusieurs colonnes accompagnée de l'**adresse physique exacte** (`ctid`) de chaque ligne dans la table.

#### 🧱 2. Ce qui se passe physiquement sur le disque : Pages, Heap, `ctid` et B-Tree

Avant de parler d'index, regardons **comment PostgreSQL range une table tout à fait normale (SANS aucun index)** sur votre disque dur. Quatre mots suffisent à tout comprendre :

| Terme technique | Image du quotidien | Rôle exact dans PostgreSQL | Existe sans index ? |
| :--- | :--- | :--- | :---: |
| **Page (bloc de 8 Ko)** | Une **boîte en carton** de taille fixe | PostgreSQL découpe tous ses fichiers en tranches identiques de **8 Ko** (`Page 0`, `Page 1`, `Page 2`...), chacune contenant plusieurs dizaines de lignes. Quand il lit une donnée, il charge toujours **au moins 1 page entière** en mémoire : c'est précisément cette unité que la commande de diagnostic **`EXPLAIN`** (détaillée en [9.2](#92-décryptage-pas-à-pas--génération-de-volume-generate_series-et-commande-explain)) appelle un **`buffer`** (`1 buffer = 1 page de 8 Ko`). | ✅ **Oui** |
| **Heap *(« le tas »)*** | Le **classeur principal** (votre table normale) | Ce nom désigne tout simplement **le fichier physique de votre table** (`etudiant`, `evaluation`...). On l'appelle « tas » car PostgreSQL y range chaque `INSERT` là où il reste de la place libre, **sans jamais trier les lignes**. | ✅ **Oui** |
| **`ctid`** | L'**adresse postale** `(n° boîte, n° fiche)` | Coordonnée physique exacte d'une ligne dans le Heap, notée `(numéro_de_page, numéro_de_ligne)`. Exemple : `(2, 1)` signifie *« Page 2, 1re ligne »*. | ✅ **Oui** |
| **Index B-Tree** | Un **répertoire alphabétique séparé** | Un **second fichier**, posé **à côté du Heap** (sans modifier la table), lui aussi découpé en pages de 8 Ko, qui recopie uniquement la colonne indexée **dans l'ordre trié** sous forme d'arbre équilibré avec le `ctid` de chaque ligne. | ❌ **Créé par `CREATE INDEX` (ou PK/UNIQUE)** |

##### A. Sans index : comment fonctionne la base par défaut (uniquement le *Heap* et ses pages)

Même si vous ne créez **aucun index**, votre table `etudiant(id_etudiant, nom, prenom, email, ...)` existe physiquement sous la forme d'un **Heap** découpé en **pages de 8 Ko**.
* **Que contiennent ces pages ?** Les **lignes complètes** de la table avec **toutes leurs colonnes** (`id_etudiant`, `nom`, `prenom`, `email`...), rangées dans le désordre de leur arrivée. Ici, `Martin` et `Bob` ne sont donc pas une colonne indexée : ce sont simplement les colonnes `nom` et `prenom` de la ligne complète de l'étudiant *Bob Martin* (comme dans notre table `etudiant` du schéma universitaire).
* Pour trouver `WHERE nom = 'Dupont'`, PostgreSQL n'a aucun raccourci : il doit ouvrir **toutes les pages les unes après les autres** et inspecter chaque ligne (`Seq Scan`).

```mermaid
flowchart LR
    Q["Requête SANS index<br/>SELECT * FROM etudiant<br/>WHERE nom = 'Dupont'"]

    subgraph HEAP["FICHIER 1 : LA TABLE etudiant = LE HEAP (lignes complètes, non triées, pages de 8 Ko)"]
        direction LR
        P0["Page 0 (8 Ko) - lignes complètes<br/>(0,1) id=2, nom=Martin, prenom=Bob, email=...<br/>(0,2) id=5, nom=Moreau, prenom=Étienne, email=..."]
        P1["Page 1 (8 Ko) - lignes complètes<br/>(1,1) id=3, nom=Bernard, prenom=Charlie, email=...<br/>(1,2) id=4, nom=Dubois, prenom=Diane, email=..."]
        P2["Page 2 (8 Ko) - lignes complètes<br/>(2,1) id=1, nom=Dupont, prenom=Alice, email=... (trouvé)<br/>(2,2) ..."]
        P0 -->|"2. Absent, page suivante"| P1
        P1 -->|"3. Absent, page suivante"| P2
    end

    Q -->|"1. Seq Scan : parcourt<br/>TOUTES les pages"| P0
```

##### B. Avec un index B-Tree : comment les deux fichiers interagissent ensemble

Lorsque vous exécutez `CREATE INDEX idx_etudiant_nom ON etudiant (nom);`, vous demandez à PostgreSQL d'indexer **précisément la colonne `nom`**. PostgreSQL **ne touche pas au Heap** ; il construit à côté un **second fichier séparé** organisé en **arbre équilibré (B-Tree)** :
* **Différence essentielle de contenu entre les 2 fichiers :**
  * **Fichier 2 — l'Index B-Tree (`idx_etudiant_nom`) :** ne contient **QUE les valeurs de la colonne choisie pour être indexée** (`nom` : `'Bernard'`, `'Dubois'`, `'Dupont'`, `'Martin'`, `'Moreau'`), **triées par ordre alphabétique**, chacune accompagnée de son adresse **`ctid`**. Les autres colonnes (`prenom`, `email`, `date_naissance`...) **ne sont pas stockées dans cet index**.
  * **Fichier 1 — le Heap (`etudiant`) :** reste inchangé et continue de stocker **toutes les colonnes complètes** de chaque étudiant.
* **Comment fonctionne l'arbre B-Tree ?**
  * **Racine** *(sommet de l'arbre)* : panneau de direction qui coupe l'alphabet en grandes plages (*« A..L à gauche, M..Z à droite »*).
  * **Nœuds internes** *(niveaux intermédiaires, présents quand il y a beaucoup de lignes)* : affinent le découpage de la même façon.
  * **Feuilles** *(bas de l'arbre)* : contiennent les valeurs triées de la colonne indexée + leur `ctid`, reliées entre elles pour les plages (`BETWEEN`) et les tris (`ORDER BY`).
* **Saut direct vers le Heap :** une fois `nom='Dupont' -> (2, 1)` trouvé dans la feuille, PostgreSQL saute **directement à la Page 2 du Heap** pour lire le reste de la ligne (`prenom='Alice'`, `email='alice@etu.fr'`..., demandés par `SELECT *`), **sans jamais ouvrir les Pages 0 et 1** !

```mermaid
flowchart TB
    Q["Requête AVEC index sur la colonne nom<br/>SELECT * FROM etudiant WHERE nom = 'Dupont'"]

    subgraph BTREE["FICHIER 2 : INDEX B-TREE idx_etudiant_nom (UNIQUEMENT la colonne nom, TRIÉE + ctid)"]
        direction TB
        R["Page Racine (panneau de direction)<br/>A..L : gauche  /  M..Z : droite"]
        F1["Page Feuille gauche (colonne nom triée)<br/>nom='Bernard' -> (1,1)<br/>nom='Dubois' -> (1,2)<br/>nom='Dupont' -> (2,1) (trouvé)"]
        F2["Page Feuille droite (colonne nom triée)<br/>nom='Martin' -> (0,1)<br/>nom='Moreau' -> (0,2)"]
        R -->|"1. D est dans A..L"| F1
        R -.->|"Ignorée"| F2
        F1 <-->|"Chaînage trié (BETWEEN / ORDER BY)"| F2
    end

    subgraph HEAP["FICHIER 1 : LA TABLE etudiant = LE HEAP (inchangé : TOUTES les colonnes de chaque ligne)"]
        direction LR
        P0["Page 0 (8 Ko) - NON LUE<br/>(0,1) id=2, nom=Martin, prenom=Bob, email=bob@etu.fr<br/>(0,2) id=5, nom=Moreau, prenom=Étienne, email=..."]
        P1["Page 1 (8 Ko) - NON LUE<br/>(1,1) id=3, nom=Bernard, prenom=Charlie, email=...<br/>(1,2) id=4, nom=Dubois, prenom=Diane, email=..."]
        P2["Page 2 (8 Ko) - LUE DIRECTEMENT<br/>(2,1) id=1, nom=Dupont, prenom=Alice, email=alice@etu.fr<br/>(2,2) ..."]
    end

    Q -->|"Démarre dans l'index (Index Scan)"| R
    F1 ==>|"2. Saut direct via ctid = (2,1)<br/>pour lire prenom, email, etc."| P2
```

> [!TIP]
> **Vous pouvez observer le `ctid` vous-même dans PostgreSQL !**  
> Chaque table PostgreSQL possède une colonne système cachée nommée `ctid`. Lancez simplement :
> ```sql
> SELECT ctid, id_etudiant, nom, prenom FROM etudiant;
> -- Exemple de sortie : (0,1) | 1 | Dupont | Alice
> ```
> Le premier nombre est le **numéro de page de 8 Ko** dans le Heap, le second est la **position de la ligne dans cette page**. Et pourquoi un B-Tree reste-t-il toujours rapide même avec 1 000 000 de lignes ? Parce que chaque page de 8 Ko de l'arbre contient **plusieurs centaines de clés** :
> * 1 page Racine $\to$ pointe vers ~300 pages internes ;
> * 300 pages internes $\to$ pointent vers ~90 000 pages feuilles ;
> * 90 000 pages feuilles $\to$ indexent facilement **des dizaines de millions de lignes** en seulement **3 à 4 sauts** !

#### 📊 Ordre de grandeur : la logique reste vraie quelle que soit la taille, mais l'écart explose au grand volume

* **Sur une petite table (ex. 5 étudiants dans `etudiant`) :** toute la table tient dans **1 seule page de 8 Ko**. La logique de conception des index reste **exactement la même**, mais le planificateur PostgreSQL choisira souvent un `Seq Scan` parce que lire 1 page d'un coup est plus rapide que lire 1 page d'index + 1 page de table !
* **Sur une grosse table (1 000 000 de lignes) :** l'écart entre $O(N)$ et $O(\log N)$ devient spectaculaire :

| Stratégie PostgreSQL | Complexité | Pages de 8 Ko lues (1 M lignes) | Volume parcouru | Temps typique |
| :--- | :---: | :---: | :---: | :---: |
| **Sans index (`Seq Scan`)** | $O(N)$ | ~10 000 à 12 000 pages | ~80 à 95 Mo | ~40 à 250 ms |
| **Avec B-Tree (`Index Scan`)** | $O(\log N)$ | **~4 pages** *(3 B-Tree + 1 Heap)* | **~32 Ko** | **~0,05 à 0,2 ms** |

👉 Sur **1 000 000 de lignes**, un arbre B-Tree ne nécessite que **3 à 4 sauts** : c'est un facteur d'accélération de **×100 à ×1 000** !

#### 🔑 3. Index implicites vs index explicites : le grand piège PostgreSQL
Avant de créer le moindre index, il faut savoir ce que PostgreSQL crée **déjà tout seul** et ce qu'il **ne crée pas** :

| Contrainte SQL | Index B-Tree créé automatiquement par PostgreSQL ? | Exemple dans notre schéma universitaire |
| :--- | :---: | :--- |
| **`PRIMARY KEY`** | ✅ **Oui** (index unique automatique) | `etudiant(id_etudiant)`, `cours(id_cours)`, `inscription(id_etudiant, id_cours)` — ne **jamais** les ré-indexer ! |
| **`UNIQUE`** | ✅ **Oui** (index unique automatique) | `etudiant(email)`, `cours(code_cours)`, `dossier_administratif(id_etudiant)` et `(num_secu)` sont déjà indexés. |
| **`FOREIGN KEY`** | ❌ **NON !** *(contrairement à MySQL InnoDB)* | **Piège classique !** `enseignant(id_dept)`, `cours(id_enseignant)` et `inscription(id_cours)` n'ont **aucun** index automatique : sans index manuel, les `JOIN` et `DELETE` sur la table parente scannent toute la table enfant. |
| **Colonne filtrée (`WHERE`) / triée (`ORDER BY`)** | ❌ **NON** | Ex. `etudiant(nom, prenom)` ou `evaluation(reference_copie)` : à indexer si le filtre est sélectif. |

---

### 9.2 Décryptage pas-à-pas : génération de volume (generate_series) et commande EXPLAIN

Pour comprendre comment on mesure concrètement le gain d'un index dans PostgreSQL, décortiquons **bloc par bloc** un script typique qui :
1. crée une table d'évaluations/copies (`evaluation`, dans la continuité directe de `etudiant` et `cours`, sans avoir besoin de créer un schéma séparé),
2. la peuple d'un seul coup avec **1 000 000 de lignes** synthétiques grâce à `generate_series()`,
3. interroge le planificateur PostgreSQL avec `EXPLAIN`.

> [!NOTE]
> **Faut-il créer un `CREATE SCHEMA` dédié pour utiliser des index ?**  
> **Non !** Un index vit directement sur n'importe quelle table de votre schéma courant (`public`, `tp_complet`, etc.). Si un exercice utilise `CREATE SCHEMA IF NOT EXISTS ...;`, ce n'est qu'une commodité optionnelle (comme créer un dossier de rangement séparé pour des tests temporaires) — cela n'a aucun lien technique obligatoire avec les index.

#### Bloc 1 — Définir une table avec une colonne métier volontairement non indexée
```sql
CREATE TABLE evaluation (
    id_evaluation   BIGSERIAL PRIMARY KEY,
    reference_copie VARCHAR(30) NOT NULL,
    id_cours        INTEGER NOT NULL,
    id_etudiant     INTEGER NOT NULL,
    date_evaluation TIMESTAMP NOT NULL,
    nb_questions    INTEGER NOT NULL,
    note            NUMERIC(6, 2),
    type_epreuve    VARCHAR(20)
);
```
* **`BIGSERIAL PRIMARY KEY` :** entier auto-incrémenté sur **64 bits** (`BIGINT`, jusqu'à $9{,}22 \times 10^{18}$ lignes, contre 2,1 milliards pour `SERIAL`). Le mot-clé `PRIMARY KEY` crée automatiquement un index B-Tree sur `id_evaluation`, mais **aucune autre colonne** n'est indexée à ce stade.
* **`reference_copie VARCHAR(30) NOT NULL` :** notez l'absence volontaire de `UNIQUE` ! Si l'on ajoutait `UNIQUE`, PostgreSQL créerait immédiatement un index B-Tree implicite sur `reference_copie`, empêchant d'observer le balayage lent (`Seq Scan`) avant indexation.
* **Variété pédagogique des colonnes :**
  * `id_cours` (`1..500`) $\to$ cardinalité moyenne (quelques centaines de cours) ;
  * `id_etudiant` (`1..10000`) $\to$ cardinalité élevée (dix mille étudiants) ;
  * `date_evaluation` (`TIMESTAMP`) $\to$ dates continues sur 1 an (plages `BETWEEN` et tri `ORDER BY`) ;
  * `type_epreuve` (`'ECRIT'`, `'ORAL'`, `'PROJET'`) $\to$ **faible cardinalité** (3 valeurs seulement, ~33 % par valeur).

#### Bloc 2 — Générer 1 000 000 de lignes en une seule requête (`INSERT INTO ... SELECT ... FROM generate_series`)
```sql
INSERT INTO evaluation (
    reference_copie,
    id_cours,
    id_etudiant,
    date_evaluation,
    nb_questions,
    note,
    type_epreuve
)
SELECT
    'COPY-' || i,
    floor(random() * 500)::int + 1,
    floor(random() * 10000)::int + 1,
    TIMESTAMP '2025-01-01'
        + random() * INTERVAL '365 days',
    floor(random() * 10)::int + 1,
    ROUND((5 + random() * 15)::numeric, 2),
    (ARRAY['ECRIT', 'ORAL', 'PROJET'])
        [1 + floor(random() * 3)::int]
FROM generate_series(1, 1000000) AS g(i);

ANALYZE evaluation;
```

Décryptons **chaque expression** de ce générateur PostgreSQL :

| Expression SQL | Rôle et mécanique exacte dans PostgreSQL |
| :--- | :--- |
| **`FROM generate_series(1, 1000000) AS g(i)`** | Fonction génératrice (*Set-Returning Function*) qui produit virtuellement **1 000 000 d'entiers** `i = 1, 2, ..., 1000000` dans une source aliasée `g` de colonne `i`. Insère un million de lignes en quelques secondes au lieu d'exécuter un million d'`INSERT` séparés. |
| **`'COPY-' \|\| i`** | L'opérateur `\|\|` est la **concaténation de texte** SQL : il fabrique `'COPY-1'`, `'COPY-2'`, `'COPY-3'`, ..., `'COPY-1000000'`. |
| **`random()`** | Renvoie un nombre décimal pseudo-aléatoire (`DOUBLE PRECISION`) uniformément réparti dans $[0.0, 1.0[$ *(strictement inférieur à `1.0`)*. |
| **`::int` et `::numeric`** | Syntaxe raccourcie PostgreSQL du **transtypage (*cast*)**, équivalente à `CAST(... AS INTEGER)` ou `CAST(... AS NUMERIC)`. |
| **`floor(random() * 500)::int + 1`** | `random() * 500` donne $[0.0, 500.0[$, `floor(...)` tronque à l'entier inférieur (`0` à `499`), `+ 1` décale vers **`1` à `500`** avec une distribution parfaitement uniforme. |
| **`TIMESTAMP '2025-01-01' + random() * INTERVAL '365 days'`** | **Arithmétique de dates native :** part du `2025-01-01 00:00:00` et lui ajoute un pourcentage aléatoire d'une durée de `365 days`, répartissant les évaluations sur toute l'année 2025. |
| **`ROUND((5 + random() * 15)::numeric, 2)`** | Génère une note entre `5.00` et `20.00` arrondie à 2 décimales (`min + random() * amplitude`). **Pourquoi `::numeric` est-il obligatoire ?** Parce qu'en PostgreSQL, `ROUND(valeur, nb_decimales)` à **2 arguments** n'existe que pour le type exact `NUMERIC`, pas pour `DOUBLE PRECISION` renvoyé par `random()`. Sans `::numeric`, PostgreSQL refuse la requête ! |
| **`(ARRAY['ECRIT', 'ORAL', 'PROJET'])[1 + floor(random() * 3)::int]`** | Crée un tableau littéral de 3 chaînes et tire un élément au hasard. **Pourquoi le `1 +` ?** En SQL / PostgreSQL, **les indices de tableaux commencent à `1`** (`[1]`, `[2]`, `[3]`), et **non à `0`** comme en Python ! `floor(random() * 3)` vaut `0`, `1` ou `2` ; en ajoutant `1`, on obtient uniformément `1`, `2` ou `3`. |
| **`ANALYZE evaluation;`** | Met immédiatement à jour les **statistiques internes** (`pg_statistic` : nombre de lignes, histogrammes, valeurs fréquentes) sur lesquelles le planificateur se base pour choisir son plan d'exécution. |

> [!TIP]
> **Nuance subtile : `(random() * 499)::int + 1` vs `floor(random() * 500)::int + 1`**  
> On rencontre parfois `(random() * 499)::int + 1`. En PostgreSQL, convertir un flottant par `::int` **arrondit au plus proche** au lieu de tronquer : `[0.0, 0.5[` donne `0`, `[0.5, 1.5[` donne `1`, ..., et `[498.5, 499.0[` donne `499`. Les deux extrémités (`1` et `500`) sortent donc **deux fois moins souvent** que les valeurs intérieures ! Préférer `floor(random() * 500)::int + 1` garantit une répartition strictement uniforme.

#### Bloc 3 — Inspecter le plan d'exécution avec `EXPLAIN`
```sql
-- Variante 1 : estimation seule (n'exécute PAS la requête)
EXPLAIN (VERBOSE, BUFFERS)
SELECT * FROM evaluation
WHERE reference_copie = 'COPY-3';

-- Variante 2 : mesure RÉELLE du temps et des blocs de 8 Ko lus (recommandée)
EXPLAIN (ANALYZE, VERBOSE, BUFFERS)
SELECT * FROM evaluation
WHERE reference_copie = 'COPY-3';
```

| Option de `EXPLAIN` | Ce qu'elle fait concrètement |
| :--- | :--- |
| **`EXPLAIN`** *(seul)* | Demande au **planificateur** (*Query Planner*) sa stratégie **prévue** (coûts et lignes **estimés**), **sans exécuter la requête**. |
| **`VERBOSE`** | Ajoute des détails techniques : la liste exacte des colonnes en sortie (`Output: id_evaluation, reference_copie, ...`) et les noms complets qualifiés des tables. |
| **`BUFFERS`** | Compte les **blocs de 8 Ko** lus en mémoire cache PostgreSQL (**`shared hit`**) ou depuis le disque/OS (**`shared read`**). **Subtilité essentielle :** sans `ANALYZE`, `BUFFERS` ne montre que les éventuels buffers du *planificateur*, **pas** ceux lus pendant l'exécution réelle ! |
| **`ANALYZE`** | **Exécute réellement** la requête et ajoute les **vraies mesures** : temps réel (`actual time`, `Execution Time` en ms), nombre réel de lignes (`rows`), boucles (`loops`) et vrais buffers lus. |

> [!WARNING]
> **Précaution vitale avec `EXPLAIN ANALYZE` :**  
> Comme `ANALYZE` **exécute réellement** la requête, ne lancez jamais `EXPLAIN ANALYZE DELETE ...` ou `EXPLAIN ANALYZE UPDATE ...` directement sans protection ! Encadrez toujours l'analyse d'une requête d'écriture dans une transaction annulée :
> ```sql
> BEGIN;
> EXPLAIN (ANALYZE, BUFFERS) DELETE FROM evaluation WHERE reference_copie = 'COPY-3';
> ROLLBACK; -- Annule la suppression tout en conservant le plan mesuré !
> ```

---

### 9.3 Lire un plan d'exécution (EXPLAIN) : Le duel Avant vs Après Index

Voici le résultat typique de `EXPLAIN (ANALYZE, VERBOSE, BUFFERS)` sur `WHERE reference_copie = 'COPY-3'` (1 000 000 de lignes) **avant**, puis **après** la création d'un index B-Tree.

#### 🐢 1. AVANT l'index : `Seq Scan` / `Parallel Seq Scan` (lecture intégrale)

```text
Gather  (cost=1000.00..17642.43 rows=1 width=60) (actual time=0.285..68.412 rows=1 loops=1)
  Output: id_evaluation, reference_copie, id_cours, id_etudiant, date_evaluation, nb_questions, note, type_epreuve
  Workers Planned: 2
  Workers Launched: 2
  Buffers: shared hit=10310
  ->  Parallel Seq Scan on public.evaluation  (cost=0.00..16642.33 rows=1 width=60) (actual time=21.110..61.840 rows=0 loops=3)
        Output: id_evaluation, reference_copie, id_cours, id_etudiant, date_evaluation, nb_questions, note, type_epreuve
        Filter: ((evaluation.reference_copie)::text = 'COPY-3'::text)
        Rows Removed by Filter: 333333
        Buffers: shared hit=10310
Planning Time: 0.140 ms
Execution Time: 68.480 ms
```

**Comment décoder chaque indicateur ?**
* **`Parallel Seq Scan on public.evaluation` :** faute d'index, PostgreSQL lit toute la table du début à la fin (ici en parallèle sur 1 processus principal + 2 *workers* = `loops=3`, regroupés par `Gather`).
* **`cost=0.00..16642.33` :** coût **estimé** en unités abstraites (`coût_démarrage..coût_total`). Ce ne sont **pas** des millisecondes : `1.0` représente environ la lecture séquentielle d'une page de 8 Ko.
* **`rows=1 width=60` :** le planificateur estime renvoyer `1` ligne de `60` octets en moyenne.
* **`Filter: ...` + `Rows Removed by Filter: 333333` (× 3 workers = `999 999` lignes !)** : preuve directe que PostgreSQL a lu puis jeté **999 999 lignes inutiles** pour en garder **1 seule** !
* **`Buffers: shared hit=10310` :** PostgreSQL a inspecté **10 310 blocs de 8 Ko**, soit $10\,310 \times 8\text{ Ko} \approx \mathbf{80{,}5\text{ Mo}}$ parcourus en mémoire (ou lus sur disque si `shared read`) pour une unique ligne !

---

#### ⚡ 2. Création de l'index B-Tree puis APRÈS l'index : `Index Scan`

```sql
CREATE INDEX idx_evaluation_reference_copie
    ON evaluation (reference_copie);

ANALYZE evaluation;

EXPLAIN (ANALYZE, VERBOSE, BUFFERS)
SELECT * FROM evaluation
WHERE reference_copie = 'COPY-3';
```

**Sortie type APRÈS l'index :**
```text
Index Scan using idx_evaluation_reference_copie on public.evaluation  (cost=0.42..8.44 rows=1 width=60) (actual time=0.031..0.033 rows=1 loops=1)
  Output: id_evaluation, reference_copie, id_cours, id_etudiant, date_evaluation, nb_questions, note, type_epreuve
  Index Cond: ((evaluation.reference_copie)::text = 'COPY-3'::text)
  Buffers: shared hit=4
Planning Time: 0.165 ms
Execution Time: 0.058 ms
```

**Le changement radical en 4 points :**
1. **`Index Scan using idx_evaluation_reference_copie` :** la table n'est plus parcourue !
2. **`Index Cond:`** remplace **`Filter:`** : la recherche est résolue **directement dans l'arbre B-Tree** (0 ligne rejetée).
3. **`Buffers: shared hit=4` :** seulement **4 pages de 8 Ko = 32 Ko** lues (3 pages pour descendre le B-Tree + 1 page du *Heap* pour lire la ligne `'COPY-3'`) au lieu de **80,5 Mo** — soit **2 500× moins de données lues** !
4. **`Execution Time: 0.058 ms`** au lieu de **`68.480 ms`** — soit plus de **1 000× plus rapide** !

```mermaid
flowchart LR
    subgraph AVANT["🐢 AVANT index (Seq Scan)"]
        A1["Requête WHERE reference_copie = 'COPY-3'"] --> A2["Lecture des 10 310 pages (80 Mo)<br/>999 999 lignes filtrées et rejetées"] --> A3["~68 ms"]
    end
    subgraph APRES["⚡ APRÈS index B-Tree (Index Scan)"]
        B1["Requête WHERE reference_copie = 'COPY-3'"] --> B2["Descente B-Tree (3 pages)<br/>+ 1 accès direct Heap (32 Ko)"] --> B3["~0.06 ms (x1000 !)"]
    end
```

---

#### 🗺️ 3. Les 4 grandes méthodes d'accès visibles dans `EXPLAIN`

| Nœud `EXPLAIN` | Mécanisme interne PostgreSQL | Quand PostgreSQL le choisit-il ? |
| :--- | :--- | :--- |
| **`Seq Scan`** *(ou `Parallel Seq Scan`)* | Lit séquentiellement toutes les pages de la table du début à la fin. | Pas d'index adapté, petite table, ou requête qui renvoie une **grande proportion** des lignes (ex. > 15–20 %). |
| **`Index Scan`** | Descend l'arbre d'index, récupère les pointeurs `ctid`, puis va chercher les lignes complètes dans la table (*Heap*). | **Haute sélectivité** (peu de lignes correspondent) ou besoin de préserver l'ordre de tri de l'index (`ORDER BY ... LIMIT`). |
| **`Index Only Scan`** | Répond à la requête **uniquement depuis l'index**, sans même lire la table (*Heap Fetches: 0* après `VACUUM` sur la *Visibility Map*). | Toutes les colonnes du `SELECT` et du `WHERE` figurent déjà dans l'index (ex. via **`INCLUDE`**). |
| **`Bitmap Index Scan` + `Bitmap Heap Scan`** | 1) Parcourt l'index pour dresser en RAM une **carte de bits** des pages contenant des lignes valides ; 2) lit chaque page du *Heap* **une seule fois dans l'ordre physique**. | Volume **intermédiaire** (quelques centaines à quelques milliers de lignes) : évite de relire aléatoirement la même page de multiples fois. |

---

### 9.4 Types d'index PostgreSQL & stratégies avancées (Composite, Couvrant INCLUDE, Partiel, Expression)

#### 🧰 1. Les 5 familles d'index PostgreSQL

| Type (`USING ...`) | Opérateurs accélérés | Cas d'usage idéal |
| :--- | :--- | :--- |
| **`BTREE`** *(par défaut)* | `=`, `<`, `<=`, `>`, `>=`, `BETWEEN`, `IN`, `IS NULL`, `ORDER BY`, `LIKE 'Dup%'` *(préfixe fixe)* | **95 % des cas** : nombres, textes, dates, clés primaires, clés étrangères, tris et plages. |
| **`HASH`** | `=` *(égalité stricte uniquement)* | Rarement nécessaire aujourd'hui (le B-Tree moderne de PostgreSQL est quasiment aussi rapide et beaucoup plus polyvalent). |
| **`GIN`** *(Generalized Inverted Index)* | `@>`, `?`, `&&`, `@@` | Colonnes contenant **plusieurs valeurs** : `JSONB`, tableaux `ARRAY`, recherche plein texte (`tsvector`) ou motifs `%texte%` via l'extension `pg_trgm`. |
| **`GiST`** *(Generalized Search Tree)* | Recouvrement, proximité, inclusions | Géométrie (`PostGIS`), intervalles de dates (`daterange`), hiérarchies `ltree` (voir [Chapitre 10.2.2](#1022-méthode-2--le-chemin-matérialisé-materialized-path--postgresql-ltree)). |
| **`BRIN`** *(Block Range Index)* | `<`, `<=`, `=`, `>=`, `>` sur plages de blocs | **Ultra-compact** (quelques Ko au lieu de centaines de Mo !) sur des tables géantes insérées naturellement par ordre chronologique. |

---

#### 🎯 2. Les 4 stratégies d'indexation professionnelles (illustrées sur notre schéma universitaire)

1. **Index Composite & Règle du Préfixe Gauche (*Leftmost Prefix*) :**
   ```sql
   CREATE INDEX idx_etudiant_nom_prenom
       ON etudiant (nom, prenom);

   -- Et sur notre table volumétrique evaluation (1 000 000 lignes) :
   CREATE INDEX idx_evaluation_etudiant_date
       ON evaluation (id_etudiant, date_evaluation);
   ```
   Un index composite `(A, B)` est trié **d'abord par `A`**, puis **par `B` à l'intérieur d'un même `A`** (exactement comme un annuaire trié par `Nom`, puis par `Prénom`). Vérifions concrètement les **3 cas de figure** avec `EXPLAIN (ANALYZE, BUFFERS)` :
   ```sql
   -- ✅ Cas 1 : préfixe gauche seul (id_etudiant) -> index UTILISÉ (~100 lignes / étudiant)
   EXPLAIN (ANALYZE, BUFFERS)
   SELECT * FROM evaluation
   WHERE id_etudiant = 42;

   -- ✅ Cas 2 : préfixe gauche + plage sur la 2e colonne -> les 2 colonnes de l'index sont UTILISÉES
   --    (encore moins de lignes et de buffers lus que le Cas 1 !)
   EXPLAIN (ANALYZE, BUFFERS)
   SELECT * FROM evaluation
   WHERE id_etudiant = 42
     AND date_evaluation >= '2025-06-01';

   -- ❌ Cas 3 : 2e colonne seule (sans id_etudiant) -> index NON utilisé (Seq Scan) !
   EXPLAIN (ANALYZE, BUFFERS)
   SELECT * FROM evaluation
   WHERE date_evaluation >= '2025-06-01';
   ```
   * ✅ Le Cas 1 prouve qu'il est **inutile de créer un index séparé sur `(id_etudiant)` seul** (ou sur `(nom)` seul quand `(nom, prenom)` existe déjà) : le préfixe gauche suffit !
   * ✅ Le Cas 2 montre que la 2e colonne affine la recherche **à l'intérieur** du groupe déjà trié par `id_etudiant = 42`.
   * ❌ Le Cas 3 illustre la limite : chercher une plage de dates sans fixer la 1re colonne revient à chercher tous les prénoms « Alice » dans un annuaire trié par nom de famille.
   * 💡 **Règle d'or pour l'ordre des colonnes :** placer d'abord les colonnes filtrées par **égalité (`=`)**, puis les colonnes filtrées par **plage (`>=`, `BETWEEN`) ou tri (`ORDER BY`)**, par ex. `ON inscription (id_cours, note DESC)`.

2. **Index Couvrant (`INCLUDE`) $\to$ débloquer `Index Only Scan` :**
   ```sql
   CREATE INDEX idx_inscription_cours_note
       ON inscription (id_cours, note DESC)
       INCLUDE (date_inscription);
   ```
   Les colonnes listées dans `INCLUDE (...)` sont stockées uniquement dans les **feuilles** de l'arbre B-Tree (sans alourdir les clés de tri internes). Une requête `SELECT id_cours, note, date_inscription FROM inscription WHERE id_cours = 201 ORDER BY note DESC` trouve **toutes** ses colonnes dans l'index sans ouvrir la table (*Heap Fetches: 0*) !

3. **Index Partiel (`WHERE ...`) $\to$ index miniature et chirurgical :**
   ```sql
   -- N'indexe que les cours ayant un enseignant assigné (ignore les cours sans prof) :
   CREATE INDEX idx_cours_id_enseignant
       ON cours (id_enseignant)
       WHERE id_enseignant IS NOT NULL;

   -- N'indexe que les rares étudiants suspendus (évite d'indexer toute la colonne 'statut') :
   CREATE INDEX idx_etudiant_statut_suspendu
       ON etudiant (id_etudiant)
       WHERE statut = 'suspendu';
   ```
   Si seulement 2 % ou 5 % des lignes vérifient la condition `WHERE`, l'index pèse **20 fois moins lourd** sur le disque, reste en RAM et coûte quasiment zéro maintenance lors des écritures sur les étudiants `actif` !

4. **Index d'Expression (ou fonctionnel) :**
   ```sql
   -- Accélère les recherches insensibles à la casse sur le nom d'étudiant :
   CREATE INDEX idx_etudiant_nom_lower
       ON etudiant (LOWER(nom));
   ```
   Indispensable dès qu'une requête filtre sur une transformation (`WHERE LOWER(nom) = 'dupont'`).

---

### 9.5 Les 5 pièges classiques & quand NE PAS créer d'index

> [!CAUTION]
> **Un index n'est JAMAIS gratuit !**  
> Si l'on pouvait tout accélérer sans contrepartie, PostgreSQL indexerait toutes les colonnes automatiquement. Chaque index supplémentaire entraîne **deux coûts permanents** :
> 1. **Espace disque & mémoire RAM :** sur une table d'1 000 000 de lignes ($\approx$ 80 Mo), un seul index texte pèse déjà **~25 à 35 Mo** ! Multiplier 5 index sur une table peut doubler ou tripler sa taille totale.
> 2. **Ralentissement des écritures (`INSERT`, `UPDATE`, `DELETE`) :** à chaque écriture, PostgreSQL doit mettre à jour la table **ET** rééquilibrer **chaque** arbre B-Tree concerné (ainsi qu'écrire ces mises à jour dans le journal WAL).

Voici les **5 erreurs les plus fréquentes** à éviter :

| # | Piège classique | Pourquoi cela échoue | Bonne pratique |
| :---: | :--- | :--- | :--- |
| **1** | **Indexer une colonne à faible sélectivité** *(ex. `type_epreuve` à 3 valeurs ou `etudiant.statut` global)* | Chaque valeur représente ~33 % (ou 80 %) de la table. Lire des centaines de milliers de lignes en sauts aléatoires dans le *Heap* coûte **plus cher** que tout lire séquentiellement : PostgreSQL **ignore l'index** et fait un `Seq Scan` ! | Ne pas indexer globalement les colonnes peu sélectives ; utiliser un **index partiel** uniquement sur une valeur rare (`WHERE statut = 'suspendu'`). |
| **2** | **Créer des index redondants** | Créer `CREATE INDEX ON etudiant(email)` alors que `email` est déjà `UNIQUE`, ou créer `(nom)` quand `(nom, prenom)` existe déjà. | Auditer `pg_indexes` : **1 seul index** suffit pour couvrir `PK`/`UNIQUE` ou le préfixe gauche `(nom)`. |
| **3** | **Appliquer une fonction ou un `%` en tête dans le `WHERE`** | `WHERE LOWER(nom) = 'dupont'` ou `WHERE reference_copie LIKE '%-3'` empêche d'utiliser un B-Tree classique $\to$ retour brutal en `Seq Scan`. | Écrire des filtres *SARGable* (`date_evaluation >= '2025-01-01' AND date_evaluation < '2026-01-01'` au lieu de `EXTRACT(YEAR FROM date_evaluation) = 2025`), ou créer un index d'expression / `pg_trgm`. |
| **4** | **Oublier d'indexer les clés étrangères (`FK`)** | PostgreSQL ne crée pas d'index automatique sur les `FOREIGN KEY` (`enseignant.id_dept`, `inscription.id_cours`). Sur de gros volumes, les `JOIN` et `ON DELETE RESTRICT/CASCADE` deviennent lents. | Indexer les colonnes `FK` sollicitées par les jointures et suppressions (sauf si déjà couvertes par une `PK` ou `UNIQUE`, comme `dossier_administratif.id_etudiant`). |
| **5** | **Sur-indexer de petites tables ou créer les index avant un import massif** | Sur 5 étudiants, tout tient dans 1 page de 8 Ko (`Seq Scan` optimal). Et lors d'un import de 1 000 000 de lignes, maintenir un index ligne par ligne est beaucoup plus lent que de créer l'index **après** le chargement. | Charger d'abord les données massives, puis `CREATE INDEX`, puis `ANALYZE`, et surveiller les index inutilisés dans `pg_stat_user_indexes` (`idx_scan = 0`). |

---

### 9.6 Introspection PostgreSQL & mise en pratique (Chapitre 12 et Exploration Spatiale)

#### 1. Commandes d'introspection PostgreSQL (à garder sous la main)
Ces trois requêtes système permettent d'auditer n'importe quelle base PostgreSQL (sans toucher aux données) :

```sql
-- 1. Lister tous les index d'un schéma (implicites PK/UNIQUE vs explicites) et leur taille
SELECT
    t.relname AS nom_table,
    i.relname AS nom_index,
    CASE
        WHEN ix.indisprimary THEN 'Implicite (PK)'
        WHEN ix.indisunique  THEN 'Implicite (UNIQUE)'
        ELSE 'Explicite (CREATE INDEX)'
    END AS origine,
    pg_size_pretty(pg_relation_size(i.oid)) AS taille
FROM pg_index ix
INNER JOIN pg_class t ON t.oid = ix.indrelid
INNER JOIN pg_class i ON i.oid = ix.indexrelid
INNER JOIN pg_namespace n ON n.oid = t.relnamespace
WHERE n.nspname = 'tp_complet'
ORDER BY t.relname, ix.indisprimary DESC, ix.indisunique DESC, i.relname;

-- 2. Comparer le poids disque complet d'une table par rapport à ses index
--    Note : pg_table_size() + pg_indexes_size() = pg_total_relation_size() exactement !
SELECT
    pg_size_pretty(pg_table_size('evaluation'))          AS taille_table,
    pg_size_pretty(pg_indexes_size('evaluation'))        AS taille_index,
    pg_size_pretty(pg_total_relation_size('evaluation')) AS taille_totale;

-- 3. Mesurer la taille de CHAQUE index individuel + son nombre réel d'utilisations (idx_scan)
--    La vue pg_stat_user_indexes évite toute jointure sur pg_class et expose directement indexrelid.
SELECT
    relname                                       AS nom_table,
    indexrelname                                  AS nom_index,
    pg_size_pretty(pg_relation_size(indexrelid))  AS taille,
    idx_scan                                      AS nb_utilisations,
    idx_tup_read                                  AS entrees_lues
FROM pg_stat_user_indexes
WHERE schemaname = 'public'
  AND relname = 'evaluation'
ORDER BY pg_relation_size(indexrelid) DESC;
```

> [!TIP]
> **Nuance importante : `pg_table_size()` vs `pg_relation_size()`**  
> * **`pg_relation_size(objet)`** mesure uniquement le fichier principal (*main fork*) d'un objet unique — c'est la fonction idéale pour mesurer **un index précis** via `pg_relation_size(indexrelid)`.  
> * **`pg_table_size(table)`** mesure la table **complète hors index** (*Heap* + tables *TOAST* pour les longs textes + *Free Space Map* + *Visibility Map*). C'est la fonction recommandée pour comparer une table à ses index car on a toujours l'égalité exacte : **`pg_table_size(t) + pg_indexes_size(t) = pg_total_relation_size(t)`**.

#### 2. Mise en pratique directe dans les projets du dépôt
* **Continuité directe au [Chapitre 12](#12-le-grand-cas-pratique-dintégration--larchitecture-complète-pas-à-pas-de-a-à-z) (`tp_complet`) :** le cas pratique d'intégration applique les 5 motifs clés sur les 6 tables de l'Institut Supérieur d'Ingénierie (`idx_enseignant_id_dept`, index partiel `idx_cours_id_enseignant`, index composite `idx_etudiant_nom_prenom`, index partiel `idx_etudiant_statut_suspendu`, index M:N inversé couvrant `idx_inscription_cours_note`) et vérifie les plans avec `EXPLAIN`.
* **Application au projet [`exploration_spatiale`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/exploration_spatiale/) :** les 8 tables 3NF de [`sql/01_schema.sql`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/exploration_spatiale/sql/01_schema.sql) intègrent 6 index secondaires non redondants (clés étrangères, index partiel `id_responsable`, composite `(pays_operateur, date_lancement DESC)`, graphe inversé `(id_corps_arrivee, id_corps_depart)` et M:N inversé `mission_instrument(id_instrument)`). Le script [`sql/04_index_explain.sql`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/exploration_spatiale/sql/04_index_explain.sql) et l'**option `14`** de [`app.py`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/exploration_spatiale/app.py) permettent de comparer `Seq Scan` vs `Index Scan` sur 1 000 000 de paquets dans une table temporaire (`CREATE TEMP TABLE telemetrie_spatiale`), sans créer de schéma supplémentaire.

---

## 10. Structures Hiérarchiques & Réseaux en SQL : Modéliser et Requêter les Arbres et les Graphes

### 10.1 Le Défi des Données Non-Plates en SQL (Arbres vs Graphes vs Tables)

Le modèle relationnel conçu par Edgar F. Codd repose sur une idée directrice : **des relations plates composées de n-uplets (lignes et colonnes)**. Chaque table est un ensemble non ordonné où les données sont normalisées (1NF, 2NF, 3NF).

Cependant, le monde réel regorge de données qui ne sont pas naturellement "plates" :
- **Les Arbres (Hiérarchies strictes) :** Organigrammes d'entreprise, catalogues de catégories e-commerce, dossiers et fichiers d'un système de fichiers, fils de commentaires imbriqués (Reddit, Slack).
- **Les Graphes (Réseaux complexes) :** Réseaux de transport (lignes de trains, vols aériens), réseaux sociaux (amis, followers), détection de réseaux de fraude bancaire, cartographies de dépendances logicielles.

```mermaid
flowchart TD
    subgraph TABLE["1. Modèle Plat (Table Relationnelle)"]
        direction LR
        T1["Ligne 1 : id, nom, prix"]
        T2["Ligne 2 : id, nom, prix"]
        T3["Ligne 3 : id, nom, prix"]
    end

    subgraph ARBRE["2. Modèle Hiérarchique (Arbre)"]
        direction TB
        ROOT["Racine (1 parent max / Aucun cycle)"]
        B1["Branche A"]
        B2["Branche B"]
        F1["Feuille A1"]
        F2["Feuille A2"]
        ROOT --> B1
        ROOT --> B2
        B1 --> F1
        B1 --> F2
    end

    subgraph GRAPHE["3. Modèle en Réseau (Graphe)"]
        direction TB
        G1["Nœud 1"]
        G2["Nœud 2"]
        G3["Nœud 3"]
        G4["Nœud 4"]
        G1 <-->|"Multi-parents & Cycles"| G2
        G2 --> G3
        G3 --> G1
        G1 --> G4
        G2 --> G4
    end
```

| Critère | 📋 Table Plate Classique | 🌲 Arbre (Hiérarchie) | 🕸️ Graphe (Réseau) |
| :--- | :--- | :--- | :--- |
| **Nombre de parents par nœud** | Sans objet (lignes indépendantes) | **Exactement 1** (sauf la racine qui en a 0) | **0, 1 ou plusieurs** (multi-parents) |
| **Cycles (boucles fermées)** | Aucun | **Strictement interdits** (Acyclique) | **Autorisés** (ex: $A \to B \to C \to A$) |
| **Complexité de traversée** | $O(1)$ (lecture directe) | Nécessite récursion ou structure dédiée | Traversée de chemins multiples + gestion des cycles |
| **Exemples concrets** | Liste d'étudiants, factures | Catégories e-commerce, organigramme | Réseau routier, réseau d'amis, fraude |

---

### 10.2 Modéliser et Requêter les Arbres en SQL (Les 4 Grandes Méthodes)

Pour illustrer pas-à-pas les différentes méthodes, nous utiliserons un cas d'étude fil rouge : **l'arborescence des catégories d'un site e-commerce de matériel informatique**.

```mermaid
graph TD
    C1["1. High-Tech (Racine)"]
    C2["2. Informatique"]
    C3["3. Audio & Vidéo"]
    C4["4. Ordinateurs"]
    C5["5. Périphériques"]
    C6["6. Casques"]
    C7["7. Portables"]
    C8["8. Serveurs"]
    C9["9. Claviers"]

    C1 --> C2
    C1 --> C3
    C2 --> C4
    C2 --> C5
    C3 --> C6
    C4 --> C7
    C4 --> C8
    C5 --> C9
```

---

#### 10.2.1 Méthode 1 : La Liste d'Adjacence (*Adjacency List*) & les Requêtes Récursives (`WITH RECURSIVE`)

C'est l'approche la plus intuitive et la plus répandue dans l'industrie. Chaque ligne possède une colonne `parent_id` qui est une **clé étrangère réflexive** pointant sur la même table.

##### 🏗️ DDL & Données de départ :

```sql
CREATE TABLE categorie_adjacence (
    id INT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    parent_id INT REFERENCES categorie_adjacence(id) ON DELETE CASCADE
);

-- Insertion de la hiérarchie :
INSERT INTO categorie_adjacence (id, nom, parent_id) VALUES
(1, 'High-Tech', NULL),          -- Racine (pas de parent)
(2, 'Informatique', 1),
(3, 'Audio & Vidéo', 1),
(4, 'Ordinateurs', 2),
(5, 'Périphériques', 2),
(6, 'Casques', 3),
(7, 'Portables', 4),
(8, 'Serveurs', 4),
(9, 'Claviers', 5);
```

##### 🔄 Comment fonctionne une CTE Récursive (`WITH RECURSIVE`) ?

Une CTE récursive se compose toujours de **3 éléments fondamentaux** articulés par un **`UNION ALL`** :

```mermaid
flowchart TD
    A["1. Membre d'ancrage (Anchor Member)<br/>SELECT initial : charge la racine ou le point de départ"] --> U["UNION ALL"]
    U --> R["2. Membre récursif (Recursive Member)<br/>JOIN entre la table physique et le résultat intermédiaire précédent"]
    R --> C{"La jointure trouve-t-elle<br/>de nouvelles lignes ?"}
    C -- "Oui (Nouvelle génération)" --> U
    C -- "Non (Ensemble vide)" --> FIN["3. Arrêt automatique de la récursion<br/>Résultat final renvoyé"]
```

##### 💻 Exemple 1 : Afficher tout l'arbre avec indentation visuelle et calcul de profondeur

```sql
WITH RECURSIVE arbre_categories AS (
    -- ÉTAPE 1 : Point d'ancrage (La racine où parent_id est NULL)
    SELECT 
        id, 
        nom, 
        parent_id, 
        1 AS niveau,
        nom::TEXT AS fil_ariane
    FROM categorie_adjacence
    WHERE parent_id IS NULL

    UNION ALL

    -- ÉTAPE 2 : Membre récursif (On joint les enfants aux parents de l'étape précédente)
    SELECT 
        c.id, 
        c.nom, 
        c.parent_id, 
        a.niveau + 1 AS niveau,
        a.fil_ariane || ' > ' || c.nom AS fil_ariane
    FROM categorie_adjacence c
    INNER JOIN arbre_categories a ON c.parent_id = a.id
)
SELECT 
    id,
    REPEAT('  └── ', niveau - 1) || nom AS arborescence,
    niveau,
    fil_ariane
FROM arbre_categories
ORDER BY fil_ariane;
```

**Résultat produit par PostgreSQL :**

| `id` | `arborescence` | `niveau` | `fil_ariane` |
| :---: | :--- | :---: | :--- |
| **1** | `High-Tech` | 1 | High-Tech |
| **3** | `  └── Audio & Vidéo` | 2 | High-Tech > Audio & Vidéo |
| **6** | `    └── Casques` | 3 | High-Tech > Audio & Vidéo > Casques |
| **2** | `  └── Informatique` | 2 | High-Tech > Informatique |
| **4** | `    └── Ordinateurs` | 3 | High-Tech > Informatique > Ordinateurs |
| **7** | `      └── Portables` | 4 | High-Tech > Informatique > Ordinateurs > Portables |
| **8** | `      └── Serveurs` | 4 | High-Tech > Informatique > Ordinateurs > Serveurs |
| **5** | `    └── Périphériques` | 3 | High-Tech > Informatique > Périphériques |
| **9** | `      └── Claviers` | 4 | High-Tech > Informatique > Périphériques > Claviers |

##### 💻 Exemple 2 : Trouver tous les sous-produits de "Informatique" (id = 2)

Pour extraire une branche entière, il suffit de changer le point d'ancrage :

```sql
WITH RECURSIVE sous_arbre AS (
    -- Ancrage : le sous-nœud de départ
    SELECT id, nom, parent_id, 1 AS profondeur
    FROM categorie_adjacence
    WHERE id = 2  -- Informatique

    UNION ALL

    -- Récursion : tous ses descendants
    SELECT c.id, c.nom, c.parent_id, sa.profondeur + 1
    FROM categorie_adjacence c
    JOIN sous_arbre sa ON c.parent_id = sa.id
)
SELECT * FROM sous_arbre;
```

##### 💻 Exemple 3 : Déplacer une branche complète (La force absolue de l'adjacence)

Si l'on souhaite déplacer toute la branche "Ordinateurs" (id = 4) sous "Audio & Vidéo" (id = 3), **une seule mise à jour élémentaire suffit** :

```sql
-- Déplace 'Ordinateurs' ET TOUS ses enfants (Portables, Serveurs...) en une fraction de milliseconde !
UPDATE categorie_adjacence 
SET parent_id = 3 
WHERE id = 4;
```

> [!TIP]
> **Bilan de la Liste d'Adjacence :**  
> - **Forces :** Modélisation évidente, intégrité référentielle native (`FOREIGN KEY ... REFERENCES`), déplacement d'une branche ultra-performant ($O(1)$).  
> - **Faiblesses :** La lecture d'un sous-arbre nécessite une récursion SQL en mémoire. Sur des arbres très profonds (plusieurs centaines de niveaux), la récursion consomme du CPU et de la RAM.

---

#### 10.2.2 Méthode 2 : Le Chemin Matérialisé (*Materialized Path*) & PostgreSQL `ltree`

Le principe consiste à enregistrer explicitement dans chaque ligne la **lignée complète depuis la racine**, matérialisée sous forme d'une chaîne de caractères (ex: `'1.2.4.7'`).

```mermaid
flowchart TD
    P1["1. High-Tech<br/><code>path = '1'</code>"]
    P2["2. Informatique<br/><code>path = '1.2'</code>"]
    P3["4. Ordinateurs<br/><code>path = '1.2.4'</code>"]
    P4["7. Portables<br/><code>path = '1.2.4.7'</code>"]

    P1 --> P2
    P2 --> P3
    P3 --> P4
```

##### 🐘 La solution native PostgreSQL : Le module `ltree`

Bien que l'on puisse utiliser un simple `VARCHAR` avec des filtres `LIKE '1.2.%'`, PostgreSQL propose un type dédié d'une efficacité redoutable : **`ltree`**, doté d'opérateurs d'arbre et d'index GiST.

```sql
-- 1. Activer l'extension native PostgreSQL
CREATE EXTENSION IF NOT EXISTS ltree;

-- 2. Création de la table
CREATE TABLE categorie_path (
    id INT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    chemin ltree NOT NULL
);

-- 3. Création d'un index GiST spécialisé pour la hiérarchie
CREATE INDEX idx_cat_chemin_gist ON categorie_path USING GIST (chemin);

-- 4. Insertion des données
INSERT INTO categorie_path (id, nom, chemin) VALUES
(1, 'High-Tech',      'HighTech'),
(2, 'Informatique',   'HighTech.Informatique'),
(3, 'Audio & Vidéo',  'HighTech.AudioVideo'),
(4, 'Ordinateurs',    'HighTech.Informatique.Ordinateurs'),
(5, 'Périphériques',  'HighTech.Informatique.Peripheriques'),
(6, 'Casques',        'HighTech.AudioVideo.Casques'),
(7, 'Portables',      'HighTech.Informatique.Ordinateurs.Portables'),
(8, 'Serveurs',       'HighTech.Informatique.Ordinateurs.Serveurs'),
(9, 'Claviers',       'HighTech.Informatique.Peripheriques.Claviers');
```

##### 💻 Requêtes avec `ltree` : Zéro récursion requise !

```sql
-- 1. Obtenir tous les descendants de "Informatique" avec l'opérateur <@ (est sous-arbre de) :
SELECT id, nom, chemin, nlevel(chemin) AS profondeur
FROM categorie_path
WHERE chemin <@ 'HighTech.Informatique';

-- 2. Obtenir tous les ancêtres de "Portables" pour créer le fil d'Ariane avec @> (est ancêtre de) :
SELECT id, nom, chemin
FROM categorie_path
WHERE chemin @> 'HighTech.Informatique.Ordinateurs.Portables'
ORDER BY chemin ASC;

-- 3. Requête par motif d'expression régulière (ex: tous les enfants directs de niveau 2) :
SELECT * FROM categorie_path WHERE chemin ~ 'HighTech.*{1}';
```

> [!TIP]
> **Bilan du Chemin Matérialisé (`ltree`) :**  
> - **Forces :** Requêtes de sous-arbre et de fil d'Ariane instantanées sans récursion, indexation GiST surpuissante.  
> - **Faiblesses :** Renommer ou déplacer un dossier parent oblige à mettre à jour par substitution de texte le chemin de **tous ses descendants**.

---

#### 10.2.3 Méthode 3 : La Table de Fermeture (*Closure Table*)

La **Closure Table** est la solution la plus formellement relationnelle (3NF pure). On sépare la table des entités et la table qui enregistre **toutes les relations ancêtre-descendant possibles** (directes et indirectes), ainsi que leur distance.

```mermaid
erDiagram
    CATEGORIE_NOEUD ||--o{ CATEGORIE_CHEMIN : "ancestor_id"
    CATEGORIE_NOEUD ||--o{ CATEGORIE_CHEMIN : "descendant_id"

    CATEGORIE_NOEUD {
        int id PK
        varchar nom
    }

    CATEGORIE_CHEMIN {
        int ancestor_id PK, FK
        int descendant_id PK, FK
        int depth
    }
```

##### 🏗️ DDL :

```sql
CREATE TABLE categorie_noeud (
    id INT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL
);

CREATE TABLE categorie_chemin (
    ancestor_id INT REFERENCES categorie_noeud(id) ON DELETE CASCADE,
    descendant_id INT REFERENCES categorie_noeud(id) ON DELETE CASCADE,
    depth INT NOT NULL, -- 0 = lui-même, 1 = enfant direct, 2 = petit-enfant...
    PRIMARY KEY (ancestor_id, descendant_id)
);
```

##### 📥 Insertion d'un nouveau nœud (Exemple pour `Portables` (7) sous `Ordinateurs` (4)) :

Chaque nœud s'insère lui-même à distance 0, puis hérite de tous les chemins de son parent incrémentés de 1 :

```sql
-- Insérer le nœud :
INSERT INTO categorie_noeud (id, nom) VALUES (7, 'Portables');

-- Enregistrer les chemins :
-- 1. Le lien réflexif vers lui-même (depth = 0)
INSERT INTO categorie_chemin (ancestor_id, descendant_id, depth)
VALUES (7, 7, 0);

-- 2. Tous les ancêtres de son parent (4) deviennent ses propres ancêtres avec depth + 1 :
INSERT INTO categorie_chemin (ancestor_id, descendant_id, depth)
SELECT ancestor_id, 7, depth + 1
FROM categorie_chemin
WHERE descendant_id = 4;
```

##### 💻 Requêtes de lecture : La simplicité du SQL pur sans récursion

```sql
-- 1. Trouver tous les descendants de "Informatique" (id = 2) :
SELECT n.id, n.nom, c.depth
FROM categorie_noeud n
JOIN categorie_chemin c ON n.id = c.descendant_id
WHERE c.ancestor_id = 2
ORDER BY c.depth;

-- 2. Obtenir uniquement les enfants DIRECTS (depth = 1) :
SELECT n.id, n.nom
FROM categorie_noeud n
JOIN categorie_chemin c ON n.id = c.descendant_id
WHERE c.ancestor_id = 2 AND c.depth = 1;

-- 3. Compter le nombre total de descendants de chaque catégorie :
SELECT n.nom, COUNT(c.descendant_id) - 1 AS nb_descendants
FROM categorie_noeud n
JOIN categorie_chemin c ON n.id = c.ancestor_id
GROUP BY n.id, n.nom
ORDER BY nb_descendants DESC;
```

> [!TIP]
> **Bilan de la Table de Fermeture :**  
> - **Forces :** Requêtes ultra-rapides et simples (de simples `JOIN`), calcul direct des distances, intégrité référentielle stricte (`ON DELETE CASCADE`), compatible avec n'importe quel moteur SQL (même SQLite).  
> - **Faiblesses :** La table auxiliaire grandit rapidement en taille ($O(N \times \text{profondeur})$ lignes).

---

#### 10.2.4 Méthode 4 : Les Intervalles Imbriqués (*Nested Sets* de Joe Celko)

Popularisée par l'expert SQL Joe Celko, cette méthode modélise l'arbre comme des ensembles géométriquement emboîtés. Chaque nœud reçoit deux nombres entiers : une borne gauche (`lft`) et une borne droite (`rgt`).

```mermaid
flowchart LR
    subgraph S1["High-Tech [1 ------------------------------------------- 18]"]
        subgraph S2["Informatique [2 ----------------------- 13]"]
            subgraph S3["Ordinateurs [3 --------- 8]"]
                S4["Portables [4 - 5]"]
                S5["Serveurs [6 - 7]"]
            end
            subgraph S6["Périphériques [9 ------- 12]"]
                S7["Claviers [10 - 11]"]
            end
        end
        subgraph S8["Audio & Vidéo [14 ---------- 17]"]
            S9["Casques [15 - 16]"]
        end
    end
```

```sql
CREATE TABLE categorie_intervalles (
    id INT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    lft INT NOT NULL UNIQUE,
    rgt INT NOT NULL UNIQUE,
    CHECK (lft < rgt)
);
```

##### 💻 Lecture du sous-arbre en un seul filtre mathématique :

```sql
-- Trouver tous les descendants de "Informatique" (lft = 2, rgt = 13) :
SELECT c.*
FROM categorie_intervalles c, categorie_intervalles parent
WHERE parent.id = 2
  AND c.lft BETWEEN parent.lft AND parent.rgt
ORDER BY c.lft;
```

> [!CAUTION]
> **Pourquoi cette méthode est aujourd'hui déconseillée :**  
> Insérer ou déplacer un seul nœud au milieu de l'arbre nécessite de faire un `UPDATE` massif pour décaler de $+2$ toutes les bornes `lft` et `rgt` de la moitié de la base de données. En environnement multi-utilisateurs à fort trafic, cela verrouille les tables et provoque des blocages sévères (*locks*). Avec l'arrivée des CTE récursives (`WITH RECURSIVE`) et de `ltree`, cette méthode a perdu son intérêt principal.

---

#### 10.2.5 Matrice de Comparaison & Guide de Choix pour les Arbres

| Critère | 1. Liste d'Adjacence (`WITH RECURSIVE`) | 2. Chemin Matérialisé (`ltree`) | 3. Table de Fermeture (*Closure Table*) | 4. Intervalles Imbriqués (*Nested Sets*) |
| :--- | :---: | :---: | :---: | :---: |
| **Simplicité du DDL** | ⭐⭐⭐ (1 seule FK) | ⭐⭐⭐ (1 colonne) | ⭐⭐ (2 tables) | ⭐⭐ (2 entiers) |
| **Facilité d'insertion** | ⭐⭐⭐ ($O(1)$) | ⭐⭐ (Calcul du chemin) | ⭐⭐ (Insertions multiples) | ❌ ($O(N)$ - Réindexation) |
| **Déplacement de branche** | ⭐⭐⭐ (1 simple `UPDATE`) | ⭐ (Remplacement textuel) | ⭐⭐ (Mise à jour des chemins) | ❌ (Blocage complet) |
| **Vitesse de lecture sous-arbre** | ⭐⭐ (Récursion en RAM) | ⭐⭐⭐ (Index GiST direct) | ⭐⭐⭐ (Jointure indexée B-Tree) | ⭐⭐⭐ (Simple `BETWEEN`) |
| **Standard SQL universel** | ✅ Oui (Norme SQL:1999) | ⚠️ Extension PG spécifique | ✅ Oui (100% SQL standard) | ✅ Oui |

```mermaid
flowchart TD
    Q1{"Quel est votre SGBD<br/>et votre cas d'usage ?"}
    Q1 -- "PostgreSQL & Beaucoup d'arbres<br/>(Dossiers, taxonomies)" --> PG["👉 Chemin Matérialisé avec <b>ltree</b><br/>(Performances et index GiST exceptionnels)"]
    Q1 -- "Cas général (90% des projets)<br/>MySQL, SQLite, Postgres" --> ADJ["👉 <b>Liste d'Adjacence + WITH RECURSIVE</b><br/>(Simple, propre, standard et facile à maintenir)"]
    Q1 -- "Besoin de requêtes ultra-fréquentes<br/>sans récursion et sans extension" --> CLO["👉 <b>Table de Fermeture (Closure Table)</b><br/>(Lectures instantanées par simples jointures)"]
```

---

### 10.3 Modéliser et Requêter les Graphes en SQL (Réseaux, Multi-Parents & Cycles)

Un **graphe** se distingue de l'arbre par trois caractéristiques majeures :
1. Un nœud peut avoir **plusieurs parents ou prédécesseurs**.
2. Il peut exister **plusieurs chemins distincts** pour aller d'un nœud $A$ à un nœud $B$.
3. Le graphe peut contenir des **cycles** ($A \to B \to C \to A$).

Prenons comme cas d'étude un **réseau de transport ferroviaire de fret** reliant plusieurs grandes métropoles françaises avec les distances en kilomètres :

```mermaid
flowchart LR
    NANTES["Nantes (1)"]
    PARIS["Paris (2)"]
    LYON["Lyon (3)"]
    BORDEAUX["Bordeaux (4)"]
    TOULOUSE["Toulouse (5)"]
    MARSEILLE["Marseille (6)"]

    NANTES <-->|"380 km"| PARIS
    NANTES <-->|"340 km"| BORDEAUX
    PARIS <-->|"460 km"| LYON
    PARIS <-->|"580 km"| BORDEAUX
    BORDEAUX <-->|"240 km"| TOULOUSE
    LYON <-->|"315 km"| MARSEILLE
    TOULOUSE <-->|"400 km"| MARSEILLE
    LYON <-->|"540 km"| TOULOUSE
```

---

#### 10.3.1 Structure DDL : Nœuds (`nodes`) et Arêtes (`edges`)

Dans le paradigme relationnel, un graphe se décompose toujours en **deux tables fondamentales** :
- Une table pour les entités : les **Nœuds** (*Vertices*).
- Une table pour les connexions : les **Arêtes** (*Edges*), enrichie de propriétés (distance, type de liaison, temps de parcours).

```sql
-- 1. Les Sommets (Nœuds)
CREATE TABLE ville (
    id INT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL
);

-- 2. Les Arêtes (Liaisons orientées ou bidirectionnelles)
CREATE TABLE liaison (
    ville_depart_id INT REFERENCES ville(id) ON DELETE CASCADE,
    ville_arrivee_id INT REFERENCES ville(id) ON DELETE CASCADE,
    distance_km INT NOT NULL CHECK (distance_km > 0),
    type_ligne VARCHAR(20) DEFAULT 'LGV',
    PRIMARY KEY (ville_depart_id, ville_arrivee_id)
);

-- Insertion des villes
INSERT INTO ville (id, nom) VALUES
(1, 'Nantes'), (2, 'Paris'), (3, 'Lyon'),
(4, 'Bordeaux'), (5, 'Toulouse'), (6, 'Marseille');

-- Insertion des liaisons (Graphe non-orienté = on insère les deux sens pour chaque voie)
INSERT INTO liaison (ville_depart_id, ville_arrivee_id, distance_km) VALUES
(1, 2, 380), (2, 1, 380), -- Nantes <-> Paris
(1, 4, 340), (4, 1, 340), -- Nantes <-> Bordeaux
(2, 3, 460), (3, 2, 460), -- Paris <-> Lyon
(2, 4, 580), (4, 2, 580), -- Paris <-> Bordeaux
(4, 5, 240), (5, 4, 240), -- Bordeaux <-> Toulouse
(3, 6, 315), (6, 3, 315), -- Lyon <-> Marseille
(5, 6, 400), (6, 5, 400), -- Toulouse <-> Marseille
(3, 5, 540), (5, 3, 540); -- Lyon <-> Toulouse
```

##### 🔀 Variante : Graphe Orienté Pondéré à Double Sens Asymétrique (et Interdiction des Boucles)
Dans de nombreux domaines (trajectoires orbitales avec budget $\Delta v$ aller $\neq$ retour, flux logistiques, réseaux routiers à sens uniques ou pentes), le coût de $A \to B$ diffère radicalement de $B \to A$, et certaines liaisons n'existent que dans un sens. Deux contraintes DDL garantissent alors l'intégrité mathématique du graphe :

```sql
CREATE TABLE trajectoire (
    id_trajectoire   SERIAL PRIMARY KEY,
    id_depart        INTEGER NOT NULL REFERENCES sommet(id_sommet) ON DELETE CASCADE,
    id_arrivee       INTEGER NOT NULL REFERENCES sommet(id_sommet) ON DELETE CASCADE,
    cout_energie     NUMERIC(9, 2) NOT NULL CHECK (cout_energie > 0),
    duree_jours      NUMERIC(7, 1) NOT NULL CHECK (duree_jours > 0),
    -- 1. Autorise le double sens asymétrique (A->B et B->A) tout en bloquant les doublons :
    CONSTRAINT uq_arete_orientee UNIQUE (id_depart, id_arrivee),
    -- 2. Interdit les boucles réflexives (A -> A) grâce à l'opérateur SQL "<>" ("différent de") :
    CONSTRAINT chk_sommets_differents CHECK (id_depart <> id_arrivee)
);
```

* L'opérateur **`<>`** est l'équivalent standard SQL de `!=` en Python ; `CHECK (id_depart <> id_arrivee)` empêche toute arête reliant un sommet à lui-même.
* Plusieurs colonnes de poids (`cout_energie`, `duree_jours`) permettent d'optimiser un même réseau selon des critères différents (trajet le moins coûteux vs trajet le plus rapide).

---

#### 10.3.2 Requêter le Graphe : Voisins Directs vs Correspondances

##### 💻 1. Requête à 1 saut : Voisins directs depuis Paris
```sql
SELECT v_dest.nom AS destination, l.distance_km
FROM liaison l
JOIN ville v_dest ON l.ville_arrivee_id = v_dest.id
WHERE l.ville_depart_id = 2; -- Paris
```

##### 💻 2. Requête à 2 sauts : Correspondances avec exactement 1 escale depuis Nantes
```sql
SELECT 
    v_dep.nom AS depart,
    v_esc.nom AS escale,
    v_arr.nom AS destination_finale,
    (l1.distance_km + l2.distance_km) AS distance_totale
FROM liaison l1
JOIN liaison l2 ON l1.ville_arrivee_id = l2.ville_depart_id
JOIN ville v_dep ON l1.ville_depart_id = v_dep.id
JOIN ville v_esc ON l1.ville_arrivee_id = v_esc.id
JOIN ville v_arr ON l2.ville_arrivee_id = v_arr.id
WHERE l1.ville_depart_id = 1           -- Départ de Nantes
  AND l2.ville_arrivee_id != 1         -- Ne pas revenir à Nantes
ORDER BY distance_totale;
```

##### 💻 3. Détecter les liaisons en « Double sens » vs « Sens unique » (Auto-jointure `LEFT JOIN`)
Sur un graphe orienté, une auto-jointure `LEFT JOIN` inversant départ et arrivée identifie instantanément si une arête retour existe :

```sql
SELECT
    s_dep.nom AS depart,
    s_arr.nom AS arrivee,
    t.cout_energie,
    t.duree_jours,
    CASE
        WHEN t_retour.id_trajectoire IS NOT NULL THEN 'Double sens'
        ELSE 'Sens unique'
    END AS sens_liaison
FROM trajectoire t
INNER JOIN sommet s_dep ON t.id_depart  = s_dep.id_sommet
INNER JOIN sommet s_arr ON t.id_arrivee = s_arr.id_sommet
LEFT JOIN trajectoire t_retour
    ON t_retour.id_depart  = t.id_arrivee
   AND t_retour.id_arrivee = t.id_depart
ORDER BY s_dep.nom, t.cout_energie ASC;
```

---

#### 10.3.3 Le Piège Mortel des Cycles & Comment les Détecter

Contrairement aux arbres où la progression s'arrête naturellement aux feuilles, **un réseau en boucle enferme le moteur SQL dans une récursion infinie**.

```mermaid
flowchart LR
    P["Paris"] -->|"l1"| L["Lyon"]
    L -->|"l2"| M["Marseille"]
    M -->|"l3"| T["Toulouse"]
    T -->|"l4"| B["Bordeaux"]
    B -->|"l5"| P
    P -.->|"BOUCLE INFINIE 💣"| L
```

Si l'on exécute une requête `WITH RECURSIVE` naïve sur ce graphe, PostgreSQL continuera de tourner en boucle jusqu'à saturer le disque dur (fichiers temporaires) ou renvoyer l'erreur fatale :  
`ERROR: temporary file size exceeds temp_file_limit`.

##### 🛡️ Solution 1 : Le tableau des nœuds visités (Standard SQL universel)

On accumule les identifiants de chaque étape dans un tableau `ARRAY`, et l'on interdit de visiter un nœud déjà présent dans le tableau :

```sql
WITH RECURSIVE itineraires AS (
    -- ANCRAGE : Départ de Nantes (id = 1)
    SELECT 
        ville_depart_id,
        ville_arrivee_id,
        ARRAY[ville_depart_id, ville_arrivee_id] AS villes_visitees,
        distance_km AS distance_cumulee,
        1 AS nb_etapes
    FROM liaison
    WHERE ville_depart_id = 1

    UNION ALL

    -- RECURSION : On prolonge vers la ville suivante
    SELECT 
        iti.ville_depart_id,
        l.ville_arrivee_id,
        iti.villes_visitees || l.ville_arrivee_id,
        iti.distance_cumulee + l.distance_km,
        iti.nb_etapes + 1
    FROM itineraires iti
    JOIN liaison l ON iti.ville_arrivee_id = l.ville_depart_id
    -- 🚨 CONDITION ANTI-BOUCLE CRUCIALE :
    WHERE NOT (l.ville_arrivee_id = ANY(iti.villes_visitees))
      AND iti.nb_etapes < 5 -- Sécurité supplémentaire sur la profondeur
)
SELECT 
    v_arr.nom AS destination,
    nb_etapes,
    distance_cumulee,
    villes_visitees
FROM itineraires iti
JOIN ville v_arr ON iti.ville_arrivee_id = v_arr.id
WHERE iti.ville_arrivee_id = 6 -- Destination : Marseille
ORDER BY distance_cumulee;
```

##### 🛡️ Solution 2 : La clause native `CYCLE` (PostgreSQL 14+ / Norme SQL:2016)

PostgreSQL 14 implémente la clause officielle de la norme SQL spécialement conçue pour les graphes : **`CYCLE`** :

```sql
WITH RECURSIVE parcours AS (
    SELECT ville_depart_id, ville_arrivee_id, distance_km
    FROM liaison
    WHERE ville_depart_id = 1
    UNION ALL
    SELECT p.ville_depart_id, l.ville_arrivee_id, p.distance_km + l.distance_km
    FROM parcours p
    JOIN liaison l ON p.ville_arrivee_id = l.ville_depart_id
)
-- La clause magique qui détecte les boucles sur ville_arrivee_id :
CYCLE ville_arrivee_id SET boucle_detectee USING trace_chemin
SELECT * FROM parcours WHERE NOT boucle_detectee;
```

---

#### 10.3.4 Recherche du Plus Court Chemin (Dijkstra simplifié en SQL)

Pour calculer le chemin ferroviaire le plus court entre **Nantes (1)** et **Marseille (6)**, on combine la récursion avec un filtre d'agrégation minimale :

```sql
WITH RECURSIVE tous_les_chemins AS (
    SELECT 
        l.ville_depart_id,
        l.ville_arrivee_id,
        ARRAY[v_dep.nom, v_arr.nom]::TEXT[] AS itineraire,
        l.distance_km AS total_km
    FROM liaison l
    JOIN ville v_dep ON l.ville_depart_id = v_dep.id
    JOIN ville v_arr ON l.ville_arrivee_id = v_arr.id
    WHERE l.ville_depart_id = 1 -- Départ : Nantes

    UNION ALL

    SELECT 
        c.ville_depart_id,
        l.ville_arrivee_id,
        c.itineraire || v_arr.nom,
        c.total_km + l.distance_km
    FROM tous_les_chemins c
    JOIN liaison l ON c.ville_arrivee_id = l.ville_depart_id
    JOIN ville v_arr ON l.ville_arrivee_id = v_arr.id
    WHERE NOT (v_arr.nom = ANY(c.itineraire))
)
SELECT 
    ARRAY_TO_STRING(itineraire, ' ➔ ') AS trajet_le_plus_court,
    total_km || ' km' AS distance
FROM tous_les_chemins
WHERE ville_arrivee_id = 6 -- Arrivée : Marseille
ORDER BY total_km ASC
LIMIT 1;
```

**Résultat produit :**
```text
trajet_le_plus_court                       | distance
-------------------------------------------+---------
Nantes ➔ Bordeaux ➔ Toulouse ➔ Marseille   | 980 km
```
*(Le trajet alternatif passant par Paris et Lyon totalise $380 + 460 + 315 = 1\,155\text{ km}$ : le moteur a bien retenu l'itinéraire optimal).*

> [!TIP]
> **Arbitrage d'architecture : CTE récursive SQL vs Dijkstra en Python (`heapq`)**  
> La CTE récursive ci-dessus énumère **tous les chemins simples** avant de trier par `LIMIT 1`. Sur un petit graphe pédagogique, c'est immédiat ; sur un graphe dense ou avec optimisation multi-critères dynamique (ex. basculer entre poids `delta_v` et `duree`), cette énumération peut exploser combinatoirement. En architecture applicative, il est alors préférable de **stocker les sommets et arêtes dans PostgreSQL** (pour l'intégrité `FK`/`UNIQUE`/`CHECK`) et de charger la table des arêtes en Python pour exécuter un véritable **algorithme de Dijkstra avec file de priorité (`heapq`)** en $O((V + E) \log V)$ (voir [Chapitre 11.1](#111-séparation-des-responsabilités--fichiers-sql-statiques-vs-couche-python)).

---

### 10.4 L'Avenir du Graphe en SQL : La Norme SQL:2023 (SQL/PGQ) & Apache AGE

Le besoin d'interroger des réseaux s'est tellement intensifié que deux avancées majeures ont transformé l'écosystème SQL :

#### 1. La Norme SQL:2023 et SQL/PGQ (*Property Graph Queries*)
La norme internationale SQL:2023 a officiellement intégré le langage de motif par flèches (inspiré de Cypher). On peut désormais créer une vue graphique sur ses tables relationnelles :

```sql
-- Norme SQL:2023 PGQ (disponible dans Oracle 23c, en cours d'intégration dans Postgres) :
CREATE PROPERTY GRAPH reseau_sncf
    VERTEX TABLES (ville KEY (id) PROPERTIES (nom))
    EDGE TABLES (
        liaison KEY (ville_depart_id, ville_arrivee_id)
        SOURCE KEY (ville_depart_id) REFERENCES ville (id)
        DESTINATION KEY (ville_arrivee_id) REFERENCES ville (id)
        PROPERTIES (distance_km)
    );

-- Requêtage déclaratif avec syntaxe de flèches (MATCH) :
SELECT *
FROM GRAPH_TABLE (reseau_sncf
    MATCH (v1:ville)-[l:liaison]->(v2:ville)
    WHERE v1.nom = 'Paris'
    COLUMNS (v1.nom AS depart, v2.nom AS arrivee, l.distance_km)
);
```

#### 2. L'extension PostgreSQL `Apache AGE`
Pour les projets nécessitant de requêter des graphes sans quitter PostgreSQL, l'extension officielle open-source **`Apache AGE`** (*A Graph Extension*) permet d'écrire des requêtes complètes en **openCypher** à l'intérieur même d'une requête SQL PostgreSQL :

```sql
SELECT * FROM cypher('reseau', $$
    MATCH (v1:Ville {nom: 'Nantes'})-[:LIAISON*1..3]->(v2:Ville {nom: 'Marseille'})
    RETURN v1.nom, v2.nom
$$) as (depart text, destination text);
```

---

### 10.5 Duel d'Architecture : Base Relationnelle (PostgreSQL) vs Base Graphe Dédiée (Neo4j, Memgraph)

Face à des structures de graphes complexes, une question stratégique se pose : **faut-il rester sous PostgreSQL ou adopter une base de données graphe native comme Neo4j ?**

```mermaid
flowchart TD
    Q{"Quelle est la nature principale<br/>de vos données et requêtes ?"}
    
    Q -- "Traversée profonde (5 à 10 sauts)<br/>Algorithmes de graphes purs<br/>(PageRank, Détection de fraude, Louvain)" --> G["🚀 <b>Base Graphe Dédiée</b><br/>(Neo4j, Memgraph, AWS Neptune)<br/><i>Index-Free Adjacency ultra-rapide</i>"]
    
    Q -- "Hiérarchies, arbres, organigrammes<br/>Traversée courte (1 à 3 sauts)<br/>Fort besoin de cohérence ACID avec factures/utilisateurs" --> R["🐘 <b>Rester sous PostgreSQL / SQL</b><br/>(CTE récursives, ltree, tables de fermeture)<br/><i>Simplicité d'exploitation et intégrité totale</i>"]
```

#### ⚙️ L'Explication Technique : Pourquoi Neo4j est plus rapide sur les traversées profondes ?

* **En SQL Relationnel :** Chaque traversée d'arête est une **recherche dans un index B-Tree** ($O(\log N)$). À 1 saut, c'est instantané. À 6 sauts successifs sur 50 millions de lignes, le moteur doit enchaîner 6 recherches d'index et jointures massives, ce qui entraîne une dégradation exponentielle des temps de réponse.
* **Dans une base graphe native (Neo4j) :** Les relations sont stockées sous forme de **pointeurs mémoire bidirectionnels directs** (*Index-Free Adjacency*). Parcourir une arête consiste simplement à suivre une adresse mémoire en $O(1)$. Que la base contienne 100 nœuds ou 1 milliard de nœuds, passer d'un voisin à l'autre prend rigoureusement le même temps.

#### ⚖️ Synthèse Comparative Finale :

| Critère | 🐘 PostgreSQL (SQL) | 🕸️ Neo4j / Memgraph (Graphe Natif) |
| :--- | :--- | :--- |
| **Idéal pour** | Transactions commerciales, comptabilité, arbres, catalogues, réseaux à 1-3 sauts. | Réseaux sociaux profonds, cartographie d'infrastructures, détection de fraude complexe, bio-informatique. |
| **Intégrité & ACID** | **Absolue** (contraintes `CHECK`, `FK`, `CASCADE`, types stricts). | Bonne, mais schéma souvent optionnel (*Schema-flexible*). |
| **Complexité opérationnelle** | **Très faible** (une seule base existante à sauvegarder et superviser). | **Moyenne à élevée** (nouvelle infrastructure, double synchronisation des données). |
| **Algorithmes avancés** | Difficiles à exprimer en SQL pur. | **Natif** (PageRank, plus court chemin $A^*$, similarité cosinus, Louvain en C++). |

---

## 11. Architecture Applicative : Piloter PostgreSQL avec Python (`psycopg`), Ingestion & Environnement `uv`

Une base de données relationnelle ne vit pas isolée dans un terminal : elle constitue le socle de persistance d'une application logicielle (CLI, API web, pipeline de données). Ce chapitre synthétise les principes professionnels d'intégration entre **PostgreSQL** et **Python (`psycopg` v3)**.

---

### 11.1 Séparation des Responsabilités : Fichiers SQL Statiques vs Couche Python

Les scripts `.sql` sont indispensables pour définir le schéma, les contraintes et les requêtes de référence, mais ils sont **statiques**. Une couche applicative Python les complète sans les remplacer :

| Besoin concret | Scripts `.sql` seuls (`psql` / pgAdmin) | Couche applicative Python (`psycopg`) |
| :--- | :--- | :--- |
| **Quand s'exécutent-ils ?** | Au déploiement du schéma, aux migrations et lors d'analyses manuelles. | En continu : menu interactif, serveur API, tâches d'import planifiées. |
| **Origine des données** | Figées dans le script `.sql`. | Saisies utilisateur en direct, fichiers CSV/JSON, flux réseau externes. |
| **Sécurité des entrées** | Concaténer du texte brut dans du SQL expose aux **injections SQL** et plante sur une apostrophe (`Chang'e 5`). | **Requêtes paramétrées (`%s`)** séparant strictement la structure SQL des valeurs. |
| **Secrets & collaboration Git** | Un `.sql` ne sait pas lire un fichier `.env` local. | Lit le fichier local `.env` (exclu de Git) pour ne jamais exposer de mot de passe dans le dépôt. |
| **Sessions & permissions métier** | Ne gère pas un parcours interactif ni un blocage de menu applicatif. | Authentifie l'utilisateur côté PostgreSQL puis adapte les actions autorisées selon son profil. |
| **Algorithmes complexes** | Les algorithmes itératifs ou de graphes pondérés multi-critères sont lourds en pur SQL. | Charge les données depuis PostgreSQL et exécute l'algorithme optimal en mémoire (ex. Dijkstra via `heapq`). |

* **Image mentale :** **PostgreSQL + les fichiers `.sql`** forment la **bibliothèque, ses rayonnages et son règlement** (schéma 3NF, contraintes `PK`/`FK`/`CHECK`/`UNIQUE`, requêtes de référence). **La couche Python (`psycopg`)** est le **logiciel d'accueil** qui authentifie les usagers, valide leurs saisies, importe les catalogues externes et orchestre les transactions.

```mermaid
flowchart LR
    CSV["Sources externes (CSV, API, saisies CLI)"] --> PY["Application Python (psycopg v3)"]
    ENV["Fichier local .env (exclu de Git)"] --> DB["Module db.py (DbConfig + connexion)"]
    DB --> PY
    PY -->|"Requêtes paramétrées (%s) + COMMIT / ROLLBACK"| PG[("Serveur PostgreSQL (Tables 3NF & Contraintes)")]
    PG -->|"Lignes SQL (SELECT / RETURNING)"| PY
```

---

### 11.2 Connexion Sécurisée (`psycopg` v3), Gestion des Secrets (`.env`) & Typage Propre

#### 1. Pourquoi ne JAMAIS écrire ses identifiants PostgreSQL en dur dans le code ?
Écrire `password="mon_mdp"` dans un fichier `.py` suivi par Git pose deux problèmes graves :
1. **Fuite de secrets dans l'historique Git :** tout fichier commité est conservé dans l'historique et exposé si le dépôt est partagé ou publié.
2. **Conflits multi-machines en équipe :** le mot de passe, l'utilisateur ou le port PostgreSQL varient d'un poste à l'autre ; coder ces valeurs en dur crée des conflits à chaque `git pull` / `git push`.

| Fichier | Suivi par Git ? | Rôle |
| :--- | :---: | :--- |
| **`.env.example`** | ✅ Oui (partagé) | Modèle sans secret montrant les variables attendues (`PGHOST`, `PGPORT`, `PGDATABASE`, `PGUSER`, `PGPASSWORD`). |
| **`.env`** | ❌ Non (listé dans `.gitignore`) | Contient uniquement les vrais identifiants locaux de la machine courante. |

#### 2. Modèle propre de module `db.py` (`pathlib`, `dotenv`, `dataclass` & UTF-8 Windows)

```python
import io
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import psycopg
from dotenv import load_dotenv


@dataclass(frozen=True)
class DbConfig:
    """Paramètres de connexion PostgreSQL typés et immuables."""
    dbname: str
    user: str
    password: str
    host: str
    port: int


def configurer_sortie_utf8() -> None:
    """Évite les erreurs d'affichage d'accents dans les consoles Windows."""
    for flux in (sys.stdout, sys.stderr):
        if isinstance(flux, io.TextIOWrapper):
            flux.reconfigure(encoding="utf-8", errors="replace")


def charger_config_db() -> DbConfig:
    """Charge le fichier .env situé à côté du module, sans dépendre du répertoire courant."""
    env_path = Path(__file__).resolve().parent / ".env"
    load_dotenv(env_path)

    mot_de_passe = os.getenv("PGPASSWORD")
    if not mot_de_passe:
        raise RuntimeError("Variable PGPASSWORD manquante dans .env.")

    return DbConfig(
        dbname=os.getenv("PGDATABASE", "ma_base"),
        user=os.getenv("PGUSER", "postgres"),
        password=mot_de_passe,
        host=os.getenv("PGHOST", "localhost"),
        port=int(os.getenv("PGPORT", "5432")),
    )


def ouvrir_connexion(cfg: DbConfig | None = None) -> psycopg.Connection[tuple[Any, ...]]:
    """Passe des arguments nommés explicites (vérification statique Pylance/mypy optimale)."""
    c = cfg if cfg is not None else charger_config_db()
    return psycopg.connect(
        dbname=c.dbname,
        user=c.user,
        password=c.password,
        host=c.host,
        port=c.port,
    )
```

* **`Path(__file__).resolve().parent / ".env"` :** résout le chemin absolu du fichier Python courant (`__file__`), remonte au dossier parent (`.parent`) et assemble `".env"` indépendamment du répertoire depuis lequel on lance la commande.
* **Annotations de type (`-> None`, `DbConfig | None`) & `@dataclass(frozen=True)` :** rendent les contrats d'interface explicites pour l'IDE (Pylance/mypy) et empêchent toute modification accidentelle de la configuration en mémoire.
* **Arguments nommés vs dépaquetage `**dico` :** `psycopg.connect(**dico)` est valide en Python, mais passer des arguments nommés explicites depuis une `dataclass` garantit une vérification statique complète des types (`port: int`, `host: str`).

---

### 11.3 Requêtes Paramétrées (`%s`), Prévention des Injections SQL & Lecture des Résultats

> [!CAUTION]
> **Règle de sécurité absolue : ne JAMAIS construire une requête SQL par f-string ou concaténation (`+`) !**  
> Si un utilisateur saisit `' OR '1'='1` ou un nom contenant une apostrophe (`Chang'e 5`), une f-string casse la requête ou ouvre une faille critique d'**injection SQL** permettant de lire, modifier ou détruire la base.

```python
# ❌ DANGEREUX : vulnérable aux injections SQL et plante sur les apostrophes
cur.execute(f"SELECT id_etudiant, nom FROM etudiant WHERE nom = '{saisie}';")

# ✅ SÉCURISÉ : requête paramétrée (%s) — PostgreSQL sépare strictement le code SQL des données
with ouvrir_connexion() as conn, conn.cursor() as cur:
    cur.execute(
        """
        INSERT INTO etudiant (id_etudiant, nom, prenom, email, date_naissance)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING id_etudiant;
        """,
        (10, "O'Connor", "Sarah", "sarah.oconnor@etu.fr", "2002-04-12"),
    )
    row = cur.fetchone()
    if row is None:
        raise RuntimeError("Aucun identifiant retourné.")
    nouvel_id = row[0]

    # Lecture multi-lignes avec fetchall() et formatage aligné (:<15 gauche, :>6 droite)
    cur.execute("SELECT id_etudiant, nom, email FROM etudiant ORDER BY nom;")
    for id_etu, nom, email in cur.fetchall():
        print(f"{id_etu:>4} | {nom:<15} | {email}")
```

* **`%s` en `psycopg` :** marqueur universel pour **tous** les types Python (`str`, `int`, `float`, `date`, `bool`, `None` $\to$ `NULL`), jamais entouré de guillemets dans la chaîne SQL ! Notez que pour un seul paramètre, on passe un tuple à 1 élément avec virgule finale : `(valeur,)`.
* **`fetchone()` vs `fetchall()` :** `fetchone()` retourne un tuple ou `None` (toujours vérifier `if row is None:` avant d'indexer `row[0]`) ; `fetchall()` retourne la liste de tous les tuples résultants.
* **Gestionnaires de contexte (`with`) :** garantissent la fermeture propre du curseur et de la connexion même en cas d'exception.

---

### 11.4 Pilotage des Transactions côté Python (`commit`, `rollback`, `conn.transaction()`)

Dans `psycopg` v3, une connexion s'ouvre par défaut avec **`autocommit = False`** : aucune écriture n'est persistée tant qu'un `commit` n'est pas déclenché. Deux motifs coexistent :

#### 1. Contrôle manuel (`conn.commit()` / `conn.rollback()`) — Opérations unitaires
```python
try:
    with conn.cursor() as cur:
        cur.execute("UPDATE inscription SET note = %s WHERE id_etudiant = %s;", (16.5, 1))
    conn.commit()    # Valide définitivement (Durabilité WAL)
except psycopg.Error as err:
    conn.rollback()  # Annule proprement l'état d'erreur de la connexion
    print(f"Erreur SQL : {err}")
```

#### 2. Bloc transactionnel déclaratif `with conn.transaction():` — Recommandé en multi-tables
```python
conn.rollback()  # Referme une éventuelle transaction de lecture implicite ouverte par un SELECT antérieur
with conn.transaction(), conn.cursor() as cur:
    cur.execute("INSERT INTO etudiant (...) VALUES (...);", (...))
    cur.execute("INSERT INTO dossier_administratif (...) VALUES (...);", (...))
    # -> Succès du bloc : COMMIT automatique à la sortie
    # -> Exception levée : ROLLBACK automatique !
```

> [!IMPORTANT]
> **Le piège subtil du `SELECT` précédent sous `autocommit = False` :**  
> Lorsque `autocommit = False`, le moindre `SELECT` exécuté auparavant (par exemple pour afficher un menu ou lister des options) ouvre automatiquement une **transaction implicite** côté `psycopg`. Si l'on appelle ensuite `with conn.transaction():` sans avoir refermé cette lecture, `psycopg` imbrique un simple **`SAVEPOINT`** dans la transaction existante au lieu de démarrer un vrai `BEGIN` de premier niveau ! Appeler `conn.rollback()` avant `with conn.transaction():` clôt proprement la transaction de lecture seule afin que la sortie du bloc déclenche un véritable **`COMMIT`** durable et visible par les autres connexions.

---

> [!NOTE]
> **Sécurité applicative (RBAC 3NF, hachage des mots de passe & DCL) :**  
> La séparation entre les privilèges SGBD (DCL : `CREATE ROLE`, `GRANT`, `REVOKE`) et le contrôle d'accès applicatif (tables `profil` et `utilisateur` en 3NF, hachage `Argon2id` / `bcrypt` en production vs `md5()` d'illustration) est détaillée au **[Chapitre 8 — DCL](#8-dcl-data-control-language--rôles-privilèges--sécurité-des-accès)** (en particulier la [section 8.2](#82-sécurité-applicative--profils-rbac-3nf-hachage-de-mots-de-passe--articulation-dcl)).

---

### 11.5 Ingestion de Données Externes (CSV) : `COPY` vs `\copy` vs ETL Python Idempotent

Lorsque des données proviennent de fichiers CSV externes, trois stratégies existent :

| Approche | Où s'exécute la lecture du fichier ? | Avantages | Limites principales |
| :--- | :--- | :--- | :--- |
| **SQL `COPY table FROM '/chemin'`** | Côté **serveur** PostgreSQL | Vitesse maximale sur des millions de lignes déjà propres. | Exige un chemin absolu lisible par l'utilisateur système `postgres` : **non portable** en équipe / multi-OS ; aucune transformation complexe possible. |
| **Méta-commande `psql` `\copy`** | Côté **client** `psql` | Lit des chemins relatifs locaux sans droits système serveur. | Spécifique au terminal **`psql`** : échoue dans pgAdmin Query Tool ou via `psycopg` ; transformations très limitées. |
| **Script ETL Python (`csv` + `psycopg`)** | Côté **application** Python | **100 % portable**, permet de filtrer les colonnes, normaliser des libellés, convertir les chaînes vides en `NULL`, résoudre les `FK`, et rendre l'import **idempotent** (`ON CONFLICT ... DO UPDATE`) dans un seul `with conn.transaction():`. | Légèrement plus lent que `COPY` brut (largement compensé par le traitement par lots ou `cur.copy()` de `psycopg` v3 pour les très gros volumes). |

---

### 11.6 Gestion d'Environnement Python Reproductible (`uv` + Compatibilité `venv`/`pip`)

#### 1. Pourquoi ne JAMAIS versionner `.venv/` dans Git ?
Le dossier d'environnement virtuel `.venv/` doit toujours figurer dans `.gitignore` pour trois raisons techniques :
1. **Chemins absolus liés à la machine :** sur Windows notamment, `.venv/Scripts/*.exe` et `pyvenv.cfg` encodent le chemin exact de l'interpréteur local (`C:\Users\...`), rendant le dossier inutilisable sur un autre poste.
2. **Binaires natifs dépendants de l'OS et de la version Python :** les paquets compilés comme `psycopg-binary` embarquent des bibliothèques natives (`.pyd` Windows vs `.so` Linux/macOS) propres à une plateforme précise.
3. **Alourdissement inutile du dépôt Git :** des dizaines de mégaoctets de dépendances tierces polluent l'historique.

#### 2. Flux moderne reproductible avec `uv` (et passerelle `requirements.txt` pour `venv`/`pip`)

```mermaid
flowchart LR
    P["pyproject.toml (dépendances directes PEP 621)"] -->|"uv add / uv lock"| L["uv.lock (versions exactes & hashes)"]
    L -->|"uv sync / uv run (Poste avec uv)"| V1[".venv local géré par uv"]
    L -->|"uv export --no-dev"| R["requirements.txt (liste plate figée)"]
    R -->|"python -m venv + pip install -r (Poste sans uv)"| V2[".venv local via pip"]
```

| Fichier | Rôle |
| :--- | :--- |
| **`pyproject.toml`** | Déclare la version minimale de Python et les dépendances directes du projet (standard PEP 621). |
| **`uv.lock`** | Verrouille les versions exactes et empreintes cryptographiques de tout l'arbre de dépendances (ne jamais éditer à la main). |
| **`.python-version`** | Indique la version Python cible recommandée pour `uv`. |
| **`requirements.txt`** *(optionnel, travail hybride)* | Liste plate exportée depuis `uv.lock` pour les collaborateurs utilisant `python -m venv` + `pip`. |

```powershell
# Utilisation quotidienne avec uv (recommandée : pas besoin d'activer .venv manuellement)
uv sync                      # Installe/synchronise l'environnement depuis uv.lock
uv add "psycopg[binary]"     # Ajoute une dépendance dans pyproject.toml + uv.lock
uv run python mon_script.py  # Exécute le script dans le bon .venv isolé

# Exporter un requirements.txt propre pour un collaborateur sans uv :
uv export --format requirements.txt --no-hashes --no-dev --no-emit-project -o requirements.txt
```
*(L'option `--no-dev` exclut les linters locaux comme `ruff`, et `--no-emit-project` évite d'inscrire le projet lui-même en paquet éditable.)*

---

## 12. Le Grand Cas Pratique d'Intégration : L'Architecture Complète Pas-à-Pas (De A à Z)

Pour mettre en œuvre l'architecture relationnelle de bout en bout, cette étude de cas industrielle complète réunit **l'ensemble des concepts fondamentaux** :  
- **Les 3 cardinalités relationnelles** : Une relation $1:1$ optionnelle (`||--o|`), des relations $1:N$ (`||--o{` et `|o--o{`), et une relation $M:N$ porteuse de données.
- **Toutes les contraintes d'intégrité** : `PRIMARY KEY` (simples et composites), `CHECK`, `UNIQUE`, `NOT NULL`, `DEFAULT`.
- **Toutes les politiques de suppression** : `ON DELETE RESTRICT`, `ON DELETE CASCADE`, `ON DELETE SET NULL`.
- **Toutes les familles du langage SQL** : **DDL** (`CREATE`, `ALTER`, `INDEX`, `VIEW`), **DML** (`INSERT`, `UPDATE`, `UPSERT`, `DELETE`), **DQL** (`SELECT`, `JOIN`, `GROUP BY`, `HAVING`, `ORDER BY`, `LIMIT`), **TCL** (`BEGIN`, `SAVEPOINT`, `ROLLBACK`, `COMMIT`) et **DCL** (`GRANT`, `REVOKE`).

Les scripts complets et exécutables sont disponibles dans le dossier dédié :  
👉 [`projets_sql/cours_complet/tp_complet/`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/tp_complet/)

---

### 12.1 Le Scénario Métier & Les 3 Relations Cardinales (1:1, 1:N, M:N)

Nous modélisons le système d'information académique de **l'Institut Supérieur d'Ingénierie** :

```mermaid
erDiagram
    DEPARTEMENT ||--o{ ENSEIGNANT : "1:N (id_dept)"
    ENSEIGNANT |o--o{ COURS : "0..1:N (id_enseignant)"
    ETUDIANT ||--o| DOSSIER_ADMINISTRATIF : "1:1 (id_etudiant)"
    ETUDIANT ||--o{ INSCRIPTION : "M:N (id_etudiant)"
    COURS ||--o{ INSCRIPTION : "M:N (id_cours)"

    DEPARTEMENT {
        int id_dept PK
        varchar nom UK
        varchar batiment
        numeric budget
    }

    ENSEIGNANT {
        int id_enseignant PK
        varchar nom
        varchar email UK
        numeric salaire
        int id_dept FK
    }

    COURS {
        int id_cours PK
        varchar code_cours UK
        varchar titre
        int credits_ects
        int id_enseignant FK
    }

    ETUDIANT {
        int id_etudiant PK
        varchar nom
        varchar prenom
        varchar email UK
        date date_naissance
        varchar statut
    }

    DOSSIER_ADMINISTRATIF {
        int id_dossier PK
        int id_etudiant FK, UK
        varchar num_secu UK
        int bourse_echelon
        varchar contact_urgence
    }

    INSCRIPTION {
        int id_etudiant PK, FK
        int id_cours PK, FK
        numeric note
        date date_inscription
    }
```

#### 🧩 Analyse Métier des Relations et Cardinalités :

1. **Relation $1:1$ optionnelle (`||--o|`) : `ETUDIANT` $\longleftrightarrow$ `DOSSIER_ADMINISTRATIF`**  
   - *Règle Métier :* Un étudiant possède au maximum un dossier administratif/médical confidentiel (`0..1` : un nouvel étudiant comme Étienne peut exister avant le dépôt de son dossier). Un dossier appartient obligatoirement à un et un seul étudiant (`1..1`).
   - *Implémentation SQL :* Conformément à la règle d'or de la [section 4.6](#46-parentalité-notation-crows-foot--combinatoire-des-cardinalités-erd-vs-sql), la clé étrangère `id_etudiant` vit dans la table dépendante `dossier_administratif` avec **`NOT NULL UNIQUE`**, produisant exactement la liaison **`||--o|`**.
   - *Politique de suppression :* `ON DELETE CASCADE`. Si l'étudiant quitte l'établissement et que sa fiche est supprimée, son dossier administratif est détruit automatiquement.

2. **Relations $1:N$ (One-to-Many) :**  
   - **`DEPARTEMENT` $\longleftrightarrow$ `ENSEIGNANT` (`||--o{`)** : Un département héberge `0..N` enseignants ; chaque enseignant appartient obligatoirement à `1` département (`id_dept NOT NULL`).  
     *Politique :* `ON DELETE RESTRICT`. Il est **interdit** de supprimer un département s'il compte encore des professeurs en activité.
   - **`ENSEIGNANT` $\longleftrightarrow$ `COURS` (`|o--o{`)** : Un enseignant est responsable de `0..N` cours ; un cours peut temporairement ne pas avoir d'enseignant titulaire (`id_enseignant` nullable, ex. séminaire sans prof assigné).  
     *Politique :* `ON DELETE SET NULL`. Si un enseignant démissionne ou part à la retraite, le cours n'est pas détruit : son champ `id_enseignant` passe temporairement à `NULL` en attendant la nomination d'un remplaçant.

3. **Relation $M:N$ (Many-to-Many) : `ETUDIANT` $\longleftrightarrow$ `COURS` (via `INSCRIPTION`)**  
   - *Règle Métier :* Un étudiant s'inscrit à plusieurs cours ; un cours accueille une promotion d'étudiants.
   - *Implémentation SQL :* Table de liaison `inscription` avec **clé primaire composite** `PRIMARY KEY (id_etudiant, id_cours)`.
   - *Données portées :* La note d'examen (`note`) et la date d'inscription (`date_inscription`).
   - *Politique :* `ON DELETE CASCADE`. La suppression d'un étudiant ou d'un cours nettoie automatiquement les inscriptions associées.

---

### 12.2 Phase 1 — DDL : Structure des Tables, Contraintes & Vues

Le script [`01_ddl_structure.sql`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/tp_complet/01_ddl_structure.sql) met en place l'environnement complet dans un schéma PostgreSQL dédié (`tp_complet`) :

```sql
-- 0. Isolation dans un schéma propre
CREATE SCHEMA IF NOT EXISTS tp_complet;
SET search_path TO tp_complet;

-- 1. Nettoyage préalable dans l'ordre inverse des dépendances
DROP VIEW IF EXISTS vue_bulletin_notes CASCADE;
DROP TABLE IF EXISTS inscription CASCADE;
DROP TABLE IF EXISTS dossier_administratif CASCADE;
DROP TABLE IF EXISTS etudiant CASCADE;
DROP TABLE IF EXISTS cours CASCADE;
DROP TABLE IF EXISTS enseignant CASCADE;
DROP TABLE IF EXISTS departement CASCADE;

-- 2. Création des entités 1:N
CREATE TABLE departement (
    id_dept  INTEGER PRIMARY KEY,
    nom      VARCHAR(100) NOT NULL UNIQUE,
    batiment VARCHAR(50)  NOT NULL
);

CREATE TABLE enseignant (
    id_enseignant INTEGER PRIMARY KEY,
    nom           VARCHAR(100) NOT NULL,
    email         VARCHAR(150) NOT NULL UNIQUE,
    salaire       NUMERIC(8,2) NOT NULL CHECK (salaire > 0),
    id_dept       INTEGER NOT NULL,
    CONSTRAINT fk_enseignant_dept 
        FOREIGN KEY (id_dept) 
        REFERENCES departement(id_dept) 
        ON DELETE RESTRICT -- Sécurité : impossible de supprimer le département
);

CREATE TABLE cours (
    id_cours      INTEGER PRIMARY KEY,
    code_cours    VARCHAR(10)  NOT NULL UNIQUE,
    titre         VARCHAR(150) NOT NULL,
    credits_ects  INTEGER      NOT NULL CHECK (credits_ects BETWEEN 1 AND 30),
    id_enseignant INTEGER,
    CONSTRAINT fk_cours_enseignant 
        FOREIGN KEY (id_enseignant) 
        REFERENCES enseignant(id_enseignant) 
        ON DELETE SET NULL -- Souplesse : le cours subsiste sans enseignant
);

-- 3. Création de la relation 1:1 stricte
CREATE TABLE etudiant (
    id_etudiant    INTEGER PRIMARY KEY,
    nom            VARCHAR(100) NOT NULL,
    prenom         VARCHAR(100) NOT NULL,
    email          VARCHAR(150) NOT NULL UNIQUE,
    date_naissance DATE NOT NULL CHECK (date_naissance < CURRENT_DATE),
    statut         VARCHAR(20) DEFAULT 'actif' CHECK (statut IN ('actif', 'diplome', 'suspendu'))
);

CREATE TABLE dossier_administratif (
    id_dossier      INTEGER PRIMARY KEY,
    id_etudiant     INTEGER NOT NULL UNIQUE, -- Clé unique = garantit le 1:1 strict !
    num_secu        VARCHAR(15) NOT NULL UNIQUE,
    bourse_echelon  INTEGER DEFAULT 0 CHECK (bourse_echelon BETWEEN 0 AND 7),
    contact_urgence VARCHAR(150) NOT NULL,
    CONSTRAINT fk_dossier_etudiant 
        FOREIGN KEY (id_etudiant) 
        REFERENCES etudiant(id_etudiant) 
        ON DELETE CASCADE -- Nettoyage automatique en cascade
);

-- 4. Création de la relation M:N
CREATE TABLE inscription (
    id_etudiant      INTEGER NOT NULL,
    id_cours         INTEGER NOT NULL,
    note             NUMERIC(4,2) CHECK (note BETWEEN 0 AND 20),
    date_inscription DATE NOT NULL DEFAULT CURRENT_DATE,
    CONSTRAINT pk_inscription 
        PRIMARY KEY (id_etudiant, id_cours), -- Clé composite
    CONSTRAINT fk_inscription_etudiant 
        FOREIGN KEY (id_etudiant) REFERENCES etudiant(id_etudiant) ON DELETE CASCADE,
    CONSTRAINT fk_inscription_cours 
        FOREIGN KEY (id_cours) REFERENCES cours(id_cours) ON DELETE CASCADE
);

-- 5. Commandes DDL d'évolution et d'optimisation
-- A. ALTER TABLE : ajout de colonne et de contrainte
ALTER TABLE departement ADD COLUMN budget NUMERIC(12,2) DEFAULT 50000.00;
ALTER TABLE departement ADD CONSTRAINT chk_budget_positif CHECK (budget >= 0);

-- B. Stratégie d'indexation complète (5 index ciblés, sans doublon avec PK / UNIQUE)
-- 1. Clé étrangère enseignant -> departement (jointures + ON DELETE RESTRICT)
CREATE INDEX idx_enseignant_id_dept
    ON enseignant (id_dept);

-- 2. Index PARTIEL sur FK nullable (ignore les séminaires sans professeur titulaire)
CREATE INDEX idx_cours_id_enseignant
    ON cours (id_enseignant)
    WHERE id_enseignant IS NOT NULL;

-- 3. Index COMPOSITE (nom, prenom) : couvre aussi les recherches par nom seul (préfixe gauche)
CREATE INDEX idx_etudiant_nom_prenom
    ON etudiant (nom, prenom);

-- 4. Index PARTIEL sur valeur rare (évite d'indexer toute la colonne statut à faible sélectivité)
CREATE INDEX idx_etudiant_statut_suspendu
    ON etudiant (id_etudiant)
    WHERE statut = 'suspendu';

-- 5. Index M:N INVERSÉ + COMPOSITE + COUVRANT (INCLUDE) sur inscription :
--    La PK (id_etudiant, id_cours) couvre les recherches par étudiant ; cet index
--    accélère les classements par cours, ON DELETE CASCADE et les Index Only Scan.
CREATE INDEX idx_inscription_cours_note
    ON inscription (id_cours, note DESC)
    INCLUDE (date_inscription);

-- C. CREATE VIEW : table virtuelle du bulletin scolaire synthétique
-- (DDL car "CREATE VIEW" crée un objet persistant dans le dictionnaire du SGBD,
--  même si la formule interne utilise des jointures DQL)
CREATE VIEW vue_bulletin_notes AS
SELECT 
    e.id_etudiant,
    e.nom || ' ' || e.prenom AS etudiant_complet,
    c.code_cours,
    c.titre AS intitule_cours,
    c.credits_ects,
    i.note,
    ens.nom AS professeur_responsable
FROM inscription i
INNER JOIN etudiant   e   ON i.id_etudiant = e.id_etudiant
INNER JOIN cours      c   ON i.id_cours = c.id_cours
LEFT  JOIN enseignant ens ON c.id_enseignant = ens.id_enseignant; 
-- Note : LEFT JOIN ici conserve les cours dont id_enseignant est NULL (ex: sans prof assigné)
```

#### ⚡ Synthèse de la stratégie d'indexation de `tp_complet` (Implicites vs Explicites)

| Table | Index implicites (`PK` / `UNIQUE`) — déjà créés | Index explicites ajoutés (`CREATE INDEX`) | Pourquoi ce choix ? |
| :--- | :--- | :--- | :--- |
| **`departement`** | `id_dept` (`PK`), `nom` (`UNIQUE`) | *(aucun)* | Table de référence très courte, déjà couverte par `PK` + `UNIQUE`. |
| **`enseignant`** | `id_enseignant` (`PK`), `email` (`UNIQUE`) | `idx_enseignant_id_dept` | Clé étrangère non indexée par défaut (`JOIN` département + `ON DELETE RESTRICT`). |
| **`cours`** | `id_cours` (`PK`), `code_cours` (`UNIQUE`) | `idx_cours_id_enseignant` *(partiel `IS NOT NULL`)* | FK nullable : l'index partiel ignore les cours sans professeur assigné. |
| **`etudiant`** | `id_etudiant` (`PK`), `email` (`UNIQUE`) | `idx_etudiant_nom_prenom` *(composite)* + `idx_etudiant_statut_suspendu` *(partiel)* | Le composite couvre `(nom, prenom)` et `(nom)` seul (préfixe gauche) ; le partiel évite le piège de faible sélectivité sur `statut`. |
| **`dossier_administratif`** | `id_dossier` (`PK`), `id_etudiant` (`UNIQUE`), `num_secu` (`UNIQUE`) | *(aucun)* | **Zéro doublon :** la FK `id_etudiant` est déjà `UNIQUE`, donc déjà indexée automatiquement ! |
| **`inscription`** | `(id_etudiant, id_cours)` (`PK` composite) | `idx_inscription_cours_note` *(inversé + `INCLUDE`)* | La `PK` couvre `id_etudiant` ; cet index couvre les classements par `id_cours`, le `ON DELETE CASCADE` et permet des `Index Only Scan`. |

---

### 12.3 Phase 2 — DML : Peuplement, Mises à Jour & Politiques ON DELETE

Le script [`02_dml_donnees.sql`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/tp_complet/02_dml_donnees.sql) démontre toutes les opérations de manipulation de données.

#### 1. Insertions initiales :
```sql
-- Départements
INSERT INTO departement (id_dept, nom, batiment, budget) VALUES 
(1, 'Informatique & IA', 'Bâtiment Alan Turing', 120000.00),
(2, 'Génie Mécanique',   'Bâtiment Léonard de Vinci', 95000.00),
(3, 'Mathématiques',     'Bâtiment Henri Poincaré', 70000.00);

-- Enseignants
INSERT INTO enseignant (id_enseignant, nom, email, salaire, id_dept) VALUES 
(101, 'Prof. Ada Lovelace',  'ada.lovelace@ecole.fr',  4200.00, 1),
(102, 'Prof. Donald Knuth',  'donald.knuth@ecole.fr',  4500.00, 1),
(103, 'Prof. Marie Curie',   'marie.curie@ecole.fr',   4800.00, 2),
(104, 'Prof. Carl F. Gauss', 'carl.gauss@ecole.fr',    4100.00, 3);

-- Cours
INSERT INTO cours (id_cours, code_cours, titre, credits_ects, id_enseignant) VALUES 
(201, 'INFO101', 'Bases de Données & Modélisation', 6, 101),
(202, 'INFO102', 'Algorithmes & Structures',        6, 102),
(203, 'MECA201', 'Mécanique des Fluides',           5, 103),
(204, 'MATH101', 'Algèbre Linéaire Avancée',        4, 104),
(205, 'SEMI001', 'Séminaire Éthique & IA',          2, NULL); -- Cours sans enseignant titulaire

-- Étudiants & Dossiers (1:1)
INSERT INTO etudiant (id_etudiant, nom, prenom, email, date_naissance, statut) VALUES 
(1, 'Dupont',   'Alice',   'alice.dupont@etu.fr',   '2003-05-14', 'actif'),
(2, 'Martin',   'Bob',     'bob.martin@etu.fr',     '2002-11-20', 'actif'),
(3, 'Bernard',  'Charlie', 'charlie.bernard@etu.fr','2004-02-03', 'actif'),
(4, 'Dubois',   'Diane',   'diane.dubois@etu.fr',   '2003-08-29', 'actif'),
(5, 'Moreau',   'Étienne', 'etienne.moreau@etu.fr', '2001-07-12', 'suspendu');

INSERT INTO dossier_administratif (id_dossier, id_etudiant, num_secu, bourse_echelon, contact_urgence) VALUES 
(501, 1, '103057501234567', 3, 'Mme Dupont - 0601020304'),
(502, 2, '102116909876543', 0, 'M. Martin - 0611223344'),
(503, 3, '104029204561234', 5, 'Dr Bernard - 0699887766'),
(504, 4, '203083307894561', 2, 'Mme Dubois - 0655443322');

-- Inscriptions (M:N)
INSERT INTO inscription (id_etudiant, id_cours, note, date_inscription) VALUES 
(1, 201, 18.5, '2026-09-01'), (1, 202, 16.0, '2026-09-01'), (1, 204, 14.0, '2026-09-02'),
(2, 201, 12.0, '2026-09-01'), (2, 203, 15.5, '2026-09-03'),
(3, 201, 09.0, '2026-09-02'), (3, 202, 11.0, '2026-09-02'),
(4, 201, 19.0, '2026-09-01'), (4, 204, 17.5, '2026-09-02');
```

#### 2. Mises à jour ciblées (`UPDATE`) et UPSERT :
```sql
-- A. Augmentation de 5% du salaire des profs d'informatique
UPDATE enseignant 
SET salaire = ROUND(salaire * 1.05, 2) 
WHERE id_dept = 1;

-- B. Correction de la note de Bob en BDD suite à un recours
UPDATE inscription 
SET note = 13.50 
WHERE id_etudiant = 2 AND id_cours = 201;

-- C. UPSERT : Insérer ou mettre à jour la note si l'inscription existe déjà
INSERT INTO inscription (id_etudiant, id_cours, note, date_inscription) 
VALUES (1, 201, 19.5, CURRENT_DATE)
ON CONFLICT (id_etudiant, id_cours) 
DO UPDATE SET note = EXCLUDED.note;
```

#### 3. Démonstration des politiques `ON DELETE` :
- **Test `ON DELETE RESTRICT` :**  
  `DELETE FROM departement WHERE id_dept = 1;`  
  ❌ **Bloqué !** PostgreSQL refuse car des enseignants sont rattachés au département.
- **Test `ON DELETE SET NULL` :**  
  `DELETE FROM enseignant WHERE id_enseignant = 103;`  
  ✅ **Réussi :** Le cours de mécanique subsiste mais son `id_enseignant` passe à `NULL`.
- **Test `ON DELETE CASCADE` :**  
  `DELETE FROM etudiant WHERE id_etudiant = 3;`  
  ✅ **Réussi :** Charlie est effacé, son dossier administratif n°503 et ses deux inscriptions sont effacés en cascade.

---

### 12.4 Phase 3 — DQL : La Symphonie Complète des Requêtes

Le script [`03_dql_requetes.sql`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/tp_complet/03_dql_requetes.sql) mobilise l'ensemble des constructions DQL et d'analyse de plans d'exécution.

#### 1. Jointure 1:1 stricte : Profil administratif des étudiants
```sql
SELECT 
    e.id_etudiant,
    e.nom,
    e.prenom,
    d.num_secu,
    d.bourse_echelon,
    d.contact_urgence
FROM etudiant e
INNER JOIN dossier_administratif d ON e.id_etudiant = d.id_etudiant
ORDER BY d.bourse_echelon DESC;
```

#### 2. Multi-jointure 5 tables en cascade (Traversée intégrale du graphe)
```sql
SELECT 
    e.nom || ' ' || e.prenom    AS etudiant,
    c.titre                     AS cours,
    i.note                      AS note_obtenue,
    ens.nom                     AS enseignant_responsable,
    dept.nom                    AS departement
FROM inscription i
INNER JOIN etudiant    e    ON i.id_etudiant = e.id_etudiant
INNER JOIN cours       c    ON i.id_cours = c.id_cours
LEFT  JOIN enseignant  ens  ON c.id_enseignant = ens.id_enseignant
LEFT  JOIN departement dept ON ens.id_dept = dept.id_dept
ORDER BY c.titre, i.note DESC;
```

#### 3. `LEFT JOIN` : Détecter les étudiants sans inscription
```sql
SELECT 
    e.id_etudiant,
    e.nom,
    e.prenom,
    c.titre AS cours_inscrit,
    i.note
FROM etudiant e
LEFT JOIN inscription i ON e.id_etudiant = i.id_etudiant
LEFT JOIN cours c       ON i.id_cours = c.id_cours
ORDER BY e.id_etudiant;
```
*(Permet de repérer instantanément Étienne qui s'affiche avec des valeurs `NULL` pour le cours et la note).*

#### 4. Bilan Statistique par Cours (`GROUP BY` + Agrégats)
```sql
SELECT 
    c.code_cours,
    c.titre,
    COUNT(i.id_etudiant)  AS effectif,
    ROUND(AVG(i.note), 2) AS moyenne_promo,
    MIN(i.note)           AS note_min,
    MAX(i.note)           AS note_max
FROM cours c
LEFT JOIN inscription i ON c.id_cours = i.id_cours
GROUP BY c.id_cours, c.code_cours, c.titre
ORDER BY effectif DESC, moyenne_promo DESC NULLS LAST;
```

#### 5. Filtrage après agrégation (`HAVING`)
```sql
-- Retenir uniquement les cours d'au moins 2 inscrits ayant une moyenne >= 14
SELECT 
    c.code_cours,
    c.titre,
    COUNT(i.id_etudiant)  AS effectif,
    ROUND(AVG(i.note), 2) AS note_moyenne
FROM cours c
INNER JOIN inscription i ON c.id_cours = i.id_cours
GROUP BY c.code_cours, c.titre
HAVING COUNT(i.id_etudiant) >= 2 
   AND AVG(i.note) >= 14.00
ORDER BY note_moyenne DESC;
```

#### 6. Podium d'excellence (`ORDER BY` + `LIMIT`)
```sql
-- Les 2 meilleures notes attribuées dans l'école
SELECT 
    e.nom || ' ' || e.prenom AS etudiant,
    c.titre AS cours,
    i.note
FROM inscription i
INNER JOIN etudiant e ON i.id_etudiant = e.id_etudiant
INNER JOIN cours c    ON i.id_cours = c.id_cours
ORDER BY i.note DESC
LIMIT 2;
```

#### 7. Interrogation directe de la vue DDL (`vue_bulletin_notes`)
```sql
SELECT * 
FROM vue_bulletin_notes 
WHERE note >= 15.0
ORDER BY note DESC;
```

#### 8. Analyse du plan d'exécution (`EXPLAIN (ANALYZE, VERBOSE, BUFFERS)`)
```sql
-- Requête ciblant exactement l'index couvrant idx_inscription_cours_note :
-- (Sur 9 lignes de démonstration, PostgreSQL peut choisir Seq Scan ;
--  dès que la table grandit, cette requête bascule en Index Only Scan.)
EXPLAIN (ANALYZE, VERBOSE, BUFFERS)
SELECT id_cours, note, date_inscription
FROM inscription
WHERE id_cours = 201
ORDER BY note DESC;
```

#### 9. Audit complet des index actifs du schéma `tp_complet`
```sql
SELECT
    t.relname AS nom_table,
    i.relname AS nom_index,
    CASE
        WHEN ix.indisprimary THEN 'Implicite (PK)'
        WHEN ix.indisunique  THEN 'Implicite (UNIQUE)'
        ELSE 'Explicite (CREATE INDEX)'
    END AS origine,
    pg_size_pretty(pg_relation_size(i.oid)) AS taille
FROM pg_index ix
INNER JOIN pg_class t ON t.oid = ix.indrelid
INNER JOIN pg_class i ON i.oid = ix.indexrelid
INNER JOIN pg_namespace n ON n.oid = t.relnamespace
WHERE n.nspname = 'tp_complet'
ORDER BY t.relname, ix.indisprimary DESC, ix.indisunique DESC, i.relname;
```

---

### 12.5 Phase 4 — TCL & DCL : Transactions ACID & Privilèges

Le script [`04_tcl_dcl.sql`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/tp_complet/04_tcl_dcl.sql) illustre la robustesse industrielle :

#### 1. TCL : Virement de budget sécurisé avec point de sauvegarde (`SAVEPOINT`)
```sql
BEGIN; -- Début de la transaction

-- Étape 1 : Débit de 10 000 € au département Informatique
UPDATE departement 
SET budget = budget - 10000.00 
WHERE id_dept = 1;

SAVEPOINT etape_debit; -- On marque une balise de sécurité

-- Étape 2 : Erreur humaine de saisie ! On crédite le département 3 par erreur
UPDATE departement 
SET budget = budget + 10000.00 
WHERE id_dept = 3;

-- Annulation de l'erreur jusqu'au point de sauvegarde :
ROLLBACK TO SAVEPOINT etape_debit;

-- Étape 3 : Bon crédit appliqué au département 2
UPDATE departement 
SET budget = budget + 10000.00 
WHERE id_dept = 2;

COMMIT; -- Écriture définitive et permanente sur disque
```

#### 2. DCL : Gestion de la sécurité et des privilèges
```sql
-- Création d'un rôle enseignant
CREATE ROLE enseignant_lecteur WITH LOGIN PASSWORD 'secret123';

-- Attribution des droits de lecture seule (GRANT)
GRANT SELECT ON vue_bulletin_notes TO enseignant_lecteur;

-- Révocation de droits (REVOKE)
REVOKE SELECT ON vue_bulletin_notes FROM enseignant_lecteur;
```

---

### 12.6 Comment exécuter ce projet en local (Scripts SQL fournis)

Tous les fichiers de ce TP d'intégration sont stockés dans le sous-dossier :  
📁 [`projets_sql/cours_complet/tp_complet/`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/tp_complet/)

| Fichier | Couche | Contenu et Rôle |
| :--- | :---: | :--- |
| [`01_ddl_structure.sql`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/tp_complet/01_ddl_structure.sql) | **DDL** | Schéma `tp_complet`, 6 tables, relations 1:1, 1:N, M:N, PK, FK, CHECK, UNIQUE, `ALTER TABLE`, **5 index ciblés** (FK, composite, partiels, couvrant `INCLUDE`), `VIEW`. |
| [`02_dml_donnees.sql`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/tp_complet/02_dml_donnees.sql) | **DML** | `INSERT INTO`, `UPDATE`, `UPSERT` (`ON CONFLICT`), tests des politiques `ON DELETE` (`RESTRICT`, `CASCADE`, `SET NULL`). |
| [`03_dql_requetes.sql`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/tp_complet/03_dql_requetes.sql) | **DQL** | 11 requêtes de synthèse : jointures 1:1, 1:N, M:N, `LEFT JOIN`, `CROSS JOIN`, `GROUP BY`, `HAVING`, `ORDER BY`, `LIMIT`, **`EXPLAIN (ANALYZE, VERBOSE, BUFFERS)`** et audit `pg_index`. |
| [`04_tcl_dcl.sql`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/tp_complet/04_tcl_dcl.sql) | **TCL / DCL** | Transactions atomiques avec `SAVEPOINT` et `ROLLBACK`, gestion des privilèges `GRANT` / `REVOKE`. |
| [`run_tp.py`](file:///c:/Users/guill/dev/perso/base_de_donnee/projets_sql/cours_complet/tp_complet/run_tp.py) | **Runner Python** | Exécute automatiquement les 4 scripts SQL dans PostgreSQL et affiche les résultats formatés en console. |

#### 🚀 Commande de lancement en une seule ligne (avec `uv`) :
Dans votre terminal à la racine du projet :
```powershell
uv run python projets_sql/cours_complet/tp_complet/run_tp.py
```

---

> ## 📚 PARTIE IV — Annexes & Références Rapides

## 13. Schémas Relationnels Globaux (Mermaid ERD)

Voici la représentation graphique complète générée automatiquement (Analyse statique des fichiers SQL [public (8 tables), tp_complet (6 tables)]) :

### Schéma `public`

```mermaid
erDiagram
    CLIENT ||--o{ PROJET : "code_client"
    COURS ||--o{ INSCRIPTION : "code_cours"
    EMPLOYE ||--o{ AFFECTATION : "matricule"
    ENSEIGNANT ||--o{ COURS : "num_enseignant"
    ETUDIANT ||--o{ INSCRIPTION : "num_etudiant"
    PROJET ||--o{ AFFECTATION : "code_projet"

    AFFECTATION {
        int matricule PK, FK
        int code_projet PK, FK
        int nb_heures
    }

    CLIENT {
        int code_client PK
        varchar nom
    }

    COURS {
        varchar code_cours PK
        varchar titre
        int credits
        int num_enseignant FK
    }

    EMPLOYE {
        int matricule PK
        varchar nom
        varchar statut
    }

    ENSEIGNANT {
        int num_enseignant PK
        varchar nom
        varchar bureau
    }

    ETUDIANT {
        int num_etudiant PK
        varchar nom
        varchar email UK
    }

    INSCRIPTION {
        int num_etudiant PK, FK
        varchar code_cours PK, FK
        numeric note
    }

    PROJET {
        int code_projet PK
        varchar nom
        int code_client FK
    }

```

### Schéma `tp_complet`

```mermaid
erDiagram
    COURS ||--o{ INSCRIPTION : "id_cours"
    DEPARTEMENT ||--o{ ENSEIGNANT : "id_dept"
    ENSEIGNANT |o--o{ COURS : "id_enseignant"
    ETUDIANT ||--o| DOSSIER_ADMINISTRATIF : "id_etudiant"
    ETUDIANT ||--o{ INSCRIPTION : "id_etudiant"

    COURS {
        int id_cours PK
        varchar code_cours UK
        varchar titre
        int credits_ects
        int id_enseignant FK
    }

    DEPARTEMENT {
        int id_dept PK
        varchar nom UK
        varchar batiment
        numeric budget
    }

    DOSSIER_ADMINISTRATIF {
        int id_dossier PK
        int id_etudiant FK, UK
        varchar num_secu UK
        int bourse_echelon
        varchar contact_urgence
    }

    ENSEIGNANT {
        int id_enseignant PK
        varchar nom
        varchar email UK
        numeric salaire
        int id_dept FK
    }

    ETUDIANT {
        int id_etudiant PK
        varchar nom
        varchar prenom
        varchar email UK
        date date_naissance
        varchar statut
    }

    INSCRIPTION {
        int id_etudiant PK, FK
        int id_cours PK, FK
        numeric note
        date date_inscription
    }

```

---

## 14. Aide-Mémoire, Checklist Méthodologique & Anti-Sèche SQL

Ce chapitre réunit l'ensemble des bonnes pratiques à suivre dans l'ordre logique d'un projet de base de données, ainsi que l'anti-sèche complète des commandes par couche (`DDL`, `DML`, `DQL`, `TCL`, `DCL`).

---

### 14.1 Checklist Méthodologique : Le Cycle de Vie d'un Projet SQL

#### 📐 Phase 0 — Modélisation Conceptuelle (Avant la moindre ligne de SQL)
- [ ] **1. Identification des entités :** Chaque table représente **un concept unique, autonome et au singulier** (`etudiant`, `cours`, `departement`).
- [ ] **2. Choix des clés primaires (PK) :**
  - Chaque table a une clé primaire explicite (jamais `NULL`, toujours unique).
  - Privilégier une clé artificielle auto-incrémentée (`id INT/BIGINT GENERATED ALWAYS AS IDENTITY`) pour la stabilité des entités métier, sans jamais oublier `UNIQUE` sur la clé naturelle.
  - Pour les tables d'association pures ($N:M$), privilégier une clé primaire composite `PRIMARY KEY (id_a, id_b)`.
- [ ] **3. Validation des 3 Formes Normales (sans sur-découpage inutile) :**
  - **1NF (Atomicité) :** Aucune valeur répétée ou multivaluée dans une case (bannir `"Alice, Bob"` dans un champ).
  - **2NF (Dépendance pleine) :** Tout attribut non-clé dépend de **la totalité** de la clé primaire (et non d'un sous-morceau de clé composite).
  - **3NF (Absence de transitivité) :** Aucun attribut non-clé ne dépend d'un autre attribut non-clé (ex: pas de `nom_departement` dans la table `enseignant` si `id_dept` est déjà présent ; inutile en revanche d'extraire une table pour un attribut simple sans attributs dépendants).
- [ ] **4. Implémentation des Relations & Cardinalités (Crow's Foot) :**
  - **Relation $1:1$ optionnelle (`||--o|`) :** Clé étrangère dans la table **dépendante / optionnelle** avec contrainte `NOT NULL UNIQUE`.
  - **Relation $1:N$ (`||--o{` ou `|o--o{`) :** Clé étrangère positionnée dans la table côté $N$ pointant vers la table côté $1$ (`NOT NULL` si parent obligatoire, nullable si optionnel).
  - **Relation $N:M$ :** Table d'association intermédiaire dédiée avec clé composite `PRIMARY KEY (id_a, id_b)` et deux `FOREIGN KEY` vers les tables parentes.

---

#### 🏗️ Phase 1 — DDL (*Data Definition Language*) : Forger la Structure
- [ ] **5. Ordre de création, de suppression et DDL transactionnel :**
  - **Création :** D'abord les tables indépendantes (fondations), puis les tables intermédiaires, enfin les feuilles.
  - **Suppression :** Toujours dans l'ordre strictement inverse (feuilles $\to$ fondations) avec `DROP TABLE IF EXISTS ... CASCADE;` (qui nettoie les objets du **schéma**, à ne pas confondre avec `ON DELETE CASCADE` sur les données).
  - **PostgreSQL :** Encadrer le script DDL dans `BEGIN; ... COMMIT;` pour bénéficier du DDL 100 % transactionnel.
- [ ] **6. Règle d'or absolue du DDL & mots-clés réservés :**
  - Tout ordre qui commence par **`CREATE`**, **`ALTER`** ou **`DROP`** (`TABLE`, `INDEX`, `VIEW`, `SCHEMA`, `TRIGGER`) est du **DDL**.
  - Éviter les mots-clés réservés PostgreSQL (`user` $\to$ `utilisateur`, vérifiable via `pg_get_keywords()`).
- [ ] **7. Typage strict et adapté au domaine :**
  - Entiers : `INTEGER` par défaut, `BIGINT` pour les clés à très fort volume.
  - Textes : `VARCHAR(n)` pour les champs calibrés (codes, emails), `TEXT` pour les contenus libres.
  - Monnaie / Notes / Mesures exactes : Toujours `NUMERIC(p, s)` ; réserver `DOUBLE PRECISION` aux grandeurs scientifiques à large dynamique (jusqu'à $10^{\pm 308}$).
  - Dates : `DATE` (jour sans heure) ou `TIMESTAMPTZ` (horodatage précis avec fuseau horaire).
  - Booléens : `BOOLEAN NOT NULL DEFAULT ...` (pour éviter le 3e état `NULL` si indésirable).
- [ ] **8. Contraintes d'intégrité SQL :**
  - `NOT NULL`, `UNIQUE`, `CHECK (...)` (incluant `CHECK (a <> b)` pour interdire les boucles d'un graphe).
  - Politiques `ON DELETE` adaptées :
    - `ON DELETE NO ACTION` *(défaut PostgreSQL)* : refuse la suppression s'il reste des enfants (contrôle différable en fin de transaction).
    - `ON DELETE RESTRICT` : refus **immédiat et non différable** ; recommandé pour documenter explicitement l'interdiction dans le DDL.
    - `ON DELETE CASCADE` : supprime automatiquement les enfants (entités faibles `1:1` et tables de liaison `N:M`).
    - `ON DELETE SET NULL` : détache l'enfant si la clé étrangère est optionnelle (nullable).
    - `ON DELETE SET DEFAULT` : remplace par la valeur par défaut (rare).
- [ ] **9. Objets de performance, indexation et simplification :**
  - Indexer les clés étrangères (`FOREIGN KEY`) non couvertes par une `PK`/`UNIQUE`, ainsi que les filtres sélectifs (`WHERE`) ou tris fréquents (`ORDER BY`) ; éviter tout doublon avec `PK`/`UNIQUE` et les colonnes à faible sélectivité.
  - Valider l'impact réel sur de gros volumes avec `EXPLAIN (ANALYZE, VERBOSE, BUFFERS)` (`Seq Scan` vs `Index Scan` / `Index Only Scan`, voir [Chapitre 9](#9-indexation-plans-dexécution-explain--optimisation-des-performances-postgresql)).
  - `CREATE VIEW` pour encapsuler les jointures complexes.

---

#### ✍️ Phase 2 — DML (*Data Manipulation Language*) : Peupler & Mettre à Jour
- [ ] **10. Insertions propres, Upserts et `RETURNING` :**
  - Insérer sans IDs en dur grâce à `INSERT INTO ... SELECT ... FROM (VALUES ...) AS v(...) JOIN ...`.
  - Rendre les chargements idempotents avec `ON CONFLICT (...) DO UPDATE SET col = EXCLUDED.col RETURNING ...`.
- [ ] **11. Prudence absolue sur les modifications :**
  - Toujours exécuter un `SELECT ... WHERE condition` **avant** un `UPDATE` ou un `DELETE` pour vérifier le périmètre exact.
  - Ne jamais oublier la clause `WHERE` sous peine d'altérer ou vider toute la table.

---

#### 🔍 Phase 3 — DQL (*Data Query Language*) : Interroger & Extraire
- [ ] **12. Syntaxe moderne SQL-92 :**
  - Toujours utiliser `INNER JOIN ... ON` explicite ; bannir les jointures par virgule dans le `FROM`.
- [ ] **13. Jointures externes & expressions analytiques :**
  - Utiliser `LEFT JOIN` dès qu'une information secondaire peut être absente, et formater les `NULL` avec `COALESCE(...)` ainsi que les comptages conditionnels avec `SUM(CASE WHEN ... THEN 1 ELSE 0 END)`.
- [ ] **14. Ordre d'exécution logique d'une requête :**
  - 1. `FROM` & `JOIN` $\to$ 2. `WHERE` $\to$ 3. `GROUP BY` $\to$ 4. `HAVING` $\to$ 5. `SELECT` $\to$ 6. `DISTINCT` $\to$ 7. `ORDER BY` $\to$ 8. `LIMIT` / `OFFSET`.

---

#### 🛡️ Phase 4 & 5 — TCL & DCL : Sécuriser & Contrôler
- [ ] **15. Transactions ACID & Concurrence (TCL) :** Encadrer les opérations critiques multi-tables dans `BEGIN ... COMMIT` (avec `SAVEPOINT` si besoin), et choisir le niveau d'isolation adapté (`READ COMMITTED` par défaut, `REPEATABLE READ` pour un rapport figé, `SERIALIZABLE` pour une cohérence stricte).
- [ ] **16. Principe du moindre privilège (DCL) :** Accorder uniquement les droits minimaux nécessaires aux rôles SGBD (`GRANT SELECT ON vue_bulletin TO lecteur;`).

---

#### 🐍 Phase 6 — Intégration Python (`psycopg`), Sécurité & Environnement (`uv`)
- [ ] **17. Zéro secret dans Git :** Stocker `PGPASSWORD` dans `.env` (exclu par `.gitignore`), partager uniquement `.env.example`, et charger via `Path(__file__).resolve().parent / ".env"`.
- [ ] **18. Requêtes paramétrées systématiques :** Toujours passer les valeurs via `%s` et un tuple de paramètres (jamais de f-string SQL) pour bloquer les injections SQL et gérer les apostrophes.
- [ ] **19. Transactions Python propres :** Utiliser `with conn.transaction():` pour les écritures multi-tables (après un `conn.rollback()` si un `SELECT` préalable a ouvert une transaction implicite sous `autocommit = False`).
- [ ] **20. Sécurité applicative & Reproductibilité :** Hacher les mots de passe applicatifs (`Argon2id` / `bcrypt` en production, jamais en clair) et gérer l'environnement avec `uv sync` / `uv run` sans jamais commiter `.venv/`.

---

### 14.2 L'Anti-Sèche Complète des Commandes SQL (Cheat Sheet)

| Famille | Nom Complet | Rôle & Action | Verbes Piliers | Exemples Pratiques (PostgreSQL) |
| :---: | :--- | :--- | :--- | :--- |
| **DDL** | *Data Definition Language* | Crée, modifie ou détruit la **structure physique** des objets de la base (le meuble). | `CREATE`<br/>`ALTER`<br/>`DROP`<br/>`TRUNCATE` | • `CREATE TABLE etudiant (id INT PRIMARY KEY, nom VARCHAR(50) NOT NULL);`<br/>• `ALTER TABLE etudiant ADD COLUMN email VARCHAR(100) UNIQUE;`<br/>• `ALTER TABLE etudiant ADD CONSTRAINT chk_age CHECK (age >= 18);`<br/>• `CREATE INDEX idx_etudiant_nom_prenom ON etudiant(nom, prenom);`<br/>• `CREATE INDEX idx_cours_prof ON cours(id_enseignant) WHERE id_enseignant IS NOT NULL;`<br/>• `CREATE VIEW v_bulletin AS SELECT ...;`<br/>• `DROP TABLE IF EXISTS etudiant CASCADE;`<br/>• `TRUNCATE TABLE inscription RESTART IDENTITY;` |
| **DML** | *Data Manipulation Language* | Insère, met à jour ou supprime les **données** à l'intérieur des tables (les dossiers). | `INSERT INTO`<br/>`UPDATE`<br/>`DELETE FROM`<br/>`MERGE`<br/>`RETURNING` | • `INSERT INTO etudiant (id, nom) VALUES (1, 'Alice'), (2, 'Bob');`<br/>• `INSERT INTO etudiant (id, nom) VALUES (1, 'Alice') ON CONFLICT (id) DO UPDATE SET nom = EXCLUDED.nom RETURNING id;`<br/>• `UPDATE etudiant SET nom = 'Alice Dupont' WHERE id = 1 RETURNING *;`<br/>• `DELETE FROM etudiant WHERE id = 2;` |
| **DQL** | *Data Query Language* | **Interroge**, filtre, croise et analyse les données en lecture seule sans les modifier. | `SELECT`<br/>`FROM`<br/>`JOIN ... ON`<br/>`WHERE`<br/>`GROUP BY`<br/>`HAVING`<br/>`ORDER BY`<br/>`LIMIT`<br/>`COALESCE` / `CASE`<br/>`WITH [RECURSIVE]`<br/>`EXPLAIN` | • `SELECT e.nom, COUNT(i.id_cours) AS nb_cours, COALESCE(ROUND(AVG(i.note), 2), 0) AS moyenne`<br/>&nbsp;&nbsp;`FROM etudiant e`<br/>&nbsp;&nbsp;`LEFT JOIN inscription i ON e.id_etudiant = i.id_etudiant`<br/>&nbsp;&nbsp;`WHERE e.statut = 'actif'`<br/>&nbsp;&nbsp;`GROUP BY e.id_etudiant, e.nom`<br/>&nbsp;&nbsp;`HAVING AVG(i.note) >= 10.0`<br/>&nbsp;&nbsp;`ORDER BY moyenne DESC LIMIT 5;`<br/>• *Plan d'exécution & buffers :* `EXPLAIN (ANALYZE, VERBOSE, BUFFERS) SELECT * FROM evaluation WHERE reference_copie = 'COPY-3';`<br/>• *Récursion / Arbre :*<br/>&nbsp;&nbsp;`WITH RECURSIVE arbre AS (`<br/>&nbsp;&nbsp;&nbsp;&nbsp;`SELECT id, nom, 1 AS niv FROM cat WHERE parent_id IS NULL`<br/>&nbsp;&nbsp;&nbsp;&nbsp;`UNION ALL`<br/>&nbsp;&nbsp;&nbsp;&nbsp;`SELECT c.id, c.nom, a.niv + 1 FROM cat c JOIN arbre a ON c.parent_id = a.id`<br/>&nbsp;&nbsp;`) SELECT * FROM arbre;` |
| **TCL** | *Transaction Control Language* | Pilote les **transactions** pour garantir l'atomicité, l'isolation et la durabilité **ACID**. | `BEGIN`<br/>`COMMIT`<br/>`ROLLBACK`<br/>`SAVEPOINT`<br/>`SET TRANSACTION` | • `BEGIN;`<br/>• `SET TRANSACTION ISOLATION LEVEL REPEATABLE READ;`<br/>• `UPDATE departement SET budget = budget - 5000 WHERE id_dept = 1;`<br/>• `SAVEPOINT etape_budget;`<br/>• `UPDATE departement SET budget = budget + 5000 WHERE id_dept = 2;`<br/>• `ROLLBACK TO SAVEPOINT etape_budget;`<br/>• `COMMIT;` |
| **DCL** | *Data Control Language* | Gère les **droits d'accès**, les rôles et les permissions de sécurité sur les objets. | `CREATE ROLE`<br/>`GRANT`<br/>`REVOKE` | • `CREATE ROLE lecteur_bulletin WITH LOGIN PASSWORD '...';`<br/>• `GRANT SELECT ON vue_bulletin_notes TO lecteur_bulletin;`<br/>• `REVOKE INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA tp_complet FROM lecteur_bulletin;` |

> [!NOTE]
> **Convention de lecture dans la documentation SQL (`[ ... ]`) :**  
> Dans les syntaxes officielles (comme `WITH [RECURSIVE]` ci-dessus), les crochets **`[ ]`** ne se tapent **jamais** en SQL : ils indiquent simplement qu'un mot-clé est **optionnel**. On écrit donc soit `WITH ma_requete AS (...)` *(CTE simple)*, soit `WITH RECURSIVE arbre AS (...)` *(CTE récursive pour arbres/graphes, sans crochets)*.
