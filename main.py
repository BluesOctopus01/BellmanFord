# from bellman_ford.algorithm import formula
from bellman_ford.algorithm import formula
from bellman_ford.graph import create_list_vertex, open_graph
from bellman_ford.interface.show_results import show_results
from bellman_ford.interface.choose_graph import choose_graph
from bellman_ford.interface.choose_vertex import choose_vertex


def main():
    """
    Lance le choix du graphe, lit ses arêtes et demande le sommet de départ.
    """
    graph_path = choose_graph()

    try:
        edges = open_graph(graph_path)
    except (ValueError) as error:
        print(error)
        return
    
    vertices = create_list_vertex(edges)

    vertex = choose_vertex(vertices)

    formula(edges,vertex)

    show_results()
    
if __name__ == "__main__":
    main()
