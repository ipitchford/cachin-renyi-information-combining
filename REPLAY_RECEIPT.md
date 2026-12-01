# Replay receipt (v0.1.0-candidate)

Release replay, 1 December 2026, macOS arm64, fresh copy of the approved candidate, cwd = package root, commands as in
README.md (flags -I -B -O). Interpreter recorded inside the run: CPython 3.12.11 (see ENVIRONMENT.txt).

| Run | Exit | Output vs shipped |
|---|---|---|
| code/verify.py (SymPy 1.14.0, mpmath 1.3.0) | 0 | results/verification.json byte-identical; status PASS |
| code/numerics.py (NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0) | 0 | results/numerics.json byte-identical; status PASS |

Negative control: verify.py with the reported enclosure of the lower witness shifted by 1e-12, under python -O: exit 1,
"FAIL: enclosure lower_witness".

Comparison policy for other platforms (ENVIRONMENT.txt, ci/compare_results.py): the "environment" field is excluded;
verification.json exact; numerics.json floats to 1e-9, everything else exact.

After the replay only the DOI line on the title page of manuscript.tex was added, the PDF was rebuilt (pdflatex
twice) and release records were written. Code and results are byte-identical to the replayed candidate. GitHub CI
(Linux) reruns both scripts, the comparison and the negative control on every push.
