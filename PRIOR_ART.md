# Prior art and positioning (v0.1.0-candidate)

Dated record of the literature checks behind the paper's attributions. It records the scrutiny performed, not
historical priority; the search was of limited scope. Machine-readable version: RESEARCH_GATES.json.

## Searches (25 November 2026)

- Semantic Scholar forward citations of Hirche, "Rényi bounds on information combining" (ISIT 2020): five citing works
  (Hirche 2025 on BISO partial orders; Hirche, Guan and Tomamichel 2023; Béguinot et al. 2023 and 2024; a 2021 Rényi
  bottleneck paper). None treats Cachin's entropy in the range between (√13 − 1)/2 and 2.
- arXiv search on Rényi information combining, Cachin conditional entropy and Mrs Gerber's lemma: no treatment of the
  mixed range found.
- Evidence Press corpus: no release on information combining, Cachin entropy or Mrs Gerber's lemma.

## Sources read in full and what the paper takes from them

| Work | Used for |
|---|---|
| Hirche, ISIT 2020 (arXiv 2004.14408v1) | The problem; Cachin's definition (Eq. 13); numerical bending for 1.387 < α < 1.95 (Lemma IV.16); conjecture IV.18; the number 1.3863 (Remark IV.17); open direction (Section VI) |
| Hirche, Guan and Tomamichel, ISIT 2023 | Different conditional entropies and chain rules (scope contrast) |
| Hirche, arXiv 2508.19951v1 | Pure-channel extremality for a fixed Sibson/Arimoto capacity (a different problem) |
| trureturing research dossier (accessed 25 November 2026) | Concavity for α ≥ 2 and convexity below 5/4 (proof assistant); paper proof of the threshold (√13 − 1)/2; local failure of convexity above it |
| Kripner et al., Hexagon 2611.00051v1, Section 8 | Third-derivative sign of the Riccati function and the one-valley elasticity (Lemmas 3.1, 3.2); two-input edge analysis (Theorem 8.1) |
| Song et al., arXiv 1703.02858v2 / QIP 2019 | Earlier appearance of the order (√13 − 1)/2 |
| Kim and Sanders, J. Phys. A 2010 | The same function in Rényi-entanglement monogamy |
| Wyner and Ziv, IEEE Trans. Inf. Theory 1973 | Context only: the historical name of Mrs Gerber's lemma (statement used as restated in Hirche 2020, Section II) |

## What is claimed as new (within these searches)

The quotient-concavity lemma (Lemma 4.1); preservation of a single inflection under averaging (Theorem 5.1); the
extremal channel shapes for two and for any number of inputs in the range between (√13 − 1)/2 and 2 (Theorems 2.1,
2.2); the finite candidate rule for faces with two or more free coordinates (Theorem 2.3); the phase-diagram
statements marked new after Corollary 2.5, including the identification of Hirche's 1.3863 as 2 log 2; the certified
example at order 3/2.
