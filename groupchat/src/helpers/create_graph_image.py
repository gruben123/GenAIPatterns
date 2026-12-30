import json

from IPython.display import Image, display


def render(app):
    png_bytes = app.get_graph().draw_mermaid_png(
        max_retries=5,
        retry_delay=2.0,
    )

    with open("workflow_graph.png", "wb") as f:
        f.write(png_bytes)

    display(Image(filename="workflow_graph.png"))


def render_text(app):
    graph_data = app.get_graph().to_json()

    with open("workflow_graph.json", "w", encoding="utf-8") as f:
        json.dump(graph_data, f, indent=2)

    print(json.dumps(graph_data, indent=2))
    return graph_data
