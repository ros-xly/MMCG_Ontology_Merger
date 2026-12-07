from rdflib import Graph


def load_ttl(
    file_path
):

    graph = Graph()

    graph.parse(
        file_path,
        format="turtle"
    )

    return graph