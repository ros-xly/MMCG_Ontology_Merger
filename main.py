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


INPUT_FOLDER = Path(
    "input"
)

OUTPUT_FILE = Path(
    "output/MMCG_Enterprise_Ontology.ttl"
)


def main():

    ttl_files = list(
        INPUT_FOLDER.glob(
            "*.ttl"
        )
    )

    if not ttl_files:

        raise ValueError(
            "No TTL files found."
        )

    print(
        f"Found {len(ttl_files)} files"
    )

    graphs = []

    for file in ttl_files:

        print(
            f"Loading {file.name}"
        )

        graphs.append(
            load_ttl(file)
        )

    merged_graph = merge_graphs(
        graphs
    )

    OUTPUT_FILE.parent.mkdir(
        exist_ok=True
    )

    save_graph(
        merged_graph,
        OUTPUT_FILE
    )

    print(
        f"\nMerged ontology saved to:\n{OUTPUT_FILE}"
    )

    print(
        f"\nTriples: {len(merged_graph)}"
    )


if __name__ == "__main__":
    main()