# Knapsack Blitz — build notes

## Method choice (per case, in main.py)

1. Drop items with weight > W or value 0. If the remaining items' total
   weight ≤ W, answer = their total value.
2. Else compute costW = n·(W+1), costV = n·(total value+1).
   - n ≤ 30 and both costs > 2,000,000 → meet in the middle.
   - Else the cheaper DP whose cost ≤ 2,000,000: capacity-DP (list
     comprehension inner loop) or value-DP (min weight per value).
   - Else (unreachable under the bounds) → Pareto-frontier DP.
3. File contract: reads the single `.in` file in `/input`, writes
   `/output/<same id>.out`; stdin/stdout fallback for local testing only.

## Test results (all local, Python 3.12.3; grader runs Python 3.13)

- Public examples, run through the real `/input` + `/output` contract
  (bind-mounted temp dirs in a mount namespace): all 4 pass byte-for-byte
  vs `examples/reference/*.out` — ex1-brief, ex2-brief (0, 11),
  ex3-edges (9 cases), p1-practice (20 cases).
- Independent reference checker (`/tmp/knapsack-test/check_brute.py`,
  NOT part of the entry): 275 cases, all correct.
  - 240 random small cases (N ≤ 18) across all four method kinds.
  - 16 edge cases: N=0, W=0, all too heavy, exact fit, zero values,
    all-equal items, greedy-loses, take-twice-would-win, W=10^18 all-fit,
    weights 10^12 / values 10^9, identical huge items.
  - 9 meet-in-the-middle cases (n = 26, 28, 30; huge W and values).
  - 5 value-DP cases (n = 40–80, values 0–10, weights up to 10^12).
  - 5 weight-DP cases (n = 80–120, W = 500–800).
  - Reference methods are independent of the solver: exhaustive subsets
    (n ≤ 15), textbook plain-loop capacity DP (W ≤ 20000), Pareto frontier.
- Synthetic benchmark answers cross-checked against the same reference:
  all 5 match.

## Benchmarks (this VM, `time`, wall clock; grader Python is ~4–5× slower)

| Test | Time |
| --- | --- |
| p1-practice (20 cases, N 80–120, W 500–800) | 0.105 s |
| N=20000, W=4000, only 250 usable items | 0.089 s |
| N=20000, W=60 | 0.110 s |
| N=150, W=8000, value ≈ weight+800 | 0.091 s |
| MITM batch, n = 26/28/30 | 0.107 s |
| N=500, values 1–4, weights 10^9–10^12 | 0.092 s |

All are far inside the 1–1.6 s per-test caps even at 4–5× grader slowdown
(≈0.5 s worst case).

## Files

- `main.py` — the solver (only entry file)
- `README.md` — description, badges, how to run
- `LICENSE` — MIT
- `repo_about.json` — description (211 chars), homepage, topics
