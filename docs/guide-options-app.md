# Mode d'Emploi des Boutons de `app.py` (Exemples Pas-à-Pas)

> **À qui sert ce guide ?** Si vous ouvrez [`app.py`](../app.py) et que vous vous demandez *« À quoi sert tel numéro ? Qu'est-ce que je dois taper ? Où voir ce que je viens d'ajouter ? Où est Dijkstra ? »*, ce guide répond concrètement pour **chaque bouton**.

---

## 0. Pourquoi je ne voyais pas ma nouvelle mission après le bouton `1` ?

Trois pièges classiques expliquaient cette impression :
1. **L'État 1 (bouton `6`) n'affiche PAS toutes les missions :** il utilise un `INNER JOIN` sur `mission_instrument`, donc seules les missions qui ont **au moins un instrument scientifique rattaché** y apparaissent. Une mission tout juste créée via le bouton `1` n'a pas encore d'instrument, donc elle n'apparaît pas dans l'État 1 (c'est normal en SQL !).
2. **Format de date SQL :** la date attendue est `AAAA-MM-JJ` (ex. `2026-12-07`), ou vide (`Entrée`). Si vous tapez `07/12/2026`, PostgreSQL rejette l'insertion (`[ERREUR SQL] Insertion annulée`).
3. **Maintenant c'est immédiat :**
   * Dès que le bouton **`1`** réussit, `app.py` affiche automatiquement un **tableau `PREUVE D'ENREGISTREMENT`** avec votre nouvelle ligne.
   * Le nouveau bouton **`16. Voir/chercher missions`** affiche par défaut les **15 dernières missions ajoutées** (la vôtre apparaît donc **en toute première ligne** !), et permet de chercher n'importe quelle mission par mot-clé.

---

## 1. Écran d'Accueil (au démarrage, avant le menu principal)

Dès que la base est prête, `app.py` ouvre un écran d'accueil qui permet de gérer les comptes **avant même d'entrer dans l'application** :

| Bouton | Nom | Ce que ça fait concrètement |
| :---: | :--- | :--- |
| **`1`** | **Se connecter** | Ouvre la session avec `username` + mot de passe vérifié par `md5(...)`. Comptes prêts : `tlenfant`/`password` (admin), `admin`/`admin123` (admin), `s.curie`/`science123` (scientifique), `invite`/`invite123` (observateur). |
| **`2`** | **Créer un nouveau compte** | Affiche les 3 profils (`1=administrateur`, `2=scientifique`, `3=observateur`), puis crée un utilisateur avec son mot de passe **haché en MD5** en base. |
| **`3`** | **Supprimer un compte** | Propose 2 modes :<br/>• **Mode `1` :** donner le **mot de passe du compte à supprimer** (n'importe qui peut supprimer son propre compte).<br/>• **Mode `2` :** s'identifier en **administrateur** pour supprimer un autre compte **sans connaître le mot de passe du compte supprimé**. |
| **`4`** | **Voir les comptes existants** | Affiche tous les comptes (`id`, `username`, `nom_complet`, `profil`) et un aperçu de leur hash MD5 (prouve qu'aucun mot de passe n'est stocké en clair). |
| **`0`** | **Quitter** | Ferme proprement le programme. |

---

## 2. Les 16 boutons du Menu Principal expliqués un par un

### Bloc A — Consulter et modifier les données (CRUD)

#### `16. Voir / chercher missions` *(Lecture — tous profils)*
* **À quoi ça sert :** explorer les 279 missions historiques **et** retrouver immédiatement les missions que vous venez d'ajouter.
* **Utilisation :**
  * Appuyez sur **Entrée** (vide) ➔ affiche les **15 dernières missions enregistrées** (les vôtres apparaissent tout en haut avec ID `#280`, `#281`...).
  * Tapez un mot-clé (ex. `Apollo`, `Mars`, `Chang`, `France`) ➔ affiche jusqu'à 20 missions correspondantes.

#### `1. Insérer mission` *(Écriture : `scientifique` ou `administrateur`)*
* **À quoi ça sert :** ajouter une nouvelle mission spatiale dans la table `mission` (démontre l'`INSERT` et la relation `0..1:N` vers `corps_celeste`).
* **Exemple de saisie :**
  * Nom mission : `Artemis 2`
  * Date lancement : `2026-04-01` *(ou vide)*
  * Pays / agence : `United States`
  * Type mission : `Crewed Lunar Flyby`
  * Lanceur : `SLS` *(ou vide)*
  * Masse kg : `26000` *(ou vide)*
  * ID corps cible : `10` *(Moon, indiqué dans la liste affichée juste au-dessus)*
* **Où voir le résultat :** affiché **immédiatement** dans le tableau de preuve, dans le bouton **`16`** (1re ligne), et le compteur de `Moon` augmente de `+1` dans le bouton **`7`** (`État 2`).

#### `2. Échantillon 1:1` *(Écriture : `scientifique` ou `administrateur`)*
* **À quoi ça sert :** associer un échantillon géologique unique à une mission (démontre la **relation `1:1`** grâce à `UNIQUE (id_mission)` et l'**UPSERT** `ON CONFLICT DO UPDATE`).
* **Exemple de saisie :**
  * Filtre : `Chang` ➔ repérez l'ID de `Chang'e 5`
  * Code tube : `CHG-05-OCE`
  * Type de roche : `Basalte lunaire`
  * Masse (g) : `1731`
  * ID mission : *(l'ID affiché pour `Chang'e 5`)*
* **Où voir le résultat :** bouton **`8`** (`État 3` : le nombre d'échantillons sur `Moon` passe de `1` à `2` !). Si vous relancez `2` sur la même mission, PostgreSQL met à jour l'échantillon existant au lieu de créer un doublon.

#### `3. Trajectoire graphe` *(Écriture : `scientifique` ou `administrateur`)*
* **À quoi ça sert :** ajouter une nouvelle flèche orientée pondérée (`delta_v_ms`, `duree_jours`) entre deux corps célestes dans `trajectoire_orbitale`.
* **Exemple de saisie :** départ `4` (`Mars`), arrivée `12` (`Asteroid`), Delta-v `4100`, Durée `320`, Type `Transfert ceinture principale`.
* **Où voir le résultat :** bouton **`9`** (`Réseau orbital`) et exploitable aussitôt dans **`10`** (`Dijkstra`).

#### `4. Modifier (Avant/Après)` *(Écriture : `scientifique` ou `administrateur`)*
* **À quoi ça sert :** modifier une mission (`1`) ou un échantillon (`2`) en affichant clairement les valeurs **Avant** et **Après** (`UPDATE ... RETURNING`), comme demandé pour la démonstration CRUD.
* **Exemple :** choix `1`, taper `Artemis` pour trouver votre mission, saisir son ID, changer le type en `Crewed Lunar Orbit`.

#### `5. Supprimer (vérif.)` *(Suppression : `administrateur` uniquement)*
* **À quoi ça sert :** supprimer un échantillon (`1`), une mission (`2`) ou une trajectoire (`3`), puis exécuter automatiquement `SELECT COUNT(*)` pour prouver **`Lignes restantes : 0`**.
* **À tester pour les droits :** connecté en `s.curie` (`scientifique`), ce bouton répond `[ACCÈS REFUSÉ]`. Connecté en `tlenfant` (`administrateur`), il supprime et prouve la disparition.

---

### Bloc B — Les 3 États SQL officiels (Lecture seule — tous profils)

Ces 3 boutons correspondent aux **3 requêtes multi-tables demandées par le cours** :

| Bouton | Requête SQL | Question métier à laquelle il répond | Ce qu'il faut montrer |
| :---: | :--- | :--- | :--- |
| **`6`** | **État 1 (`INNER JOIN` 5 tables)** | Quels instruments scientifiques équipent les missions suivies (sans échec au lancement), vers quel astre et sous quel responsable ? | 9 lignes propres sur 6 missions célèbres (`Mars 2020`, `Rosetta`, `JUICE`, `Cassini`, `Voyager 1`, `Mars Science Laboratory`). |
| **`7`** | **État 2 (`LEFT JOIN` + `GROUP BY`)** | Combien de missions ciblent chacun des **15 corps célestes** du catalogue ? | Grâce au `LEFT JOIN`, **`Uranus` (0)** et **`Neptune` (0)** apparaissent quand même tout en bas du tableau (un `INNER JOIN` les aurait cachées). |
| **`8`** | **État 3 (`GROUP BY` + `HAVING`)** | Quel est le bilan des masses d'échantillons collectés par astre exploré ? | `HAVING COUNT >= 1` ne garde que les astres ayant au moins 1 échantillon (`Moon`, `Asteroid`, `Mars`, `Comet`) avec total et moyenne en grammes. |

---

### Bloc C — Le Graphe Orbital & l'Algorithme de Dijkstra (Lecture — tous profils)

#### `9. Réseau orbital`
* **À quoi ça sert :** affiche toutes les arêtes orientées pondérées de `trajectoire_orbitale` (19 liaisons au départ) et indique automatiquement **`Double sens`** (ex. `Earth -> Moon` 13 200 m/s et `Moon -> Earth` 2 800 m/s) ou **`Sens unique`**.

#### `10. Itinéraire Dijkstra` — **Où est Dijkstra dans le code ?**
* **Dans le code [`app.py`](../app.py#L662-L746) :**
  * La fonction **`dijkstra(adjacence, depart, arrivee, critere)`** se trouve aux lignes **[`662-705`](../app.py#L662-L705)** (tas de priorité `heapq`, relaxation des arêtes, reconstruction du chemin optimal).
  * La fonction **`itineraire_dijkstra(conn)`** aux lignes **[`708-746`](../app.py#L708-L746)** lit les sommets et arêtes depuis PostgreSQL, vous demande départ/arrivée/critère, puis appelle `dijkstra(...)`.
* **2 exemples bluffants à tester tout de suite avec le bouton `10` :**
  1. **Comparer carburant vs temps (`Earth` ➔ `Jupiter`) :**
     * Départ `3` (`Earth`), Arrivée `5` (`Jupiter`), Critère **`1` (`Delta-v`)** ➔ trajet direct `Earth -> Jupiter` (**16 500 m/s**, 1 800 j).
     * Départ `3` (`Earth`), Arrivée `5` (`Jupiter`), Critère **`2` (`Durée`)** ➔ passe par Mars : `Earth -> Mars -> Jupiter` (**1 160 j** soit 640 jours plus rapide, pour 18 800 m/s) !
  2. **Le « Grand Tour » (`Earth` ➔ `Neptune`) :**
     * Départ `3` (`Earth`), Arrivée `8` (`Neptune`), Critère `1` ➔ calcule automatiquement le chemin en 4 sauts : `Earth -> Jupiter -> Saturn -> Uranus -> Neptune`.

---

### Bloc D — Comptes, Transactions ACID, Index & Reset

| Bouton | Nom | Ce que ça fait et pourquoi c'est utile |
| :---: | :--- | :--- |
| **`11`** | **Gérer comptes (MD5)** | Liste les comptes et leurs empreintes MD5, puis propose `1=Créer` ou `2=Supprimer` (si vous êtes connecté en **`administrateur`**, vous supprimez n'importe quel autre compte **sans demander son mot de passe** ; sinon le mot de passe du compte ou d'un admin est exigé). |
| **`12`** | **Retour accueil / Changer** | Ramène à l'écran d'accueil pour changer d'utilisateur (ex. passer d'`invite` à `tlenfant`) ou créer/supprimer un compte. |
| **`13`** | **Démo Transactions ACID** *(écriture)* | • **Choix `1` (`ROLLBACK` auto, 0 saisie) :** insère une mission test, ouvre une **2e connexion PostgreSQL** pour prouver qu'elle voit `0` ligne avant `COMMIT` (**Isolation**), tente un échantillon `-5 g` rejeté par `CHECK` (**Cohérence**), annule tout automatiquement (**Atomicité**) et prouve `0` ligne restante.<br/>• **Choix `2` (`COMMIT` multi-tables) :** insère ensemble 1 mission + 1 instrument + 1 échantillon dans une seule transaction et prouve que la 2e connexion passe de `0` à `1` après `COMMIT` (**Durabilité**). |
| **`14`** | **Index & `EXPLAIN ANALYZE`** | • **Choix `1` (tous profils) :** affiche tous les index de la base (`PK`, `UNIQUE`, et les **6 index explicites** ajoutés).<br/>• **Choix `2` (écriture) :** crée une table temporaire (`200 000` lignes par défaut, `1 000 000` possible), lance `EXPLAIN (ANALYZE, VERBOSE, BUFFERS)` **Avant** (`Seq Scan`) puis **Après** `CREATE INDEX` (`Index Scan`), affiche le gain (`x100`+) et détruit la table temporaire. |
| **`15`** | **Réinitialiser la base** *(admin)* | Efface et recrée proprement les 8 tables, 6 index et 279 missions depuis le SQL embarqué dans `app.py` (idéal pour repartir au propre après des tests). |
| **`0`** | **Quitter** | Ferme la connexion PostgreSQL et quitte `app.py`. |
