"""Standalone exact-rational GSP CCE verifier (Python 3 stdlib only).

Model (Caragiannis et al., JET 2015, arXiv:1201.6429 Section 2):
- Full-information GSP auction: n bidders with rational values v_i >= 0,
  n slots with rational CTRs alpha_0 >= ... >= alpha_{n-1} >= 0.
- Pointwise per-bidder no-overbidding: 0 <= b_i <= v_i for every bidder i in every support profile.
- Bids are ranked descending; ties broken by a deterministic priority order pi in S_n.
- Bidder in slot s pays the bid of the bidder in slot s+1 per click (0 for slot n-1).
- Utility of bidder i in slot s: alpha_s * (v_i - price).
- OPT = sum_s alpha_s * v_{(s)} (values sorted descending).
- E[SW] = sum_{b in support} prob(b) * sum_s alpha_s * v_{rank(b)[s]}.

Checks performed:
1. Calibration on published 2-slot pure NE (ratio = 5/4) and 3-slot pure NE (ratio >= 1.259133),
   plus negative control (invalid bid vector rejected).
2. Validity of instance.json: probabilities >= 0 summing to 1, alpha nonincreasing >= 0,
   0 <= b_i <= v_i, and strictly tie-free support (all n bids distinct in every profile).
3. Exact CCE inequality E[u_i(x, b_{-i})] <= E[u_i(b)] for EVERY bidder i, EVERY breakpoint
   (0, v_i, every support bid <= v_i, and all midpoints between consecutive breakpoints),
   and EVERY ONE of the n! = 720 deterministic priority tie-breaking orders in S_6.
4. Exact OPT / E[SW] > 1.259134.
"""
import itertools
import json
import sys
from fractions import Fraction as F


def rank_perm(bids, perm):
    return sorted(range(len(bids)), key=lambda i: (-bids[i], perm[i]))


def util_perm(i, bids, v, alpha, perm):
    r = rank_perm(bids, perm)
    s = r.index(i)
    p = bids[r[s + 1]] if s + 1 < len(bids) else F(0)
    return alpha[s] * (v[i] - p)


def check_cce_perm(v, alpha, support, perm):
    n = len(v)
    worst = None
    for i in range(n):
        base = sum(p * util_perm(i, b, v, alpha, perm) for b, p in support)
        bp = sorted({F(0), v[i]} | {b[j] for b, _ in support for j in range(n) if b[j] <= v[i]})
        pts = bp + [(a + c) / 2 for a, c in zip(bp, bp[1:])]
        for x in pts:
            dev = sum(p * util_perm(i, b[:i] + (x,) + b[i + 1:], v, alpha, perm) for b, p in support)
            g = dev - base
            if worst is None or g > worst:
                worst = g
    opt = sum(a * x for a, x in zip(alpha, sorted(v, reverse=True)))
    esw = sum(p * sum(alpha[k] * v[rank_perm(b, perm)[k]] for k in range(n)) for b, p in support)
    return worst, opt, esw


def calibrate():
    # 2-slot published pure NE: v=(1, 1/2), alpha=(1, 1/2), b=(0, 1/2), ratio 5/4
    w2, o2, s2 = check_cce_perm([F(1), F(1, 2)], [F(1), F(1, 2)], [((F(0), F(1, 2)), F(1))], (0, 1))
    assert w2 <= 0 and o2 / s2 == F(5, 4), f"2-slot calibration failed: {w2}, {o2/s2}"
    print(f"CALIBRATION 2-slot pure NE: PASS | ratio = {o2/s2} ({float(o2/s2):.6f}) | max_gain = {w2}")

    # 3-slot published pure NE (arXiv:1201.6429 Thm 4.2): ratio >= 1.259133
    a1, a2 = F(551, 1000), F(471, 1000)
    v1, v2 = 1 - a2, 1 - a2 / a1
    w3, o3, s3 = check_cce_perm([F(1), v1, v2], [F(1), a1, a2], [((F(0), v1, v2), F(1))], (0, 1, 2))
    assert w3 <= 0 and o3 / s3 >= F("1.259133"), f"3-slot calibration failed: {w3}, {float(o3/s3)}"
    print(f"CALIBRATION 3-slot pure NE: PASS | ratio = {o3/s3} ({float(o3/s3):.9f}) >= 1.259133 | max_gain = {w3}")

    # Negative control: non-NE bid vector must fail
    wn, _, _ = check_cce_perm([F(1), F(1, 2)], [F(1), F(1, 2)], [((F(0), F(1, 4)), F(1))], (0, 1))
    assert wn > 0, "Negative control failed to reject non-NE"
    print(f"CALIBRATION negative control: PASS (rejected with max_gain = {wn})")


def main():
    calibrate()
    path = sys.argv[1] if len(sys.argv) > 1 else "instance.json"
    with open(path) as f:
        d = json.load(f)
    v = [F(x) for x in d["v"]]
    alpha = [F(x) for x in d["alpha"]]
    n = len(v)
    support = [(tuple(F(x) for x in s["bids"]), F(s["prob"])) for s in d["support"]]

    assert len(alpha) == n
    assert all(x >= 0 for x in v)
    assert all(alpha[k] >= alpha[k + 1] >= 0 for k in range(n - 1))
    assert sum(p for _, p in support) == 1 and all(p > 0 for _, p in support)
    assert all(0 <= b[i] <= v[i] for b, _ in support for i in range(n))
    tie_free = all(len(set(b)) == n for b, _ in support)
    assert tie_free, "Support contains tied bids"

    perms = list(itertools.permutations(range(n)))
    worst_all = None
    opt0, esw0 = None, None
    for perm in perms:
        w, opt, esw = check_cce_perm(v, alpha, support, perm)
        if opt0 is None:
            opt0, esw0 = opt, esw
        else:
            assert opt == opt0 and esw == esw0
        if worst_all is None or w > worst_all:
            worst_all = w
        assert w <= 0, f"CCE violated under perm {perm}: gain = {w}"

    ratio = opt0 / esw0
    bar = F("1.259134")
    assert ratio > bar, f"Ratio {float(ratio)} does not exceed {bar}"
    print(f"INSTANCE: n={n}, support_size={len(support)}, tie_free_support={tie_free}")
    print(f"TIE RULES CHECKED: {len(perms)}/{len(perms)} (all permutations in S_{n})")
    print(f"MAX DEVIATION GAIN (must be <= 0): {worst_all}")
    print(f"OPT = {opt0} ({float(opt0):.10f})")
    print(f"E[SW] = {esw0} ({float(esw0):.10f})")
    print(f"OPT/E[SW] = {ratio} ({float(ratio):.10f})")
    print(f"EXCEEDS 1.259134: {ratio > bar} (margin = +{float(ratio - bar):.10f})")
    print("VERDICT: PASS")


if __name__ == "__main__":
    main()
