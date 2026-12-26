# REPRODUCE skeptic report

context: subagent

## Scope

Independent reproduction of the partial-win claim in `claim/CLAIM.md` (target `gsp-pure-nash-poa-conjecture`, scope partial win `p1` only). The author's `claim/verify.py` and `claim/indep_verify.py` were read only after the independent checker below had already produced its verdict.

## Definition used

`claim/CLAIM.md` attributes the model to arXiv:1201.6429 Section 2 and states:

> Full-information separable-CTR GSP auction ... Pointwise per-bidder no-overbidding: `0 <= b_i <= v_i` in every profile of the support. Slot `s` pays the next-ranked bid per click (`0` for the last slot); utility of bidder `i` in slot `s` is `alpha_s * (v_i - price)`. `OPT = sum_s alpha_s * v_{(s)}` (values sorted descending); `E[SW] = E[sum_s alpha_s * v_{rank(b)[s]}]`.

The criterion text in `claim/CLAIM.md` says the checker must verify "the CCE inequality for every bidder against every deviation bid in [0, v_i]". The coarse-correlated-equilibrium inequality used by the independent checker is:

```
E_{b ~ D}[u_i(b)] >= E_{b ~ D}[u_i(b_i', b_{-i})]    for every bidder i and every deviation b_i' in [0, v_i].
```

Bids are ranked descending. A deterministic priority order is a permutation of the bidders; on equal bids, the bidder earlier in that order ranks higher. Quality factors are 1, matching the separable-CTR statement in `claim/CLAIM.md`.

The independent checker was written from scratch with `fractions.Fraction`. For each bidder it enumerates the breakpoints `{0, v_i}` together with every other bidder's support bid that lies in `[0, v_i]`, plus the midpoint of every consecutive pair of those breakpoints. On each open interval between breakpoints the ranking of a deviating bidder is constant and tie-free, so these points exhaust the deviations.

## Hash

```
sha256 instance.json: 57a1a7df597456007347437e438e6cdcda1121158fb8c656386aee9c0ae970ae
declared instance.sha256: 57a1a7df597456007347437e438e6cdcda1121158fb8c656386aee9c0ae970ae
sha match: True
```

`sha256sum -c instance.sha256` printed `instance.json: OK`.

## Instance validity

```
n: 6
v: [Fraction(1, 1), Fraction(71, 100), Fraction(71, 100), Fraction(71, 100), Fraction(1, 10000), Fraction(1, 10000000)]
alpha: [Fraction(1, 1), Fraction(291, 1000), Fraction(581, 2000), Fraction(29, 100), Fraction(0, 1), Fraction(0, 1)]
alpha equals claim text (1, 291/1000, 2905/10000, 290/1000, 0, 0): True
valid separable-CTR instance (v>0, alpha nonincreasing >=0): True []
alpha strictly decreasing among positive slots: True alpha[4],alpha[5]= 0 0
support size: 6
probs: ['89/600', '37/200', '89/600', '37/200', '89/600', '37/200']
probs positive: True sum: 1 sum==1: True
no-overbidding 0<=b_i<=v_i all profiles: True
support tie-free: True profiles with ties: []
```

`claim/CLAIM.md` writes the third and fourth CTRs as `2905/10000` and `290/1000`. `claim/instance.json` writes `581/2000` and `29/100`. These are equal as rationals.

All six support profiles have six distinct bids, so the support is tie-free. Every support bid satisfies `0 <= b_i <= v_i`.

## Calibration

Published 2-slot pure NE from arXiv:1201.6429 Theorem 4.2: valuations `(1, 1/2)`, CTRs `(1, 1/2)`, bids `(0, 1/2)`.

```
CALIB 2slot: tie_free=True pureNE_all_2_tie_orders=True worst_gain=0 checks=16
CALIB 2slot: OPT=5/4 SW=1 OPT/SW=5/4 = 1.2500000000
CALIB 2slot ratio == 5/4: True
```

Published 3-slot pure NE, using the decimal parameters printed in the paper: valuations `(1, 0.5296, 0.14583)`, CTRs `(1, 0.55071, 0.4704)`, bids `(0, 0.5296, 0.14583)`.

