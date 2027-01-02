import numpy as np

IGNORANT, SPREADER, STIFLER = 0, 1, 2


def run_once(N, S0, p, k, seed, max_days=10_000, record_states=False):
    """Simulate one run. Returns arrays I, S, R with one entry per day (day 0 first).
    With record_states=True it also returns the state of every person on every day."""
    rng = np.random.default_rng(seed)

    state = np.zeros(N, dtype=np.int8)                 # everyone starts ignorant
    starters = rng.choice(N, size=S0, replace=False)   # S0 random starters
    state[starters] = SPREADER

    I, S, R = [N - S0], [S0], [0]                      # day 0
    snapshots = [state.copy()] if record_states else None

    for day in range(max_days):
        spreaders_today = np.flatnonzero(state == SPREADER)
        if len(spreaders_today) == 0:
            break
        rng.shuffle(spreaders_today)

        for i in spreaders_today:
            for _ in range(k):
                j = rng.integers(0, N - 1)             # pick one of the other N-1 people
                if j >= i:
                    j += 1                              # skip yourself

                if state[j] == IGNORANT:
                    if rng.random() < p:
                        state[j] = SPREADER             # new spreader, acts tomorrow
                else:
                    state[i] = STIFLER                  # met someone who knows: stop
                    break

        I.append(int(np.sum(state == IGNORANT)))
        S.append(int(np.sum(state == SPREADER)))
        R.append(int(np.sum(state == STIFLER)))
        if record_states:
            snapshots.append(state.copy())

    if record_states:
        return np.array(I), np.array(S), np.array(R), np.array(snapshots)
    return np.array(I), np.array(S), np.array(R)


if __name__ == "__main__":
    from params import get_params

    N, S0, p, k = get_params()
    print(f"N = {N}, S0 = {S0}, p = {p}, k = {k}")

    I, S, R = run_once(N, S0, p, k, seed=1)
    print("days:", len(I) - 1)
    print("final ignorants:", I[-1], "of", N)
    print("always I+S+R == N:", bool(np.all(I + S + R == N)))

    I2, S2, R2 = run_once(N, S0, p, k, seed=1)
    print("same seed, same result:", bool(np.array_equal(I, I2)))

    I0, S0_, R0 = run_once(N, S0, 0.0, k, seed=1, max_days=30)
    print("p=0, ignorants never drop:", int(I0[-1]) == N - S0)
