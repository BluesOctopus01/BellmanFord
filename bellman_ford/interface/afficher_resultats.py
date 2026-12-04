from math import inf


def afficher_resultats(
    source: str, distances: dict[str, float], predecesseurs: dict[str, str | None]
) -> None:
    """
    Affiche les distances minimales et les chemins depuis le sommet source.

    reversed(sommet destination -> source)
    """
    print(f"\nSommet source : {source}")

    # Parcourir chaque sommet et sa distance depuis la source
    for sommet, distance in distances.items():
        if distance == inf:
            print(f"{sommet} : inaccessible")
            continue

        chemin: list[str] = []

        # Commencer la reconstruction depuis le sommet de destination
        sommet_courant: str | None = sommet

        # Remonter les prédécesseurs jusqu'à source
        while sommet_courant is not None:
            chemin.append(sommet_courant)
            sommet_courant = predecesseurs[sommet_courant]
        chemin_formate = " -> ".join(reversed(chemin))

        print(f"{sommet} : distance = {distance}, chemin = {chemin_formate}")
