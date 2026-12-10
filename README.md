[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/biruttt/makefun-knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/biruttt/makefun-knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz — Fastest Solver

A fast exact 0/1 knapsack solver in pure Python 3.13, standard library only,
built for make.fun's
["0/1 Knapsack Blitz: Fastest Solver Wins"](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
bounty ($2 in USDC).

## How it works

`main.py` reads the batch from `/input/<id>.in` (the only file in `/input`)
and writes one maximum total value per case to `/output/<id>.out`. When
`/input` does not exist it falls back to stdin/stdout, so you can test it
locally with `python3 main.py < input.in`.

Each case is solved exactly, with the method picked per case:

- **Take-all** — if every usable item (weight ≤ W, value > 0) fits, the
  answer is their total value.
- **Capacity DP** — when `n × (W + 1)` is the cheaper bound, a DP over
  capacities with a list-comprehension inner loop.
- **Value DP** — when `n × (total value + 1)` is cheaper, a DP of minimum
  weight per value (handles capacities up to 10^18).
- **Meet in the middle** — when `n ≤ 30` and neither DP is small, split the
  items, enumerate both halves, prune dominated pairs and binary-search the
  best complement.
- **Pareto frontier** — safety fallback if no bound applies (cannot happen
  under the competition's guarantees).

Input is parsed in one pass (`data.split()` + `map(int, ...)`), zero-value
and overweight items are dropped up front, and per-case overhead is kept
tiny so batches of up to 2,000 small cases stay fast.

## Run it

```sh
python3 main.py < input.in   # local test via stdin/stdout
```

On the grader it reads `/input/<id>.in` and writes `/output/<id>.out`.

## Benchmarks

Measured locally (Python 3.12, wall clock; the grader runs ~4–5× slower
with caps of 1–1.6 s per test):

| Test | Time |
| --- | --- |
| Practice example, 20 cases | 0.105 s |
| N=20,000, W=4,000, 250 usable | 0.089 s |
| N=20,000, W=60 | 0.110 s |
| N=150, W=8,000 | 0.091 s |
| Meet-in-the-middle batch, n=26/28/30 | 0.107 s |
| N=500, values 1–4, weights 10⁹–10¹² | 0.092 s |

All four public examples pass byte-for-byte, and 275 random/edge cases
were verified against an independent brute-force reference.

## License

MIT — see [LICENSE](LICENSE).
