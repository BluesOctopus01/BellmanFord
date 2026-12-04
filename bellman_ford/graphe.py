from pathlib import Path


def lire_graphe(chemin_graphe: Path) -> list[tuple[str, str, float]]:
    """
    Lit le fichier du graphe et renvoie ses arêtes avec des poids numériques.
    ->[["A", "B", 4.0]],...]
    """
    aretes: list[list[str | float]] = []
    lignes = chemin_graphe.read_text(encoding="utf-8").splitlines()
    for numero_ligne, ligne in enumerate(lignes, start=1):
        arete = ligne.split()
        if len(arete) != 3:
            raise ValueError(f"Ligne {numero_ligne} : trois valeurs attendues.")
        arete[2] = float(arete[2])
        aretes.append(arete)
    return aretes


def extraire_sommets(aretes: list[tuple[str, str, float]]) -> list[str]:
    """
    Extrait les sommets des arêtes sans doublons, dans leur ordre d’apparition.
    -> ["A","B","C"]
    """
    sommets = []

    for arete in aretes:
        for sommet in arete[:2]:
            if sommet not in sommets:
                sommets.append(sommet)
    return sommets
