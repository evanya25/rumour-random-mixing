import numpy as np

INDEX_SEED = 17352          # digits of the index number (s17352)


def get_params():
    """Draw N, S0, p, k in this order, from the ranges in Table 1."""
    rng = np.random.default_rng(INDEX_SEED)

    N = int(rng.integers(150, 401))           # 150 to 400, whole number
    S0 = int(rng.integers(1, 6))              # 1 to 5, whole number
    p = int(rng.integers(25, 51)) / 100       # 0.25 to 0.50, two decimal places
    k = int(rng.integers(3, 9))               # 3 to 8, whole number

    return N, S0, p, k


if __name__ == "__main__":
    N, S0, p, k = get_params()
    print("numpy version:", np.__version__)
    print(f"N = {N}, S0 = {S0}, p = {p}, k = {k}")
