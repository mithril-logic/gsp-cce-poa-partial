"""Construct and verify exact-rational, tie-free, ALL-S_n-tie-rule-valid CCEs for n=4 (4 profiles) and n=6 (6 profiles)."""
import itertools, json
from fractions import Fraction as F

def rank_perm(bids, perm):
    return sorted(range(len(bids)), key=lambda i: (-bids[i], perm[i]))

def util_perm(i, bids, v, alpha, perm):
    r = rank_perm(bids, perm)
    s = r.index(i)
    p = bids[r[s+1]] if s+1 < len(bids) else F(0)
    return alpha[s] * (v[i] - p)

def verify_all_perms(v, alpha, support, check_all_perms=True):
    n = len(v)
    assert all(len(set(b)) == n for b, _ in support), "Support has ties!"
    assert sum(p for _, p in support) == 1 and all(p > 0 for _, p in support)
    assert all(0 <= b[i] <= v[i] for b, _ in support for i in range(n))
    assert all(alpha[k] >= alpha[k+1] >= 0 for k in range(n-1))

    # For n=4 check all 24 perms; for n=6 check all 720 perms!
    perms = list(itertools.permutations(range(n))) if check_all_perms else [tuple(range(n)), tuple(reversed(range(n)))]
    # Precompute base utilities (tie-free so independent of perm!)
    p0 = tuple(range(n))
    base_u = [sum(p * util_perm(i, b, v, alpha, p0) for b, p in support) for i in range(n)]
    # Precompute breakpoints per bidder
    pts_by_i = []
    for i in range(n):
        bp = sorted({F(0), v[i]} | {b[j] for b, _ in support for j in range(n) if b[j] <= v[i]})
        pts_by_i.append(bp + [(a + c)/2 for a, c in zip(bp, bp[1:])])

    # Note: for a fixed bidder i and bid x, perm only matters via which j!=i with b[j]==x beat i.
    # Checking all 2^(|tying_j|) subsets of tying_j is EXACT and covers ALL n! perms (and more!) much faster!
    worst_gain = F(-10**9)
    worst_info = None
    for i in range(n):
        others = [j for j in range(n) if j != i]
        for x in pts_by_i[i]:
            tying_j = sorted({j for b, _ in support for j in others if b[j] == x})
            for mask in range(1 << len(tying_j)):
                beats_i = {tying_j[k] for k in range(len(tying_j)) if (mask >> k) & 1}
                # Build a perm where beats_i < i < otherseats_i
                perm = [0] * n
                rank_val = 0
                for j in beats_i:
                    perm[j] = rank_val; rank_val += 1
                perm[i] = rank_val; rank_val += 1
                for j in others:
                    if j not in beats_i:
                        perm[j] = rank_val; rank_val += 1
                dev_u = sum(p * util_perm(i, b[:i] + (x,) + b[i+1:], v, alpha, perm) for b, p in support)
                g = dev_u - base_u[i]
                if g > worst_gain:
                    worst_gain = g
                    worst_info = (i, x, sorted(beats_i))

    opt = sum(a * x for a, x in zip(alpha, sorted(v, reverse=True)))
    esw = sum(p * sum(alpha[k] * v[rank_perm(b, p0)[k]] for k in range(n)) for b, p in support)
    return {
        "n": n,
        "support_size": len(support),
        "is_cce_all_perms": worst_gain <= 0,
        "worst_gain": worst_gain,
        "worst_info": worst_info,
        "ratio": opt / esw,
        "ratio_float": float(opt / esw),
    }

# --- Construct clean n=4 (4 profiles, ALL 24 tie rules!) ---
# Parameters around a=3/8, v=5/8, q=11/40, p=9/40, b0=7/25, eps=1/1000
v4 = [F(1), F(5, 8), F(5, 8), F(1, 1000)]
a1 = F(376, 1000) # slightly above 1 - 5/8 = 3/8 = 0.375 so bidder 0 has strict slack!
a2 = F(375, 1000) # a1*(1 - eps) = 0.375624 > 0.375 so bidder 0 prefers slot 1 over slot 2!
alpha4 = [F(1), a1, a2, F(0)]
b0 = F(284, 1000) # 71/250
eps = F(1, 1000)
q = F(11, 40)
p = F(1, 2) - q   # 9/40
sup4 = [
    ((b0, F(0), F(5, 8), eps), p),
    ((b0, eps, F(5, 8), F(0)), q),
    ((b0, F(5, 8), F(0), eps), p),
    ((b0, F(5, 8), eps, F(0)), q),
]
res4 = verify_all_perms(v4, alpha4, sup4)
print("=== n=4 (4 profiles) ===")
print(res4)

# Also check strictly positive slack on ALL non-identity deviations for n=4!
# Now construct clean n=6 (6 profiles, ALL 720 tie rules!)
# From analytic table: m=3 (n=6): a ~ 0.2894, v ~ 0.7106, b0 ~ 0.3198, q_eff ~ 0.3666 => q = q_eff/2 ~ 0.1833, p = 1/3 - q ~ 0.1500
v6_val = F(71, 100)
eps1 = F(1, 1000)
eps2 = F(2, 1000)
eps3 = F(3, 1000)
v6 = [F(1), v6_val, v6_val, v6_val, eps3, eps2]
a1_6 = F(292, 1000) # > (1 - 0.71)/(1 - 0.003) = 0.29087
a2_6 = F(291, 1000) # < a1_6*(1 - 0.003) = 0.29112
a3_6 = F(290, 1000) # < a2_6
alpha6 = [F(1), a1_6, a2_6, a3_6, F(0), F(0)]
b0_6 = F(32, 100)
q6 = F(37, 200)     # 0.185 => q_eff = 2*q6 = 0.370 (> 0.3666)
p6 = F(1, 3) - q6   # 89/600 ~ 0.14833
# 6 tie-free profiles:
# For winner w in {1, 2, 3}, let others be o1, o2:
#   Profile A (prob p6): winner bids v6_val, b0 bids b0_6, bidder 4 bids eps3, bidder 5 bids eps2, o1 bids eps1, o2 bids 0
#   Profile B (prob q6): winner bids v6_val, b0 bids b0_6, o1 bids eps3, o2 bids eps2, bidder 4 bids eps1, bidder 5 bids 0
# Wait: in Profile B, o1 gets slot 2 (a2_6) paying eps2, o2 gets slot 3 (a3_6) paying eps1!
# To keep o1 and o2 symmetric across the 3 winners, assign (o1, o2) cyclically: (2,3), (3,1), (1,2)!
sup6 = []
for w, o1, o2 in [(1, 2, 3), (2, 3, 1), (3, 1, 2)]:
    # Profile A (prob p6): bidders 4,5 take slots 2,3; o1,o2 take slots 4,5 (CTR 0)
    bA = [None] * 6
    bA[0] = b0_6; bA[w] = v6_val; bA[4] = eps3; bA[5] = eps2; bA[o1] = eps1; bA[o2] = F(0)
    sup6.append((tuple(bA), p6))
    # Profile B (prob q6): o1,o2 take slots 2,3; bidders 4,5 take slots 4,5 (CTR 0)
    bB = [None] * 6
    bB[0] = b0_6; bB[w] = v6_val; bB[o1] = eps3; bB[o2] = eps2; bB[4] = eps1; bB[5] = F(0)
    sup6.append((tuple(bB), q6))

res6 = verify_all_perms(v6, alpha6, sup6)
print("\n=== n=6 (6 profiles) ===")
print(res6)
