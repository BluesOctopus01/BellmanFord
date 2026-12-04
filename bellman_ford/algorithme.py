import math


def bellman_ford(
    aretes: list[list[str | float]], source: str, sommets: list[str]
) -> tuple[dict[str, float], dict[str, str | None]]:
    """
    Calcule les plus courts chemins depuis un sommet source
    dans un graphe orienté et pondéré.

    Formule de relaxation :
        d(v) = min(d(v), d(u) + poids(u, v))

    u : sommet de départ de l'arête
    v : sommet d'arrivée de l'arête
    d(u) : distance connue depuis la source jusqu'à u
    d(v) : distance connue depuis la source jusqu'à v
    poids(u, v) : poids de l'arête reliant u à v

    Retourne les distances minimales et les prédécesseurs.
    Lève une ValueError si un cycle négatif accessible
    depuis la source est détecté.
    """

    distances = {}
    predecesseurs = {}

    # Initialiser avec valeurs par defauts
    for v in sommets:
        distances[v] = math.inf

        predecesseurs[v] = None

    # d[source] = 0
    distances[source] = 0

    # Parcourir les arêtes V - 1 fois, car chaque passage peut être améliorer
    for _ in range(len(sommets) - 1):
        for arete in aretes:
            u, v, poids = arete

            distance_totale = distances[u] + poids

            # Vérifier si ce chemin est meilleur que celui déjà connu
            if distance_totale < distances[v]:
                # Actualiser la distance minimale connue
                distances[v] = distance_totale

                # Mémoriser le sommet par lequel on est passé
                predecesseurs[v] = u

    # Effectuer un dernier passage pour détecter un cycle négatif
    for arete in aretes:
        u, v, poids = arete
        distance_totale = distances[u] + poids

        # Après V - 1 passages,
        # Si un coût peut encore baisser : signaler un cycle négatif accessible.
        if distance_totale < distances[v]:
            raise ValueError("Cycle de poids négatif détecté.")

    return distances, predecesseurs
