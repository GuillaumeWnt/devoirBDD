# Comprendre Visuellement les 3 États SQL (`app.py`)

> **Objectif :** visualiser étape par étape comment PostgreSQL **colle les tables ensemble (`JOIN`)**, **filtre les lignes (`WHERE` / `HAVING`)**, **regroupe en paquets (`GROUP BY`)**, **choisit les colonnes (`SELECT`)** et **trie le résultat (`ORDER BY`)** pour chacun des 3 états de [`produire_etats()`](../app.py#L434-L477).

---

## 0. La règle d'or : l'ordre RÉEL d'exécution en SQL

En SQL, on **écrit** `SELECT` en premier, mais PostgreSQL **exécute** toujours les clauses dans cet ordre précis :

```mermaid
flowchart LR
    E1["1. FROM / JOIN<br/>Assemble les tables<br/>en 1 grand tableau"] --> E2["2. WHERE<br/>Filtre les lignes<br/>une par une"]
    E2 --> E3["3. GROUP BY<br/>Regroupe les lignes<br/>en paquets"]
    E3 --> E4["4. HAVING<br/>Filtre les paquets<br/>après calcul"]
    E4 --> E5["5. SELECT<br/>Garde et calcule<br/>les colonnes finales"]
    E5 --> E6["6. ORDER BY<br/>Trie les lignes<br/>du résultat final"]
```

> 💡 **Pourquoi c'est capital ?** Cela explique par exemple pourquoi l'État 1 peut trier sur `m.date_lancement` (`ORDER BY`) alors que cette colonne n'est pas affichée dans `SELECT`, ou pourquoi `HAVING` peut tester `COUNT(...)` alors que `WHERE` ne le peut pas.

---

# ÉTAT 1 — Jointure fermée (`INNER JOIN` sur 5 tables + `LEFT JOIN`)

**Question métier :** *Quels instruments scientifiques équipent les missions réussies au lancement, vers quel astre et sous quel responsable ?*

```sql
SELECT m.nom_mission, c.nom, COALESCE(u.nom_complet, 'Non assigné'), i.nom_instrument, mi.role
FROM mission m
INNER JOIN corps_celeste c ON m.id_corps = c.id_corps
LEFT JOIN utilisateur u ON m.id_responsable = u.id_utilisateur
INNER JOIN mission_instrument mi ON m.id_mission = mi.id_mission
INNER JOIN instrument_scientifique i ON mi.id_instrument = i.id_instrument
WHERE m.echec_lancement = FALSE
ORDER BY m.date_lancement DESC;
```

## 1.1 Schéma d'assemblage des 5 tables

```mermaid
flowchart LR
    M["mission (m)<br/>279 lignes<br/>(id_mission, id_corps, id_responsable)"]
    C["corps_celeste (c)<br/>15 lignes<br/>(id_corps, nom)"]
    U["utilisateur (u)<br/>4 lignes<br/>(id_utilisateur, nom_complet)"]
    MI["mission_instrument (mi)<br/>9 lignes<br/>(id_mission, id_instrument, role)"]
    I["instrument_scientifique (i)<br/>7 lignes<br/>(id_instrument, nom_instrument)"]

    M -->|"INNER JOIN<br/>m.id_corps = c.id_corps<br/>(276 lignes : 3 sans cible retirées)"| J1["mission + corps"]
    C --> J1
    J1 -->|"LEFT JOIN<br/>m.id_responsable = u.id_utilisateur<br/>(276 lignes : NULL gardés !)"| J2["+ responsable"]
    U --> J2
    J2 -->|"INNER JOIN<br/>m.id_mission = mi.id_mission<br/>(9 lignes : seules les missions avec instrument)"| J3["+ liaisons M:N"]
    MI --> J3
    J3 -->|"INNER JOIN<br/>mi.id_instrument = i.id_instrument<br/>(9 lignes complètes)"| J4["Tableau assemblé<br/>(9 lignes)"]
    I --> J4
```

## 1.2 Ce qui se passe concrètement étape par étape

### Étape 1 — `FROM` + `JOIN` : coller les tables côte à côte
PostgreSQL part de `mission (m)` et colle les colonnes des autres tables quand les IDs correspondent :

* **`INNER JOIN corps_celeste c`** : colle le nom de la planète (`Mars`, `Saturn`...). Les 3 missions sans cible (`id_corps = NULL`, comme `Kepler`) n'ont pas de correspondance ➔ **éliminées**.
* **`LEFT JOIN utilisateur u`** : colle le nom du responsable (`Sophie Curie`, `Thibault Lenfant`). Si une mission a `id_responsable = NULL`, le **`LEFT JOIN` la garde quand même** et met `NULL` dans `u.nom_complet`.
* **`INNER JOIN mission_instrument mi`** : c'est ici que le nombre de lignes chute de **276 à 9** !
  * Une mission sans instrument (ex. `Sputnik 1`, `Apollo 11`) n'a aucune ligne dans `mission_instrument` ➔ **éliminée**.
  * Une mission avec **3 instruments** (`Mars 2020`) correspond à **3 lignes** dans `mission_instrument` ➔ **`Mars 2020` est dupliquée 3 fois** (1 ligne par instrument) !
* **`INNER JOIN instrument_scientifique i`** : remplace `id_instrument` par le vrai nom (`SuperCam`, `Mastcam-Z`, `PIXL`...).

Extrait du **grand tableau assemblé** (avant filtrage et choix des colonnes) :

| `m.nom_mission` | `m.date_lancement` | `m.echec_lancement` | `c.nom` | `u.nom_complet` | `i.nom_instrument` | `mi.role` |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| `Voyager 1` | `1977-09-05` | `FALSE` | `Jupiter` | `Thibault Lenfant` | `Magnétomètre` | `Champs magnétiques...` |
| `Cassini` | `1997-10-15` | `FALSE` | `Saturn` | `Thibault Lenfant` | `Magnétomètre` | `Cartographie de la...` |
| `Rosetta` | `2004-03-02` | `FALSE` | `Comet` | `Thibault Lenfant` | `ROLIS` | `Imagerie in-situ...` |
| `Mars 2020` | `2020-07-30` | `FALSE` | `Mars` | `Sophie Curie` | `SuperCam` | `Minéralogie laser...` |
| `Mars 2020` | `2020-07-30` | `FALSE` | `Mars` | `Sophie Curie` | `Mastcam-Z` | `Stéréophotographie...` |
| `Mars 2020` | `2020-07-30` | `FALSE` | `Mars` | `Sophie Curie` | `PIXL` | `Analyse élémentaire...` |
| `JUICE` | `2023-04-14` | `FALSE` | `Ganymede` | `Sophie Curie` | `JANUS` | `Cartographie optique...` |
| `JUICE` | `2023-04-14` | `FALSE` | `Ganymede` | `Sophie Curie` | `Magnétomètre` | `Champ magnétique...` |

### Étape 2 — `WHERE m.echec_lancement = FALSE` : sélectionner les lignes
PostgreSQL regarde la colonne `m.echec_lancement` de chaque ligne : toute ligne à `TRUE` est jetée. Ici nos 9 lignes valent toutes `FALSE`, elles restent toutes.

### Étape 3 — `SELECT` : découper uniquement les 5 colonnes finales
On jette toutes les autres colonnes (`id_mission`, `lanceur`, `masse_kg`, `echec_lancement`...) et on applique `COALESCE(u.nom_complet, 'Non assigné')` pour remplacer un éventuel `NULL` par un texte propre.

### Étape 4 — `ORDER BY m.date_lancement DESC` : trier du plus récent au plus ancien
PostgreSQL réordonne les 9 lignes selon `m.date_lancement` en ordre **décroissant (`DESC`)** :
1. **`2023-04-14`** ➔ `JUICE` (2 lignes : `JANUS`, `Magnétomètre`) — passe en **haut** !
2. **`2020-07-30`** ➔ `Mars 2020` (3 lignes : `SuperCam`, `Mastcam-Z`, `PIXL`)
3. **`2011-11-26`** ➔ `Mars Science Laboratory` (`ChemCam`)
4. **`2004-03-02`** ➔ `Rosetta` (`ROLIS`)
5. **`1997-10-15`** ➔ `Cassini` (`Magnétomètre`)
6. **`1977-09-05`** ➔ `Voyager 1` (`Magnétomètre`) — passe en **bas** !

---

# ÉTAT 2 — Jointure ouverte (`LEFT JOIN` + `GROUP BY`)

**Question métier :** *Combien de missions ciblent CHACUN des 15 corps célestes (y compris ceux qui ont 0 mission) ?*

```sql
SELECT c.nom, c.type_corps, COUNT(m.id_mission)
FROM corps_celeste c
LEFT JOIN mission m ON c.id_corps = m.id_corps
GROUP BY c.nom, c.type_corps
ORDER BY COUNT(m.id_mission) DESC;
```

## 2.1 Schéma d'assemblage et de regroupement

```mermaid
flowchart LR
    C["corps_celeste (c)<br/>15 lignes<br/>(dont Uranus & Neptune)"] -->|"LEFT JOIN<br/>c.id_corps = m.id_corps<br/>(garde TOUS les astres à gauche)"| J["Tableau assemblé<br/>278 lignes<br/>(276 missions + 2 lignes NULL<br/>pour Uranus & Neptune)"]
    M["mission (m)<br/>279 lignes<br/>(276 avec id_corps)"] --> J
    J -->|"GROUP BY<br/>c.nom, c.type_corps"| G["15 tiroirs<br/>(1 par corps céleste)"]
    G -->|"SELECT COUNT(m.id_mission)<br/>+ ORDER BY ... DESC"| R["Tableau final<br/>15 lignes triées<br/>(Moon=139 ... Neptune=0)"]
```

## 2.2 Ce qui se passe concrètement étape par étape

### Étape 1 — `LEFT JOIN` : pourquoi `Uranus` et `Neptune` survivent ?
On part de `corps_celeste (c)` **à gauche** et on essaie de lui coller les missions de `mission (m)` **à droite** :

| `c.nom` | `c.type_corps` | `m.id_mission` | `m.nom_mission` | Explication |
| :--- | :--- | :---: | :--- | :--- |
| `Moon` | `Moon` | `6` | `Pioneer 0` | Correspondance trouvée |
| `Moon` | `Moon` | `...` | *(138 autres lignes)* | `Moon` apparaît 139 fois |
| `Mars` | `Planet` | `21` | `Mars 1960A` | `Mars` apparaît 49 fois |
| `Uranus` | `Planet` | **`NULL`** | **`NULL`** | **Aucune mission ! Gardée grâce au `LEFT JOIN`** |
| `Neptune` | `Planet` | **`NULL`** | **`NULL`** | **Aucune mission ! Gardée grâce au `LEFT JOIN`** |

> ⚠️ **Si on avait écrit `INNER JOIN` au lieu de `LEFT JOIN` :** `Uranus` et `Neptune` auraient été **supprimées** du résultat (13 lignes au lieu de 15).

### Étape 2 — `GROUP BY c.nom, c.type_corps` : ranger en 15 tiroirs
PostgreSQL rassemble toutes les lignes qui ont le même `(c.nom, c.type_corps)` dans un même **tiroir**, puis on les compte avec **`COUNT(m.id_mission)`** :

* Tiroir **`(Moon, Moon)`** : contient 139 valeurs non nulles de `m.id_mission` ➔ `COUNT = 139`.
* Tiroir **`(Mars, Planet)`** : contient 49 valeurs non nulles ➔ `COUNT = 49`.
* Tiroir **`(Uranus, Planet)`** : contient 1 ligne dont `m.id_mission` vaut **`NULL`** ➔ **`COUNT(m.id_mission) = 0`** !

> 💡 **Piège classique d'examen (`COUNT(m.id_mission)` vs `COUNT(*)`) :**
> * `COUNT(*)` compte le nombre de **lignes** dans le tiroir ➔ pour `Uranus`, il aurait renvoyé **`1`** (FAUX !).
> * `COUNT(m.id_mission)` ne compte que les valeurs **non `NULL`** ➔ pour `Uranus`, il renvoie bien **`0`** !

### Étape 3 — `SELECT` + `ORDER BY COUNT(m.id_mission) DESC`
On garde les 3 colonnes (`c.nom`, `c.type_corps`, `COUNT(m.id_mission)`) et on trie du plus grand nombre de missions au plus petit :

| `c.nom` | `c.type_corps` | `COUNT(m.id_mission)` |
| :--- | :--- | :---: |
| `Moon` | `Moon` | **`139`** |
| `Mars` | `Planet` | **`49`** |
| `Venus` | `Planet` | **`41`** |
| ... | ... | ... |
| `Uranus` | `Planet` | **`0`** |
| `Neptune` | `Planet` | **`0`** |

---

# ÉTAT 3 — Agrégation et filtrage de groupes (`GROUP BY` + `HAVING`)

**Question métier :** *Pour chaque astre ayant au moins 1 échantillon collecté, combien d'échantillons avons-nous, quelle est leur masse totale et leur masse moyenne ?*

```sql
SELECT c.nom, COUNT(e.id_echantillon), ROUND(SUM(e.masse_grammes), 2), ROUND(AVG(e.masse_grammes), 2)
FROM corps_celeste c
INNER JOIN mission m ON c.id_corps = m.id_corps
INNER JOIN echantillon e ON m.id_mission = e.id_mission
GROUP BY c.nom
HAVING COUNT(e.id_echantillon) >= 1
ORDER BY SUM(e.masse_grammes) DESC;
```

## 3.1 Schéma d'assemblage, regroupement et filtrage `HAVING`

```mermaid
flowchart LR
    C["corps_celeste (c)<br/>15 lignes"] -->|"INNER JOIN<br/>c.id_corps = m.id_corps"| J1["astre + mission<br/>(276 lignes)"]
    M["mission (m)<br/>279 lignes"] --> J1
    J1 -->|"INNER JOIN<br/>m.id_mission = e.id_mission"| J2["Tableau assemblé<br/>5 lignes seulement !"]
    E["echantillon (e)<br/>5 lignes"] --> J2
    J2 -->|"GROUP BY c.nom"| G["4 groupes<br/>(Moon: 1, Asteroid: 2,<br/>Mars: 1, Comet: 1)"]
    G -->|"HAVING COUNT >= 1<br/>(filtre APRÈS regroupement)"| H["4 groupes retenus"]
    H -->|"SELECT COUNT, SUM, AVG<br/>+ ORDER BY SUM DESC"| R["Tableau final<br/>4 lignes triées par masse"]
```

## 3.2 Ce qui se passe concrètement étape par étape

### Étape 1 — Les 2 `INNER JOIN` : passer de 279 missions à 5 lignes
Seules les 5 missions qui possèdent une ligne dans `echantillon` survivent au `INNER JOIN echantillon` :

| `c.nom` | `m.nom_mission` | `e.id_echantillon` | `e.code_tube` | `e.masse_grammes` |
| :--- | :--- | :---: | :--- | :---: |
| `Mars` | `Mars 2020` | `1` | `PER-01-ROU` | `8.24` |
| `Moon` | `Apollo 11` | `2` | `APO-11-MAR` | `21550.00` |
| `Asteroid` | `OSIRIS-REx` | `3` | `OSR-01-BEN` | `121.60` |
| `Asteroid` | `Hayabusa 2` | `4` | `HYB-02-RYU` | `5.40` |
| `Comet` | `Stardust` | `5` | `STD-01-WLD` | `0.01` |

### Étape 2 — `GROUP BY c.nom` : fusionner les lignes par astre
Les 2 lignes de `Asteroid` (`OSIRIS-REx` et `Hayabusa 2`) sont réunies dans le même tiroir ! Sur chaque tiroir, PostgreSQL calcule :
* **`COUNT(e.id_echantillon)`** : nombre d'échantillons dans le tiroir.
* **`SUM(e.masse_grammes)`** : somme des masses (`121.60 + 5.40 = 127.00` pour `Asteroid`).
* **`AVG(e.masse_grammes)`** : moyenne des masses (`127.00 / 2 = 63.50` pour `Asteroid`).
* **`ROUND(..., 2)`** : arrondit proprement à 2 chiffres après la virgule.

### Étape 3 — `HAVING COUNT(e.id_echantillon) >= 1` : filtrer les groupes
* **Différence `WHERE` vs `HAVING` :**
  * `WHERE` filtre **chaque ligne individuelle** *avant* `GROUP BY` (ex. `WHERE m.echec_lancement = FALSE`).
  * `HAVING` filtre **chaque groupe entier** *après* `GROUP BY` (il peut donc utiliser `COUNT`, `SUM`, `AVG`).
* Ici, les 4 groupes ont au moins `1` échantillon ➔ les 4 passent. *(Si on changeait en `HAVING COUNT(e.id_echantillon) >= 2`, seul le groupe `Asteroid` avec ses 2 échantillons resterait !)*

### Étape 4 — `SELECT` + `ORDER BY SUM(e.masse_grammes) DESC`
On affiche les 4 colonnes calculées, triées de la plus grosse masse totale à la plus petite :

| `c.nom` | `COUNT` | `ROUND(SUM, 2)` | `ROUND(AVG, 2)` |
| :--- | :---: | :---: | :---: |
| **`Moon`** | `1` | **`21550.00`** | `21550.00` |
| **`Asteroid`** | `2` | **`127.00`** | `63.50` |
| **`Mars`** | `1` | **`8.24`** | `8.24` |
| **`Comet`** | `1` | **`0.01`** | `0.01` |

---

## Récapitulatif comparatif des 3 États

| État | Tables assemblées | Type de `JOIN` | Filtrage des lignes / groupes | Regroupement | Tri (`ORDER BY`) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | 5 tables (`mission`, `corps_celeste`, `utilisateur`, `mission_instrument`, `instrument_scientifique`) | `INNER JOIN` (+ `LEFT JOIN utilisateur`) | `WHERE m.echec_lancement = FALSE` | Aucun (1 ligne par couple mission/instrument) | `m.date_lancement DESC` (du plus récent au plus ancien) |
| **2** | 2 tables (`corps_celeste`, `mission`) | **`LEFT JOIN`** (garde Uranus/Neptune à `0`) | Aucun | `GROUP BY c.nom, c.type_corps` + `COUNT(m.id_mission)` | `COUNT(m.id_mission) DESC` (astre le plus exploré en premier) |
| **3** | 3 tables (`corps_celeste`, `mission`, `echantillon`) | `INNER JOIN` | **`HAVING COUNT(...) >= 1`** | `GROUP BY c.nom` + `COUNT`, `SUM`, `AVG` | `SUM(e.masse_grammes) DESC` (plus grosse masse en premier) |
