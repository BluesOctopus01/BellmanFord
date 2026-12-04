def OpenGraph(graph : str) -> list[list[str]] | None:
    separated_graph  : list[list[str]]= []
    graphs = graph.splitlines()
    for g in graphs:
        g1 = g.split()
        if (len(g1) != 3):
            print("error")
        separated_graph.append(g.split(g1))
    print(separated_graph)
