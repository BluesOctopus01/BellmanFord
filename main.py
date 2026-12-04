# from bellman_ford.algorithme import bellman_ford
from bellman_ford.algorithme import bellman_ford
from bellman_ford.graphe import extraire_sommets, lire_graphe
from bellman_ford.interface.afficher_resultats import afficher_resultats
from bellman_ford.interface.choisir_graphe import choisir_graphe
from bellman_ford.interface.choisir_sommet import choisir_sommet


def main():
    """
    Orchestre le programme
    Lance le choix du graphe
    lit ses arêtes et demande le sommet de départ
    applique la formule de bellman ford
    affiche les résultats
    """
    try:
        chemin_graphe = choisir_graphe()

        aretes = lire_graphe(chemin_graphe)

        sommets = extraire_sommets(aretes)

        source = choisir_sommet(sommets)

        distances, predecesseurs = bellman_ford(aretes, source, sommets)

        afficher_resultats(source, distances, predecesseurs)

    except (ValueError, OSError) as erreur:
        print(f"Erreur : {erreur}")


if __name__ == "__main__":
    main()
