# Guide Pratique & Lecture du Code : `app.py`

> **Objectif :** savoir lancer et utiliser [`app.py`](../app.py) en 1 minute, visualiser d'un seul coup d'œil l'enchaînement complet des menus, puis comprendre son organisation **bloc par bloc** et **fonction par fonction**.  
> 👉 Pour comprendre en détail **ce que fait chaque bouton avec des exemples concrets**, consultez aussi [`docs/guide-options-app.md`](guide-options-app.md).

---

## 1. Comment lancer `app.py` ?

### Étape 1 — Vérifier la connexion PostgreSQL
1. Assurez-vous que votre serveur **PostgreSQL** est démarré localement.
2. Ouvrez [`app.py`](../app.py#L27-L33) et adaptez `DB_CONFIG["password"]` si votre mot de passe PostgreSQL local diffère de `"postgres"` :

```python
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "exploration_spatiale",
    "user": "postgres",
    "password": "postgres",
}
```

### Étape 2 — Exécuter le script (2 méthodes au choix)

| Méthode | Commandes PowerShell (depuis la racine `devoirBDD/`) |
| :--- | :--- |
| **Moderne (`uv`, recommandée)** | `uv sync`<br/>`uv run python app.py` |
| **Classique (`venv` + `pip`)** | `python -m venv .venv`<br/>`.\.venv\Scripts\Activate.ps1`<br/>`pip install -r requirements.txt`<br/>`python app.py` |

> **100 % autonome :** aucun fichier `.env`, `.sql` ou `.csv` n'est lu à l'exécution. Au premier lancement, `app.py` crée automatiquement la base `exploration_spatiale` (si absente) et charge les **8 tables**, les **6 index** et les **279 missions** depuis le SQL embarqué.

---

## 2. Comment utiliser `app.py` ?

### Comptes de démonstration (authentification `md5`)

| Identifiant | Mot de passe | Profil | Droits dans le menu |
| :--- | :--- | :--- | :--- |
| `tlenfant` | `password` | `administrateur` | Tout (`1` à `16`, dont suppression, comptes sans mot de passe du compte cible, reset BDD) |
| `admin` | `admin123` | `administrateur` | Tout (`1` à `16`) |
| `s.curie` | `science123` | `scientifique` | Lecture + écriture (`1` à `4`, `6` à `14`, `16`), **suppression (`5`) et reset (`15`) refusés** |
| `invite` | `invite123` | `observateur` | Lecture seule (`6` à `12`, `14` choix `1`, `16`), **toute écriture/suppression refusée** |

### Astuces d'utilisation rapide
* **Gérer les comptes dès le démarrage :** l'écran d'accueil permet de **créer** un compte (en choisissant son profil) ou d'en **supprimer** un (avec le mot de passe du compte, ou en mode administrateur sans connaître le mot de passe du compte cible).
* **Voir aussitôt vos missions ajoutées :** après l'option **`1`**, un tableau de preuve s'affiche immédiatement, et l'option **`16. Voir/chercher missions`** affiche les 15 dernières missions ajoutées (votre mission apparaît en 1re ligne).
* **Remettre la base à neuf :** choisissez **`o`** au démarrage, ou utilisez l'option **`15`** dans le menu (profil `administrateur`).

---

## 3. Déroulement complet de l'application (graphe des menus)

```mermaid
flowchart TD
    START(["Lancement : app.py"]) --> UTF8["configurer_utf8()"]
    UTF8 --> CHKDB{"Base 'exploration_spatiale'<br/>existe-t-elle ?"}
    CHKDB -- "Non" --> CRDB["CREATE DATABASE<br/>(via base 'postgres')"]
    CHKDB -- "Oui" --> CHKTBL{"Table 'profil'<br/>déjà créée ?"}
    CRDB --> INITS["Exécution atomique<br/>SQL_SCHEMA + SQL_SEED"]
    CHKTBL -- "Non" --> INITS
    CHKTBL -- "Oui" --> ASKRES{"Réinitialiser schéma<br/>+ données ? (o/N)"}
    ASKRES -- "o" --> INITS
    ASKRES -- "N (défaut)" --> ACCUEIL
    INITS --> ACCUEIL

    ACCUEIL{"ÉCRAN D'ACCUEIL<br/>1=Connecter | 2=Créer compte<br/>3=Supprimer | 4=Lister | 0=Quitter"}
    ACCUEIL -- "0" --> EXIT(["Fin du programme"])
    ACCUEIL -- "2 / 3 / 4" --> GACC["Créer / Supprimer / Lister<br/>(MDP du compte ou Admin)"]
    GACC --> ACCUEIL
    ACCUEIL -- "1 : Auth MD5 OK" --> MENU{"MENU PRINCIPAL<br/>(boucle while True)"}

    MENU -- "0" --> EXIT
    MENU -- "12" --> ACCUEIL

    subgraph CRUD ["CRUD & Consultation (1 à 5 + 16)"]
        direction TB
        M16["16. Voir / chercher missions<br/>(15 dernières ou mot-clé)"]
        M1["1. Insérer mission + preuve<br/>(ecrire)"]
        M2["2. Échantillon 1:1 UPSERT<br/>(ecrire)"]
        M3["3. Insérer trajectoire<br/>(ecrire)"]
        M4["4. Modifier Avant/Après<br/>(1=Mission, 2=Échantillon)"]
        M5["5. Supprimer + vérif COUNT=0<br/>(1=Échantillon, 2=Mission, 3=Traj.)"]
    end

    subgraph ETATS ["Les 3 États SQL (lecture)"]
        direction TB
        M6["6. État 1 : INNER JOIN 5 tables"]
        M7["7. État 2 : LEFT JOIN 15 astres"]
        M8["8. État 3 : GROUP BY + HAVING"]
    end

    subgraph GRAPHE ["Graphe orbital (lecture)"]
        direction TB
        M9["9. Réseau orbital<br/>(Double sens / Sens unique)"]
        M10["10. Dijkstra : dijkstra()<br/>(1=Delta-v, 2=Durée)"]
    end

    subgraph AVANCE ["Comptes, ACID, Index & Reset"]
        direction TB
        M11["11. Gérer comptes MD5<br/>(Lister / 1=Créer / 2=Supprimer)"]
        M13["13. Démo ACID<br/>(1=ROLLBACK, 2=COMMIT 3 tables)"]
        M14["14. Index & EXPLAIN<br/>(1=Inventaire, 2=Benchmark TEMP)"]
        M15["15. Réinitialiser la base<br/>(admin uniquement)"]
    end

    MENU -- "1 à 5, 16" --> CRUD
    MENU -- "6 à 8" --> ETATS
    MENU -- "9 à 10" --> GRAPHE
    MENU -- "11, 13 à 15" --> AVANCE

    CRUD --> MENU
    ETATS --> MENU
    GRAPHE --> MENU
    AVANCE --> MENU
```

---

## 4. Structure de `app.py` : bloc par bloc et fonction par fonction

[`app.py`](../app.py) est découpé en **10 blocs numérotés** : les **9 premiers** contiennent toute la logique Python, et le **10e** contient uniquement le SQL brut embarqué.

### Carte rapide des 10 blocs

| Bloc | Lignes | Rôle |
| :---: | :---: | :--- |
| **1** | [`L23-L84`](../app.py#L23-L84) | Configuration `DB_CONFIG`, connexion PostgreSQL, création auto de la base et init/reset ACID |
| **2** | [`L86-L144`](../app.py#L86-L144) | Outils réutilisables : saisie clavier validée, affichage tabulaire générique, contrôle des droits |
| **3** | [`L146-L336`](../app.py#L146-L336) | Écran d'accueil, authentification MD5, création et suppression de comptes (MDP du compte ou Admin) |
| **4** | [`L338-L577`](../app.py#L338-L577) | CRUD complet : consultation/filtre missions, `INSERT` + preuve, `UPSERT 1:1`, `UPDATE` Avant/Après, `DELETE` vérifié |
| **5** | [`L579-L636`](../app.py#L579-L636) | Les 3 états SQL multi-tables (`INNER JOIN`, `LEFT JOIN`, `GROUP BY + HAVING`) |
| **6** | [`L638-L747`](../app.py#L638-L747) | Affichage du graphe orienté pondéré et **algorithme de Dijkstra** (`dijkstra()` + `itineraire_dijkstra()`) |
| **7** | [`L749-L821`](../app.py#L749-L821) | Démonstration interactive Transactions SQL & ACID (avec 2e connexion pour l'Isolation) |
| **8** | [`L823-L913`](../app.py#L823-L913) | Audit des index de `public` et benchmark `EXPLAIN (ANALYZE, VERBOSE, BUFFERS)` sur `TEMP TABLE` |
| **9** | [`L915-L975`](../app.py#L915-L975) | Point d'entrée `main()` : démarrage, écran d'accueil, boucle du menu et routage des 16 options |
| **10** | [`L977-L1476`](../app.py#L977-L1476) | Constantes brutes `SQL_SCHEMA` (8 tables + 6 index) et `SQL_SEED` (15 astres + 279 missions) |

---

### Détail fonction par fonction

#### Bloc 1 — Configuration & Initialisation BDD ([`L23-L84`](../app.py#L23-L84))
| Élément | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `DB_CONFIG` | [`L27-L33`](../app.py#L27-L33) | Dictionnaire central des paramètres PostgreSQL (`host`, `port`, `dbname`, `user`, `password`). |
| `configurer_utf8()` | [`L38-L42`](../app.py#L38-L42) | Configure `stdout`/`stderr` en UTF-8 pour éviter les erreurs d'accents sous Windows. |
| `connecter(dbname, autocommit)` | [`L45-L54`](../app.py#L45-L54) | Ouvre une connexion `psycopg` (vers `exploration_spatiale` par défaut, ou `"postgres"` pour créer la base). |
| `assurer_base_existe()` | [`L57-L64`](../app.py#L57-L64) | Se connecte à `"postgres"` (`autocommit=True`), vérifie `pg_database`, et exécute `CREATE DATABASE` si absente. |
| `initialiser_bdd(conn, forcer)` | [`L67-L83`](../app.py#L67-L83) | Vérifie si `public.profil` existe (`to_regclass`), demande confirmation sinon, puis exécute `SQL_SCHEMA` + `SQL_SEED` dans `with conn.transaction():`. |

#### Bloc 2 — Outils CLI minimalistes ([`L86-L144`](../app.py#L86-L144))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `saisir_texte(invite, optionnel)` | [`L91-L98`](../app.py#L91-L98) | Redemande une saisie tant que la chaîne est vide (ou renvoie `None` si `optionnel=True`). |
| `saisir_nombre(invite, flottant, optionnel)` | [`L101-L113`](../app.py#L101-L113) | Lit un `int` ou `float > 0` (accepte la virgule `,`), boucle en cas d'erreur de format. |
| `afficher_resultat(conn, titre, query, params)` | [`L116-L136`](../app.py#L116-L136) | **Moteur d'affichage universel :** exécute un `SELECT`, lit les noms de colonnes (`cur.description`) et imprime un tableau aligné. |
| `a_droit(user, cle)` | [`L139-L143`](../app.py#L139-L143) | Garde-fou des permissions : vérifie `user["ecrire"]` ou `user["supprimer"]`, sinon affiche `[ACCÈS REFUSÉ]`. |

#### Bloc 3 — Authentification & Gestion des Comptes ([`L146-L336`](../app.py#L146-L336))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `saisir_mdp(invite)` | [`L151-L153`](../app.py#L151-L153) | Masque la saisie clavier en terminal interactif (`getpass`). |
| `lister_utilisateurs(conn)` | [`L156-L167`](../app.py#L156-L167) | Affiche tous les comptes (`id`, `username`, `nom_complet`, `profil`, aperçu `hash_md5`). |
| `authentifier(conn)` | [`L170-L198`](../app.py#L170-L198) | Jusqu'à 3 essais ; vérifie `u.password_hash = md5(%s)` et renvoie le dictionnaire `user` avec ses permissions. |
| `creer_compte(conn)` | [`L201-L228`](../app.py#L201-L228) | Affiche les 3 profils et insère un nouveau compte avec `md5(%s)` (utilisé à l'accueil et dans le menu `11`). |
| `supprimer_compte(conn, user_connecte)` | [`L231-L298`](../app.py#L231-L298) | Supprime un compte : directement sans mot de passe si connecté en `administrateur`, sinon demande le mot de passe du compte ciblé OU les identifiants d'un administrateur. |
| `menu_accueil(conn)` | [`L301-L326`](../app.py#L301-L326) | Écran de démarrage : se connecter (`1`), créer un compte (`2`), supprimer un compte (`3`), voir les comptes (`4`), quitter (`0`). |
| `gerer_utilisateurs(conn, user)` | [`L329-L335`](../app.py#L329-L335) | Option **`11`** : liste les comptes et propose de créer ou supprimer un compte. |

#### Bloc 4 — CRUD & Consultation ([`L338-L577`](../app.py#L338-L577))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `lister_corps(conn)` | [`L343-L348`](../app.py#L343-L348) | Affiche les 15 corps célestes et leurs IDs avant une saisie. |
| `lister_missions(conn)` | [`L351-L377`](../app.py#L351-L377) | Option **`16`** (et aide CRUD) : filtre par mot-clé (`ILIKE %s`) ou affiche les 15 dernières missions ajoutées (`ORDER BY id_mission DESC`). |
| `inserer_mission(conn, user)` | [`L380-L420`](../app.py#L380-L420) | Option **`1`** : ajoute une mission dans `mission`, `commit()` et affiche immédiatement la ligne enregistrée en preuve. |
| `inserer_echantillon(conn, user)` | [`L423-L451`](../app.py#L423-L451) | Option **`2`** : **UPSERT 1:1** (`ON CONFLICT (id_mission) DO UPDATE`) dans `echantillon`. |
| `inserer_trajectoire(conn, user)` | [`L454-L478`](../app.py#L454-L478) | Option **`3`** : ajoute une arête orientée pondérée dans `trajectoire_orbitale`. |
| `modifier_enregistrement(conn, user)` | [`L481-L530`](../app.py#L481-L530) | Option **`4`** : lit l'état **Avant**, exécute `UPDATE ... RETURNING` (choix `1` mission ou `2` échantillon) et affiche **Avant / Après**. |
| `supprimer_enregistrement(conn, user)` | [`L533-L576`](../app.py#L533-L576) | Option **`5`** (`admin`) : exécute `DELETE ... RETURNING` (`1`/`2`/`3`), `commit()`, puis `SELECT COUNT(*)` pour prouver `0` ligne restante. |

#### Bloc 5 — Les 3 États SQL ([`L579-L636`](../app.py#L579-L636))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `etat_1(conn)` | [`L584-L600`](../app.py#L584-L600) | Option **`6`** : `INNER JOIN` sur 5 tables (+ `LEFT JOIN utilisateur`) listant missions suivies et instruments. |
| `etat_2(conn)` | [`L603-L617`](../app.py#L603-L617) | Option **`7`** : `LEFT JOIN corps_celeste -> mission` + `GROUP BY` conservant `Uranus` et `Neptune` à `0`. |
| `etat_3(conn)` | [`L620-L635`](../app.py#L620-L635) | Option **`8`** : `GROUP BY + HAVING COUNT >= 1` calculant nombre, masse totale et moyenne des échantillons par astre. |

#### Bloc 6 — Graphe orbital & Dijkstra ([`L638-L747`](../app.py#L638-L747))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `afficher_graphe(conn)` | [`L643-L659`](../app.py#L643-L659) | Option **`9`** : liste les arêtes de `trajectoire_orbitale` avec détection `Double sens` vs `Sens unique`. |
| `dijkstra(adjacence, depart, arrivee, critere)` | [`L662-L705`](../app.py#L662-L705) | **Algorithme de Dijkstra pur** (tas binaire `heapq`, relaxation des arêtes, reconstruction du chemin minimal selon `delta_v` ou `duree`). |
| `itineraire_dijkstra(conn)` | [`L708-L746`](../app.py#L708-L746) | Option **`10`** : charge le graphe depuis PostgreSQL, demande départ/arrivée/critère, appelle `dijkstra()` et affiche les étapes + totaux. |

#### Bloc 7 — Transactions SQL & ACID ([`L749-L821`](../app.py#L749-L821))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `_compter_externe(nom_mission)` | [`L754-L758`](../app.py#L754-L758) | Ouvre une **2e connexion PostgreSQL indépendante** pour prouver l'**Isolation** (`0` avant `COMMIT`, `1` après). |
| `demo_acid(conn, user)` | [`L761-L820`](../app.py#L761-L820) | Option **`13`** : choix `1` provoque un `ROLLBACK` auto (violation `CHECK`) ; choix `2` insère 3 tables liées en un seul `COMMIT` atomique. |

#### Bloc 8 — Indexation & `EXPLAIN ANALYZE` ([`L823-L913`](../app.py#L823-L913))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `menu_index_explain(conn, user)` | [`L828-L912`](../app.py#L828-L912) | Option **`14`** : choix `1` interroge `pg_index`/`pg_class` (inventaire `PK`/`UNIQUE`/`EXPLICITE`) ; choix `2` crée une `TEMP TABLE telemetrie_spatiale`, compare `EXPLAIN (ANALYZE, VERBOSE, BUFFERS)` Avant vs Après `CREATE INDEX`, calcule le gain `xN` et affiche les tailles disque. |

#### Bloc 9 — Boucle principale ([`L915-L975`](../app.py#L915-L975))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `main()` | [`L920-L974`](../app.py#L920-L974) | Orchestre le démarrage (`configurer_utf8` ➔ `assurer_base_existe` ➔ `initialiser_bdd` ➔ `menu_accueil`), construit `actions` (`"1"` à `"16"`) et fait tourner le menu en boucle jusqu'à `"0"`. |

#### Bloc 10 — SQL embarqué ([`L977-L1476`](../app.py#L977-L1476))
| Constante | Lignes | Contenu |
| :--- | :---: | :--- |
| `SQL_SCHEMA` | [`L981-L1077`](../app.py#L981-L1077) | `DROP TABLE ... CASCADE`, `CREATE TABLE` des 8 tables 3NF et `CREATE INDEX` des 6 index secondaires. |
| `SQL_SEED` | [`L1079-L1473`](../app.py#L1079-L1473) | Données complètes : 3 profils, 4 utilisateurs MD5, 15 corps célestes, 19 trajectoires, 279 missions réelles, 7 instruments, 9 affectations M:N et 5 échantillons 1:1. |

---

## 5. Comment lire ce code efficacement (méthode en 4 étapes)

Ne lisez **jamais** `app.py` linéairement de la ligne 1 à la ligne 1476 :

1. **Commencez par [`main()`](../app.py#L920-L974) :** vous voyez tout le flux du programme et le lien direct entre chaque numéro du menu (`1` à `16`) et sa fonction Python.
2. **Lisez les Blocs 1 et 2 ([`L23-L144`](../app.py#L23-L144)) :** les briques de base réutilisées partout (`DB_CONFIG`, `connecter`, `initialiser_bdd`, `afficher_resultat`, `a_droit`).
3. **Ouvrez à la demande la fonction qui vous intéresse dans les Blocs 3 à 8 :** elles suivent presque toutes le même schéma simple (`vérif droit` ➔ `saisir` ➔ `cur.execute(sql, (%s))` ➔ `commit()` / `rollback()`).
4. **Ignorez le Bloc 10 ([`L981-L1473`](../app.py#L981-L1473)) lors de la lecture Python :** ce n'est que du SQL brut embarqué (identique à [`sql/01_schema.sql`](../sql/01_schema.sql) et [`sql/02_seed.sql`](../sql/02_seed.sql)).

### Mini-lexique des 5 syntaxes clés à repérer dans `app.py`
* **`with connecter() as conn:` / `with conn.cursor() as cur:`** : ferme automatiquement la connexion ou le curseur à la fin du bloc.
* **`cur.execute(query, (val1, val2))`** : injecte les valeurs via `%s` (zéro injection SQL) ; un tuple à 1 élément s'écrit `(val1,)`.
* **`with conn.transaction():`** : transaction PostgreSQL atomique (`BEGIN` ➔ `COMMIT` auto si succès, `ROLLBACK` auto si exception).
* **`prepare=False`** (dans `menu_index_explain`) : force PostgreSQL à calculer le vrai plan d'exécution avec le paramètre réel lors du `EXPLAIN ANALYZE`.
* **`actions = {"1": lambda: ...}`** : table de routage compacte remplaçant une longue suite de `if / elif`.
