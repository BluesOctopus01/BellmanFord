def open_graph(graph_text: str) -> list[list[str | float]]:
    edges: list[list[str | float]] = []
    lines = graph_text.splitlines()
    for line in lines:
        edge = line.split()
        edge[2] = float(edge[2])
        edges.append(edge)
    return edges
