def choisir_sommet(sommets: list[str]) -> str:
    """
    Demande le sommet de départ et prend le premier si le choix est invalide.
    """
    if not sommets:
        raise ValueError("Le graphe ne contient aucun sommet.")

    print("\nSommets disponibles")
    for numero, sommet in enumerate(sommets, start=1):
        print(f"  {numero}. {sommet}")

    saisie = input("\nNuméro du sommet de départ [1] > ").strip()
    try:
        choix = int(saisie or "1")
    except ValueError:
        choix = 1

    if not 1 <= choix <= len(sommets):
        choix = 1

    return sommets[choix - 1]
