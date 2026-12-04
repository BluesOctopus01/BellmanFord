from bellman_ford.formula import formula
from bellman_ford.interface.choose_vertex import choose_vertex
from bellman_ford.interface.choose_graph import choose_graph
from bellman_ford.open_graph import open_graph


def main():
    graph_text = choose_graph()
    edges = open_graph(graph_text)
    formula(edges, choose_vertex(edges))
    
main()
