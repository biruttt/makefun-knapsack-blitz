#!/usr/bin/env python3
"""Fast exact 0/1 knapsack solver (Python 3.13, standard library only).

Reads one batch of cases from /input/<id>.in and writes one answer line
per case to /output/<id>.out (standard input is closed and standard output
is not read by the grader, so the file contract is the real one). When
/input does not exist, falls back to stdin/stdout for local testing.

Per case the solver picks the cheapest exact method:
  * all usable items fit            -> their total value
  * n * (W + 1) small               -> DP over capacities
  * n * (total value + 1) small     -> DP over values (min weight per value)
  * n <= 30 and neither DP is small -> meet in the middle
  * otherwise (unreachable per the bounds) -> Pareto-frontier DP

Speed notes: the DP inner loops are list comprehensions evaluated fully
before assignment, so each item is used at most once per case and no
temporary copy of the whole table is kept. Parsing is a single
data.split() + map(int, ...) pass, and items heavier than W or worth
zero are dropped before any DP runs, which keeps the 20,000-item
cases with few usable items near-instant.
"""

import os
import sys
from bisect import bisect_right

INF = 10 ** 19
LIMIT = 2_000_000


def _subsets(part, W):
    """All (weight, value) pairs of subsets of part that fit in W."""
    res = [(0, 0)]
    for wi, vi in part:
        res += [(w + wi, v + vi) for w, v in res if w + wi <= W]
    return res


def _prune(pairs):
    """Keep only pairs no other pair beats: sort by weight, values strictly up."""
    pairs.sort()
    out = []
    best = -1
    for w, v in pairs:
        if v > best:
            best = v
            out.append((w, v))
    return out


def _meet_in_middle(items, W):
    half = len(items) // 2
    left = _prune(_subsets(items[:half], W))
    right = _subsets(items[half:], W)
    weights = [w for w, _ in left]
    values = [v for _, v in left]
    ans = 0
    for w, v in right:
        i = bisect_right(weights, W - w) - 1
        if i >= 0:
            tot = v + values[i]
            if tot > ans:
                ans = tot
    return ans


def _pareto(items, W):
    """Fallback: frontier of (weight, value) pairs no other pair beats."""
    front = [(0, 0)]
    for wi, vi in items:
        new = [(w + wi, v + vi) for w, v in front if w + wi <= W]
        front = _prune(front + new)
    return front[-1][1] if front else 0


def _weight_dp(items, W):
    """dp[w] = best value with capacity exactly w (list-comprehension inner loop)."""
    dp = [0] * (W + 1)
    for wi, vi in items:
        dp[wi:] = [a if a >= b + vi else b + vi for a, b in zip(dp[wi:], dp)]
    return dp[W]


def _value_dp(items, sum_v, W):
    """dp[v] = min weight achieving value v; answer is the largest v with dp[v] <= W."""
    dp = [INF] * (sum_v + 1)
    dp[0] = 0
    for wi, vi in items:
        dp[vi:] = [a if a <= b + wi else b + wi for a, b in zip(dp[vi:], dp)]
    for v in range(sum_v, -1, -1):
        if dp[v] <= W:
            return v
    return 0


def solve(nums):
    t = nums[0]
    idx = 1
    out = []
    for _ in range(t):
        n_in = nums[idx]
        W = nums[idx + 1]
        idx += 2
        items = []
        tot_w = 0
        tot_v = 0
        for _ in range(n_in):
            wi = nums[idx]
            vi = nums[idx + 1]
            idx += 2
            if wi <= W and vi > 0:
                items.append((wi, vi))
                tot_w += wi
                tot_v += vi
        if not items:
            out.append("0")
            continue
        if tot_w <= W:
            out.append(str(tot_v))
            continue
        n = len(items)
        cost_w = n * (W + 1)
        cost_v = n * (tot_v + 1)
        if n <= 30 and cost_w > LIMIT and cost_v > LIMIT:
            ans = _meet_in_middle(items, W)
        elif cost_w <= cost_v and cost_w <= LIMIT:
            ans = _weight_dp(items, W)
        elif cost_v <= LIMIT:
            ans = _value_dp(items, tot_v, W)
        else:
            ans = _pareto(items, W)
        out.append(str(ans))
    return "\n".join(out) + "\n"


def main():
    data = None
    out_path = None
    in_dir = "/input"
    if os.path.isdir(in_dir):
        names = [nm for nm in os.listdir(in_dir) if nm.endswith(".in")]
        if names:
            name = names[0]
            with open(os.path.join(in_dir, name), "rb") as f:
                data = f.read()
            os.makedirs("/output", exist_ok=True)
            out_path = "/output/" + name[:-3] + ".out"
    if data is None:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    result = solve(nums)
    if out_path is not None:
        with open(out_path, "w") as f:
            f.write(result)
    else:
        sys.stdout.write(result)


if __name__ == "__main__":
    main()
