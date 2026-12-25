
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import plotly.graph_objects as go

from engine import ROOMS


COLORS = {
    "residential": "#cfe3f5",
    "wet": "#bfe8e0",
    "commercial": "#f7dcae",
    "service": "#e4dced",
    "open": "#d8edc4",
    "parking": "#d9d9d9",
    "stair": "#f3c4c0"
}


def plot_floor(c, layout, n):
    k = c["k"]
    unit = "m" if c["unit"] == "metres" else "ft"

    fig, ax = plt.subplots(figsize=(8, 10))

    ox, oy = c["left"], c["front"]

    def rect(x, y, w, l, **kw):
        ax.add_patch(
            Rectangle(
                (x / k, y / k),
                w / k,
                l / k,
                **kw
            )
        )

    # Plot boundary and buildable area
    rect(0, 0, c["width"], c["length"], fill=False, ls="--")
    rect(ox, oy, c["W"], c["D"], fill=False, lw=3)

    # Corridor
    x0, y0, x1, y1 = layout["floors"][n]["corridor"]

    rect(
        ox + x0,
        oy,
        x1 - x0,
        y1,
        fc="#f4f4f4",
        ec="#999"
    )

    ax.text(
        (ox + (x0 + x1) / 2) / k,
        (oy + y1 / 2) / k,
        "CORRIDOR",
        rotation=90,
        ha="center",
        va="center",
        fontsize=7
    )

    # Draw rooms
    for r in layout["floors"][n]["rooms"]:
        room_name = r["name"]

        if room_name not in ROOMS:
            continue

        category = ROOMS[room_name][3]
        color = COLORS.get(category, "#eeeeee")

        rect(
            ox + r["x"],
            oy + r["y"],
            r["w"],
            r["l"],
            fc=color,
            ec="black"
        )

        ax.text(
            (ox + r["x"] + r["w"] / 2) / k,
            (oy + r["y"] + r["l"] / 2) / k,
            f"{room_name.replace('_', ' ').title()}\n"
            f"{r['w']/k:.1f} x {r['l']/k:.1f}\n"
            f"{r['w']*r['l']/k**2:.0f} sq {unit}",
            ha="center",
            va="center",
            fontsize=7
        )

    # North direction
    dx, dy = {
        "South": (0, 1),
        "North": (0, -1),
        "East": (1, 0),
        "West": (-1, 0)
    }[c["road"]]

    ax.annotate(
        "N",
        xy=(1.08 + .05 * dx, .93 + .05 * dy),
        xytext=(1.08 - .05 * dx, .93 - .05 * dy),
        xycoords="axes fraction",
        arrowprops={"arrowstyle": "->"},
        ha="center",
        va="center"
    )

    ax.set(
        xlim=(-1, c["width"] / k + 1),
        ylim=(-1, c["length"] / k + 1),
        aspect="equal",
        xlabel=f"Width ({unit}) | Road side: {c['road']} (bottom)",
        ylabel=f"Length ({unit})",
        title=f"Floor {n}: Concept Plan - NOT FOR CONSTRUCTION"
    )

    fig.tight_layout()

    return fig


def plot_3d(c, layout):
    fig = go.Figure()

    k = c["k"]

    # Provisional floor height in feet
    height_ft = 10

    # Convert floor height to the same unit as the layout
    height = height_ft * k if c["unit"] == "metres" else height_ft

    for n, fl in enumerate(layout["floors"]):

        for r in fl["rooms"]:

            room_name = r["name"]

            if room_name not in ROOMS:
                continue

            xs = (
                r["x"] / k,
                (r["x"] + r["w"]) / k
            )

            ys = (
                r["y"] / k,
                (r["y"] + r["l"]) / k
            )

            zs = (
                n * height / k,
                (n * height + height) / k
            )

            vertices = [
                (x, y, z)
                for z in zs
                for y in ys
                for x in xs
            ]

            category = ROOMS[room_name][3]
            color = COLORS.get(category, "#eeeeee")

            fig.add_trace(
                go.Mesh3d(
                    x=[p[0] for p in vertices],
                    y=[p[1] for p in vertices],
                    z=[p[2] for p in vertices],
                    alphahull=0,
                    color=color,
                    opacity=0.75,
                    name=f"Floor {n}: {room_name}",
                    hoverinfo="name"
                )
            )

    fig.update_layout(
        title="SmartBuild AI - 3D Floor Visualization",
        scene={
            "aspectmode": "data",
            "xaxis_title": "Width",
            "yaxis_title": "Length",
            "zaxis_title": "Height"
        },
        height=650,
        margin={
            "l": 0,
            "r": 0,
            "t": 40,
            "b": 0
        }
    )

    return fig
