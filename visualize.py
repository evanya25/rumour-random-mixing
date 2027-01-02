import os
import numpy as np
import matplotlib
matplotlib.use("Agg")                      # save files without opening a window
import matplotlib.pyplot as plt
from params import get_params
from method1 import ode_curve, final_ignorant_share


def pad_to(curves, length):
    """Repeat each curve's last value so that every curve has the same length."""
    return np.pad(curves, ((0, 0), (0, length - curves.shape[1])), mode="edge")


def figure_mean_curve(N, S0, p, k):
    data = np.load(f"results/base_p{p}_k{k}.npz")
    c = data["curves"]
    days = np.arange(c.shape[1])
    lo, hi = np.percentile(c, [5, 95], axis=0)
    t, ode = ode_curve(N, S0, p, k, days=c.shape[1] - 1)

    plt.figure(figsize=(8, 5))
    plt.fill_between(days, 100 * lo, 100 * hi, alpha=0.3,
                     label="simulation, 5th-95th percentile")
    plt.plot(days, 100 * c.mean(axis=0), lw=2, label="simulation, mean of 2000 runs")
    plt.plot(t, 100 * ode, "--", lw=2, label="Method 1 (differential equations)")
    plt.axhline(75, color="red", ls=":", label="75% target")
    plt.xlabel("day")
    plt.ylabel("mathematicians who have heard the claim (%)")
    plt.title(f"Spread of the claim (N={N}, S0={S0}, p={p}, k={k})")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.savefig("results/fig1_spread_curve.png", dpi=150, bbox_inches="tight")
    plt.close()


def figure_histogram(N, S0, p, k):
    data = np.load(f"results/base_p{p}_k{k}.npz")
    finals = data["finals"]
    limit = N - int(np.ceil(0.75 * N))          # at most this many ignorants for 75%
    formula = N * final_ignorant_share(p)

    plt.figure(figsize=(8, 5))
    plt.hist(finals, bins=30, color="steelblue", edgecolor="white")
    plt.axvline(finals.mean(), color="black", label=f"simulation mean {finals.mean():.1f}")
    plt.axvline(formula, color="orange", ls="--", label=f"Method 1 formula {formula:.1f}")
    plt.axvline(limit, color="red", ls=":", label=f"needed for 75%: {limit} or fewer")
    plt.xlabel("mathematicians who never hear the claim")
    plt.ylabel("number of runs (out of 2000)")
    plt.title("How many never hear the claim")
    plt.legend()
    plt.savefig("results/fig2_never_hear.png", dpi=150, bbox_inches="tight")
    plt.close()


def figure_scenarios(N, S0, p, k):
    files = {
        f"base (p={p}, k={k})": "scenario_base",
        f"p + 0.05 (p={round(p + 0.05, 2)}, k={k})": "scenario_p_plus_0.05",
        f"k + 1 (p={p}, k={k + 1})": "scenario_k_plus_1",
    }
    if not all(os.path.exists(f"results/{f}.npz") for f in files.values()):
        print("scenario files missing: run scenarios.py first, skipping figure 3")
        return

    loaded = {label: np.load(f"results/{f}.npz")["curves"] for label, f in files.items()}
    longest = max(c.shape[1] for c in loaded.values())

    plt.figure(figsize=(8, 5))
    for label, c in loaded.items():
        plt.plot(np.arange(longest), 100 * pad_to(c, longest).mean(axis=0), lw=2, label=label)
    plt.axhline(75, color="red", ls=":", label="75% target")
    plt.xlabel("day")
    plt.ylabel("mathematicians who have heard the claim (%)")
    plt.title("Effect of raising p or k (mean of 2000 runs)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.savefig("results/fig3_scenarios.png", dpi=150, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    N, S0, p, k = get_params()
    os.makedirs("results", exist_ok=True)
    figure_mean_curve(N, S0, p, k)
    figure_histogram(N, S0, p, k)
    figure_scenarios(N, S0, p, k)
    print("saved figures to results/")
