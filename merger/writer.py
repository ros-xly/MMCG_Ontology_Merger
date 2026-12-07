def save_graph(
    graph,
    output_file
):

    graph.serialize(
        destination=output_file,
        format="turtle"
    )