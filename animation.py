import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.colors import ListedColormap
from matplotlib.lines import Line2D
from params import get_params
from model import run_once


def make_animation(seed=1, filename="results/animation_run.gif"):
    N, S0, p, k = get_params()
    I, S, R, snaps = run_once(N, S0, p, k, seed, record_states=True)
    days = np.arange(len(I))

    # layout: dots on a grid (positions have no meaning in random mixing)
    cols = int(np.ceil(np.sqrt(N)))
    xs = np.arange(N) % cols
    ys = -(np.arange(N) // cols)

    cmap = ListedColormap(["lightgrey", "crimson", "steelblue"])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5),
                                   gridspec_kw={"width_ratios": [1, 1.2]})

    scat = ax1.scatter(xs, ys, c=snaps[0], cmap=cmap, vmin=0, vmax=2, s=60)
    ax1.set_xticks([])
    ax1.set_yticks([])
    ax1.legend(handles=[
        Line2D([], [], marker="o", ls="", color="lightgrey", label="ignorant"),
        Line2D([], [], marker="o", ls="", color="crimson", label="spreader"),
        Line2D([], [], marker="o", ls="", color="steelblue", label="stifler"),
    ], loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=3, frameon=False)

    lineI, = ax2.plot([], [], color="grey", lw=2, label="ignorant")
    lineS, = ax2.plot([], [], color="crimson", lw=2, label="spreader")
    lineR, = ax2.plot([], [], color="steelblue", lw=2, label="stifler")
    ax2.axhline(0.25 * N, color="black", ls=":", label="75% heard (ignorants below this line)")
    ax2.set_xlim(0, len(I) - 1)
    ax2.set_ylim(0, N)
    ax2.set_xlabel("day")
    ax2.set_ylabel("number of mathematicians")
    ax2.legend(loc="center right", fontsize=8)
    ax2.grid(alpha=0.3)

    def update(f):
        scat.set_array(snaps[f])
        lineI.set_data(days[:f + 1], I[:f + 1])
        lineS.set_data(days[:f + 1], S[:f + 1])
        lineR.set_data(days[:f + 1], R[:f + 1])
        ax1.set_title(f"day {f}:  {N - I[f]} of {N} have heard the claim")
        return scat, lineI, lineS, lineR

    ani = FuncAnimation(fig, update, frames=len(snaps), interval=700)
    os.makedirs("results", exist_ok=True)
    ani.save(filename, writer=PillowWriter(fps=1.5))
    plt.close(fig)
    print("saved", filename)


if __name__ == "__main__":
    make_animation(seed=1)