# Guide Pratique & Lecture du Code : `app.py`

> **Objectif :** savoir lancer et utiliser [`app.py`](../app.py) en 1 minute, visualiser d'un seul coup d'œil l'enchaînement complet des menus, puis comprendre son organisation **bloc par bloc** et **fonction par fonction**.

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
| `tlenfant` | `password` | `administrateur` | Tout (`1` à `15`, dont suppression, création comptes, reset BDD) |
| `admin` | `admin123` | `administrateur` | Tout (`1` à `15`) |
| `s.curie` | `science123` | `scientifique` | Lecture + écriture (`1` à `4`, `6` à `14`), **suppression (`5`) et reset (`15`) refusés** |
| `invite` | `invite123` | `observateur` | Lecture seule (`6` à `12`, `14` choix `1`), **toute écriture/suppression refusée** |

### Astuces d'utilisation rapide
* **Champs optionnels / valeurs par défaut :** appuyez simplement sur **Entrée** (ex. filtre mission vide = affiche les 12 plus récentes ; volume benchmark vide = `200 000` lignes ; réinitialisation au démarrage = `N` par défaut).
* **Tester les droits en live :** connectez-vous d'abord en `invite`, essayez `1` (refusé), puis utilisez l'option **`12`** pour basculer sur `s.curie` ou `tlenfant` sans quitter le programme.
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
    ASKRES -- "N (défaut)" --> AUTH
    INITS --> AUTH

    AUTH["Authentification MD5<br/>(3 essais max — vide = quitter)"]
    AUTH -- "Échec / Vide" --> EXIT(["Fin du programme"])
    AUTH -- "OK : profil chargé" --> MENU{"MENU PRINCIPAL<br/>(boucle while True)"}

    MENU -- "0" --> EXIT

    subgraph CRUD ["CRUD — Données (droits requis)"]
        direction TB
        M1["1. Insérer mission<br/>(ecrire)"]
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
        M10["10. Dijkstra<br/>(1=Delta-v, 2=Durée)"]
    end

    subgraph SESSION ["Comptes & Session"]
        direction TB
        M11["11. Lister comptes MD5<br/>(+ créer si admin)"]
        M12["12. Changer d'utilisateur"]
    end

    subgraph AVANCE ["ACID, Index & Reset"]
        direction TB
        M13["13. Démo ACID<br/>(1=ROLLBACK, 2=COMMIT 3 tables)"]
        M14["14. Index & EXPLAIN<br/>(1=Inventaire, 2=Benchmark TEMP)"]
        M15["15. Réinitialiser la base<br/>(admin uniquement)"]
    end

    MENU -- "1 à 5" --> CRUD
    MENU -- "6 à 8" --> ETATS
    MENU -- "9 à 10" --> GRAPHE
    MENU -- "11 à 12" --> SESSION
    MENU -- "13 à 15" --> AVANCE

    CRUD --> MENU
    ETATS --> MENU
    GRAPHE --> MENU
    SESSION --> MENU
    AVANCE --> MENU
