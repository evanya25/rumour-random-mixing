import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def final_ignorant_share(p):
    """Solve ln x = -(1+p)(1-x) for the final share of ignorants (x < 1)."""
    f = lambda x: np.log(x) + (1 + p) * (1 - x)
    return brentq(f, 1e-9, 0.99)


def ode_curve(N, S0, p, k, days=40):
    """Method 1: solve the equations and return (days, share who have heard the claim)."""
    def rhs(t, y):
        i, s = y
        return [-k * p * s * i, k * p * s * i - k * s * (1 - i)]

    t = np.arange(0, days + 1)
    sol = solve_ivp(rhs, (0, days), [1 - S0 / N, S0 / N], t_eval=t,
                    rtol=1e-8, atol=1e-10)
    return sol.t, 1 - sol.y[0]
