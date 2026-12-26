# Status source snapshot

- **Primary URL**: `https://arxiv.org/abs/1201.6429`
- **UTC fetch time**: `2026-12-25T03:21:49Z` (panel novelty fetch, HTTP 200); scout fetch `2026-12-25T03:03:40Z`; re-read while packaging `2026-12-25T03:28:48Z`
- **HTTP status**: `200`
- **Selected headers** (packaging re-read): `content-type: text/html; charset=utf-8`, `content-length: 44795`, `last-modified: Mon, 24 Aug 2026 20:28:52 GMT`
- **SHA-256 of page body**: `bd4ec7ea47ea86d24b49554f177d6ab3198241949746bfc9d3e2fc2352c15665` (identical at the scout fetch and the packaging re-read)
- **Extracted statement**: full-information pure Nash PoA upper bound `1.282`, "nearly matching a lower bound of 1.259 for the case of three advertisers". The 3-slot pure NE lower bound is `>= 1.259133`, with 3-slot supremum `1.259134`. For mixed Nash and coarse correlated equilibria the paper gives the upper bound `2.310` and no mixed/CCE lower bound above the pure example.
- **Comparison value used**: `1.259134`, the prior lower bound for the mixed and CCE PoA under per-bidder pointwise no-overbidding named by partial win p1.
- **Prior art compared against**: arXiv:2609.39532 reaches about `2.310` for CCE, but under aggregate in-expectation no-overbidding with pointwise overbidding, a different model. V3R1T4S PR #821 is a pure-NE upper bound for n = 4 (p2), not a CCE lower bound.
