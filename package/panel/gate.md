# Honesty gate: gsp-pure-nash-poa-conjecture (partial win p1)

- Gate time (UTC): 2026-12-25 03:29 UTC
- Run: runs/2026-12-25-0301

## Panel files
- panel/reproduce.md: present; `context: subagent`; last line `pass: true`; no absolute paths; no never-publish terms.
- panel/novelty.md: present; `context: subagent`; last line `pass: true`; no absolute paths; no never-publish terms. Primary status source https://arxiv.org/abs/1201.6429 fetched once at 2026-12-25 03:21:49 UTC, HTTP 200, sha256 bd4ec7ea47ea86d24b49554f177d6ab3198241949746bfc9d3e2fc2352c15665 (same as the scout copy). Less than 6 hours old, so no gate re-fetch was required.
- panel/criterion.md: present; `context: subagent`; last line `pass: true`; no absolute paths; no never-publish terms.

## Honesty checks
- No hedging panelist: all three end with `pass: true`. NOVELTY records two limitations (Semantic Scholar HTTP 429, covered through arXiv, web search, Zenodo and GitHub; absence from search results is not proof of absence). These are stated limits of coverage, not hedges on the verdict, and the prior-work record already quotes arXiv:2609.39532 saying the best known lower bound under pointwise no-overbidding is 1.259.
- No reproduction mismatch: REPRODUCE wrote its own exact-Fraction checker, matched the object sha256 57a1a7df597456007347437e438e6cdcda1121158fb8c656386aee9c0ae970ae, passed both calibrations and the negative control, and found 0 violations over all 720 priority orders (46080 checks), uniform random tie-breaking, and 192 global pairwise rules. The 3-slot calibration fraction differs from the author's only because of a nearby parameter choice; both are pure NE with ratio >= 1.259133.
- Value strictly better than the live comparison: 323753000000/245951793031 = 1.31632705747... > 1.259134, the prior pointwise lower bound (3-slot pure NE). The larger ~2.310 bound of arXiv:2609.39532 uses aggregate in-expectation no-overbidding and is a different model. PR #821 is a pure-NE upper bound (p2).
- Criterion read literally: CRITERION judged partial win p1 (finite-support rational CCE, pointwise b_i <= v_i, OPT/E[SW] > 1.259134, breakpoints and tie sides checked). Zero-CTR tail slots are allowed by alpha_1 >= ... >= alpha_n >= 0. Not the main pure-Nash criterion.
- Scope no wider than reproduced: the confirmed scope is limited to fixed priority tie-breaking orders in S_6 and uniform random tie-breaking.
- No sample presented as complete: the breakpoint reduction is exact and all 720 orders were enumerated.
- Null model: not required (PREREG: exact rational certificate, not a statistical search).

## Tie-breaking scope caveat (recorded by REPRODUCE and CRITERION)
If the tie resolution were chosen adversarially and independently in each support profile, bidders 1, 2 and 3 would each gain 36741175003219/600000000000000 by deviating to 317/1000. Both skeptics judge that such a profile-dependent resolution is not a tie-breaking rule of the game, that every fixed deterministic priority order and uniform random tie-breaking satisfy the inequalities, and that p1's requirement that each tie side be checked is met by enumerating all priority orders. The caveat does not defeat partial win p1, but the confirmed scope is limited to fixed deterministic priority rules and uniform random tie-breaking, and does not extend to profile-dependent tie resolution. The preregistered robustness goal of deviator-favourable tie-breaking is therefore not met in the profile-dependent sense; this is recorded, not claimed.

## Decision
All three fresh-context skeptics passed. Status is the partial win p1 only, not the main pure-Nash criterion.

status: CONFIRMED_PARTIAL
confirmed_scope: The six-profile rational distribution in claim/instance.json is a coarse correlated equilibrium, under pointwise no-overbidding and under every fixed priority tie-breaking order in S_6 and uniform random tie-breaking, of the 6-bidder full-information GSP instance with values (1, 71/100, 71/100, 71/100, 1/10000, 1/10000000) and CTRs (1, 291/1000, 581/2000, 29/100, 0, 0), with exact welfare ratio 323753000000/245951793031 > 1.259134, which meets partial win p1.