```

---

## 4. Structure de `app.py` : bloc par bloc et fonction par fonction

[`app.py`](../app.py) est découpé en **10 blocs numérotés** : les **9 premiers** contiennent toute la logique Python (~800 lignes), et le **10e** contient uniquement le SQL brut embarqué (~500 lignes).

### Carte rapide des 10 blocs

| Bloc | Lignes | Rôle |
| :---: | :---: | :--- |
| **1** | [`L23-L84`](../app.py#L23-L84) | Configuration `DB_CONFIG`, connexion PostgreSQL, création auto de la base et init/reset ACID |
| **2** | [`L86-L144`](../app.py#L86-L144) | Outils réutilisables : saisie clavier validée, affichage tabulaire générique, contrôle des droits |
| **3** | [`L146-L216`](../app.py#L146-L216) | Authentification par hash `md5(%s)`, liste et création de comptes utilisateurs |
| **4** | [`L218-L444`](../app.py#L218-L444) | CRUD complet : listes de référence, `INSERT`, `UPSERT 1:1`, `UPDATE` Avant/Après, `DELETE` vérifié |
| **5** | [`L446-L503`](../app.py#L446-L503) | Les 3 états SQL multi-tables (`INNER JOIN`, `LEFT JOIN`, `GROUP BY + HAVING`) |
| **6** | [`L505-L587`](../app.py#L505-L587) | Affichage du graphe orienté pondéré et calcul du plus court chemin (Dijkstra) |
| **7** | [`L589-L661`](../app.py#L589-L661) | Démonstration interactive Transactions SQL & ACID (avec 2e connexion pour l'Isolation) |
| **8** | [`L663-L753`](../app.py#L663-L753) | Audit des index de `public` et benchmark `EXPLAIN (ANALYZE, VERBOSE, BUFFERS)` sur `TEMP TABLE` |
| **9** | [`L755-L811`](../app.py#L755-L811) | Point d'entrée `main()` : démarrage, boucle du menu et routage des 15 options |
| **10** | [`L814-L1313`](../app.py#L814-L1313) | Constantes brutes `SQL_SCHEMA` (8 tables + 6 index) et `SQL_SEED` (15 astres + 279 missions) |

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
| `afficher_resultat(conn, titre, query, params)` | [`L116-L136`](../app.py#L116-L136) | **Moteur d'affichage universel :** exécute un `SELECT`, lit les noms de colonnes (`cur.description`), calcule la largeur de chaque colonne et imprime un tableau aligné. |
| `a_droit(user, cle)` | [`L139-L143`](../app.py#L139-L143) | Garde-fou des permissions : vérifie `user["ecrire"]` ou `user["supprimer"]`, sinon affiche `[ACCÈS REFUSÉ]`. |

#### Bloc 3 — Authentification & Utilisateurs ([`L146-L216`](../app.py#L146-L216))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `authentifier(conn)` | [`L151-L179`](../app.py#L151-L179) | Jusqu'à 3 essais ; masque le mot de passe (`getpass`), vérifie `u.password_hash = md5(%s)` et renvoie un dictionnaire `user` avec ses droits. |
| `gerer_utilisateurs(conn, user)` | [`L182-L215`](../app.py#L182-L215) | Option **`11`** : affiche tous les comptes et un extrait de leur hash MD5 ; si `admin`, propose d'en créer un nouveau (`md5(%s)`). |

#### Bloc 4 — CRUD minimaliste ([`L218-L444`](../app.py#L218-L444))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `lister_corps(conn)` | [`L223-L228`](../app.py#L223-L228) | Aide visuelle affichant les 15 corps célestes et leurs IDs avant une saisie. |
| `lister_missions(conn)` | [`L231-L255`](../app.py#L231-L255) | Aide visuelle filtrant les 279 missions par mot-clé (`ILIKE %s`) ou affichant les 12 plus récentes. |
| `inserer_mission(conn, user)` | [`L258-L287`](../app.py#L258-L287) | Option **`1`** : ajoute une ligne dans `mission` (rattachée à `user["id"]`) et affiche l'ID retourné (`RETURNING`). |
| `inserer_echantillon(conn, user)` | [`L290-L318`](../app.py#L290-L318) | Option **`2`** : réalise un **UPSERT 1:1** (`ON CONFLICT (id_mission) DO UPDATE`) dans `echantillon`. |
| `inserer_trajectoire(conn, user)` | [`L321-L345`](../app.py#L321-L345) | Option **`3`** : ajoute une arête orientée pondérée dans `trajectoire_orbitale`. |
| `modifier_enregistrement(conn, user)` | [`L348-L397`](../app.py#L348-L397) | Option **`4`** : lit l'état **Avant**, exécute `UPDATE ... RETURNING` (choix `1` mission ou `2` échantillon) et affiche **Avant / Après**. |
| `supprimer_enregistrement(conn, user)` | [`L400-L443`](../app.py#L400-L443) | Option **`5`** (`admin`) : exécute `DELETE ... RETURNING` (choix `1`/`2`/`3`), `commit()`, puis lance `SELECT COUNT(*)` pour prouver `0` ligne restante. |

#### Bloc 5 — Les 3 États SQL ([`L446-L503`](../app.py#L446-L503))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `etat_1(conn)` | [`L451-L467`](../app.py#L451-L467) | Option **`6`** : `INNER JOIN` sur 5 tables (+ `LEFT JOIN utilisateur`) listant missions suivies et instruments. |
| `etat_2(conn)` | [`L470-L484`](../app.py#L470-L484) | Option **`7`** : `LEFT JOIN corps_celeste -> mission` + `GROUP BY` conservant `Uranus` et `Neptune` à `0`. |
| `etat_3(conn)` | [`L487-L502`](../app.py#L487-L502) | Option **`8`** : `GROUP BY + HAVING COUNT >= 1` calculant nombre, masse totale et moyenne des échantillons par astre. |

#### Bloc 6 — Graphe orbital & Dijkstra ([`L505-L587`](../app.py#L505-L587))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `afficher_graphe(conn)` | [`L510-L526`](../app.py#L510-L526) | Option **`9`** : liste les arêtes de `trajectoire_orbitale` avec auto-jointure `LEFT JOIN` détectant `Double sens` vs `Sens unique`. |
| `itineraire_dijkstra(conn)` | [`L529-L586`](../app.py#L529-L586) | Option **`10`** : charge la liste d'adjacence depuis PostgreSQL et calcule le plus court chemin via tas binaire (`heapq`) selon `delta_v` ou `duree`. |

#### Bloc 7 — Transactions SQL & ACID ([`L589-L661`](../app.py#L589-L661))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `_compter_externe(nom_mission)` | [`L594-L598`](../app.py#L594-L598) | Ouvre une **2e connexion PostgreSQL indépendante** pour compter une mission et prouver l'**Isolation** (`0` avant `COMMIT`, `1` après). |
| `demo_acid(conn, user)` | [`L601-L660`](../app.py#L601-L660) | Option **`13`** : choix `1` provoque un `ROLLBACK` auto (violation `CHECK masse_grammes > 0`) ; choix `2` insère 3 tables liées en un seul `COMMIT` atomique. |

#### Bloc 8 — Indexation & `EXPLAIN ANALYZE` ([`L663-L753`](../app.py#L663-L753))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `menu_index_explain(conn, user)` | [`L668-L752`](../app.py#L668-L752) | Option **`14`** : choix `1` interroge `pg_index`/`pg_class` (inventaire `PK`/`UNIQUE`/`EXPLICITE`) ; choix `2` génère une `TEMP TABLE telemetrie_spatiale`, compare `EXPLAIN (ANALYZE, VERBOSE, BUFFERS)` Avant (`Seq Scan`) vs Après (`Index Scan`), calcule le gain `xN` et affiche les tailles disque. |

#### Bloc 9 — Boucle principale ([`L755-L811`](../app.py#L755-L811))
| Fonction | Lignes | Rôle exact |
| :--- | :---: | :--- |
| `main()` | [`L760-L811`](../app.py#L760-L811) | Orchestre le démarrage (`configurer_utf8` ➔ `assurer_base_existe` ➔ `initialiser_bdd` ➔ `authentifier`), construit le dictionnaire de routage `actions` (`"1"` à `"15"`) et fait tourner le menu en boucle jusqu'à `"0"`. |

#### Bloc 10 — SQL embarqué ([`L814-L1313`](../app.py#L814-L1313))
| Constante | Lignes | Contenu |
| :--- | :---: | :--- |
| `SQL_SCHEMA` | [`L818-L914`](../app.py#L818-L914) | `DROP TABLE ... CASCADE`, `CREATE TABLE` des 8 tables 3NF et `CREATE INDEX` des 6 index secondaires. |
| `SQL_SEED` | [`L916-L1310`](../app.py#L916-L1310) | Données complètes : 3 profils, 4 utilisateurs MD5, 15 corps célestes, 19 trajectoires, 279 missions réelles, 7 instruments, 9 affectations M:N et 5 échantillons 1:1. |

---

## 5. Comment lire ce code efficacement (méthode en 4 étapes)

Ne lisez **jamais** `app.py` linéairement de la ligne 1 à la ligne 1313 — vous seriez ralenti par le SQL brut à la fin. Lisez-le dans cet ordre :

1. **Commencez par [`main()`](../app.py#L760-L811) (50 lignes) :** vous comprenez immédiatement tout le cycle de vie du programme et quelle fonction correspond à quel numéro du menu via le dictionnaire `actions`.
2. **Lisez les Blocs 1 et 2 ([`L23-L144`](../app.py#L23-L144)) :** ce sont les fondations utilisées par tout le reste (`DB_CONFIG`, `connecter`, `initialiser_bdd`, `afficher_resultat` et `a_droit`).
3. **Ouvrez à la demande une fonction des Blocs 3 à 8 :** elles sont toutes indépendantes et suivent le même modèle simple en 4 temps :
   ```python
   # 1. Vérifier le droit du profil connecté
   if not a_droit(user, "ecrire"):
       return
   # 2. Demander les valeurs à l'utilisateur
   nom = saisir_texte("...")
   # 3. Exécuter une requête paramétrée (%s = zéro injection SQL)
   try:
       with conn.cursor() as cur:
           cur.execute("INSERT INTO ... VALUES (%s);", (nom,))
       conn.commit()      # 4a. Valider si tout est OK
   except psycopg.Error as err:
       conn.rollback()    # 4b. Annuler proprement en cas d'erreur SQL
       print(f"[ERREUR SQL] {err}")
   ```
4. **Ignorez le Bloc 10 ([`L818-L1310`](../app.py#L818-L1310)) lors de la lecture Python :** ce sont uniquement les chaînes `r"""..."""` contenant le SQL embarqué (équivalentes à [`sql/01_schema.sql`](../sql/01_schema.sql) et [`sql/02_seed.sql`](../sql/02_seed.sql)).

### Mini-lexique des 5 syntaxes clés à repérer dans `app.py`
* **`with connecter() as conn:` / `with conn.cursor() as cur:`** : ferme automatiquement la connexion ou le curseur à la fin du bloc, même en cas d'erreur.
* **`cur.execute(query, (val1, val2))`** : injecte les valeurs en toute sécurité via `%s` (sans f-string SQL) ; un tuple à 1 élément s'écrit `(val1,)` avec une virgule finale.
* **`with conn.transaction():`** : ouvre une transaction PostgreSQL atomique (`BEGIN` ➔ `COMMIT` auto si succès, `ROLLBACK` auto si exception).
* **`prepare=False`** (dans `menu_index_explain`) : évite un plan générique mis en cache lors de `EXPLAIN ANALYZE` pour mesurer le vrai choix du planificateur avec le paramètre réel.
* **`actions = {"1": lambda: ...}`** : remplace une longue chaîne de `if / elif` par une table de correspondance compacte entre le choix tapé au clavier et la fonction appelée.
