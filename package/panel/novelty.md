# Novelty review (skeptic panel)

context: subagent

Role: novelty skeptic. Default stance was `pass: false`; the verdict below follows the checks recorded here.

## Claim under review

From `claim/CLAIM.md` and `claim/instance.json`:

- Target `gsp-pure-nash-poa-conjecture`, partial win `p1` only (a coarse correlated equilibrium statement, not the pure-Nash criterion).
- Object: a 6-bidder full-information separable-CTR GSP instance, `v = (1, 71/100, 71/100, 71/100, 1/10000, 1/10000000)`, `alpha = (1, 291/1000, 581/2000, 29/100, 0, 0)`, with a tie-free support of 6 bid profiles with rational probabilities (3 x `89/600`, 3 x `37/200`).
- Model restriction: pointwise per-bidder no-overbidding, `0 <= b_i <= v_i` in every profile of the support.
- Claimed exact ratio: `OPT / E[SW] = 323753000000 / 245951793031 = 1.3163270575...`, asserted to exceed the prior per-bidder pointwise lower bound `1.259134`.
- `claim/instance.json` sha256 as recorded in `claim/instance.sha256`: `57a1a7df597456007347437e438e6cdcda1121158fb8c656386aee9c0ae970ae`.

Novelty question: does any published paper, preprint, repository, Zenodo deposit, or V3R1T4S pull request already establish a full-information separable-CTR GSP CCE or mixed-NE PoA lower bound under per-bidder pointwise no-overbidding that equals or exceeds `1.3163270575` (`323753000000/245951793031`), or is the object a trivial edit of a published object?

## Primary status source (fetched once)

- URL: `https://arxiv.org/abs/1201.6429`
- Command time: `2026-12-25 03:21:49 UTC` (before and after the single request)
- Result: `HTTP 200`, final URL `https://arxiv.org/abs/1201.6429`
- sha256 of fetched page: `bd4ec7ea47ea86d24b49554f177d6ab3198241949746bfc9d3e2fc2352c15665` (matches the sha256 recorded in `claim/CLAIM.md`)
- Page content: "Bounding the inefficiency of outcomes in generalized second price auctions", Caragiannis, Kaklamanis, Kanellopoulos, Kyropoulou, Lucier, Paes Leme, Tardos. Submission history: v1 31 Jan 2012, v2 25 Apr 2014. Abstract: full-information pure Nash PoA upper bound `1.282`, "nearly matching a lower bound of 1.259 for the case of three advertisers".
- Full text (arXiv HTML v2) checked for the relevant statements:
  - The `1.259` lower bound is the 3-slot pure NE example in Appendix B: `v = (1, 0.5296, 0.14583)`, `alpha = (1, 0.55071, 0.4704)`, pure profile `b = (0, 0.5296, 0.14583)`, ratio `>= 1.259133`; the 3-slot supremum is `1.259134`.
  - For mixed Nash and coarse correlated equilibria the paper gives the upper bound `2.310`. It gives no mixed/CCE lower bound above the pure `1.259` example.
  - Section 2.3 treats no-overbidding as avoidance of the dominated strategy `b_i > v_i`, i.e. the per-bidder pointwise restriction.

## Searches performed

### arXiv (API, sorted by last update)
- `"generalized second price" AND "price of anarchy"` and the hyphenated variant: 12 results. Updated within the last 24 months: `2609.39532` (v2, 10 Nov 2026) and `2602.21966` (Feb 2026). Older: `2311.10679`, `2310.03105`, `2206.02948`, `2103.06177`, `1804.09649`, `1511.07397`, `1305.5404`, `1205.2740`, `1201.6429`, `1011.3268`.
- `GSP AND "coarse correlated"`: only `1011.3268`.
- `"second price" AND "coarse correlated equilibria" AND auction`: only `2609.39532`.
- `"generalized second price"` (all fields, 61 entries), filtered to updates on or after 2024-12-25: `2609.39532`, `2611.04475`, `2611.00543`, `2610.39426`, `2610.29310`, `2601.09541`, `2608.00334`, `2602.21966`, `2205.08674` (v6), `2412.10798`.
- `"second price" AND "position auction"`, same window: `2609.39532`, `2602.20429`, `2609.27285`, `2601.09541`.
- Abstracts of the recent non-Kroll hits were read: `2602.21966`, `2610.29310`, `2611.04475`, `2611.00543` are autobidding (budget/ROI value-maximizer) equilibrium existence or complexity results; `2608.00334` is about pure equilibria in the generalized first-price auction; `2601.09541` is an auction-design revenue paper. None states a full-information, quasi-linear, pointwise no-overbidding GSP CCE or mixed-NE welfare lower bound.

### Web / Scholar-style search
Queries on GSP mixed/CCE PoA lower bounds, conservative bidding, and no-overbidding returned the classical sources (`1201.6429`, `1011.3268`, `1305.5404`, Paes Leme-Tardos FOCS 2010), `2609.39532`, `2310.03105` (value maximizers), `2206.02948`, and `1601.07702` (single-item auctions). No source reported a pointwise no-overbidding mixed/CCE lower bound above `1.259134`.

