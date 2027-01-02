# Modeling Problem 02: spread of an AI-assisted proof among mathematicians

AM 3038/3084, Part 2. Index: s17352. Method used: **random-mixing stochastic simulation**
(Method 2 of the Part 1 report), repeated 2000 times (Monte Carlo).

## The model in short

- `N` mathematicians, each in one of three states: **ignorant** (has not heard the claim),
  **spreader** (knows it and still tells it), **stifler** (knows it but has stopped).
- `S0` randomly chosen mathematicians are spreaders on day 0.
- Each day, the spreaders (taken in random order) each make up to `k` picks, one after
  another. Each pick is a uniformly random person other than themselves.
  - Pick is an **ignorant**: they become a spreader with probability `p`.
  - Pick is a **spreader or stifler**: the picker becomes a stifler and makes no more picks.
- People who learn the claim on a given day start spreading on the **next** day.
- A run ends when there are no spreaders left.
- "Heard the claim" means spreader or stifler. 75% of 190 people is 143 people.

## Values (drawn from the index number)

`params.py` seeds NumPy's `default_rng` with 17352 and draws in the order N, S0, p, k:

| N | S0 | p | k |
|---|---|---|---|
| 190 | 2 | 0.50 | 3 |

Software used: Python 3.__ (fill in), NumPy 2.5.5. The same seed can give different
numbers with other NumPy versions, so use the versions in `requirements.txt`.

## Files

| File | Purpose |
|---|---|
| `params.py` | Draws N, S0, p, k from the index seed |
| `model.py` | One run of the simulation (`run_once`) |
| `test_model.py` | Hand-checked 2-person case, invariants, quick average |
| `experiments.py` | 2000 runs of one scenario, saves results to `results/` |
| `method1.py` | Method 1 (differential equations and the final-size formula) |
| `validate.py` | Compares the simulation with Method 1 |
| `scenarios.py` | Q3(c): base case, p + 0.05, k + 1 |
| `check_p_runs.py` | Seeds, days and counts of the runs that reached 75% with p + 0.05 |
| `visualize.py` | Static figures (Q4) |
| `animation.py` | Animation of one run (Q4) |
| `results/` | Saved data (`.npz`), figures (`.png`) and the animation (`.gif`) |

## How to run it

Use a terminal in this folder.

```
pip install -r requirements.txt
python params.py          # prints the four values
python test_model.py      # checks the model
python experiments.py     # base case, 2000 runs
python validate.py        # comparison with Method 1
python scenarios.py       # Q3(c), 3 scenarios x 2000 runs
python check_p_runs.py    # the runs that reached 75% with p = 0.55
python visualize.py       # figures 1 to 3 (needs the two steps above)
python animation.py       # results/animation_run.gif
```

Run them in this order. `experiments.py` and `scenarios.py` can take a few minutes.
Run number `m` always uses random seed `m` (1 to 2000), so all numbers below are reproducible.

## Results to reproduce

Base case (p = 0.50, k = 3), printed by `experiments.py`:

| Quantity | Value |
|---|---|
| Final ignorants, mean | 78.9 (5th to 95th percentile 65 to 94, min 50, max 111) |
| Never heard the claim | 41.5% |
| Highest share reached | mean 58.5%, best run 73.7% |
| Runs reaching 75% | 0 of 2000 |
| Run length | mean 10.7 days, max 19 |

Method 1 check (`validate.py`): formula gives 0.417 of N, i.e. 79.3 people; simulation 78.9
(standard error 0.20). The simulation is about two days slower than the differential equations,
because newly informed people only start spreading the next day.

Q3(c), printed by `scenarios.py` (same seeds 1 to 2000 in every scenario):

| Scenario | p | k | Formula | Mean never hear | 5th to 95th | Avg. highest share | Best run | Runs at 75% | Day to 30% |
|---|---|---|---|---|---|---|---|---|---|
| Base | 0.50 | 3 | 79.3 | 78.9 | 65 to 94 | 58.5% | 73.7% | 0 | 4.99 |
| p + 0.05 | 0.55 | 3 | 73.4 | 73.3 | 59 to 88 | 61.4% | 78.4% | 2 | 4.63 |
| k + 1 | 0.50 | 4 | 79.3 | 79.0 | 64 to 95 | 58.4% | 72.1% | 0 | 4.29 |

Note: p = 0.55 is slightly above the range in Table 1, as the question asks.
The two runs that reached 75% with p = 0.55 were seeds 937 (day 10, 47 ignorants left)
and 1102 (day 7, 41 ignorants left).

## Figures (Q4)

- `results/fig1_spread_curve.png`: share who have heard the claim by day (mean and
  5th to 95th percentile of 2000 runs) with the Method 1 curve.
- `results/fig2_never_hear.png`: histogram of the number who never hear the claim.
- `results/fig3_scenarios.png`: base case, p + 0.05 and k + 1.
- `results/animation_run.gif`: one run (seed 1). Each dot is a mathematician, coloured by
  state. The positions of the dots are only a layout and have no meaning, because in
  this model everybody can meet everybody. Open the GIF in a web browser to see it move.

## AI-use statement

See `ai_use_statement.md`.