```
CALIB 3slot: tie_free=True pureNE_all_6_tie_orders=True worst_gain=0 checks=90
CALIB 3slot: OPT=85015903/62500000 SW=10803100393/10000000000 OPT/SW=13602544480/10803100393 = 1.2591333955
CALIB 3slot ratio >= 1.259133: True
CALIB 3slot ratio == 83253881/66120000: False
```

The author's later output reports the 3-slot calibration ratio as `83253881/66120000`. That fraction comes from a nearby parameter choice (`alpha = (1, 551/1000, 471/1000)` with derived valuations), not from the decimals printed in the paper. Rechecked with the independent checker:

```
author calib params v= [Fraction(1, 1), Fraction(529, 1000), Fraction(80, 551)] alpha= [Fraction(1, 1), Fraction(551, 1000), Fraction(471, 1000)]
CALIB author-3slot-params: tie_free=True pureNE_all_6_tie_orders=True worst_gain=0 checks=90
CALIB author-3slot-params: OPT=749284929/551000000 SW=27/25 OPT/SW=83253881/66120000 = 1.2591331065
author params ratio >= 1.259133: True is NE: True
```

Both 3-slot instances are pure Nash equilibria with ratio `>= 1.259133`. The difference of fractions is a parameter choice, not a failed calibration.

Negative control, bids `(0, 1/4)` on the 2-slot instance, is rejected by the independent checker:

```
CALIB neg-control: tie_free=True pureNE_all_2_tie_orders=False worst_gain=1/4 checks=16
negative control is NOT NE: True
```

## CCE inequalities

Candidate deviations per bidder:

```
bidder 0: v=1 breakpoints=['0', '1/10000000000', '1/10000000', '1/10000', '1/5000', '71/100', '1'] n_candidates=13
bidder 1: v=71/100 breakpoints=['0', '1/10000000000', '1/10000000', '1/10000', '1/5000', '317/1000', '71/100'] n_candidates=13
bidder 2: v=71/100 breakpoints=['0', '1/10000000000', '1/10000000', '1/10000', '1/5000', '317/1000', '71/100'] n_candidates=13
bidder 3: v=71/100 breakpoints=['0', '1/10000000000', '1/10000000', '1/10000', '1/5000', '317/1000', '71/100'] n_candidates=13
bidder 4: v=1/10000 breakpoints=['0', '1/10000000000', '1/10000000', '1/10000'] n_candidates=7
bidder 5: v=1/10000000 breakpoints=['0', '1/10000000000', '1/10000000'] n_candidates=5
```

All 720 priority orders in `S_6`:

```
number of permutations S_6: 720
ALL 720: checks: 46080 worst_gain: 0 violations: 0 permutations failing: 0
```

Uniform random tie-breaking, computed as the exact average over the 720 priority orders. Because the support is tie-free, this agrees with uniform random order within each tied block:

```
UNIFORM random tie-breaking: checks: 64 worst_gain: 0 violations: 0
```

Global pairwise tie rules, fixed across profiles. For each bidder, every subset of the other five bidders may be the set that outranks that bidder on a tie. A unilateral deviation from a tie-free profile can tie at most one other bidder, so these rules cover pairwise tie resolution, including intransitive pairwise preferences:

```
GLOBAL pairwise (profile-independent) rules: 192 checks 2048 worst_gain 0 violations 0
```

Index order and reverse index order were also checked separately: worst gain `0`, violations `0`.

Equilibrium expected utilities are independent of the tie rule, because the support is tie-free:

```
eq_min == eq_max (equilibrium tie-independent): True
```

## Tie-breaking nuance

The claim in `claim/CLAIM.md` is scoped to "all 720 deterministic priority tie-breaking orders in `S_6` (and all randomized mixtures thereof)". Under that scope, every checked rule has worst deviation gain `0`.

A stronger reading of arbitrary tie-breaking lets the resolution depend on the bid profile, and lets it favour the deviator separately in each profile. Under that profile-dependent best-for-deviator rule, the independent checker found profitable deviations:

