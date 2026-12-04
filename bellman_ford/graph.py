from pathlib import Path


def open_graph(graph_path: Path) -> list[list[str | float]]:
    """
    Lit le fichier du graphe et renvoie ses arêtes avec des poids numériques.
    """
    edges: list[list[str | float]] = []
    lines = graph_path.read_text(encoding="utf-8").splitlines()
    for line_number, line in enumerate(lines, start=1):
        edge = line.split()
        if len(edge) != 3:
            raise ValueError(f"Ligne {line_number} : trois valeurs attendues.")
        edge[2] = float(edge[2])
        edges.append(edge)
    return edges


def create_list_vertex(edges: list[list[str | float]]) -> list[str]:
    """
    Extrait les sommets des arêtes sans doublons, dans leur ordre d’apparition.
    """
    vertices = []

    for edge in edges:
        for vertex in edge[:2]:
            if vertex not in vertices:
                vertices.append(vertex)
    return vertices
