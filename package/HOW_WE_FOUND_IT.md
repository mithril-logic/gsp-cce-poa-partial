# How we found it (contributor text, unverified)

The brief was partial win p1 of the GSP target: a finite-support rational coarse correlated equilibrium of a full-information GSP instance under pointwise per-bidder no-overbidding with OPT/E[SW] > 1.259134. An earlier unpanelled attempt from November 2026 had a 4-bidder, 12-profile distribution with ratio about 1.2999, but an audit in this run found it passes only 18 of the 24 priority orders in S_4.

The adversary lens looked at profile-dependent adversarial tie-breaking, split bids, symmetric constructions without low-value bidders, and strictly decreasing positive tail click-through rates. Those lines stayed well below the new construction.

What worked was the reframe lens. It treated each bidder's own value as a hard ceiling on its bid and built an explicit family with 2m profiles on 2m bidders: one bidder of value 1, m bidders of equal intermediate value, and m - 1 low-value bidders. The n = 6 member of that family is the object in this package. It was checked with exact rational arithmetic over all 720 priority orders, and two separately written verifiers agreed.

The panel then recorded one caveat: the equilibrium holds for every fixed priority order and for uniform random tie-breaking, but not if ties may be resolved adversarially and differently in each support profile.
