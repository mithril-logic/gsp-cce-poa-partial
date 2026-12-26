# How we built it

- `PREREG.md`: preregistration written before the search.
- `CLAIM.md`: the claim as given to the panel.
- `code/analytic_family.py`, `code/build_clean_cce.py`, `code/polish_n6.py`: construction of the 2m-profile family and the n = 6 object (Python standard library).
- `code/polish_n6_output.txt`: saved output of the polishing step.
- `code/verify.py`: exact-Fraction verifier over all 720 priority orders, with 2-slot and 3-slot calibrations and a negative control. Run: `python3 code/verify.py ../object/instance.json`.
- `code/indep_verify.py`: second exact-Fraction verifier over pairwise tie rules, a dense grid and uniform random tie-breaking. Run: `python3 code/indep_verify.py ../object/instance.json`.
- `code/verify_output.txt`, `code/indep_verify_output.txt`: saved outputs of those verifiers.
- No null test was required: the certificate is exact and deterministic.