### Zenodo (API)
- `"generalized second price"` (8 hits), `"generalized second-price"` (9 hits), `"GSP auction"` (1 hit), `"price of anarchy" "second price"`, `"price of anarchy" GSP`, `"coarse correlated" auction`.
- Only auction-theory deposit of possible relevance: Zenodo `10.5281/zenodo.25514761` (22 Dec 2026), "Exact-Rational Auditing of Position Auctions ... Across VCG, GSP, and GFP". The PDF (18 pages) was downloaded and searched: it is an in-silico audit of envy-free equilibria, revenue, and budget caps, and it explicitly says its sample minima are not a theoretical Price of Anarchy. No CCE/mixed-NE lower bound.
- Other hits were unrelated (trade-preference "GSP+", materials "GSP", routing PoA, generic auction software).

### GitHub (repositories, code search, releases)
- Repository search "generalized second price": simulation/teaching repos only.
- Code search: `gsp coarse correlated`, `"coarse correlated equilibrium" GSP`, `no-overbidding GSP price of anarchy`, `245951793031`, `"1.3163270575"` returned no relevant hits; `1.259134` returned only unrelated numeric data; `gsp-pure-nash-poa-conjecture` returned the upstream target description and a prompt file, not a result.
- Releases / release assets: the upstream V3R1T4S repository has 0 releases and 0 tags. Auction-related repositories found had no releases or releases with 0 assets (one ad-click simulator, 3 releases, 0 assets).

### Local trophy case and known-knowns
- `TROPHY_CASE.md`: 0 lines matching GSP / second-price.
- `known-knowns/`: no GSP directory in the local pinned copy.

### V3R1T4S pull requests (upstream repository, open and closed; 1508 PRs listed)
- Title/body matches for GSP: PR #669 (closed bank proposal for the target), PR #821 (open, p2), PR #820 (unrelated Shapley network design, matched only on search).
- PR #821: certifies that the 4-bidder pure Nash PoA is `<= 1.259134` across all 24 rankings in `S_4`. This is a pure-NE upper bound (p2). It is not a CCE or mixed-NE lower bound and does not reach `1.3163270575`.
- PR #669: proposes the pure-equilibrium target and records `1.259134` as the comparison bar; it notes that `2609.39532` uses weaker aggregate no-overbidding.
- No PR title mentions a GSP CCE or mixed-NE lower bound. Newest PR at check time: #1570 (24 Dec 2026).

## Distinctions checked

1. `arXiv:2609.39532` (Kroll, Schafer, Tsikiridis; v1 30 Sep 2026, v2 10 Nov 2026), Theorem C.3: under NOB, the CCE PoA of budget-free GSP is at least `1/(1 - W_0(1)) ≈ 2.310`. This is larger than `1.3163270575`, but it is a different object:
   - Definition 2.4 imposes NOB "in expectation for each bidder separately" and says it "need not hold for every realized action profile".
   - Appendix B.3 contrasts NOB as a strategy refinement (action space restricted, the pointwise `b_i <= v_i` model) with NOB as an equilibrium refinement (their choice).
   - In the C.3 construction the distinguished regular bidder bids `V = 1 + r e^{-s}(1+delta) > 1`, while regular bidders have value 1 per click; the text says her value "falls short of her willingness to pay". So the construction uses pointwise overbidding, balanced in expectation.
   - Therefore `2.310` does not establish a lower bound under per-bidder pointwise no-overbidding, and it does not pre-empt this claim.
2. PR #821 is a pure-NE upper bound for n = 4 (p2), not a lower bound for CCE or mixed NE.
3. The classical `1.259133` / `1.259134` pure-NE lower bound is below `1.3163270575`. Since every pure NE is a CCE, it is the relevant prior pointwise lower bound, and the claimed ratio exceeds it by `0.0571930575` (from the claim verifier output, re-run below).
4. Trivial-edit check: the published 3-slot example has 3 bidders, valuations `(1, 0.5296, 0.14583)`, CTRs `(1, 0.55071, 0.4704)` and a single pure profile. The claimed object has 6 bidders, three equal valuations `71/100`, two near-zero bidders, four positive CTRs with two zero-CTR slots, and a 6-profile correlated support. It is not a rescaling, padding, or re-labelling of the published example, and its ratio is different.

## Reproduction sanity check (not a novelty criterion, recorded for context)

Run on copies of the claim files: `sha256sum -c` OK; `verify.py` reports all 720 tie-breaking permutations pass with max deviation gain 0 and `OPT/E[SW] = 323753000000/245951793031 (1.3163270575)`, `VERDICT: PASS`; `indep_verify.py` reports `INDEP VERDICT: PASS`. Correctness is for the other panel roles; it is noted only to confirm the object is the one described.

## Limitations

- Semantic Scholar citation lookup for `1201.6429` returned HTTP 429, so forward citations were covered through arXiv, web search, Zenodo, and GitHub instead.
- Absence from search results is not proof of absence; the conclusion is that no matching prior object was found in the sources listed.

## Conclusion

No published paper, preprint, repository, release asset, Zenodo deposit, or V3R1T4S pull request found establishes a full-information separable-CTR GSP CCE or mixed-NE PoA lower bound under per-bidder pointwise no-overbidding at or above `1.3163270575`. The `≈ 2.310` lower bound in `arXiv:2609.39532` uses aggregate in-expectation no-overbidding with pointwise overbidding, and PR #821 is a pure-NE upper bound. The claimed object is not a trivial edit of the published 3-slot pure-NE example. Novelty for partial win `p1` is confirmed.

pass: true
