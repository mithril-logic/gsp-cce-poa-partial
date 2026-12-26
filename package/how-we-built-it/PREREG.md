# Preregistration (2026-12-25 03:04:42 UTC)

Target: gsp-pure-nash-poa-conjecture (partial win p1)
Success rule (frozen before attack):
1. Calibration PASS: standalone exact-rational checker reproduces the published 2-slot pure NE (v=(1, 1/2), alpha=(1, 1/2), b=(0, 1/2), OPT/SW = 5/4) and the published 3-slot pure NE from arXiv:1201.6429 Theorem 4.2 (OPT/SW >= 1.259133, exact NE verified).
2. Exact CCE verification PASS: an explicit finite-support rational probability distribution over bid profiles with 0 <= b_i <= v_i for all i and all support profiles, probabilities >= 0 summing to 1, rational v_i >= 0 and rational alpha_1 >= ... >= alpha_n >= 0, verified in exact rational arithmetic (Python `fractions.Fraction`) to satisfy E[u_i(x, b_{-i})] <= E[u_i(b)] for every bidder i and every deviation x in [0, v_i] (checked at all support-bid breakpoints, 0, v_i, and all midpoints).
3. Tie-rule robustness goal: no tied bids inside any support profile, and CCE holds under BOTH standard deterministic tie rules (lower-index first, higher-index first) AND under deviator-favorable tie-breaking (which implies EVERY tie rule).
4. Quantitative bar: exact OPT/E[SW] strictly greater than 1.259134 (and aiming to strictly improve on the prior unpanelled 1.2999 while eliminating the 1e-6 dummy bidder and tiny slack).
null_test: not needed because this is an exact rational algebraic equilibrium certificate verified exhaustively over all breakpoints and tie-breaking orders, not a statistical search.
