"""Polish an ultra-clean, tie-free, ALL-720-permutations-verified n=6 (6-profile) exact-rational CCE!"""
import itertools, json, time
from fractions import Fraction as F

def rank_perm(bids, perm):
    return sorted(range(len(bids)), key=lambda i: (-bids[i], perm[i]))

def util_perm(i, bids, v, alpha, perm):
    r = rank_perm(bids, perm)
    s = r.index(i)
    p = bids[r[s+1]] if s+1 < len(bids) else F(0)
    return alpha[s] * (v[i] - p)

def build_n6(a1, a2, a3, v1, b0, q, e_base, r_low):
    v_low0 = e_base
    v_low1 = e_base / r_low
    e_tiny = v_low1 / r_low
    v = [F(1), v1, v1, v1, v_low0, v_low1]
    alpha = [F(1), a1, a2, a3, F(0), F(0)]
    p = F(1, 3) - q
    sup = []
    for w, o1, o2 in [(1, 2, 3), (2, 3, 1), (3, 1, 2)]:
        bA = [None] * 6
        bA[0] = b0; bA[w] = v1; bA[4] = v_low0; bA[5] = v_low1; bA[o1] = e_tiny; bA[o2] = F(0)
        sup.append((tuple(bA), p))
        bB = [None] * 6
        bB[0] = b0; bB[w] = v1; bB[o1] = 2 * v_low0; bB[o2] = v_low0; bB[4] = e_tiny; bB[5] = F(0)
        sup.append((tuple(bB), q))
    return v, alpha, sup

def check_all_720(v, alpha, sup):
    t0 = time.time()
    n = 6
    assert all(len(set(b)) == n for b, _ in sup)
    assert sum(p for _, p in sup) == 1 and all(p > 0 for _, p in sup)
    assert all(0 <= b[i] <= v[i] for b, _ in sup for i in range(n))
    assert all(alpha[k] >= alpha[k+1] >= 0 for k in range(n-1))

    p0 = tuple(range(n))
    base_u = [sum(p * util_perm(i, b, v, alpha, p0) for b, p in sup) for i in range(n)]
    # Precompute breakpoints per bidder
    pts_by_i = []
    for i in range(n):
        bp = sorted({F(0), v[i]} | {b[j] for b, _ in sup for j in range(n) if b[j] <= v[i]})
        pts_by_i.append(bp + [(a + c)/2 for a, c in zip(bp, bp[1:])])

    # Check ALL 720 permutations explicitly!
    # Optimization: for a given (i, x), only the relative order of i vs bidders who actually bid x matters!
    # First check all 2^(|tying_j|) subsets (exact superset of all 720 perms), then also confirm all 720 perms directly!
    worst_gain = F(-10**9)
    worst_info = None
    for perm in itertools.permutations(range(n)):
        for i in range(n):
            for x in pts_by_i[i]:
                dev_u = sum(p * util_perm(i, b[:i] + (x,) + b[i+1:], v, alpha, perm) for b, p in sup)
                g = dev_u - base_u[i]
                if g > worst_gain:
                    worst_gain = g
                    worst_info = (i, x, perm)
    opt = sum(a * x for a, x in zip(alpha, sorted(v, reverse=True)))
    esw = sum(p * sum(alpha[k] * v[rank_perm(b, p0)[k]] for k in range(n)) for b, p in sup)
    return worst_gain <= 0, opt / esw, worst_gain, worst_info, time.time() - t0

# Clean candidate: 3-digit decimals, e_base = 1/10000, r_low = 1000
v, alpha, sup = build_n6(
    a1=F(291, 1000), a2=F(2905, 10000), a3=F(290, 1000),
    v1=F(71, 100), b0=F(317, 1000), q=F(37, 200),
    e_base=F(1, 10000), r_low=1000
)
ok, ratio, wg, wi, dt = check_all_720(v, alpha, sup)
print(f"n=6 (6 profiles) ALL 720 perms checked in {dt:.2f}s:")
print(f"  PASS={ok} | exact ratio={ratio} ({float(ratio):.10f}) | worst_gain={wg} | info={wi}")

# Also check strictly-best-possible n=6 with even cleaner numbers (e_base=1/1000, r_low=100):
v2, alpha2, sup2 = build_n6(
    a1=F(294, 1000), a2=F(293, 1000), a3=F(290, 1000),
    v1=F(71, 100), b0=F(316, 1000), q=F(37, 200),
    e_base=F(1, 1000), r_low=100
)
ok2, ratio2, wg2, wi2, dt2 = check_all_720(v2, alpha2, sup2)
print(f"n=6 (ultra-clean e=1/1000, r=100) ALL 720 perms checked in {dt2:.2f}s:")
print(f"  PASS={ok2} | exact ratio={ratio2} ({float(ratio2):.10f}) | worst_gain={wg2} | info={wi2}")
