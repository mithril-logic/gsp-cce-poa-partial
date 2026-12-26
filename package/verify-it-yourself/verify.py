#!/usr/bin/env python3
"""Standalone checker for the GSP coarse-correlated-equilibrium partial win p1.

Python 3 standard library only. Run from the package folder:
    sh verify-it-yourself/run_checks.sh

1. Pins the SHA-256 of object/instance.json.
2. Re-derives, from the definition (Caragiannis et al., arXiv:1201.6429, Section 2),
   that the distribution is a valid instance with pointwise no-overbidding, a tie-free
   support and rational probabilities summing to 1; that the CCE inequality holds for
   every bidder, every breakpoint and midpoint deviation, under every one of the 720
   fixed priority tie-breaking orders in S_6 and under uniform random tie-breaking;
   and that OPT/E[SW] equals 323753000000/245951793031 and exceeds 1.259134.
Prints PASS as its last line on success, FAIL on any failure.
"""
import hashlib
import itertools
import json
import os
import sys
from fractions import Fraction as F

EXPECTED_SHA256 = "57a1a7df597456007347437e438e6cdcda1121158fb8c656386aee9c0ae970ae"
EXPECTED_RATIO = F(323753000000, 245951793031)
BAR = F(1259134, 1000000)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OBJ = os.path.join(ROOT, "object", "instance.json")


class Fail(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise Fail(msg)


def ranking(bids, perm):
    # higher bid first; equal bids: smaller priority index ranks higher
    return sorted(range(len(bids)), key=lambda i: (-bids[i], perm[i]))


def utility(i, bids, v, alpha, perm):
    r = ranking(bids, perm)
    s = r.index(i)
    price = bids[r[s + 1]] if s + 1 < len(bids) else F(0)
    return alpha[s] * (v[i] - price)


def social(bids, v, alpha, perm):
    r = ranking(bids, perm)
    return sum(alpha[s] * v[r[s]] for s in range(len(v)))


def candidates(i, v, support):
    n = len(v)
    bp = sorted({F(0), v[i]} | {b[j] for b, _ in support for j in range(n) if b[j] <= v[i]})
    return bp + [(a + c) / 2 for a, c in zip(bp, bp[1:])]


def check():
    print("GSP CCE partial win p1: standalone verification")
    need(os.path.isfile(OBJ), "object/instance.json missing")
    with open(OBJ, "rb") as fh:
        raw = fh.read()
    digest = hashlib.sha256(raw).hexdigest()
    need(digest == EXPECTED_SHA256, "sha256 of object/instance.json is %s, expected %s" % (digest, EXPECTED_SHA256))
    print("  sha256 object/instance.json  %s  OK" % digest)

    d = json.loads(raw.decode("utf-8"))
    n = int(d["n"])
    v = [F(x) for x in d["v"]]
    alpha = [F(x) for x in d["alpha"]]
    support = [(tuple(F(x) for x in s["bids"]), F(s["prob"])) for s in d["support"]]
    need(n == 6 and len(v) == n and len(alpha) == n, "expected n = 6")
    need(all(len(b) == n for b, _ in support), "a support profile does not have n bids")
    need(all(x > 0 for x in v), "valuations must be positive")
    need(all(alpha[k] >= alpha[k + 1] >= 0 for k in range(n - 1)), "CTRs must be nonincreasing and nonnegative")
    need(all(p > 0 for _, p in support) and sum(p for _, p in support) == 1, "probabilities must be positive and sum to 1")
    need(all(0 <= b[i] <= v[i] for b, _ in support for i in range(n)), "no-overbidding 0 <= b_i <= v_i violated")
    need(all(len(set(b)) == n for b, _ in support), "support is not tie-free")
    print("  instance valid: n=%d, support size %d, tie-free support, probabilities sum to 1, 0 <= b_i <= v_i" % (n, len(support)))

    perms = list(itertools.permutations(range(n)))
    need(len(perms) == 720, "expected 720 priority orders")
    ident = tuple(range(n))
    opt = sum(a * x for a, x in zip(alpha, sorted(v, reverse=True)))
    esw_vals = set()
    worst_fixed = None
    checks = 0
    # uniform random tie-breaking: exact average over the 720 priority orders
    base_avg = [sum(p * sum(utility(i, b, v, alpha, pm) for pm in perms) for b, p in support) / len(perms) for i in range(n)]
    worst_uniform = None
    for i in range(n):
        for x in candidates(i, v, support):
            dev = sum(p * sum(utility(i, b[:i] + (x,) + b[i + 1:], v, alpha, pm) for pm in perms) for b, p in support) / len(perms)
            g = dev - base_avg[i]
            worst_uniform = g if worst_uniform is None or g > worst_uniform else worst_uniform
    for pm in perms:
        e = sum(p * social(b, v, alpha, pm) for b, p in support)
        esw_vals.add(e)
        for i in range(n):
            base = sum(p * utility(i, b, v, alpha, pm) for b, p in support)
            for x in candidates(i, v, support):
                dev = sum(p * utility(i, b[:i] + (x,) + b[i + 1:], v, alpha, pm) for b, p in support)
                g = dev - base
                checks += 1
                worst_fixed = g if worst_fixed is None or g > worst_fixed else worst_fixed
    need(len(esw_vals) == 1, "E[SW] depends on the tie-breaking order")
    esw = esw_vals.pop()
    need(worst_fixed <= 0, "CCE inequality violated under a fixed priority order: max gain %s" % worst_fixed)
    need(worst_uniform <= 0, "CCE inequality violated under uniform random tie-breaking: max gain %s" % worst_uniform)
    print("  fixed priority orders checked: %d/720; deviation checks %d; max deviation gain %s" % (len(perms), checks, worst_fixed))
    print("  uniform random tie-breaking: max deviation gain %s" % worst_uniform)
    need(esw > 0, "E[SW] must be positive")
    ratio = opt / esw
    print("  OPT = %s" % opt)
    print("  E[SW] = %s" % esw)
    print("  OPT/E[SW] = %s" % ratio)
    need(ratio == EXPECTED_RATIO, "ratio %s differs from the claimed %s" % (ratio, EXPECTED_RATIO))
    need(ratio > BAR, "ratio does not exceed 1.259134")
    print("  ratio equals 323753000000/245951793031 and exceeds 1.259134: True")
    print("  partial win p1 (CCE under fixed priority orders and uniform random tie-breaking, ratio > 1.259134): met")
    print("PASS")


def main():
    try:
        check()
    except Fail as e:
        print("  FAILED: %s" % e)
        print("FAIL")
        return 1
    except Exception as e:  # malformed object, parse errors, etc.
        print("  FAILED: %s: %s" % (type(e).__name__, e))
        print("FAIL")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
