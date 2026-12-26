# GSP coarse correlated equilibrium: partial win p1

**Author:** lordmaster (mithril-logic)

## Result

This is a confirmed partial result, not a solution of the pure-Nash price-of-anarchy conjecture.

The six-profile rational distribution in [`package/object/instance.json`](package/object/instance.json) is a coarse correlated equilibrium of the 6-bidder full-information GSP instance with values (1, 71/100, 71/100, 71/100, 1/10000, 1/10000000) and click-through rates (1, 291/1000, 581/2000, 29/100, 0, 0). The equilibrium property holds under pointwise no-overbidding, under every fixed priority tie-breaking order in S6, and under uniform random tie-breaking.

The exact welfare ratio is

> OPT / E[SW] = 323753000000/245951793031 = 1.3163270575...

which exceeds the prior lower bound 1.259134 and meets partial win p1.

Scope caveat recorded by the reproduction and criterion reviews: if ties were resolved adversarially and independently in each support profile, bidders 1, 2 and 3 would each gain 36741175003219/600000000000000 by deviating to 317/1000. The confirmed scope is therefore limited to fixed deterministic priority tie-breaking orders and uniform random tie-breaking.

Three fresh-context reviews passed, and the honesty gate recorded `CONFIRMED_PARTIAL`.

## Check it yourself

Python 3, standard library only.

```sh
git clone https://github.com/mithril-logic/gsp-cce-poa-partial
cd gsp-cce-poa-partial/package
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`.

The two verifiers used during the run:

```sh
python3 how-we-built-it/code/verify.py object/instance.json
python3 how-we-built-it/code/indep_verify.py object/instance.json
```

## Not claimed

- The main criterion, a pure Nash equilibrium with OPT/SW > 1.259134, is not claimed.
- The CCE property is not claimed for tie resolution that depends on the bid profile and may differ from profile to profile.
- The distribution is a coarse correlated equilibrium, not a mixed Nash equilibrium.
- No upper bound and no tightness result is claimed.
- Larger members of the construction family (n = 8 and n = 10) are not part of this claim.

## Credits

- Caragiannis, Kaklamanis, Kanellopoulos, Kyropoulou, Lucier, Paes Leme and Tardos, "Bounding the inefficiency of outcomes in generalized second price auctions", [arXiv:1201.6429](https://arxiv.org/abs/1201.6429).
- Lucier and Paes Leme, "GSP auctions with correlated types", [arXiv:1011.3268](https://arxiv.org/abs/1011.3268).
- Paes Leme and Tardos, "Pure and Bayes-Nash price of anarchy for generalized second price auction", FOCS 2010.
- Ding, Wu, Qin and Liu, [arXiv:1305.5404](https://arxiv.org/abs/1305.5404).
- Kroll, Schäfer and Tsikiridis, [arXiv:2609.39532](https://arxiv.org/abs/2609.39532).

## Layout

`package/` is the verified submission package, including the instance, checkers, panel notes, and `SHA256SUMS`.

## License

Code is MIT. Text and data are CC BY 4.0. See `LICENSE` and `LICENSE-CC-BY-4.0.txt`.
