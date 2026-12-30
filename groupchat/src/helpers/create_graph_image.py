from IPython.display import Image, display


def render(app):
    png_bytes = app.get_graph().draw_mermaid_png()

    with open("workflow_graph.png", "wb") as f:
        f.write(png_bytes)

    display(Image(filename="workflow_graph.png"))
