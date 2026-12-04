from pathlib import Path

graph_paths: list[Path] = []

for graph_path in Path('graphes').iterdir():
    graph_paths.append(graph_path)

def choose_graph() -> str:
    """
    Ouvre le fichier graphes et permet de selectioner un graphe
    """
    answer = 0
    while not 1 <= answer <= len(graph_paths):
        print("\nGraphes disponibles")

        for number, graph_path in enumerate(graph_paths, start=1):
            print(f"  {number}. {graph_path.name}")

        raw_answer = input("\nNuméro du graphe > ")
        try:
            answer = int(raw_answer)
        except ValueError:
            print("Veuillez saisir un numéro entier.")
            continue
        if not 1 <= answer <= len(graph_paths):
            print(f"Choisis un numéro entre 1 et {len(graph_paths)}.")

    return(open(graph_paths[answer - 1]).read())
