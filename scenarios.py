import numpy as np
from params import get_params
from experiments import run_scenario, save_scenario
from method1 import final_ignorant_share

SPEED_LEVEL = 0.30      # speed measure: first day at least 30% have heard the claim


def describe(result, N):
    finals = result["finals"]
    lo, hi = np.percentile(finals, [5, 95])

    hit = result["curves"] >= SPEED_LEVEL
    day_speed = np.where(hit.any(axis=1), hit.argmax(axis=1), -1)
    day_speed = day_speed[day_speed >= 0]

    return {
        "mean": finals.mean(),
        "se": finals.std(ddof=1) / np.sqrt(len(finals)),
        "p5": lo, "p95": hi,
        "max_share": 100 * result["max_share"].mean(),
        "best_share": 100 * result["max_share"].max(),
        "reach75": int(np.sum(result["day75"] >= 0)),
        "speed_day": day_speed.mean(),
    }


if __name__ == "__main__":
    N, S0, p, k = get_params()
    scenarios = {
        "base": (p, k),
        "p_plus_0.05": (round(p + 0.05, 2), k),
        "k_plus_1": (p, k + 1),
    }

    rows = {}
    for name, (pp, kk) in scenarios.items():
        print(f"running {name}: p = {pp}, k = {kk} ...")
        result = run_scenario(N, S0, pp, kk)          # same seeds 1..2000 every time
        save_scenario(result, f"scenario_{name}")
        rows[name] = describe(result, N)
        rows[name]["formula"] = N * final_ignorant_share(pp)

    print()
    print(f"{'scenario':12s} {'formula':>8s} {'mean':>7s} {'5-95%':>9s} "
          f"{'avg max':>8s} {'best':>6s} {'runs>=75%':>10s} {'day to 30%':>11s}")
    for name, r in rows.items():
        print(f"{name:12s} {r['formula']:8.1f} {r['mean']:7.1f} "
              f"{r['p5']:4.0f}-{r['p95']:<4.0f} {r['max_share']:7.1f}% "
              f"{r['best_share']:5.1f}% {r['reach75']:10d} {r['speed_day']:11.2f}")

    print()
    for name in ["p_plus_0.05", "k_plus_1"]:
        d = rows[name]["mean"] - rows["base"]["mean"]
        se = np.sqrt(rows[name]["se"] ** 2 + rows["base"]["se"] ** 2)
        print(f"{name}: change in final ignorants = {d:+.1f} people "
              f"(standard error {se:.2f}, about {abs(d) / se:.1f} standard errors)")
