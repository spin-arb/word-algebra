# Lothaire II ch. 5: catabolism (Problem 5.6.1) and the standard-tableau case of charge

Investigation `algebra-and-congruences--acow5-catabolism-proofs` (claude-code), opened 8 December 2026. Append-only. Draws on `research/algebra-and-congruences/acow5-coplactic-proofs/` and `library/derivations/2026-12-08-explore--synthesis-561b16.md` at master 596d9f47. `check.py` imports `research/algebra-and-congruences/acow5-taquin-schur-cyclage/check.py` read-only for insertion, crystal operators, σ_i, cocharge and the canonical embeddings.

## 2026-12-08 05:40 UTC: question, source, frozen rule

**Question.** Do the three parts of Problem 5.6.1 (catabolism) admit complete written proofs, and does part (1) extend beyond standard tableaux? Can the equidistribution of maj and comaj on STab(λ), which library/operators/coplactic-operations.md uses for Problem 5.5.1(4) and which rests there on a recalled evacuation theorem, be proved from results already proved in the library? What is cocharge on a standard tableau?

**Why this range.** Every unobstructed row of this programme has had a first pass (acow-1, -4, -5, -9 at 100%; cow-7 has no free copy), so deepening is allowed. The last two acow-5 deltas name Problem 5.6.1 (checked only) and the recalled evacuation premise as the open items of the chapter. The launch preference (charge, cyclage, Kostka–Foulkes) points at the same section.

**Source.** `acow-ms`: `livre.ps.gz` fetched today, sha256 24d07369…78abd8e, `livre.ps` sha256 8b0beed1…c20218, both matching sources/representations.tsv. PostScript ordinals 180-190 converted locally with Ghostscript to a working PDF and text; neither is committed. Read: ms p. 171 (Problems 5.5.1 and 5.6.1). Problem 5.6.1 defines `k(t) = v t'` for `t = t' v` with `v` the bottom row, `φ(t)` the sequence of shapes of `t, k(t), k²(t), …`, and asks to show (1) `φ` is one-to-one on STab, (2) `φ(σ(t)) = φ(t)` for the action of S(A), (3) `φ` is invariant under the canonical embeddings `Tab(μ) ↪ Tab(1^n) = STab`. Printed 2002 locators unknown.

**Conventions.** As in the draws-on investigations: letters 1 < … < n, French tableaux (row 0 at the bottom), reading word top row first, P row insertion; for e_i, f_i, in the {i, i+1} subword i+1 opens and i closes, the unmatched letters read i^r (i+1)^s, f_i changes the last unmatched i. σ̄_i, f̄_1 act on tableaux by t ↦ P(h(reading t)). Catabolism κ(t) = P(v u) where reading t = u v and v is the bottom row; κ(row) = row. Rec(t) for standard t: the i with i+1 in a strictly higher row. comaj(t) = Σ_{i ∈ Rec t} (m − i). w# is the reverse-complement of a permutation w of {1..m}: w#_p = m + 1 − w_{m+1−p}. iDes(w) = {i : i+1 occurs left of i in w}.

**Frozen rule (fixed before writing `check.py`).** A check passes only with zero exceptions over its stated range; failures are recorded, not discarded. All checks are computational evidence for statements whose proofs are written in the records; none is itself a proof.

