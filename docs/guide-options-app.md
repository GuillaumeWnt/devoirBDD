# Mode d'Emploi des Boutons de `app.py` (Version Simplifiée)

> Ce guide explique **simplement** à quoi sert chaque bouton de [`app.py`](../app.py), avec un exemple concret à taper et l'endroit où vérifier le résultat.

---

## 1. Écran d'Accueil (unique endroit pour gérer les utilisateurs)

Dès que la base est prête, vous arrivez sur l'accueil. Toute la gestion des comptes (`créer`, `modifier`, `supprimer`, `lister`) est centralisée ici pour éviter les doublons :

| Bouton | Action | Comment ça marche |
| :---: | :--- | :--- |
| **`1`** | **Se connecter** | Comptes prêts : `tlenfant` / `password` (`administrateur`), `s.curie` / `science123` (`scientifique`), `invite` / `invite123` (`observateur`). |
| **`2`** | **Créer un utilisateur** | Affiche les 3 profils (`1=admin`, `2=scientifique`, `3=observateur`), demande identifiant, nom, mot de passe (haché en `md5`) et ID du profil. |
| **`3`** | **Modifier un utilisateur** | Permet de changer le nom complet, le mot de passe ou le profil (appuyer sur **Entrée** laisse le champ inchangé) :<br/>• **Mode `1` :** avec le **mot de passe actuel du compte**.<br/>• **Mode `2` :** avec un compte **administrateur** (sans connaître le mot de passe du compte modifié). |
| **`4`** | **Supprimer un utilisateur** | • **Mode `1` :** demande le **mot de passe du compte à supprimer**.<br/>• **Mode `2` :** demande identifiant + mot de passe d'un **administrateur** pour supprimer un autre compte **sans connaître son mot de passe**. |
| **`5`** | **Lister les utilisateurs** | Affiche les comptes, leur profil et le début de leur hash MD5 (prouve que les mots de passe ne sont jamais en clair). |
| **`0`** | **Quitter** | Ferme le programme. |

---

## 2. Les 7 boutons du Menu Principal

### `1. Saisir des données` *(droits : `scientifique` ou `administrateur`)*
Propose deux saisies simples :
* **Choix `1` — Nouvelle mission :**
  * Exemple : Nom `Artemis 2`, Date `2026-04-01` *(format `AAAA-MM-JJ` ou Entrée)*, Pays `United States`, Type `Crewed Lunar Flyby`, ID corps `10` (`Moon`).
  * **Preuve immédiate :** dès l'enregistrement validé, le programme affiche les **10 dernières missions en base** — votre mission apparaît **en toute première ligne** (ID `#280`) !
  * *(Astuce : l'État 1 n'affiche que les missions qui ont un instrument scientifique lié ; pour voir le compteur de `Moon` augmenter de `+1`, utilisez le bouton `4`.)*
* **Choix `2` — Nouvel échantillon (relation `1:1`) :**
  * Exemple : saisissez l'ID d'une mission (ex. `Chang'e 5` ou votre nouvelle mission), code tube `CHG-05-OCE`, roche `Basalte lunaire`, masse `1731`.
  * **Où le voir :** bouton **`4`** (État 3).

### `2. Modifier une mission` *(droits : `scientifique` ou `administrateur`)*
* Affiche les **10 dernières missions**.
* Saisissez l'ID d'une mission (ex. `#280`) puis son nouveau type (ex. `Crewed Lunar Orbit`).
* Affiche immédiatement **`Avant`** et **`Après`**.

### `3. Supprimer une mission` *(droits : `administrateur` uniquement)*
* Si vous êtes connecté en `s.curie` ou `invite` ➔ `Accès refusé : réservé aux administrateurs.`
* Connecté en `tlenfant` (admin) : choisissez l'ID de votre mission test (ex. `#280`).
* Supprime la mission puis lance `SELECT COUNT(*)` pour prouver **`Lignes restantes avec cet ID : 0`**.

### `4. Produire les 3 états SQL` *(tous profils)*
Affiche directement d'un seul coup les **3 états demandés par le cours** :
1. **État 1 (`INNER JOIN` sur 5 tables) :** missions suivies sans échec au lancement + astre cible + responsable + instruments embarqués.
2. **État 2 (`LEFT JOIN` + `GROUP BY`) :** les **15 corps célestes** avec leur nombre de missions (prouve que `Uranus` et `Neptune` apparaissent même avec `0` mission).
3. **État 3 (`GROUP BY + HAVING`) :** nombre d'échantillons, masse totale et masse moyenne par astre exploré (`HAVING COUNT >= 1`).

### `5. Plus court chemin (Dijkstra)` *(tous profils)*
* **Où est Dijkstra dans le code ?** Dans le Bloc 5 de [`app.py`](../app.py#L485-L562) : la fonction **`dijkstra()`** (écrite sans `heapq`, juste avec des boucles simples) est aux lignes [`485-521`](../app.py#L485-L521) et **`lancer_dijkstra()`** aux lignes [`524-562`](../app.py#L524-L562).
* **Tests rapides recommandés :**
  * Départ `3` (`Earth`), Arrivée `5` (`Jupiter`), Critère **`1` (`Delta-v`)** ➔ trajet direct `Earth -> Jupiter` (**16 500 m/s**, 1 800 j).
  * Départ `3` (`Earth`), Arrivée `5` (`Jupiter`), Critère **`2` (`Durée`)** ➔ détour par Mars : `Earth -> Mars -> Jupiter` (**1 160 j**, 18 800 m/s).
  * Départ `3` (`Earth`), Arrivée `8` (`Neptune`) ➔ Grand Tour en 4 étapes : `Earth -> Jupiter -> Saturn -> Uranus -> Neptune`.

### `6. Voir les 2 index et EXPLAIN ANALYZE` *(tous profils)*
* Affiche les **2 index secondaires** créés sur la table `mission` :
  1. `idx_mission_id_corps` sur `mission (id_corps)` — clé étrangère utilisée par les jointures des 3 états.
  2. `idx_mission_pays_date` sur `mission (pays_operateur, date_lancement DESC)` — index composite pour filtrer par pays/agence et trier par date récente.
* Exécute ensuite un `EXPLAIN ANALYZE` simple sur `SELECT nom_mission, date_lancement FROM mission WHERE pays_operateur = 'United States' ORDER BY date_lancement DESC;` pour montrer comment PostgreSQL lit la table et le temps réel mesuré (`Execution Time`). *(Tous les détails sur ce qu'est un index sont expliqués en commentaires dans [`app.py`](../app.py#L565-L610)).*

### `7. Retour à l'accueil` *(tous profils)*
* Ramène sur l'écran d'accueil pour changer d'utilisateur ou créer / modifier / supprimer un compte (sans quitter le programme).

### `0. Quitter`
* Ferme la connexion PostgreSQL et quitte proprement le script.
