from math import inf


def show_results(
    source: str, distances: dict[str, float], predecessors: dict[str, str | None]
) -> None:
    """Affiche la distance et le chemin depuis la source pour chaque sommet.

    Une distance infinie signale un sommet inaccessible. Pour les autres
    sommets, on remonte les prédécesseurs jusqu'à la source.
    """
    print(f"\nSommet source : {source}")

    for vertex, distance in distances.items():
        if distance == inf:
            print(f"{vertex} : inaccessible")
            continue

        path = []
        current: str | None = vertex
        while current is not None:
            path.append(current)
            current = predecessors[current]

        route = " -> ".join(reversed(path))
        print(f"{vertex} : distance = {distance}, chemin = {route}")
