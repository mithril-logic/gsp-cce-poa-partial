# Criterion skeptic report

context: subagent

target: gsp-pure-nash-poa-conjecture, partial win p1

## Verbatim p1 (bank entry)
"A coarse correlated equilibrium (finite-support distribution over bid profiles, each with b_i <= v_i, rational probabilities) of a full-information GSP instance with OPT/E[SW] > 1.259134. A mixed Nash equilibrium is a special case. The checker verifies the CCE inequality for every bidder against every deviation bid in [0, v_i]; this reduces exactly to finitely many breakpoints at the other bidders' support bids, with each tie side checked. This raises the best lower bound for the GSP mixed and CCE PoA under per-bidder no-overbidding; the upper bound is 2.310."

The p1 text quoted in claim/CLAIM.md matches this wording exactly. The main success criterion of the same bank entry defines an instance as "n bidders, rational values v_i, rational CTRs alpha_1 >= ... >= alpha_n >= 0".

## Checks performed
- claim/instance.sha256 matches claim/instance.json (sha256sum -c: OK).
- Reran claim/verify.py and claim/indep_verify.py on claim/instance.json; outputs agree with claim/verify_output.txt and claim/indep_verify_output.txt (calibrations pass, 720/720 priority orders, max gain 0, ratio 323753000000/245951793031).
- Wrote and ran a separate exact-Fraction checker (outside the claim package) that recomputes validity, OPT, E[SW], the ratio, all 720 fixed priority orders at every breakpoint and midpoint, uniform random tie-breaking, and a per-profile adversarial tie resolution.

## Findings
1. Instance form. n = 6, v = (1, 71/100, 71/100, 71/100, 1/10000, 1/10000000), alpha = (1, 291/1000, 581/2000, 29/100, 0, 0). Alpha is nonincreasing and nonnegative, so it meets alpha_1 >= ... >= alpha_n >= 0. The model source (arXiv:1201.6429, Section 2) states that unequal numbers of slots and advertisers are handled "by adding virtual slots with click-through-rate zero", so the two zero-CTR tail slots are permitted and amount to a 4-slot auction with 6 bidders. The small positive values 1/10000 and 1/10000000 are legitimate positive rational valuations; nothing in p1 imposes a lower bound on values, and these bidders are real participants whose bids set prices.
2. Distribution. Six support profiles, probabilities 89/600, 37/200, 89/600, 37/200, 89/600, 37/200, which are rational, positive, and sum to 1. Every support profile has all six bids distinct, so the on-support allocation and welfare do not depend on the tie rule.
3. No-overbidding. In every support profile every bidder satisfies 0 <= b_i <= v_i (checked entry by entry).
4. CCE inequalities. For every bidder, every breakpoint (0, v_i, and every other bidder's support bid <= v_i) and every midpoint, and for every one of the 720 fixed priority orders, the deviation gain is <= 0; the maximum over all of them is exactly 0 (some inequalities are tight, which CCE permits). Uniform random tie-breaking also gives worst gain 0. Breakpoint reduction is exact because, for a fixed tie resolution, a bidder's slot and price are constant on each open interval between consecutive other-bidder bids.
5. Ratio. OPT = 323753/200000, E[SW] = 245951793031/200000000000, OPT/E[SW] = 323753000000/245951793031 = 1.31632705747... > 1.259134 exactly.
6. Tie-breaking caveat. If the tie resolution were chosen adversarially and independently in each support profile, bidders 1, 2 and 3 would each gain 36741175003219/600000000000000 by deviating to 317/1000. That resolution is not a tie-breaking rule of the game: it is profile-dependent and chosen to favour the deviator. Every fixed deterministic priority order and uniform random tie-breaking satisfy the inequalities, and the main criterion asks only for a stated deterministic tie-breaking rule. p1 asks that each tie side be checked, which the enumeration of all priority orders does. So this caveat does not defeat p1, but the scope is limited to fixed deterministic priority rules and uniform random tie-breaking.
7. Null model. Not required. This is an explicit exact-rational witness checked deterministically against a fixed threshold, with no statistical component.
8. Subsumption. A pure Nash equilibrium is a CCE, so the known three-slot pure lower bound of about 1.259134 is the relevant prior CCE lower bound named by p1. A ratio of 1.3163... exceeds it, and it lies below the stated CCE upper bound of 2.310, so there is no contradiction with the source. No evidence inside claim/ shows a higher published mixed or CCE lower bound.

confirmed_scope: The six-profile rational distribution in claim/instance.json is a coarse correlated equilibrium, under pointwise no-overbidding and under every fixed priority tie-breaking order in S_6 and uniform random tie-breaking, of the 6-bidder full-information GSP instance with values (1, 71/100, 71/100, 71/100, 1/10000, 1/10000000) and CTRs (1, 291/1000, 581/2000, 29/100, 0, 0), with exact welfare ratio 323753000000/245951793031 > 1.259134, which meets partial win p1.

pass: true
