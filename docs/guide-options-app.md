# Mode d'Emploi des Boutons de `app.py` (Version Simplifiée)

> Ce guide explique **simplement** à quoi sert chaque bouton de [`app.py`](../app.py), avec un exemple concret à taper et l'endroit où vérifier le résultat.

---

## 1. Écran d'Accueil (au démarrage)

Dès que la base est initialisée, vous arrivez sur l'accueil :

| Bouton | Action | Comment ça marche |
| :---: | :--- | :--- |
| **`1`** | **Se connecter** | Comptes prêts : `tlenfant` / `password` (`administrateur`), `s.curie` / `science123` (`scientifique`), `invite` / `invite123` (`observateur`). |
| **`2`** | **Créer un utilisateur** | Affiche les 3 profils (`1=admin`, `2=scientifique`, `3=observateur`), demande identifiant, nom, mot de passe (haché en `md5`) et ID du profil. |
| **`3`** | **Supprimer un utilisateur** | • **Mode `1` :** demande le **mot de passe du compte à supprimer**.<br/>• **Mode `2` :** demande identifiant + mot de passe d'un **administrateur** pour supprimer un autre compte **sans connaître son mot de passe**. |
| **`0`** | **Quitter** | Ferme le programme. |

---

## 2. Les 7 boutons du Menu Principal

### `1. Saisir des données` *(droits : `scientifique` ou `administrateur`)*
Propose deux saisies simples :
* **Choix `1` — Nouvelle mission :**
  * Exemple : Nom `Artemis 2`, Date `2026-04-01` *(format `AAAA-MM-JJ` ou Entrée)*, Pays `United States`, Type `Crewed Lunar Flyby`, ID corps `10` (`Moon`).
  * **Preuve immédiate :** dès l'enregistrement validé, le programme affiche les **5 dernières missions en base** — votre mission apparaît **en toute première ligne** (ID `#280`) !
  * *(Astuce : l'État 1 n'affiche que les missions qui ont un instrument scientifique lié ; pour voir le compteur de `Moon` augmenter de `+1`, utilisez l'État 2 dans le bouton `4`.)*
* **Choix `2` — Nouvel échantillon (relation `1:1`) :**
  * Exemple : filtrez par `Chang`, prenez l'ID de `Chang'e 5`, code tube `CHG-05-OCE`, roche `Basalte lunaire`, masse `1731`.
  * **Où le voir :** bouton **`4`** ➔ État 3 (`Moon` passe de `1` à `2` échantillons).

### `2. Modifier des données` *(droits : `scientifique` ou `administrateur`)*
* Affiche les **10 dernières missions** (ou recherche par mot-clé).
* Saisissez l'ID d'une mission (ex. `#280`) puis son nouveau type (ex. `Crewed Lunar Orbit`).
* Affiche immédiatement **`[UPDATE OK] Avant`** et **`[UPDATE OK] Après`** (grâce à `RETURNING`).

### `3. Supprimer des données` *(droits : `administrateur` uniquement)*
* Si vous êtes connecté en `s.curie` ou `invite` ➔ `[ACCÈS REFUSÉ]`.
* Connecté en `tlenfant` (admin) : choisissez l'ID de votre mission test (ex. `#280`).
* Supprime la mission puis lance `SELECT COUNT(*)` pour prouver **`Lignes restantes : 0`**.

### `4. Produire les 3 états SQL` *(tous profils)*
Appuyez simplement sur **Entrée** (ou `4`) pour afficher les **3 états demandés par le cours** d'un coup, ou choisissez `1`, `2` ou `3` :
1. **État 1 (`INNER JOIN` sur 5 tables) :** missions suivies sans échec au lancement + astre cible + responsable + instruments embarqués.
2. **État 2 (`LEFT JOIN` + `GROUP BY`) :** les **15 corps célestes** avec leur nombre de missions (prouve que `Uranus` et `Neptune` apparaissent même avec `0` mission).
3. **État 3 (`GROUP BY + HAVING`) :** nombre d'échantillons, masse totale et masse moyenne par astre exploré (`HAVING COUNT >= 1`).

### `5. Plus court chemin (Dijkstra)` *(tous profils)*
* **Où est Dijkstra dans le code ?** Dans le Bloc 6 de [`app.py`](../app.py#L534-L613) : la fonction **`dijkstra()`** est aux lignes [`534-571`](../app.py#L534-L571) et la fonction **`calculer_itineraire()`** aux lignes [`574-613`](../app.py#L574-L613).
* **Test rapide recommandé :**
  * Départ `3` (`Earth`), Arrivée `5` (`Jupiter`), Critère **`1` (`Delta-v`)** ➔ trajet direct `Earth -> Jupiter` (**16 500 m/s**, 1 800 j).
  * Départ `3` (`Earth`), Arrivée `5` (`Jupiter`), Critère **`2` (`Durée`)** ➔ détour par Mars : `Earth -> Mars -> Jupiter` (**1 160 j**, 18 800 m/s).
  * Départ `3` (`Earth`), Arrivée `8` (`Neptune`) ➔ Grand Tour en 4 étapes : `Earth -> Jupiter -> Saturn -> Uranus -> Neptune`.

### `6. Gérer les utilisateurs` *(tous profils)*
* Affiche la liste des utilisateurs et un extrait de leur **hash MD5** (prouve que les mots de passe ne sont jamais en clair).
* Propose **`1 = Créer`** ou **`2 = Supprimer`** :
  * Si vous êtes connecté en **`administrateur`**, vous supprimez un autre compte **sans avoir à saisir son mot de passe**.
  * Sinon, le mot de passe du compte à supprimer (ou un compte administrateur) est demandé.

### `7. Voir les 2 index et `EXPLAIN ANALYZE`` *(tous profils)*
* Affiche les **2 index secondaires** créés sur la table `mission` :
  1. `idx_mission_id_corps` sur `mission (id_corps)` — clé étrangère utilisée par les jointures des 3 états.
  2. `idx_mission_pays_date` sur `mission (pays_operateur, date_lancement DESC)` — index composite pour filtrer par pays/agence et trier par date récente.
* Exécute ensuite un `EXPLAIN ANALYZE` simple sur `SELECT nom_mission, date_lancement FROM mission WHERE pays_operateur = 'United States' ORDER BY date_lancement DESC;` pour montrer le plan d'exécution et le temps réel (`Execution Time`).

### `0. Quitter`
* Ferme la connexion PostgreSQL et quitte proprement le script.
