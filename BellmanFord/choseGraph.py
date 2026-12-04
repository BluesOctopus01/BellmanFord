from pathlib import Path

graphs : list[Path] = []

for x in Path('graphes').iterdir():
    graphs.append(x)

def ChoseGraph() -> str:
    """
    Ouvre le fichier graphes et permet de selectioner un graphe
    """
    answer = 0
    while not 1 <= answer <= len(graphs):
        print("Veuillez choisir un graph: ")

        for number, graph in enumerate(graphs, start=1):
            print(f"{number} - {graph}")

        raw_answer = input(">")
        try:
            answer = int(raw_answer)
        except ValueError:
            print("Veuillez saisir un numéro entier.")
            continue
        if not 1 <= answer <= len(graphs):
            print("Numéro non valide veuillez recommencer..")

    return(open(graphs[answer - 1]).read())
