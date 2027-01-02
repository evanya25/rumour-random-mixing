import numpy as np

d = np.load("results/scenario_p_plus_0.05.npz")
idx = np.flatnonzero(d["day75"] >= 0)
print("seeds:", idx + 1)
print("first day at 75%:", d["day75"][idx])
print("final ignorants:", d["finals"][idx])