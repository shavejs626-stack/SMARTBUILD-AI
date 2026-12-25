import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import plotly.graph_objects as go

COLORS = {"residential": "#cfe3f5", "wet": "#bfe8e0", "commercial": "#f7dcae",
          "service": "#e4dced", "open": "#d8edc4", "parking": "#d9d9d9", "stair": "#f3c4c0"}

def plot_floor(c, layout, n):
    from engine import ROOMS
    k, unit = c["k"], "m" if c["unit"] == "metres" else "ft"
    fig, ax = plt.subplots(figsize=(8, 10))
    ox, oy = c["left"], c["front"]
    fig, ax = plt.subplots(figsize=(8, 10))
    ox, oy = c["left"], c["front"]
    def rect(x, y, w, l, **kw): ax.add_patch(Rectangle((x / k, y / k), w / k, l / k, **kw))
    rect(0, 0, c["width"], c["length"], fill=False, ls="--")
    rect(ox, oy, c["W"], c["D"], fill=False, lw=3)
    x0, y0, x1, y1 = layout["floors"][n]["corridor"]
    rect(ox + x0, oy, x1 - x0, y1, fc="#f4f4f4", ec="#999")
    ax.text((ox + (x0 + x1) / 2) / k, (oy + y1 / 2) / k, "CORRIDOR", rotation=90, ha="center", va="center", fontsize=7)
    for r in layout["floors"][n]["rooms"]:
        rect(ox + r["x"], oy + r["y"], r["w"], r["l"], fc=COLORS[ROOMS[r["name"]][3]], ec="black")
        ax.text((ox + r["x"] + r["w"] / 2) / k, (oy + r["y"] + r["l"] / 2) / k,
                f"{r['name'].replace('_', ' ').title()}\n{r['w']/k:.1f} x {r['l']/k:.1f}\n{r['w']*r['l']/k**2:.0f} sq {unit}",
                ha="center", va="center", fontsize=7)
    # arrow points to true North; the road is always drawn at the bottom
    dx, dy = {"South": (0, 1), "North": (0, -1), "East": (1, 0), "West": (-1, 0)}[c["road"]]
    ax.annotate("N", xy=(1.08 + .05 * dx, .93 + .05 * dy), xytext=(1.08 - .05 * dx, .93 - .05 * dy),
                xycoords="axes fraction", arrowprops={"arrowstyle": "->"}, ha="center", va="center")
    ax.set(xlim=(-1, c["width"] / k + 1), ylim=(-1, c["length"] / k + 1), aspect="equal",
           xlabel=f"Width ({unit})  |  Road side: {c['road']} (bottom)", ylabel=f"Length ({unit})",
           title=f"Floor {n}: concept plan, NOT for construction")
    fig.tight_layout()
    return fig

def plot_3d(c, layout, height=10):
    from .engine import ROOMS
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
