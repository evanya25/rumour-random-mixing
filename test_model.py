import numpy as np
from model import run_once
from params import get_params


def test_two_people_by_hand():
    I, S, R = run_once(2, 1, 1.0, 1, seed=1)
    assert list(I) == [1, 0, 0]
    assert list(S) == [1, 2, 0]
    assert list(R) == [0, 0, 2]
    print("hand test passed")


def test_invariants(N, S0, p, k):
    for seed in range(1, 51):
        I, S, R = run_once(N, S0, p, k, seed)
        assert np.all(I + S + R == N)      # nobody appears or disappears
        assert np.all(np.diff(I) <= 0)     # ignorants never increase
        assert np.all(np.diff(R) >= 0)     # stiflers never decrease
        assert S[-1] == 0                  # every run ends with no spreaders
    print("invariants hold for 50 seeds")


def quick_average(N, S0, p, k, runs=200):
    finals = [run_once(N, S0, p, k, seed)[0][-1] for seed in range(1, runs + 1)]
    print(f"average final ignorants over {runs} runs: {np.mean(finals):.1f}")
    print(f"smallest / largest: {min(finals)} / {max(finals)}")
    print("Method 1 prediction: about 79")


if __name__ == "__main__":
    N, S0, p, k = get_params()
    test_two_people_by_hand()
    test_invariants(N, S0, p, k)
    quick_average(N, S0, p, k)
