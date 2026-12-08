# Lothaire II chapter 5, sections 5.4-5.6: plactic Schur functions, coplactic operations, cyclage and charge

Investigation `algebra-and-congruences--acow5-taquin-schur-cyclage` (claude-code), opened 8 December 2026. Append-only. The slug was chosen before reading; the chapter has no jeu-de-taquin section (sections 5.4-5.6 are Schur functions and the Littlewood-Richardson rule, coplactic operations, cyclage and canonical embeddings), so the declared path `library/constructions/jeu-de-taquin.md` is not used.

## 2026-12-08 04:40 UTC: question, source, frozen rule

**Question.** What do acow ch. 5 secs. 5.4-5.6 build on the plactic cross-section, which operations descend through or commute with the Knuth congruence, under what hypotheses, and which stated results survive exhaustive finite checking?

**Why this range.** Surface row acow-5 is the least-covered row under this programme (48%, 14 of 29 pp.); the uncited pages are 151, 155, 157-168, 171-172 (cited set from the records at master 48a2043). Rows cow-7 (no free copy) and acow-9 (100%) are the programme's other rows. The 0% rows acow-3, acow-4 and acow-11 belong to other programmes.

**Source.** `acow-ms` (`livre.ps.gz` sha256 24d07369…78abd8e; `livre.ps` sha256 8b0beed1…c20218; both re-checked on retrieval today). PostScript ordinals 154-184 converted locally with Ghostscript 10 to a working PDF and text; neither is committed. Manuscript pp. 153-172 (sec. 5.3 end, 5.4, 5.5, 5.6, Problems 5.4.1-5.6.1, Notes). Printed 2002 locators unknown. Errata file `acow-errata` (sha256 6c43cd6e…cc7d4) re-checked: it lists nothing for chapter 5.

**Conventions (from the manuscript, pp. 144-154 and the records at 48a2043).** Letters 1 < 2 < … < n. Tableaux in French notation, rows bottom first; reading word top row first. P is row insertion, Q the standard recording tableau.

**Frozen rule (fixed before running `check.py`).** Each check passes only with zero exceptions over its stated range; any failure is recorded, not discarded. A finite check supports or refutes; general claims rest on the written arguments in the records.

- S1 Theorem 5.4.2 (Cauchy): for n ≤ 3 and every pair of evaluations α, β of total degree ≤ 5, #N-matrices with row sums α, column sums β equals Σ_λ K_{λα}K_{λβ} (K = tableau counts).
- S2 identity after Def. 5.4.1: n^m = Σ_λ f^λ #Tab(λ, n, m) for n ≤ 4, m ≤ 7.
- S3 Theorem 5.4.3: for A = {1..n}, n ≤ 4, split A' = {1..k}, A'' = {k+1..n}, all words of length ≤ 7: the set {w : P(w|A') = t', P(w|A'') = t''} is closed under Knuth moves for every (t', t'').
- S4 Theorem 5.4.5: for n ≤ 4 and |λ|+|μ| ≤ 6, plactic Schur functions commute in Z[Pl(A)] and the number of factorisations t = t't'' (shapes λ, μ) is the same for every t ∈ Tab(ν, A), and equals c^ν_{λμ} computed independently (Schur polynomial product in |λ|+|μ| variables, extraction by dominance triangularity).
- S5 (5.4.2): for p+q ≤ 6 and words over n ≤ 3 letters, {w'w'' : Q(w') = t', Q(w'') = t''} is a union of coplactic classes indexed by the standard tableaux described; the illustration (t' = t'' = shape (2,1), row-consecutive) gives the listed number of tableaux.
- S6 Corollary 5.4.6 (Pieri) for |λ| + k ≤ 7, n ≤ 4.
- S7 Lemma 5.4.7: Yamanouchi words of evaluation λ form one plactic class with tableau y_λ, |λ| ≤ 8.
- S8 Corollary 5.4.8 and the example c^{431}_{32,21} = 2 with the two tableaux shown.
- S9 Theorem 5.5.1 (i) and (ii) for e_i, f_i, σ_i on all words over n ≤ 4 with n^m ≤ 70 000; the worked example on p. 160 reproduced.
- S10 Proposition 5.5.2: highest-weight words (all e_i = 0) are exactly Yamanouchi words; connected components are coplactic classes; for Yamanouchi y of evaluation λ, max{p : f_i^p y ≠ 0} = λ_i − λ_{i+1}; same-shape classes are isomorphic coloured graphs via (P, t) ↦ (P, t̃); different shapes are not.
- S11 Proposition 5.6.1, Theorem 5.6.3 and Corollary 5.6.4 over the S9 range.
- S12 Cocharge: (a) the reading direction of the circular algorithm that gives the p. 165 value 9 for 23141213142 and value 0 on rows; (b) independence of the dominating permutation; (c) Lemma 5.6.6 (ii)-(iv) and (i); (d) max cocharge over an evaluation equals n(μ) = Σ(i−1)μ_i (sorted).
- S13 Theorem 5.6.7 (i)-(iii) for |μ| ≤ 7, n ≤ 4: cyclage graph on Tab(·, μ) is a tree rooted at the row; permuted evaluations give isomorphic trees; the shape-preserving C-commuting embedding exists and is unique.
- S14 Theorem 5.6.8 against an independent Kostka-Foulkes computation (Lusztig's q-analogue of Kostant's multiplicity formula), all λ, μ ⊢ m, m ≤ 7.
- S15 Problems 5.4.1, 5.4.2, 5.5.1 (1), (2b), (4) and 5.6.1 (1)-(3), as finite checks of the problem statements (problem statements are source-stated; nothing here is a solution unless a record says so).

