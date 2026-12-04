# Bellman-Ford

Ce projet de cours calcule les plus courts chemins depuis un sommet de départ dans un graphe orienté et pondéré. Il accepte les poids négatifs et signale les cycles de poids négatif accessibles depuis le sommet choisi.

## Lancer le programme

Il faut Python 3.10 ou plus récent. Le projet utilise uniquement la bibliothèque standard de Python.

Depuis la racine du projet, exécuter `python3 main.py`.

1. Le menu liste les fichiers `.txt` du dossier `graphes/`. Saisir le numéro du fichier voulu. En cas de numéro invalide, le programme redemande le choix.
2. Le programme liste les sommets dans leur ordre d’apparition dans le fichier. Saisir le numéro du sommet de départ, ou appuyer sur Entrée pour choisir le premier. Une saisie invalide sélectionne aussi le premier sommet.
3. Le programme affiche la distance et le chemin vers chaque sommet accessible. Il indique les sommets inaccessibles ou affiche une erreur si le graphe est vide, si le fichier est invalide ou si un cycle de poids négatif accessible est détecté.

## Format des graphes

Chaque ligne d’un fichier texte UTF-8 décrit une arête orientée au format `sommet_départ sommet_arrivée poids`. Les trois valeurs sont séparées par des espaces ou des tabulations. Les sommets sont des identifiants sans espaces, comme `A` ou `12`. Le poids peut être entier ou décimal, avec un point comme séparateur décimal.

```text
A B 4
B C -2.5
```

Le choix du fichier se fait dans le menu. Le passage d’un chemin en argument, demandé dans l’énoncé, reste à implémenter. Le format actuel déclare les sommets par les arêtes, ce qui empêche de représenter un sommet isolé sans arête. [Énoncé du livrable](Enonce_Livrable_Bellman_Ford.pdf)

## Comment fonctionne Bellman-Ford

1. **Initialiser les distances.** La distance du sommet de départ vaut zéro. Celle des autres sommets vaut l’infini tant qu’aucun chemin vers eux n’a été trouvé. Au départ, aucun prédécesseur n’est connu.
2. **Relâcher les arêtes.** Pour chaque arête, on ajoute son poids à la distance connue jusqu’à son sommet de départ. Si le résultat améliore la distance d’arrivée, on enregistre la nouvelle distance et le prédécesseur. On répète ce parcours `V − 1` fois. Sans cycle négatif accessible, un plus court chemin peut être choisi sans répéter de sommet, avec au plus `V − 1` arêtes.
3. **Détecter un cycle négatif.** Si une distance peut encore diminuer au passage suivant, un cycle de poids négatif est accessible depuis le sommet de départ.
4. **Reconstituer les chemins.** Pour chaque sommet accessible, on remonte ses prédécesseurs jusqu’au départ, puis on inverse la liste pour l’afficher dans le sens du trajet.

### Complexité

Pour `V` sommets et `E` arêtes, l’initialisation prend `O(V)`. Les `V − 1` passages de relaxation et le passage de détection examinent chacun les `E` arêtes. Le calcul prend donc `O(V + V × E)`, soit `O(V × E)` pour un graphe avec au moins une arête. Les distances et les prédécesseurs occupent `O(V)` de mémoire supplémentaire. La reconstruction et l’affichage dépendent de la longueur totale des chemins affichés.

## Exemple d’exécution

Sélectionner `poids_negatifs_sans_cycle_negatif.txt`, puis appuyer sur Entrée pour choisir `A`. Après les menus, le programme affiche ce résultat.

```text
Sommet source : A
A : distance = 0, chemin = A
B : distance = 4.0, chemin = A -> B
C : distance = 1.0, chemin = A -> B -> C
D : distance = 4.0, chemin = A -> B -> C -> D
```

## Graphes fournis

| Fichier | Cas illustré |
| --- | --- |
| [poids_positifs.txt](graphes/poids_positifs.txt) | Calcul des plus courts chemins avec des poids positifs. |
| [poids_negatifs_sans_cycle_negatif.txt](graphes/poids_negatifs_sans_cycle_negatif.txt) | Une arête négative améliore un chemin sans créer de cycle négatif. |
| [cycle_negatif.txt](graphes/cycle_negatif.txt) | Cycle de poids négatif accessible depuis `A`. |
| [sommets_inaccessibles.txt](graphes/sommets_inaccessibles.txt) | Depuis `A`, les sommets `X` et `Y` sont inaccessibles. |
| [graphe_vide.txt](graphes/graphe_vide.txt) | Fichier vide, sans sommet à sélectionner. |
| [format_invalide.txt](graphes/format_invalide.txt) | Poids manquant sur la deuxième ligne. |
| [poids_non_numerique.txt](graphes/poids_non_numerique.txt) | Poids écrit en lettres sur la deuxième ligne. |
