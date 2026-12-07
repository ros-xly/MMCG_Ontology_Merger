from pathlib import Path

from merger.parser import (
    load_ttl
)

from merger.merger import (
    merge_graphs
)

from merger.writer import (
    save_graph
)


def main():

    #
    # Ask user for folder
    #

    input_folder = Path(
        input(
            "\nEnter folder containing TTL files: "
        ).strip().strip('"')
    )

    #
    # Validate folder
    #

    if not input_folder.exists():

        raise ValueError(
            f"Folder does not exist:\n{input_folder}"
        )

    #
    # Find all TTLs
    #

    ttl_files = list(
        input_folder.rglob("*.ttl")
    )

    print(
        f"\nLooking in:\n{input_folder}"
    )

    print(
        f"\nFound {len(ttl_files)} TTL files"
    )

    for file in ttl_files:

        print(
            f" - {file.name}"
        )

    if not ttl_files:

        raise ValueError(
            "No TTL files found."
        )

    #
    # Load ontologies
    #

    graphs = []

    for file in ttl_files:

        print(
            f"\nLoading {file.name}"
        )

        graphs.append(
            load_ttl(file)
        )

    #
    # Merge
    #

    merged_graph = merge_graphs(
        graphs
    )

    #
    # Output file
    #

    output_file = (
        input_folder /
        "Merged_Enterprise_Ontology.ttl"
    )

    save_graph(
        merged_graph,
        output_file
    )

    #
    # Complete
    #

    print(
        "\n=================================="
    )

    print(
        "MERGE COMPLETE"
    )

    print(
        "=================================="
    )

    print(
        f"\nOutput file:\n{output_file}"
    )

    print(
        f"\nTotal RDF triples:\n{len(merged_graph)}"
    )

    input(
        "\nPress Enter to close..."
    )


if __name__ == "__main__":
    main()