```
PROFILE-DEPENDENT adversarial (best for deviator vs min eq): worst_gain: 36741175003219/600000000000000 num positive: 3
  adversarial profitable deviations (first 30): [(1, '317/1000', '36741175003219/600000000000000'), (2, '317/1000', '36741175003219/600000000000000'), (3, '317/1000', '36741175003219/600000000000000')]
PROFILE-DEPENDENT worst for deviator vs max eq: worst_gain: 0
```

The profitable deviations are exactly the tie bids `317/1000` by bidders 1, 2 and 3. A dense grid of denominator 200 does not hit `317/1000`, so it misses these points:

```
DENSE GRID den=200 adversarial best-for-deviator worst_gain: 0 positive: 0
```

Under every fixed priority order, the same deviation by bidder 1 to `317/1000` is not profitable:

```
min gain -545875096781/600000000000000 max gain -260148927/200000000000000 num positive 0 num zero 0
```

This does not contradict the claim as written, because the claim restricts itself to fixed priority orders and mixtures of them. It does mean the distribution is not a CCE if the tie-breaking rule may be chosen after seeing the bids and may differ from profile to profile in favour of the deviator. `claim/indep_verify.py` applies one pairwise tie choice across all profiles, so its pairwise check is profile-independent and does not test this stronger rule.

## Welfare ratio

```
OPT values across tie orders: {Fraction(323753, 200000)}
E[SW] values across tie orders: {Fraction(245951793031, 200000000000)}
OPT: 323753/200000
E[SW]: 245951793031/200000000000
OPT/E[SW]: 323753000000/245951793031 = 1.316327057470
claimed ratio 323753000000/245951793031: 323753000000/245951793031
ratio matches claim: True
ratio > 1.259134: True
ratio - 1.259134: 7033367516852423/122975896515500000
```

A separate ranking-by-bid recomputation, valid because the support is tie-free, reproduced the same `OPT`, `E[SW]`, and ratio.

## Author verifiers, run after the independent verdict

Both scripts were run twice from `claim/`. Output was identical across the two runs and identical to the saved output files.

`claim/verify.py`:

```
CALIBRATION 2-slot pure NE: PASS | ratio = 5/4 (1.250000) | max_gain = 0
CALIBRATION 3-slot pure NE: PASS | ratio = 83253881/66120000 (1.259133106) >= 1.259133 | max_gain = 0
CALIBRATION negative control: PASS (rejected with max_gain = 1/4)
INSTANCE: n=6, support_size=6, tie_free_support=True
TIE RULES CHECKED: 720/720 (all permutations in S_6)
MAX DEVIATION GAIN (must be <= 0): 0
OPT = 323753/200000 (1.6187650000)
E[SW] = 245951793031/200000000000 (1.2297589652)
OPT/E[SW] = 323753000000/245951793031 (1.3163270575)
EXCEEDS 1.259134: True (margin = +0.0571930575)
VERDICT: PASS
```

`claim/indep_verify.py`:

```
INDEP CHECK: 885 exact pairwise-tie deviation checks + dense grid (den=200) + uniform random tie-breaking
worst_gain (all pairwise tie rules) = 0
worst_gain (uniform random tie rule) = 0
OPT/E[SW] = 323753000000/245951793031 (1.3163270575) > 1.259134: True
INDEP VERDICT: PASS
```

## Verdict

The hash matches. The instance is a valid separable-CTR GSP instance with positive valuations, nonincreasing nonnegative CTRs, and pointwise no-overbidding. The six probabilities are positive rationals summing to exactly 1, and the support is tie-free. Both published calibrations pass. For every bidder and every breakpoint, midpoint, and endpoint deviation, the CCE inequality holds under all 720 priority orders, under uniform random tie-breaking, and under global pairwise tie rules. The exact ratio is `323753000000/245951793031`, which strictly exceeds `1.259134`. The author's two verifiers reproduce these figures deterministically.

The profile-dependent adversarial tie-breaking nuance above is recorded, but it lies outside the tie-breaking class stated in the claim.

pass: true
