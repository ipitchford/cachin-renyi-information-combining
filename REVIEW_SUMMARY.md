# Review summary (internal, AI-assisted)

This is a public summary of the internal checking of version 0.1.0-candidate, without scores. It is not peer review,
independent reproduction or formal verification. No human referee has assessed the paper.

## What was done (25 November - 1 December 2026)

1. **A combined Claude review in five roles** (editor, methodology, domain, perspective, devil's advocate). All five
   found the proofs correct. Between them they re-derived the quotient lemma and its final remainder, the Riccati
   identities, the derivative formulas, the envelope lemma, the profile algebra, the face enumeration and the
   five-candidate count, and ran numerical checks (a quotient-concavity grid, random mixtures, an alternating
   minimisation and the candidate rule against brute force). Main requests: a context-first introduction; state the
   phase diagram the results already imply; credit the two-input edge analysis to Kripner et al. (Theorem 8.1); cite
   Song et al. for the threshold (√13 − 1)/2 and the Rényi-entanglement line (Kim and Sanders); connect 2 log 2 to
   Hirche's numerical 1.3863; remove process prose.
2. **A line-by-line proof audit by the lead**: no defect.
3. **One revision round with extensions**: a new introduction and abstract; the phase-diagram theorem (Theorem 2.4)
   with Table 1 and proofs, including the new Lemma 8.1; the erasure corollary extended to every order up to 2 log 2;
   exact credit to Kripner et al., Song et al., Kim and Sanders and the trureturing dossier; an interval-certified
   exact minimum at order 3/2 through the candidate rule; Remark 5.3 on how small the convex part becomes near order
   2; a neutral paragraph on the direction of two displayed inequalities in Hirche's arXiv v1; convexity up to
   (√13 − 1)/2 reproved from the quotient lemma; scripts rewritten with explicit checks that stay active under
   `python -O`.
4. **A re-review with a proof audit of the new proofs**: accept after minor revision, no critical or major finding;
   every new argument re-derived by hand with independent numerical spot checks. Its minor items (wording of
   pointwise equivalences, dossier credit, symbol collisions, a 12-digit check in verify.py, docstrings) were applied
   by the lead and the scripts rerun.
5. **Claim-to-output binding**: every number in the text was matched to a program output or a cited source.
6. **Clean replays** of both scripts under `python -O` by the lead and the publisher, byte-identical, and a negative
   control.

## Objections and how they were handled

| Objection | Disposition |
|---|---|
| The two-input edge candidates are known | Credited to Kripner et al., Theorem 8.1 (Remark 7.1); new are the quotient lemma, the averaging theorem, faces with two or more free coordinates, the joint problem and the phase diagram |
| The threshold (√13 − 1)/2 appears earlier | Credited to the trureturing dossier (paper proof) and noted in Song et al. |
| The phase diagram was left implicit | Stated and proved as Theorem 2.4 with Table 1 |
| The paper was written for insiders | Context-first introduction, purpose sentence at the start of each section |
| Effects near order 2 are numerically invisible | Remark 5.3 with a 320-digit table and a double-precision caveat |
| Verifiers relied on `assert` | Rewritten with explicit checks; a shifted enclosure exits 1 under `-O` |
| Optional map over (α, x/L) and naming the Chebyshev-system principle | Not done; the map is open question 2 |

No second-model (Astra/Codex) adversarial review ran for this release.
