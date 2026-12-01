# AI index: Extremal channels for binary information combining under Cachin's Rényi entropy (v0.1.0-candidate)

Machine-oriented map of claims, evidence and limits. Human readers should start with [README.md](README.md) ("What
this is about") and the paper [manuscript.pdf](manuscript.pdf) (source [manuscript.tex](manuscript.tex); Section 1
states the problem, why it matters, what was known, what is new and a roadmap; Section 10 the scope, open questions
and the verification and AI-use statement).
DOI 10.5281/zenodo.24728473 (concept 10.5281/zenodo.24728472).
Status: unrefereed candidate; internal AI-assisted review, proof audits and computation only.

## Notation

L = log 2 (natural logs); h_α the binary Rényi entropy of order α; p ⋆ q = p + q − 2pq; combining function
G_α(u, v) = h_α(h_α⁻¹(u) ⋆ h_α⁻¹(v)) on [0, L]²; Cachin's conditional entropy H^C_α(X|Y) = average over y of
h_α(P(X=1|Y=y)); α_c = (√13 − 1)/2 ≈ 1.3028; BSC binary symmetric channel, BEC binary erasure channel; S_α and B the
BSC and BEC values of the parity entropy; 𝓛_α(x, y), 𝓤_α(x, y) the least and largest parity entropy given input
entropies x, y; t_α(x) the bias of a BSC with output entropy x; A, E the entropy deficit and its elasticity
(Section 2.1); D the auxiliary concave function of Section 3.

## Claims and where they are proved

| ID | Claim | Location | Status / dependence |
|---|---|---|---|
| TWO | For α_c < α < 2 and 0 < x, y < L: 𝓛_α and 𝓤_α are given by explicit optimisations over (a, b); a minimiser can be chosen as BSC/erasure mixtures, a maximiser as BSC/revelation mixtures | Theorem 2.1 | written proof (Sections 4-6); optimisers can be chosen with these supports, not classified |
| MANY | Same for m ≥ 2 inputs, formulas (lower-m), (upper-m) | Theorem 2.2 | written proof |
| CAND | Minimum = max of K_m over finitely many face candidates (at most 3^m patterns, each with at most one scalar root); for two inputs at most five values | Theorem 2.3, Section 7 | written proof; two-input edge analysis credited to Kripner et al. Theorem 8.1 (Remark 7.1) |
| PHASE-a | x ↦ G_α(x, y) convex for α ≤ α_c, concave for α ≥ 2, exactly one inflection for α_c < α < 2 and 0 < y < L | Theorem 2.4(a), Theorem 5.1 | written proof; concavity for α ≥ 2 is the trureturing dossier's (formally verified there); convexity up to α_c reproved here |
| PHASE-b | BSC minimises for all inputs iff α ≤ α_c; BEC maximises iff α ≤ 2 log 2 ≈ 1.3863; BEC minimises and BSC maximises iff α ≥ 2 | Theorem 2.4(b), Table 1, Lemma 8.1, Section 8 | written proof; S − B = α(α − 2L)t⁴/(4L) + O(t⁶) checked symbolically (verify.py) |
| BEC | Erasure upper bound for every m ≥ 2 and 0 < α ≤ 2 log 2; fails for α > 2 log 2 | Corollary 2.5 | written proof |
| QUOT | D(z)/D(cz) is concave (quotient-concavity lemma) | Lemma 4.1 | written proof; remainder algebra checked symbolically |
| RICC | Riccati facts and one-valley elasticity | Lemmas 3.1, 3.2 | credited to the trureturing dossier and Kripner et al. Section 8; identities checked symbolically |
| EX | α = 3/2, x = y = L/2: exact minimum 0.7482592900465… bits (enclosure [0.748259290046, 0.748259290047]); BEC 0.75; BSC [0.750395924252, 0.750395924253]; lower witness (crossover 1/16 with erasure) [0.748294215378, 0.748294215379]; upper witness (crossover 1/5 with revelation) [0.751193096821, 0.751193096823] | Section 9 | 70-digit outward interval arithmetic and sign-certified bisection (verify.py); numerical upper optimum ≈ 0.75119312 not certified (numerics.py) |
| SCALE | Inflection point x_*/L ≈ 0.80, 0.39, 0.10, 1.2e-3, 3.0e-6, 4.1e-14 at α = 1.35, 1.5, 1.7, 1.9, 1.95, 1.98 | Remark 5.3 | numerical illustration (320-digit, numerics.py); not part of any proof |
| DIR | Hirche arXiv v1 Eqs. (79), (81) should be read with directions reversed (α = 3 example: BEC 0.75 < BSC 0.7925 bits) | Section 10 | elementary; none of the paper's arguments uses those displays |

## Evidence

- [code/verify.py](code/verify.py) → [results/verification.json](results/verification.json): eight symbolic checks, EX enclosures; exits 1 on failure, also under -O.
- [code/numerics.py](code/numerics.py) → [results/numerics.json](results/numerics.json): α_c, 2 log 2, SCALE table, quotient-concavity grid, 60 random mixtures, candidate rule against a grid, phase checks at x = y = L/2; floating point with declared tolerance 1e-9; not a proof.
- [ci/compare_results.py](ci/compare_results.py): output comparison (environment field excluded).
- [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [ENVIRONMENT.txt](ENVIRONMENT.txt): release replay and comparison policy; [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md): internal review; [RESEARCH_GATES.json](RESEARCH_GATES.json), [PRIOR_ART.md](PRIOR_ART.md): prior-art and limitation records; [refs.bib](refs.bib): bibliography.

## Limits

- Cachin's conditional Rényi entropy only; classical side information; binary inputs.
- Extremal values are exact low-dimensional optimisations, not closed formulas; upper optimisers not classified.
- No coding-rate consequence claimed. Near α = 2 the effects occur only at astronomically reliable channels.
- Literature search of limited scope. No human referee, independent reproduction or proof-assistant formalisation.

## Replay and records

Commands in [README.md](README.md). CI: [.github/workflows/replay.yml](.github/workflows/replay.yml). Hashes: [MANIFEST.sha256](MANIFEST.sha256). Licences: [LICENSE.md](LICENSE.md); citation: [CITATION.cff](CITATION.cff).
