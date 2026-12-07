from rdflib import Graph


def merge_graphs(
    graphs
):

    merged = Graph()

    for graph in graphs:

        for triple in graph:

            merged.add(
                triple
            )

    return merged