"""Analytic family of clean, tie-free, ALL-S_n-tie-rule-valid GSP CCEs!

Part 1: Exact n=4 4-profile family:
  v = (1, v1, v1, eps), alpha = (1, a1, a2, 0) with 1 > a1 > a2 > 0.
  4 profiles:
    (b0, 0, v1, eps) prob p
    (b0, eps, v1, 0) prob q
    (b0, v1, 0, eps) prob p
    (b0, v1, eps, 0) prob q
  with 2p + 2q = 1.

Part 2: General n = 1 + m + k family!
  1 bidder of value 1 (bids b0),
  m symmetric bidders of value v (one bids v, others bid 0 or eps_j),
  k low-value bidders of value eps_1 < eps_2 < ... < eps_k (pushing m-1-r of the v-bidders into 0-CTR slots!).
  Wait: for m >= 3, let's compute the exact CCE conditions for a 1-winner-of-m symmetric scheme:
    In each profile, 1 of the m v-bidders bids v (slot 0, pays b0, util v - b0).
    Bidder 0 bids b0 (slot 1, pays max(eps), util a1*(1 - eps)).
    Among the remaining m-1 v-bidders, in fraction q_eff of profiles each gets a CTR-a slot (paying ~0),
    and in the rest gets a CTR-0 slot!
  Let's check the 3 CCE inequalities for a v-bidder (as eps -> 0, a1=...=a_m=a, a_{m+1}=...=0):
    u_v = (1/m)*(v - b0) + q_eff * a * v   (where 0 <= q_eff <= (m-1)/m)
    (A) Dev to v (ties with the winning v-bidder with prob (m-1)/m -> loses tie to slot 1 paying b0):
        u_dev(v) = (1/m)*(v - b0) + ((m-1)/m) * a * (v - b0)
        Needs: q_eff * a * v >= ((m-1)/m) * a * (v - b0)
        <=>  v - b0 <= (m / (m-1)) * q_eff * v
    (C) Dev to eps+ (slot 1 when winning v-bidder was self [prob 1/m], slot 2 otherwise [prob (m-1)/m], pays ~0):
        u_dev(eps+) = (1/m)*a*v + ((m-1)/m)*a*v = a * v!
        Needs: (1/m)*(v - b0) + q_eff * a * v >= a * v
        <=>  (1/m)*(v - b0) >= (1 - q_eff) * a * v
    Combine (A) and (C) using max(v - b0) = (m/(m-1))*q_eff*v:
        (1/(m-1)) * q_eff >= (1 - q_eff) * a
        <=>  q_eff * (1/(m-1) + a) >= a
        <=>  q_eff >= a * (m-1) / (1 + a*(m-1)) !!
    Check: for m = 2: q_eff >= a / (1 + a) (matches our n=4 formula!).
    Now compute OPT and E[SW] as a function of (m, a) with v = 1 - a:
      OPT = 1 + m * a * (1 - a)
      E[SW] = (1 - a) + a + m * q_eff * a * (1 - a) = 1 + m * q_eff * a * (1 - a) !!
    Wait: check if q_eff <= (m-1)/m:
      a*(m-1)/(1 + a*(m-1)) <= (m-1)/m  <=>  m*a <= 1 + a*(m-1)  <=>  a <= 1 (ALWAYS TRUE!!)
    SO THIS WORKS FOR EVERY m >= 2 AND EVERY a in (0, 1)!!
"""
import math

print("=== General m-bidder analytic CCE PoA ceiling (n = 2m, 1+m+(m-1) bidders) ===")
for m in [2, 3, 4, 5, 6, 8, 10, 20, 100]:
    best = (0.0, 0.0, 0.0)
    for k in range(1, 10000):
        a = k / 10000.0
        v = 1.0 - a
        q_eff = a * (m - 1) / (1.0 + a * (m - 1))
        opt = 1.0 + m * a * v
        esw = 1.0 + m * q_eff * a * v
        r = opt / esw
        if r > best[0]:
            best = (r, a, q_eff)
    r, a, q_eff = best
    # Also compute required b0 = v * (1 - (m/(m-1))*q_eff)
    v = 1.0 - a
    b0 = v * (1.0 - (m / (m - 1)) * q_eff)
    print(f"m={m:3d} (n={2*m:3d}): max OPT/E[SW] = {r:.6f} | a={a:.4f}, v={v:.4f}, b0={b0:.4f}, q_eff={q_eff:.4f} (frac of non-win={(q_eff/((m-1)/m)):.4f})")
