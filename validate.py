import numpy as np
from params import get_params
from method1 import final_ignorant_share, ode_curve

N, S0, p, k = get_params()
data = np.load(f"results/base_p{p}_k{k}.npz")

# 1. final size
x = final_ignorant_share(p)
print(f"formula: {x:.3f} of N never hear it = {x * N:.1f} people")
print(f"simulation: {data['finals'].mean():.1f} people "
      f"(standard error {data['finals'].std() / np.sqrt(len(data['finals'])):.2f})")

# 2. share who know, day by day
t, ode_share = ode_curve(N, S0, p, k)
sim_share = data["curves"].mean(axis=0)
print("\nday   simulation   ODE")
for d in range(0, 16):
    sim = sim_share[d] if d < len(sim_share) else sim_share[-1]
    print(f"{d:3d}   {100 * sim:8.1f}%   {100 * ode_share[d]:6.1f}%")
