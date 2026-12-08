import matplotlib.pyplot as plt
from matplotlib.figure import Figure


def build_tour_figure(points: list[dict], tour: list[int], cost: float, is_valid: bool, name: str = "") -> Figure:
    """Builds a Matplotlib Figure showing the packet route, cost, and validity."""
    fig, ax = plt.subplots(figsize=(6.5, 5.5))

    if points and tour:
        closed_tour = tour + tour[:1]
        xs = [points[i]["x"] for i in closed_tour]
        ys = [points[i]["y"] for i in closed_tour]

        ax.plot(xs, ys, "-o", color="#2563eb", linewidth=1.8, markersize=6, label="Packet Route")
        # Draw directional arrows to clearly show asymmetric routing order
        for step in range(len(tour)):
            u, v = closed_tour[step], closed_tour[step + 1]
            ax.annotate(
                "",
                xy=(points[v]["x"], points[v]["y"]),
                xytext=(points[u]["x"], points[u]["y"]),
                arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=1.2, shrinkA=6, shrinkB=6),
            )

        ax.plot(xs[0], ys[0], "s", color="#dc2626", markersize=11, label="Start (Node 0: Server/Gateway)")

        for p in points:
            ax.annotate(
                str(p["id"]),
                (p["x"], p["y"]),
                textcoords="offset points",
                xytext=(6, 6),
                fontsize=9,
                fontweight="bold",
            )

    status_text = "VALID" if is_valid else "INVALID"
    ax.set_title(f"{name}\nTotal Cost: {cost} | Status: {status_text}", fontsize=11, fontweight="bold")
    ax.set_xlabel("X Coordinate (Network Layout)")
    ax.set_ylabel("Y Coordinate (Network Layout)")
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend(loc="best")
    fig.tight_layout()
    return fig


def plot_tour(points: list[dict], tour: list[int], cost: float, is_valid: bool, name: str = "") -> None:
    """Displays the tour plot in a standalone window."""
    build_tour_figure(points, tour, cost, is_valid, name)
    plt.show()