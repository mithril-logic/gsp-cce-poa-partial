# Claim

- **target id**: `gsp-pure-nash-poa-conjecture`
- **scope**: partial win `p1` only (NOT the main pure-Nash criterion; no pure-Nash instance above 1.259134 is claimed here).
- **one-sentence claim**: The 6-bidder full-information GSP instance in `instance.json` (sha256 `57a1a7df597456007347437e438e6cdcda1121158fb8c656386aee9c0ae970ae`) has a tie-free, 6-profile rational coarse correlated equilibrium under pointwise per-bidder no-overbidding (`0 <= b_i <= v_i`) that holds under all 720 deterministic priority tie-breaking orders in `S_6` (and all randomized mixtures thereof) with exact welfare ratio `OPT / E[SW] = 323753000000 / 245951793031` (`1.3163270575... > 1.259134`).

## Criterion `p1` (verbatim from bank/targets.json)
> A coarse correlated equilibrium (finite-support distribution over bid profiles, each with b_i <= v_i, rational probabilities) of a full-information GSP instance with OPT/E[SW] > 1.259134. A mixed Nash equilibrium is a special case. The checker verifies the CCE inequality for every bidder against every deviation bid in [0, v_i]; this reduces exactly to finitely many breakpoints at the other bidders' support bids, with each tie side checked. This raises the best lower bound for the GSP mixed and CCE PoA under per-bidder no-overbidding; the upper bound is 2.310.

## Model (Caragiannis et al., JET 2015, arXiv:1201.6429 Section 2)
- Full-information separable-CTR GSP auction: `n = 6` bidders with rational valuations `v = (1, 71/100, 71/100, 71/100, 1/10000, 1/10000000)` and rational CTRs `alpha = (1, 291/1000, 2905/10000, 290/1000, 0, 0)` (4 positive slots with strictly decreasing CTRs, 2 zero-CTR slots).
- Pointwise per-bidder no-overbidding: `0 <= b_i <= v_i` in every profile of the support.
- Slot `s` pays the next-ranked bid per click (`0` for the last slot); utility of bidder `i` in slot `s` is `alpha_s * (v_i - price)`.
- `OPT = sum_s alpha_s * v_{(s)}` (values sorted descending); `E[SW] = E[sum_s alpha_s * v_{rank(b)[s]}]`.
- Support: 6 tie-free profiles with rational probabilities `89/600` (3 profiles) and `37/200` (3 profiles), summing to `1`.

## Status source record
- URL: `https://arxiv.org/abs/1201.6429`
- Saved copy: `abs_1201.6429.html`
- Fetched UTC: `2026-12-25 03:03:40 UTC`
- HTTP status: `200`
- sha256: `bd4ec7ea47ea86d24b49554f177d6ab3198241949746bfc9d3e2fc2352c15665`
- Prior known lower bound under per-bidder pointwise no-overbidding: `1.259134` (3-slot pure NE, Theorem 4.2 of arXiv:1201.6429); CCE upper bound `2.310`.

## Files in this package
- `instance.json` (sha256 `57a1a7df597456007347437e438e6cdcda1121158fb8c656386aee9c0ae970ae`)
- `instance.sha256`
- `verify.py` (standalone Python 3 stdlib exact-Fraction verifier + 2-slot and 3-slot calibration + all 720 permutations in `S_6`)
- `verify_output.txt`
- `indep_verify.py` (independent second stdlib exact-Fraction verifier: all pairwise tie rules + uniform random tie-breaking + dense rational grid)
- `indep_verify_output.txt`
- `abs_1201.6429.html`
- `REPRODUCE.md`

## Credit
- Caragiannis, Kaklamanis, Kanellopoulos, Kyropoulou, Lucier, Paes Leme, and Tardos (JET 2015, arXiv:1201.6429, https://arxiv.org/abs/1201.6429)
- Lucier and Paes Leme (arXiv:1011.3268, https://arxiv.org/abs/1011.3268)
- Paes Leme and Tardos (FOCS 2010)
- Ding, Wu, Qin, and Liu (arXiv:1305.5404, https://arxiv.org/abs/1305.5404)
- Kroll, Schäfer, and Tsikiridis (arXiv:2609.39532, https://arxiv.org/abs/2609.39532; distinct overbidding notions)
