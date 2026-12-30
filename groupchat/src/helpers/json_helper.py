from dataclasses import dataclass
import json
from typing import Any


@dataclass
class Nodes:
    id: str
    type: str
    data: dict[str, Any]
    name: str


@dataclass
class Edges:
    source: str
    target: str


@dataclass
class RootGraph:
    graph: dict[str, Any]


def load_graph_from_json(file_path: str) -> RootGraph:
    """
    Load a graph from a JSON file.

    Args:
        file_path (str): The path to the JSON file.
    """

    with open(file_path, "r", encoding="utf-8") as f:
        graph_data = json.load(f)

    return RootGraph(graph=graph_data)


def print_graph(graph: RootGraph) -> None:
    """
    Print the graph in a readable format.

    Args:
        graph (RootGraph): The graph to print.
    """

    print(json.dumps(graph.graph, indent=2))


def print_partof_json(graph: RootGraph) -> None:
    """
    Print the graph in a readable format.

    Args:
        graph (RootGraph): The graph to print.
    """

    print(graph.graph["nodes"][0]["id"])


if __name__ == "__main__":
    graph = load_graph_from_json("workflow_graph.json")
    # print_graph(graph)
    print_partof_json(graph)
