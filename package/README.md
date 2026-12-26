# GSP coarse correlated equilibrium: partial win p1 (OPT/E[SW] = 323753000000/245951793031)

## What
The six-profile rational distribution in claim/instance.json is a coarse correlated equilibrium, under pointwise no-overbidding and under every fixed priority tie-breaking order in S_6 and uniform random tie-breaking, of the 6-bidder full-information GSP instance with values (1, 71/100, 71/100, 71/100, 1/10000, 1/10000000) and CTRs (1, 291/1000, 581/2000, 29/100, 0, 0), with exact welfare ratio 323753000000/245951793031 > 1.259134, which meets partial win p1.

Scope caveat recorded by the REPRODUCE and CRITERION skeptics: if ties were resolved adversarially and independently in each support profile, bidders 1, 2 and 3 would each gain 36741175003219/600000000000000 by deviating to 317/1000. The confirmed scope is therefore limited to fixed deterministic priority tie-breaking orders and uniform random tie-breaking, as the sentence above states.

## Check it yourself
Run from this package folder (Python 3 standard library only, well under a minute on a laptop):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`.

The checker pins the SHA-256 of `object/instance.json` (57a1a7df597456007347437e438e6cdcda1121158fb8c656386aee9c0ae970ae) and then re-derives the mathematical properties from the definition in exact rational arithmetic: instance validity, pointwise no-overbidding, tie-free support, probabilities summing to 1, the CCE inequality at every breakpoint and midpoint for every bidder under all 720 fixed priority orders in S_6 and under uniform random tie-breaking, and the exact ratio 323753000000/245951793031 > 1.259134. Changing a digit of the object makes it print `FAIL`.

## Compared to
- **Status source**: arXiv:1201.6429, "Bounding the inefficiency of outcomes in generalized second price auctions" (Caragiannis et al.)
- **Cell**: full-information GSP, mixed Nash / coarse correlated equilibrium Price of Anarchy under per-bidder pointwise no-overbidding; best prior lower bound 1.259134 (the 3-slot pure NE lower bound), upper bound 2.310
- **URL**: `https://arxiv.org/abs/1201.6429`
- **Fetch time (UTC)**: `2026-12-25T03:21:49Z` (panel novelty fetch; scout fetch `2026-12-25T03:03:40Z`; packaging re-read `2026-12-25T03:28:48Z`, same SHA-256)
- **Claimed value**: partial win p1, exact ratio 323753000000/245951793031 = 1.3163270575...

## Not claimed
- The main criterion (a pure Nash equilibrium with OPT/SW > 1.259134) is not claimed.
- The CCE property is not claimed for tie resolution that depends on the bid profile and may differ from profile to profile.
- The distribution is a coarse correlated equilibrium; it is not claimed to be a mixed Nash equilibrium.
- No upper bound and no tightness result is claimed. The 2.310 figure of arXiv:2609.39532 belongs to aggregate in-expectation no-overbidding and is not beaten or addressed here.
- The larger members of the construction family (n = 8 and n = 10) are not part of this claim.

## Credits
- Caragiannis, Kaklamanis, Kanellopoulos, Kyropoulou, Lucier, Paes Leme and Tardos, "Bounding the inefficiency of outcomes in generalized second price auctions", JET 2015, https://arxiv.org/abs/1201.6429
- Lucier and Paes Leme, "GSP auctions with correlated types", https://arxiv.org/abs/1011.3268
- Paes Leme and Tardos, "Pure and Bayes-Nash price of anarchy for generalized second price auction", FOCS 2010
- Ding, Wu, Qin and Liu, https://arxiv.org/abs/1305.5404
- Kroll, Schäfer and Tsikiridis, https://arxiv.org/abs/2609.39532 (distinguished because it uses a different no-overbidding notion)
