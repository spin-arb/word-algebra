# Lothaire II ch. 5: proofs for the coplactic, braid and cocharge results left source-stated

Investigation `algebra-and-congruences--acow5-coplactic-proofs` (claude-code), opened 8 December 2026. Append-only. Draws on `research/algebra-and-congruences/acow5-taquin-schur-cyclage/` at master 7039f2ad (its `check.py` is imported read-only for insertion, the crystal operators and cocharge).

## 2026-12-08 03:10 UTC: question, source, frozen rule

**Question.** Which results of acow ch. 5 that the previous investigation left source-stated, checked only, or unattempted admit complete written proofs here, which source arguments have gaps or hidden hypotheses, and which survive exhaustive checking? In scope: Theorem 5.5.1 (i)-(ii); the braid relation (5.6.3) and Lemma 5.6.2; Lemma 5.6.6 (ii) and (iv); max cocharge = n(μ); Theorem 5.6.7 (ii)-(iii); Problems 5.4.3 (1)-(3) and 5.5.1 (2a), (2c), (3); Lemma 5.3.4 on ms p. 151 (the only page of the chapter not yet cited).

**Why this range.** Every unobstructed row of this programme has had a first pass (acow-1, -4, -5, -9 at 97-100%; cow-7 has no free copy). acow-5 is the programme's least-covered row (97%) and its verified column is partial, with the proofs above recorded as source-stated or `unknown` in library/operators/coplactic-operations.md and library/structures/cyclage-charge.md.

**Source.** `acow-ms`: `livre.ps.gz` re-fetched today, sha256 24d07369…78abd8e, `livre.ps` sha256 8b0beed1…c20218, both matching sources/representations.tsv. PostScript ordinals 145-186 converted locally with Ghostscript to a working PDF and text; neither is committed. Pages read: ms pp. 151 (Lemma 5.3.4), 160-172. Printed 2002 locators unknown; acow-errata lists nothing for ch. 5.

**Conventions.** As in the draws-on investigation: letters 1 < … < n, French tableaux, reading word top row first, P row insertion, Q recording tableau; Knuth relations xzy ≡ zxy (x ≤ y < z) and yxz ≡ yzx (x < y ≤ z). For e_i, f_i: in the {i, i+1} subword, i+1 is an opener and i a closer; the unmatched letters read i^r (i+1)^s.

**Frozen rule (fixed before writing `check.py`).** A check passes only with zero exceptions over its stated range; failures are recorded, not discarded. C1 is an exhaustive check of a finite statement that the written argument reduces Theorem 5.5.1(ii) to; that reduction is part of the proof and is written in the record. Every other check is computational evidence.

