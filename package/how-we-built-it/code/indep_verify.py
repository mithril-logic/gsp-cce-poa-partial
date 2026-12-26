"""Independent second exact-rational verifier (stdlib only).

Written from scratch with explicit slot-assignment & payment simulation:
1. Checks ALL deterministic pairwise tie-breaking rules (2^k subsets of tying opponents per (i, x),
   strictly stronger than S_6).
2. Checks uniform random tie-breaking (exact expectation over all tie positions in tied block).
3. Checks a dense rational grid (denominator 200) in addition to all exact breakpoints and midpoints.
"""
import json
import sys
from fractions import Fraction as F


def eval_uniform_tie(i, bids, v, alpha):
    """Exact expected utility of bidder i under uniform random tie-breaking."""
    x = bids[i]
    above = [b for j, b in enumerate(bids) if j != i and b > x]
    tied = [b for j, b in enumerate(bids) if j != i and b == x]
    below = sorted([b for j, b in enumerate(bids) if j != i and b < x], reverse=True)
    s0 = len(above)
    k = len(tied)
    next_below = below[0] if below else F(0)
    total = F(0)
    for pos in range(k + 1):
        s = s0 + pos
        price = x if pos < k else next_below
        total += alpha[s] * (v[i] - price)
    return total / (k + 1)


def eval_pairwise_tie(i, bids, v, alpha, beats_i):
    """Utility of bidder i when exactly opponents in beats_i outrank i on a tie."""
    x = bids[i]
    above = sum(1 for j, b in enumerate(bids) if j != i and (b > x or (b == x and j in beats_i)))
    below_bids = [b for j, b in enumerate(bids) if j != i and (b < x or (b == x and j not in beats_i))]
    price = max(below_bids) if below_bids else F(0)
    return alpha[above] * (v[i] - price)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "instance.json"
    with open(path) as f:
        d = json.load(f)
    v = [F(x) for x in d["v"]]
    alpha = [F(x) for x in d["alpha"]]
    n = len(v)
    sup = [(tuple(F(x) for x in s["bids"]), F(s["prob"])) for s in d["support"]]

    assert sum(p for _, p in sup) == 1 and all(p > 0 for _, p in sup)
    assert all(alpha[k] >= alpha[k + 1] >= 0 for k in range(n - 1))
    assert all(0 <= b[i] <= v[i] for b, _ in sup for i in range(n))
    assert all(len(set(b)) == n for b, _ in sup), "Support not tie-free"

    # Base utilities (independent of tie rule since support is tie-free)
    base_u = [sum(p * eval_uniform_tie(i, b, v, alpha) for b, p in sup) for i in range(n)]

    worst_pair = F(-10**9)
    worst_unif = F(-10**9)
    total_checks = 0
    for i in range(n):
        others = [j for j in range(n) if j != i]
        bp = sorted({F(0), v[i]} | {b[j] for b, _ in sup for j in range(n) if b[j] <= v[i]})
        mids = [(a + c) / 2 for a, c in zip(bp, bp[1:])]
        dense = [F(k, 200) for k in range(201) if F(k, 200) <= v[i]]
        pts = sorted(set(bp + mids + dense))
        for x in pts:
            # Uniform random tie-breaking check
            u_unif = sum(p * eval_uniform_tie(i, b[:i] + (x,) + b[i + 1:], v, alpha) for b, p in sup)
            gu = u_unif - base_u[i]
            if gu > worst_unif:
                worst_unif = gu
            assert gu <= 0, f"Uniform tie-breaking failed for bidder {i} at x={x}: {gu}"

            # All pairwise deterministic tie-breaking subsets
            tying_j = sorted({j for b, _ in sup for j in others if b[j] == x})
            for mask in range(1 << len(tying_j)):
                beats_i = {tying_j[k] for k in range(len(tying_j)) if (mask >> k) & 1}
                u_pw = sum(p * eval_pairwise_tie(i, b[:i] + (x,) + b[i + 1:], v, alpha, beats_i) for b, p in sup)
                gp = u_pw - base_u[i]
                total_checks += 1
                if gp > worst_pair:
                    worst_pair = gp
                assert gp <= 0, f"Pairwise tie failed for bidder {i} at x={x}, beats_i={beats_i}: {gp}"

    opt = sum(a * x for a, x in zip(alpha, sorted(v, reverse=True)))
    esw = F(0)
    for b, p in sup:
        order = sorted(range(n), key=lambda j: -b[j])
        esw += p * sum(alpha[s] * v[order[s]] for s in range(n))
    ratio = opt / esw
    print(f"INDEP CHECK: {total_checks} exact pairwise-tie deviation checks + dense grid (den=200) + uniform random tie-breaking")
    print(f"worst_gain (all pairwise tie rules) = {worst_pair}")
    print(f"worst_gain (uniform random tie rule) = {worst_unif}")
    print(f"OPT/E[SW] = {ratio} ({float(ratio):.10f}) > 1.259134: {ratio > F('1.259134')}")
    print("INDEP VERDICT: PASS")


if __name__ == "__main__":
    main()
