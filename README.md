# Extremal channels for binary information combining under Cachin's Rényi entropy

*Between the convex and concave regimes, the extremes are mixtures of a symmetric channel with erasure or with
perfect revelation*

Version 0.1.0-candidate, 1 December 2026. DOI [10.5281/zenodo.24728473](https://doi.org/10.5281/zenodo.24728473)
(all versions: [10.5281/zenodo.24728472](https://doi.org/10.5281/zenodo.24728472)). Author: Anonymous.
Release page: https://evidencepress.org/releases/cachin-renyi-information-combining/

**Status: unrefereed research candidate.** The results are written proofs supported by symbolic and
interval-arithmetic checks. They were checked by internal AI-assisted review, proof audits and replays only; see
[REVIEW_SUMMARY.md](REVIEW_SUMMARY.md). This is not peer review, independent reproduction or formal verification.

## What this is about

Two independent bits travel through two noisy channels, and a receiver wants their parity (their sum modulo two).
Parity checks are the basic operation inside belief-propagation and polar-code decoders. Suppose we know only how
much uncertainty each channel leaves about its own bit. How uncertain can the parity be, at least and at most, and
which channels attain the two extremes?

**What was known.** For ordinary (Shannon) entropy the answer is classical (Mrs Gerber's lemma of Wyner and Ziv, with
its upper counterpart): the binary symmetric channel, which flips its bit with a fixed probability, gives the least
uncertainty, and the binary erasure channel, which either shows its bit or hides it, gives the most. Hirche asked the
same question for Rényi entropies of order α. For Cachin's version (the average of the posterior Rényi entropies)
everything depends on one combining function: if it is convex, the classical answer holds; if it is concave, the two
channels swap roles. It is convex up to α = (√13 − 1)/2 ≈ 1.3028 and concave from α = 2 (a public research dossier
of the trureturing project; the same order appears earlier in Song et al.; Kripner et al. supplied derivative facts
used here). Between 1.3028 and 2 the function bends both ways and the answer was open; Hirche had numerical evidence
of the bending on part of that range.

**What is new.**
1. *Extremal channel shapes.* For every order strictly between (√13 − 1)/2 and 2, every number of inputs and all
   prescribed input entropies, the least parity uncertainty is attained when each channel is a binary symmetric
   channel that is sometimes erased, and the most when each is a binary symmetric channel that is sometimes replaced
   by a perfect view (Theorems 2.1 and 2.2). The extremal values are exact low-dimensional optimisations.
2. *A finite rule for the minimum.* The minimum is found by comparing finitely many candidates, at most five for two
   inputs (Theorem 2.3).
3. *A complete map over all orders* (Theorem 2.4, Table 1):

   | Order α | Minimum attained by | Maximum attained by |
   |---|---|---|
   | 0 < α ≤ 1.3028 | symmetric channel | erasure channel |
   | 1.3028 < α ≤ 2 log 2 ≈ 1.3863 | symmetric channel mixed with erasure | erasure channel |
   | 2 log 2 < α < 2 | symmetric channel mixed with erasure | symmetric channel mixed with revelation |
   | α ≥ 2 | erasure channel | symmetric channel |

   The threshold 2 log 2 is the exact value behind the number 1.3863 that Hirche observed numerically.
4. *A worked example.* At order 3/2 with half a bit of uncertainty on each input, an interval-certified computation
   gives the exact minimum 0.74826 bits, below both the erasure value 0.75 and the symmetric value 0.7504 bits; a
   mixture with revelation also beats both on the upper side (0.75119 bits).

**Idea of the proof.** As a function of one input, the combining function bends from convex to concave exactly once.
The key lemma shows that a ratio D(z)/D(cz) of an auxiliary concave function stays concave, which makes this single
bend survive averaging over whatever the other channel does. A function with one bend has its extreme values under a
fixed average at two-point mixtures, and these are exactly the channel mixtures above.

**Limits.** One conditional Rényi entropy (Cachin's), classical side information and binary inputs only. The extremal
values are exact optimisations, not closed formulas; the maximisers are not classified; no consequence for coding
rates is claimed. Near order 2 the effects live at astronomically reliable channels (Remark 5.3). Credit: Hirche posed
the problem; concavity from order 2 and the threshold (√13 − 1)/2 are due to the trureturing dossier; the order also
appears in Song et al.; the two-input edge analysis is Kripner et al., Theorem 8.1.

## Contents

| Path | What it is |
|---|---|
| [manuscript.pdf](manuscript.pdf), [manuscript.tex](manuscript.tex) | The paper (Sections 1-10; AI-use statement at the end of Section 10) |
| [code/verify.py](code/verify.py) | Symbolic identities (SymPy) and 70-digit outward interval arithmetic (mpmath) for every number in Section 9; exits 1 on any failed check, also under `python -O` |
| [code/numerics.py](code/numerics.py) | Floating-point illustrations and sanity checks with declared tolerances, plus a deterministic 320-digit table (Remark 5.3); not part of any proof |
| [results/verification.json](results/verification.json), [results/numerics.json](results/numerics.json) | Outputs of the two scripts |
| [refs.bib](refs.bib) | Bibliography of the paper |
| [AI_INDEX.md](AI_INDEX.md) | Machine-oriented map of claims, evidence and limits |
| [RESEARCH_GATES.json](RESEARCH_GATES.json), [PRIOR_ART.md](PRIOR_ART.md) | Prior-art, sources and limitation records |
| [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md) | Internal AI-assisted review, objections and dispositions |
| [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [ENVIRONMENT.txt](ENVIRONMENT.txt) | Release replay and comparison policy |
| [MANIFEST.sha256](MANIFEST.sha256) | SHA-256 of every file |

## Replay (seconds)

From the package root (the scripts write to `results/`):

```sh
uv run --python 3.12 --with sympy==1.14.0 --with mpmath==1.3.0 python3 -I -B -O code/verify.py --output results/verification.json
uv run --python 3.12 --with numpy==2.3.5 --with scipy==1.17.0 --with mpmath==1.3.0 python3 -I -B -O code/numerics.py --output results/numerics.json
```

Both exit 0 and report `"status": "PASS"`. Comparison policy (see [ENVIRONMENT.txt](ENVIRONMENT.txt)): the
`environment` field (interpreter and package versions) is excluded from comparisons; `verification.json` must
otherwise match exactly; `numerics.json` must match within the declared relative tolerance 1e-9 for floating-point
values, exactly for everything else. GitHub CI on Linux applies this policy on every push and runs a negative control.

## Licence and citation

Text, paper, data and results: CC0-1.0. Code: MIT. See [LICENSE.md](LICENSE.md) and [CITATION.cff](CITATION.cff).
