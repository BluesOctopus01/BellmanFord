def choose_vertex(vertices: list[str]) -> str:
    """
    Demande le sommet de départ et prend le premier si le choix est invalide.
    """
    if not vertices:
        raise ValueError("Le graphe ne contient aucun sommet.")

    print("\nSommets disponibles")
    for number, vertex in enumerate(vertices, start=1):
        print(f"  {number}. {vertex}")

    raw_answer = input("\nNuméro du sommet de départ [1] > ").strip()
    try:
        answer = int(raw_answer or "1")
    except ValueError:
        answer = 1

    if not 1 <= answer <= len(vertices):
        answer = 1

    return vertices[answer - 1]
