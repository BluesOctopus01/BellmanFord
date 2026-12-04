# from bellman_ford.algorithm import formula
from bellman_ford.algorithm import formula
from bellman_ford.graph import create_list_vertex, open_graph
from bellman_ford.interface.choose_graph import choose_graph
from bellman_ford.interface.choose_vertex import choose_vertex
from bellman_ford.interface.show_results import show_results


def main():
    """
    Lance le choix du graphe, lit ses arêtes et demande le sommet de départ.
    """
    try:
        graph_path = choose_graph()

        edges = open_graph(graph_path)

        vertices = create_list_vertex(edges)

        vertex = choose_vertex(vertices)

        distances, predecessors = formula(edges, vertex, vertices)

        show_results(vertex, distances, predecessors)

    except (ValueError, OSError) as error:
        print(f"Erreur : {error}")


if __name__ == "__main__":
    main()