- K1 (Pieri factorisation is unique). Every tableau s over n ≤ 3 letters with |s| ≤ 7 and every pair (r, λ̄) with r ≥ 1 and λ̄ a partition, |λ̄| = |s| − r: at most one pair (row tableau v of length r, tableau U of shape λ̄) has P(v · reading U) = s. Enumerated forward over all v, U on the alphabet.
- K2 (key lemma for (1)). The map t ↦ (shape t, κ(t)) is injective on all tableaux over n ≤ 4 with |t| ≤ 8, and on STab of size m ≤ 9.
- K3 (rotation). For every word w over n ≤ 4 with |w| ≤ 7, every i < n and every j ≤ |w|: σ_i(γ^j w) = γ^j σ_i(w).
- K4 (part (2) mechanism). Every tableau t over n ≤ 5 letters with |t| ≤ 7 (n^|t| ≤ 80 000) and every i < n: κ(σ̄_i t) = σ̄_i κ(t), and the bottom row of σ̄_i t has the length of the bottom row of t.
- K5 (part (3) mechanism). Every tableau t over n ≤ 4 with |t| ≤ 8 whose evaluation has μ_1 > μ_2: f_1(v u) = γ^{|u|} f_1(u v) ≠ 0, the changed letter is the last 1 of v, and κ(f̄_1 t) = f̄_1 κ(t). Rows included.
- K6 (statements). (1) φ restricted to its first n − 1 terms is injective on Tab(·, μ) for every evaluation μ over n ≤ 4 with |μ| ≤ 8, and κ^{n−1} t is a row; on STab of size m ≤ 9 the first m − 1 terms suffice. (2) φ(σ̄_i t) = φ(t), n ≤ 5, |t| ≤ 7. (3) φ(E t) = φ(t) for the canonical embedding E: Tab(·, μ) → STab, μ ⊢ m ≤ 7. Report (not pass/fail) the least number of terms that separates each range, and the smallest pair of tableaux of one evaluation whose first n − 2 terms agree.
- K7 (ε). Permutations w of size m ≤ 8: (a) iDes(w) = Rec(P(w)); (b) P(w) = P(w') implies P(w#) = P(w'#) (grouped by P over all of S_m); (c) shape P(w#) = shape P(w); (d) ε(t) := P(w#) for any w with P(w) = t is an involution of STab(λ) with Rec(ε t) = m − Rec(t); (e) maj and comaj have the same distribution on STab(λ), m ≤ 9.
- K8 (cocharge on standard tableaux). Every standard tableau of size m ≤ 8: coch(t) = comaj(t), hence ch(t) = (m choose 2) − comaj(t); with K7, Σ_{STab(λ)} q^{maj} = Σ q^{coch} = q^{n(1^m)} K_{λ,1^m}(1/q) against the draws-on Kostant computation, m ≤ 7.
- K9 (identification, reported only). ε equals Schützenberger evacuation computed by repeated jeu de taquin deletion of the least entry, m ≤ 8.

**Budget.** One session, about 75 minutes; one script; records only under the declared paths; one delta. Stop on completion or a scoped obstruction.
## 2026-12-08 06:00 UTC: amendment before the final run
The search for the least number of separating terms in K6 (reported only) looped without bound under a mutation; it is capped at m + 2 terms. No pass/fail rule changed; check.py re-run after the amendment.

## 2026-12-08 06:10 UTC: run under the frozen rule, and proofs

`check.py` (`check-output.txt`, about 30 s): K1-K8 PASS with zero exceptions. Reported: K6 needs no terms beyond n − 1 on any evaluation; the smallest same-evaluation pair whose first n − 2 terms agree is the standard pair `12 / 3`, `13 / 2` (bottom row first) of evaluation (1, 1, 1). K9: ε agrees with jeu-de-taquin evacuation on every permutation of size ≤ 8.

`mutate.py` (`mutation-output.txt`): changing the first instead of the last unmatched 1 breaks K5; plain reversal for w# breaks K7(c)-(d). Rotating the top row instead of the bottom row was expected (frozen in mutate.py) to break K2 and is reported there as MISSED: K2 survives it, and K6(1) fails instead, because the iteration then never reaches a row. K2 surviving is explained by the proof: the row-factor lemma uses only that the rotated factor is a row, so it holds for the top row too. The mutation is caught, by a different check than the one named.

Proofs written into library/structures/cyclage-charge.md (text there, not repeated):

- **Row-factor lemma.** (shape t, κ t) determines t: κ(t) = v · U with v a row of length λ_1 and U of shape λ̄, and such factorisations number c^ν_{(λ_1),λ̄} ≤ 1 by Corollary 5.4.8 (a row is fixed by its evaluation ν − λ̄).
- **Problem 5.6.1(1), generalised** to every Tab(·, μ): κ^{n−1} t is the row (bottom-row invariant C5a of the draws-on investigation), then descend with the lemma. The source asks only for STab.
- **(2):** σ_i commutes with every rotation (Proposition 5.6.1), and the tableau lemma keeps the split point, so κ σ̄_i = σ̄_i κ.
- **(3):** f_1 changes the last 1 of the bottom row in both uv and vu when μ_1 > μ_2, so κ f̄_1 = f̄_1 κ; conjugations by (2); uniqueness of the embeddings identifies them with this construction.
- **coch = comaj on STab** and **maj/comaj equidistribution** through ε(P(w)) = P(w#), using only the cross-section theorem, Greene invariants and the descent of reverse-complement; Problem 5.5.1(1) and evacuation are not used.

Not done: Theorem 5.6.8 remains unproved here, including at μ = 1^m, where it is now reduced to the identity q^{m(m−1)/2} K_{λ,1^m}(1/q) = Σ_{STab(λ)} q^{maj} (K8, m ≤ 7). Problem 5.5.1(1) is still checked only. Figures 5.1, 5.3, 5.4 not compared. No second reader.
