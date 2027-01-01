import os
import numpy as np
from model import run_once
from params import get_params

M = 2000            # number of repeated runs
THRESHOLD = 0.75    # share of people who must know the claim


def run_scenario(N, S0, p, k, M=M):
    """Run the model M times (seeds 1..M) and collect the results."""
    finals = np.zeros(M, dtype=int)        # ignorants left at the end
    max_share = np.zeros(M)                # highest share who knew
    day75 = np.full(M, -1)                 # first day >= 75%, or -1 = never
    durations = np.zeros(M, dtype=int)     # days until the run ended
    curves = []

    for m in range(M):
        I, S, R = run_once(N, S0, p, k, seed=m + 1)
        share = (N - I) / N                # share who have heard the claim, by day

        finals[m] = I[-1]
        max_share[m] = share.max()
        durations[m] = len(I) - 1
        reached = np.flatnonzero(share >= THRESHOLD)
        if len(reached) > 0:
            day75[m] = reached[0]
        curves.append(share)

    # pad every curve to the same length (after a run ends, the share stays constant)
    longest = max(len(c) for c in curves)
    curves = np.array([np.pad(c, (0, longest - len(c)), mode="edge") for c in curves])

    return {"finals": finals, "max_share": max_share, "day75": day75,
            "durations": durations, "curves": curves}


def save_scenario(result, name):
    os.makedirs("results", exist_ok=True)
    np.savez_compressed(f"results/{name}.npz", **result)


def summarise(result, N):
    finals = result["finals"]
    lo, hi = np.percentile(finals, [5, 95])
    reached = int(np.sum(result["day75"] >= 0))
    print(f"runs: {len(finals)}")
    print(f"final ignorants: mean {finals.mean():.1f}, median {np.median(finals):.0f}, "
          f"5th-95th percentile {lo:.0f}-{hi:.0f}, min {finals.min()}, max {finals.max()}")
    print(f"never heard it as % of N: {100 * finals.mean() / N:.1f}%")
    print(f"highest share reached: mean {100 * result['max_share'].mean():.1f}%, "
          f"max {100 * result['max_share'].max():.1f}%")
    print(f"runs reaching 75%: {reached} of {len(finals)}")
    if reached > 0:
        days = result["day75"][result["day75"] >= 0]
        print(f"  first day at 75% in those runs: min {days.min()}, median {np.median(days):.0f}")
    print(f"run length in days: mean {result['durations'].mean():.1f}, "
          f"max {result['durations'].max()}")


if __name__ == "__main__":
    N, S0, p, k = get_params()
    print(f"N = {N}, S0 = {S0}, p = {p}, k = {k}")
    result = run_scenario(N, S0, p, k)
    save_scenario(result, f"base_p{p}_k{k}")
    summarise(result, N)
