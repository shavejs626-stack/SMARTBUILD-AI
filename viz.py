import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import plotly.graph_objects as go

COLORS = {"residential": "#cfe3f5", "wet": "#bfe8e0", "commercial": "#f7dcae",
          "service": "#e4dced", "open": "#d8edc4", "parking": "#d9d9d9", "stair": "#f3c4c0"}

def plot_3d(c, layout):
    from engine import ROOMS

    fig = go.Figure()
    k = c["k"]
    height = 10  # Default floor height in feet

    for n, fl in enumerate(layout["floors"]):
        for r in fl["rooms"]:
            xs = (r["x"] / k, (r["x"] + r["w"]) / k)
            ys = (r["y"] / k, (r["y"] + r["l"]) / k)

            zs = (
                n * height / k,
                (n * height + height - 1) / k
            )

            v = [
                (x, y, z)
                for z in zs
                for y in ys
                for x in xs
            ]

            fig.add_trace(
                go.Mesh3d(
                    x=[p[0] for p in v],
                    y=[p[1] for p in v],
                    z=[p[2] for p in v],
                    alphahull=0,
                    color=COLORS[ROOMS[r["name"]][3]],
                    opacity=0.75,
                    name=f"F{n} {r['name']}",
                    hoverinfo="name"
                )
            )

    fig.update_layout(
        scene={"aspectmode": "data"},
        height=600,
        margin={"l": 0, "r": 0, "t": 0, "b": 0}
    )

    return fig

def plot_3d(c, layout):
    from engine import ROOMS
    fig, k = go.Figure(), c["k"]
    for n, fl in enumerate(layout["floors"]):
        for r in fl["rooms"]:
            xs, ys = (r["x"] / k, (r["x"] + r["w"]) / k), (r["y"] / k, (r["y"] + r["l"]) / k)
            zs = (n * height / k, (n * height + height - 1) / k)
            v = [(x, y, z) for z in zs for y in ys for x in xs]
            fig.add_trace(go.Mesh3d(x=[p[0] for p in v], y=[p[1] for p in v], z=[p[2] for p in v],
                                    alphahull=0, color=COLORS[ROOMS[r["name"]][3]], opacity=0.75,
                                    name=f"F{n} {r['name']}", hoverinfo="name"))
    fig.update_layout(scene={"aspectmode": "data"}, height=600, margin={"l": 0, "r": 0, "t": 0, "b": 0})
    return fig