**Budget.** One session, about four hours; one script; records only under the declared paths; one delta. Stop on completion or a scoped obstruction.

## 2026-12-08 05:20 UTC: run under the frozen rule

`check.py` run once: every check S1-S15 PASS (`check-output.txt`, about 40 s). Mutation runs (`mutate.py`, output `mutation-output.txt`) show discrimination: bracketing `i (i+1)` instead of `(i+1) i` fails S9; transposing μ in the independent LR computation fails S4; cocharge in place of charge fails S14 at λ=(2), μ=(1,1); a strict first Knuth relation fails S7. S12c still passes under the strict relation, as expected, because a weaker relation has fewer moves to check.

Resolved under the rule:
- S12a: the leftward scan from ∞ reproduces the p. 165 value 9; the rightward scan gives 10 and is nonzero on rows. The reading "clockwise" in the source corresponds to the leftward scan.
- S15 Problem 5.5.1(4): Σ q^{maj} over STab(λ) matches the cocharge normalisation q^{m(m−1)/2} K_{λ,1^m}(1/q) for every λ ⊢ m ≤ 7 and fails the literal "K_{λ,1^m}(q)" with K as normalised in Theorem 5.6.8. Recorded as a normalisation mismatch between the problem and Theorem 5.6.8, not as an error in the major-index identity.
- S13 scope: S13(ii) was widened before the run to every evaluation over n = 2..4 (not only partitions); S13b (μ_i = μ_j + 1) is therefore a subset and is reported separately.

## 2026-12-08 05:40 UTC: records

Written: `library/laws/plactic-schur-littlewood-richardson.md`, `library/operators/coplactic-operations.md`, `library/structures/cyclage-charge.md`. Independent proofs: Theorem 5.4.3; Theorem 5.4.5 by the crystal tensor rule (the source sorts biwords); Lemma 5.4.7 given 5.5.1(ii); Corollary 5.4.8; Proposition 5.5.2 given 5.5.1; Proposition 5.6.1 (full cases); cocharge well-definedness; coch(wx) = coch(xw) − 1; Theorem 5.6.7(i). Source-stated with exhaustive evidence only: Theorem 5.5.1, the braid relation of 5.6.3, Lemma 5.6.6(ii) and (iv), Theorem 5.6.7(ii)-(iii), Theorem 5.6.8 (source omits the proof), eq. (5.4.2), Pieri, max cocharge = n(μ). Not attempted (`unknown`): Problems 5.4.3, 5.5.1(2a)(2c)(3), proofs of 5.6.1; Figures 5.1, 5.3, 5.4 not compared item by item. Pages now cited: 153-168 and 170-172 of the chapter; p. 151 (sec. 5.3) remains uncited by this investigation.