- C1 (local lemma for 5.5.1(ii)). Alphabet {1..8}, every i in 1..7, every word T of length 3 and every Knuth rewrite T' of T: (r, s)(T) = (r, s)(T'); for h ∈ {e_i, f_i}, h(T) = 0 iff h(T') = 0, and otherwise P(h(T)) = P(h(T')).
- C2 (tensor rule). Words u, v over n ≤ 3 with |uv| ≤ 8, every i: f_i(uv) = u f_i(v) if r(v) > s(u), else f_i(u) v; e_i(uv) = e_i(u) v if s(u) > r(v), else u e_i(v); and (r, s)(uv) = (r(u) + r(v) − min(s(u), r(v)), s(u) + s(v) − min(s(u), r(v))).
- C3 (tableau lemma). Every tableau t over n ≤ 5 letters with |t| ≤ 8 and every i: if f_i(reading t) ≠ 0 (resp. e_i), it is the reading word of a tableau of the same shape, and the changed letter is the last i (resp. first i+1) of its row.
- C4 (Theorem 5.5.1, full range of S9 repeated on the new proof route): the composite of C1-C3 is not rechecked; instead (i) and (ii) are rechecked on all words over n ≤ 3 with m ≤ 8.
- C5 (braid proof). Every tableau t over n ≤ 5, |t| ≤ 8, not a row: iterating κ(t) = P(v u) for t = u v (v the bottom row), after k steps every letter ≤ k+1 lies in the bottom row, and the (n−1)-th iterate is a row. Also the word form of Lemma 5.6.2: for ξ = (σ_i σ_{i+1})^3 and every word w over n ≤ 4 with m ≤ 7 and every j ≤ m, ξ(w) = w iff ξ(P(γ^j w)) = P(γ^j w) (σ acting on tableaux through reading words).
- C6 (cocharge under the four kinds of Knuth move, partition evaluations over n ≤ 4, m ≤ 9). For each Knuth rewrite w → w' at positions p..p+2: if the swapped letters differ by ≥ 2, the label of every position is the same after transporting positions by the swap; if the triple is a b a ↔ b a a or b a b ↔ b b a with b = a + 1, the labels outside the triple agree and the multisets of labels on the triple agree.
- C7 (max cocharge). Every partition evaluation μ over n ≤ 4, m ≤ 9: max coch over words of evaluation μ equals n(μ); among tableaux the maximum is attained only by y_μ (row i all i's); the j-th extracted standard subword has length μ'_j.
- C8 (Theorem 5.6.7(ii) commutation). Every evaluation μ over n ≤ 4, m ≤ 8, with μ_1 > μ_2, and every tableau t of evaluation μ that is not a row: f_1(γ(reading t)) = γ(f_1(reading t)) ≠ 0, and C(f̄_1 t) = f̄_1 C(t). Also record the smallest word (not a tableau) on which f_1 γ ≠ γ f_1, to show the tableau hypothesis is used.
- C9 (Problem 5.5.1(2a)). n ≤ 3, every composition I of m ≤ 7: the set of words with Des(w) = Des(I) equals the disjoint union of the Q-fibres over standard t with Rec(t) = Des(I).
- C10 (Problem 5.5.1(2c)). Every composition I of m ≤ 6 and λ ⊢ m: the coefficient of s_λ in the commutative image r_I, computed by polynomial expansion in m variables and dominance-triangular extraction (not via tableaux), equals the number of Yamanouchi words of evaluation λ with descent composition I.
- C11 (Problem 5.5.1(3)). n ≤ 3, words of length m ≤ 5, q-degree ≤ 12: compare Σ_m (q)_m^{-1} Σ_{|w|=m} q^{maj(w)} w with the truncated noncommutative products Π_k Π_i (1 − q^k a_i)^{-1} in the four orders (k increasing or decreasing left to right, i increasing or decreasing). Report which orders match; also the same for q^{comaj}. The printed arrow (ms p. 171) is over the k-product pointing right.
- C12 (Problem 5.4.3). (1) and (2) as polynomial identities in n ≤ 6 variables up to degree 8. (3) Character tables of S_n, n ≤ 6, computed as the problem says: p_μ = Π p_{μ_j}, each p_k expanded by (2) in hooks, products expanded in the Schur basis by Littlewood-Richardson coefficients counted as tableau factorisations (the source's Theorem 5.4.5 definition); compared entry by entry with an independent Frobenius computation (coefficient of x^{λ+δ} in a_δ p_μ) and checked for column orthogonality Σ_λ χ^λ_ρ χ^λ_σ = z_ρ δ_{ρσ}.
- C13 (Lemma 5.3.4, p. 151). Every biword (u, v) ∈ {1..3}^m × {1..3}^m, m ≤ 6: P(v') and P(u'') have the same shape.

**Budget.** One session, about four hours; one script; records only under the declared paths; one delta. Stop on completion or a scoped obstruction.

## 2026-12-08 03:25 UTC: run under the frozen rule

`check.py` run once (`check-output.txt`, about 15 s): C1-C10, C12, C13 PASS with zero exceptions. C11 is reported, as frozen, as which product orders match:

| order of the factors (1 − q^k a_i)^{-1} | Σ q^{maj(w)} w/(q)_m | Σ q^{comaj(w)} w/(q)_m |
|---|---|---|
| k increasing, i increasing (the printed arrow) | no | yes |
| k increasing, i decreasing | no | no |
| k decreasing, i increasing | yes | no |
| k decreasing, i decreasing | no | no |

Here comaj(w) = Σ_{p ∈ Des(w)} (m − p). Smallest witness: w = 213 (m = 3): maj 1, comaj 2. For m ≤ 2 the two statistics coincide, so the discrepancy first appears at length 3.

C8's smallest word on which f_1 γ ≠ γ f_1 is `11` (f_1 γ(11) = 12, γ f_1(11) = 21), so the tableau hypothesis in the proof of Theorem 5.6.7(ii) is used.

`mutate.py` (`mutation-output.txt`): bracketing i(i+1) breaks C1 at 121 ↔ 211; the rightward cocharge scan breaks C7; moving the top row instead of the bottom row breaks C5a; using f_2 in place of f_1 breaks C8. All four discriminate.

## 2026-12-08 03:40 UTC: proofs and findings

Written into the records (proof text there, not repeated here):

- **Theorem 5.5.1(ii), proved.** Tensor rule (C2, proved in the record) reduces f_i(αTβ) to α f_i(T) β or a change outside T at a letter determined by (r, s) of α, T, β. So the theorem follows from the finite local lemma for Knuth triples; the local lemma depends only on the order type of the triple relative to i, i+1, which is realised over {1..8} with i = 4, and C1 checks it exhaustively. The nullity half (h(w) = 0 iff h(w') = 0) is part of the statement proved.
- **Theorem 5.5.1(i), proved** by a route different from the source's standardisation argument: tableau lemma (f_i, e_i send a tableau reading word to the reading word of a tableau of the same shape; written proof, C3) + (ii) gives shape(P(h u)) = shape(P(u)); the tensor rule gives that every prefix of h(w) is a prefix of w or h of a prefix; Q is the sequence of prefix shapes.
- **Braid relation (5.6.3): source argument confirmed, with one repair.** Lemma 5.6.2 as stated is about a single cyclic shift of a tableau; the iteration t ↦ P(vu) needs its word form (ξ(w) = w iff ξ(P(γ^j w)) = P(γ^j w) for every j), which holds by the same two-line argument because Proposition 5.6.1 holds on all words. Iterating 5.6.2 literally would give repeated cyclage, a different map. The bottom-row invariant is proved (C5a).
- **Lemma 5.6.6(ii), proved** by a position correspondence through the labelling run; the source's "one checks" cases (a b a ↔ b a a, b a b ↔ b b a with b = a+1) need the observation that external scans always reach the right-hand letters of the triple first; in the b a b case the correspondence of the two b's is state-dependent, so labels are preserved as a multiset on the triple, not position by position (C6).
- **Lemma 5.6.6(iv)**: the source's step "w and w' are tableaux" is justified (removing the first letter of the top row leaves a tableau); proof accepted.
- **max coch = n(μ), proved**; among tableaux the maximum is attained only by y_μ (C7).
- **Theorem 5.6.7(ii), proof completed**: the source's "clearly commutes" is f_1 γ = γ f_1 on non-row tableaux with μ_1 > μ_2, proved by the bracketing; false on general words (witness 11). (iii) needs at least m letters (STab of size m lies in Tab(A) only when |A| ≥ m); hidden hypothesis recorded.
- **Problem 5.5.1(2a), (2c), solved; (3) solved for the corrected order** (k decreasing left to right); as printed, the product gives comaj. Commutative image (4) is unaffected.
- **Problem 5.4.3 (1)-(3) solved**; S_6 table in check-output.txt.
- **Lemma 5.3.4 (p. 151)**: source proof read and accepted; C13 evidence.

Not done: Problem 5.6.1 (catabolism) proofs; Theorem 5.6.8 remains unproved in the source and here; Figures 5.1, 5.3, 5.4 not compared.
