# Run it yourself

From this package folder in a fresh shell (Python 3.8+, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```text
GSP CCE partial win p1: standalone verification
  sha256 object/instance.json  57a1a7df597456007347437e438e6cdcda1121158fb8c656386aee9c0ae970ae  OK
  instance valid: n=6, support size 6, tie-free support, probabilities sum to 1, 0 <= b_i <= v_i
  fixed priority orders checked: 720/720; deviation checks 47520; max deviation gain 0
  uniform random tie-breaking: max deviation gain 0
  OPT = 323753/200000
  E[SW] = 245951793031/200000000000
  OPT/E[SW] = 323753000000/245951793031
  ratio equals 323753000000/245951793031 and exceeds 1.259134: True
  partial win p1 (CCE under fixed priority orders and uniform random tie-breaking, ratio > 1.259134): met
PASS
```

The two verifiers used during the run can also be run on the object:

```sh
python3 how-we-built-it/code/verify.py object/instance.json
python3 how-we-built-it/code/indep_verify.py object/instance.json
```

Their saved outputs are `how-we-built-it/code/verify_output.txt` and `how-we-built-it/code/indep_verify_output.txt`.

To rebuild the object from the construction, run the builder scripts in `how-we-built-it/code/` (`build_clean_cce.py`, `analytic_family.py`, `polish_n6.py`) and compare the resulting instance with `object/instance.json` by SHA-256.
