import math


def formula(
    edges: list[list[str | float]], source: str, vertices: list[str]
) -> tuple[dict[str, float], dict[str, str | None]]:
    """
    Fonction prévue pour le calcul des plus courts chemins avec Bellman-Ford.
    """
    distances = {}
    predecesseur = {}

    for v in vertices:
        distances[v] = math.inf
        predecesseur[v] = None
    distances[source] = 0

    for _ in range(len(vertices) - 1):
        for edge in edges:
            u, v, weight = edge
            sum_distance = distances[u] + weight
            if sum_distance < distances[v]:
                distances[v] = sum_distance
                predecesseur[v] = u
    for edge in edges:
        u, v, weight = edge
        sum_distance = distances[u] + weight

        if sum_distance < distances[v]:
            raise ValueError("Cycle de poids négatif détecté.")

    return distances, predecesseur
