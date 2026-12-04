# Bellman-Ford

Ce dépôt correspond au troisième livrable du cours de mathématiques. Le projet consiste à implémenter l’algorithme de Bellman-Ford pour calculer les plus courts chemins depuis un sommet source dans un graphe orienté et pondéré. L’algorithme prend en charge les poids négatifs et détecte les cycles de poids négatif accessibles depuis la source.

## Démarche prévue

1. Lire et valider un fichier texte décrivant le graphe. Chaque ligne représente une arête au format `sommet_départ sommet_arrivée poids`, avec des espaces ou des tabulations comme séparateurs.
2. Permettre de choisir le sommet source et utiliser le premier sommet par défaut.
3. Calculer les distances et reconstruire les chemins complets. Afficher le sommet source et les résultats, avec une alerte si un cycle de poids négatif est détecté.
4. Vérifier les résultats avec au moins trois fichiers de graphes, dont des cas avec et sans cycle négatif. Vérifier aussi les entrées invalides, les graphes vides et les sommets inaccessibles ou isolés.

L’algorithme doit être implémenté sans bibliothèque externe et respecter une complexité temporelle en `O(V × E)`, où `V` désigne le nombre de sommets et `E` le nombre d’arêtes.

L’[énoncé du livrable](Enonce_Livrable_Bellman_Ford.pdf) précise les formats d’entrée et de sortie ainsi que les critères d’évaluation.
