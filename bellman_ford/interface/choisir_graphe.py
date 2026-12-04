from pathlib import Path


def choisir_graphe() -> Path:
    """
    Permet de choisir un graphe parmis ceux disponibles et renvoie le chemin du fichier.
    """

    # Remonte de 3 parents et prends tout les txt dans graphes
    dossier = Path(__file__).resolve().parents[2] / "graphes"
    chemins_graphes = list(dossier.glob("*.txt"))

    if not chemins_graphes:
        raise ValueError("Aucun graphe disponible.")

    choix = 0
    while not 1 <= choix <= len(chemins_graphes):
        print("\nGraphes disponibles")

        for numero, chemin_graphe in enumerate(chemins_graphes, start=1):
            print(f"  {numero}. {chemin_graphe.name}")

        saisie = input("\nNuméro du graphe > ")
        try:
            choix = int(saisie)
        except ValueError:
            print("Veuillez saisir un numéro entier.")
            continue
        if not 1 <= choix <= len(chemins_graphes):
            print(f"Choisis un numéro entre 1 et {len(chemins_graphes)}.")

    return chemins_graphes[choix - 1]
