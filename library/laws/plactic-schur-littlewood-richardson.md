# Plactic Schur functions and the Littlewood–Richardson rule as factorisation counting

```toml
id = "plactic-schur-littlewood-richardson"
kind = "law"
notation = "A = {1 < 2 < … < n}; Tab(λ, A) semistandard tableaux of shape λ (French, rows bottom first); STab(λ) standard tableaux; P, Q Schensted insertion and recording tableaux; S_λ(A) = Σ_{t ∈ Tab(λ,A)} t ∈ Z[Pl(A)]; free Schur function S_t = Σ_{Q(w)=t} w ∈ Z⟨A⟩; s_λ the commutative image; y_λ the Yamanouchi tableau (row i filled with i); c^ν_{λμ} defined by s_λ s_μ = Σ c^ν_{λμ} s_ν"
standing = "source-stated (acow Def. 5.4.1, Theorems 5.4.2, 5.4.3, 5.4.5, eq. (5.4.2), Corollaries 5.4.6, 5.4.8, Lemma 5.4.7, Problems 5.4.1-5.4.3); independently-proved here: Problem 5.4.3 (1)-(3) (research/algebra-and-congruences/acow5-coplactic-proofs/, check C12), Theorem 5.4.3, Theorem 5.4.5 by a crystal (tensor-rule) route that differs from the source's biword sorting, Lemma 5.4.7 given Theorem 5.5.1(ii), Corollary 5.4.8; computational-evidence for all items, checks S1-S8 and S15 of research/algebra-and-congruences/acow5-taquin-schur-cyclage/"
statement = "The plactic Schur functions S_λ(A) span a commutative subring of Z[Pl(A)] with S_λ S_μ = Σ_ν c^ν_{λμ} S_ν. Equivalently, for every tableau t of shape ν over A, the number of factorisations t = t' · t'' in Pl(A) with shapes λ, μ equals c^ν_{λμ}, independent of t and of n. With the Yamanouchi cross-section this becomes c^ν_{λμ} = #{t ∈ Tab(λ) : reading(t) · reading(y_μ) is Yamanouchi of evaluation ν}."
hypotheses = ["A a finite totally ordered alphabet", "S_ν(A) = 0 when the length of ν exceeds |A|"]
sources = ["acow / acow-ms ms pp. 154-159, ch. 5 sec. 5.4: Definition 5.4.1, Theorem 5.4.2, Theorem 5.4.3, Lemma 5.4.4, Theorem 5.4.5 with eqs. (5.4.1)-(5.4.3), illustration p. 158, Corollary 5.4.6, Lemma 5.4.7, Corollary 5.4.8 and example p. 159", "acow-ms ms p. 170, Problems 5.4.1, 5.4.2, 5.4.3 (statements only)", "acow-ms ms p. 172, Notes (Schützenberger 1977 for this proof; Pieri rule)", "printed 2002 locators unknown; acow-errata lists nothing for ch. 5"]
dependencies = ["library/structures/plactic-monoid.md", "library/laws/knuth-equivalence-cross-section.md", "library/constructions/schensted-insertion.md", "library/derivations/robinson-schensted/robinson-schensted.md", "library/operators/coplactic-operations.md", "research/algebra-and-congruences/acow5-taquin-schur-cyclage/"]
```

## Objects

Write `ξ_1, …, ξ_n` for commuting variables and `w ↦ ξ^{ev(w)}` for the commutative image of a word. The Schur polynomial `s_λ(ξ_1, …, ξ_n)` is the sum of the commutative images of the tableaux of shape `λ` over `A` (acow Definition 5.4.1, ms p. 154). The chapter lifts it twice:

- to the plactic algebra, `S_λ(A) = Σ_{t ∈ Tab(λ,A)} t`, a sum of normal forms of `Pl(A)`;
- to the free algebra, one lift for each standard tableau `t` of shape `λ`: `S_t = Σ_{Q(w) = t} w`, the sum of a **coplactic class** (the words with recording tableau `t`).

By Robinson–Schensted, `w ↦ P(w)` maps the coplactic class of `t` bijectively onto `Tab(λ, A)`, so every `S_t` projects onto `S_λ(A)` (ms p. 155).

Three identities on ms p. 155 are the commutative shadows of bijections in sec. 5.3. Summing over all words gives `1/(1 − (ξ_1 + … + ξ_n)) = Σ_λ f^λ s_λ`, where `f^λ = |STab(λ)|`. Degree by degree, this says `n^m = Σ_{λ ⊢ m} f^λ · |Tab(λ, A)|` (check S2: n ≤ 4, m ≤ 7). The Cauchy identity (Theorem 5.4.2) `Π_{i,j} 1/(1 − ξ_i η_j) = Σ_λ s_λ(ξ) s_λ(η)` comes from Knuth's correspondence between monomials in biletters and pairs of tableaux of the same shape. Coefficientwise it says that the number of ℕ-matrices with row sums `α` and column sums `β` is `Σ_λ K_{λα} K_{λβ}`, where `K` counts tableaux by shape and evaluation (check S1: 909 pairs of evaluations, n ≤ 3, degree ≤ 5). Schur's identity, the sum over all `λ` of the commutative tableau series, is Theorem 5.3.10 restated.

## Theorem 5.4.3: a product of an interval-split shuffle is saturated

Split `A = A' ⊔ A''` with every letter of `A'` below every letter of `A''`. For `t' ∈ Tab(A')` and `t'' ∈ Tab(A'')`, the set `{w : w|_{A'} ≡ t', w|_{A''} ≡ t''}` is a union of plactic classes. These are the words in the shuffle of `t'` with the plactic class of `t''`. The tableaux among them are those whose restriction to `A'` equals `t'` and whose restriction to `A''` inserts to `t''` (ms p. 156).

*Proof.* `A'` and `A''` are intervals. Restriction to an interval descends through `≡` (acow Lemma 5.4.4, proved in library/laws/knuth-equivalence-cross-section.md). So if `w ≡ v`, then `w|_{A'} ≡ v|_{A'}` and `w|_{A''} ≡ v|_{A''}`. The defining conditions therefore depend only on the class of `w`. The tableau of `A'` is itself a subtableau, because the letters of `A'` are the smallest. Their boxes form a lower-left subdiagram, and that subdiagram is a tableau equal to `P(t|_{A'})`. ∎ (Check S3: every Knuth move from every word over n ≤ 4 letters, length ≤ 7 for n ≤ 3 and ≤ 6 for n = 4, for every split, 55 580 moves, stays inside its set. The sets are unions of P-fibres.)

## Theorem 5.4.5: the plactic Littlewood–Richardson rule

**Statement.** `S_λ(A) S_μ(A) = Σ_ν c^ν_{λμ} S_ν(A)` in `Z[Pl(A)]`, and the plactic Schur functions commute. Equivalently, for each `t ∈ Tab(ν, A)`, `c^ν_{λμ} = #{(t', t'') ∈ Tab(λ, A) × Tab(μ, A) : P(t' t'') = t}`. The number does not depend on which `t` of shape `ν` is chosen (ms pp. 156–157).

**Proof given here (crystal route; the source sorts biwords instead).** It uses the coplactic operators `e_i, f_i` of library/operators/coplactic-operations.md.

1. *The product of two coplactic classes is a union of coplactic classes.* Let `w = w' w''`. Bracketing of `i+1` before `i` is a parenthesis matching, with `i+1` as an opener and `i` as a closer. An unmatched `i` of `w'` stays unmatched in `w`, because only letters to its left could close it. An `i` of `w''` that is unmatched in `w''` may be matched in `w` by a leftover `i+1` of `w'`. The matching is greedy from the left, so those leftover openers consume the *leftmost* unmatched closers of `w''`. Hence the rightmost unmatched `i` of `w` is either the rightmost unmatched `i` of `w''`, or, if `w''` has none left, the rightmost unmatched `i` of `w'`. So `f_i(w' w'')` is `w' f_i(w'')` or `f_i(w') w''`. Symmetrically, unmatched `i+1`'s of `w''` stay unmatched, and those of `w'` lose their *rightmost* members to closers in `w''`. So `e_i(w'w'')` is `e_i(w') w''` or `w' e_i(w'')`. By Theorem 5.5.1(i), `e_i` and `f_i` preserve `Q`. So the set `C_{t'} C_{t''} = {w'w'' : Q(w') = t', Q(w'') = t''}` is closed under every `e_i` and `f_i`, and is therefore a union of connected components of the crystal graph. By Proposition 5.5.2(i) these components are coplactic classes. So `S_{t'} S_{t''} = Σ_{t ∈ T} S_t` for a set `T = T_n(t', t'')` of standard tableaux. Moreover `T_n` is the set of members of `T_N` (any `N ≥ n`) with at most `n` rows. A coplactic class over `n` letters lies inside the class over `N` letters with the same recording tableau, and a class over `n` letters is non-empty exactly when its shape has at most `n` rows.
2. *Projection.* `S_t ↦ S_{shape(t)}(A)` under `Z⟨A⟩ → Z[Pl(A)]`, so `S_λ S_μ = Σ_ν d_ν S_ν` with `d_ν = #{t ∈ T : shape(t) = ν}` ≥ 0.
3. *Identification and commutation.* Take first `n` at least `|λ| + |μ|`, so that no shape is lost. In `n` variables the `s_ν` with `ℓ(ν) ≤ n` are linearly independent. The monomial `ξ^ν` occurs in `s_ν` with coefficient 1, through the tableau `y_ν`. Any other tableau of shape `ν` has an evaluation strictly below `ν` in dominance order, because letters `≤ k` occupy only the bottom `k` rows. Taking commutative images, `s_λ s_μ = Σ d_ν s_ν`. So `d_ν = c^ν_{λμ}` for `ℓ(ν) ≤ n`, and `S_ν(A) = 0` otherwise. For a smaller alphabet, step 1 shows that the members of `T` of each shape with at most `n` rows are unchanged, so `d_ν = c^ν_{λμ}` holds for every `n`. The same holds for `S_μ S_λ`, and `s_λ s_μ = s_μ s_λ`, so the two plactic products have equal coefficients.
4. *Factorisations.* The coefficient of a tableau `t` in `S_λ S_μ = Σ_{t',t''} P(t't'')` is the number of factorisations of `t`. Step 3 says it equals `c^ν_{λμ}` for every `t` of shape `ν`. ∎

The symmetry of `s_λ` is not used. Step 3 needs only triangularity.

Check S4 compares the factorisation counts in `Pl(A)`, for n ≤ 4 and |λ|+|μ| ≤ 6, with `c^ν_{λμ}` computed independently: it multiplies Schur polynomials in |λ|+|μ| variables and extracts coefficients by dominance triangularity. It covers 61 726 (λ, μ, t) instances, all equal, and both orders of multiplication agree. A mutation that transposes `μ` in the independent computation makes S4 fail.

**The index set `T` (eq. (5.4.2), source-stated).** The source identifies `T(t', t'')`: it is the set of standard `t` whose entries `≤ p` form `t'` and whose entries `> p`, read as a word, are plactically congruent to `t''` shifted by `p = |t'|`. Check S5 covers all `t', t''` with |t'|, |t''| ≤ 3 over n = 2, 3, 128 products. Each product set is the union of the predicted coplactic classes. The illustration on ms p. 158 (`t' = t''` = the row-consecutive standard tableau of shape (2,1)) has 8 tableaux, as listed.

## Corollary 5.4.6 (Pieri) and Lemma 5.4.7 (Yamanouchi class)

**Pieri, source-stated.** `S_λ S_(k)` is the sum of `S_ν` over the shapes `ν` obtained from `λ` by adding `k` boxes, no two in one column. `S_λ S_(1^k)` is the same with no two in one row (ms p. 158). Check S6: 320 products in `Z[Pl(A)]`, n ≤ 4, |λ| + k ≤ 7. Each product is multiplicity-free and has exactly the predicted support. Multiplicity-freeness is what Lemma 5.6.6(iv) later uses.

**Lemma 5.4.7.** A word `w` is **Yamanouchi** if every suffix `v` has `|v|_1 ≥ |v|_2 ≥ … ≥ |v|_n`. *The Yamanouchi words of evaluation `λ` form one plactic class, that of `y_λ`* (ms pp. 158–159).

*Argument.* (a) A word is Yamanouchi if and only if `e_i(w) = 0` for all `i`. An unmatched `i+1` at position `p` exists exactly when the suffix from `p` contains more `i+1`'s than `i`'s: in a parenthesis matching an opener is unmatched precisely when its suffix has an excess of openers. (b) Whether `e_i(w) = 0` depends only on the class of `w`. This is the nullity half of Theorem 5.5.1(ii), source-stated and checked exhaustively in S9. (c) A tableau is Yamanouchi exactly when row `i` consists of `i`'s. Its top row must consist of the largest letter that occurs, and so on downwards. So `y_λ` is the only Yamanouchi tableau of evaluation `λ`, and the cross-section theorem finishes the proof. ∎ The source instead checks directly that each Knuth move preserves the Yamanouchi property. Check S7: for |λ| ≤ 8, the Knuth closure of `y_λ` equals the set of Yamanouchi words of evaluation `λ`.

**Corollary 5.4.8.** `c^ν_{λμ} = #{t ∈ Tab(λ) : reading(t)·reading(y_μ) is Yamanouchi of evaluation ν}` (ms p. 159).

*Proof.* By Theorem 5.4.5 with `t = y_ν`, `c^ν_{λμ}` counts pairs `(t, t')` of shapes `λ, μ` with `P(t t') = y_ν`. By Lemma 5.4.7 this means that `t t'` is Yamanouchi of evaluation `ν`. A suffix of a Yamanouchi word is Yamanouchi, so `t'` is a Yamanouchi tableau of shape `μ`. It equals `y_{ev(t')}`, and its shape forces `ev(t') = μ`, so `t' = y_μ`. ∎ The example on ms p. 159, `c^{431}_{32,21} = 2`, has exactly the two tableaux shown there: bottom rows `112` and `113` with top rows `23` and `22`. Check S8 confirms the identity for all 139 pairs with |λ|+|μ| ≤ 6.

**Classical form.** If `t'` and `t''` are chosen as standardised Yamanouchi tableaux, the members of `T` become, after the entries of `t'` are erased and the entries of `t''` relabelled, the skew Yamanouchi (Littlewood–Richardson) tableaux of shape `ν/λ` and evaluation `μ` (ms p. 159). This is source-stated and not separately checked here.

## Problems 5.4.1–5.4.3 (statements are source-stated; 5.4.3 solved here)

- 5.4.1: products of two rectangular Schur functions are multiplicity-free. Check S15 covers `(k^l)` and `(r^s)` with `kl + rs ≤ 9`: all coefficients are 0 or 1. The requested graphical description is not attempted.
- 5.4.2: `h_μ = Σ_λ K_{λμ} s_λ` with `K_{λμ} = |Tab(λ, μ)|`. Check S15 covers m ≤ 6 by expanding products of one-row Schur polynomials.
- 5.4.3 (power sums and character tables), solved in research/algebra-and-congruences/acow5-coplactic-proofs/. (1) Since `H(t)E(−t) = 1`, `H'(t)E(−t) = H'(t)/H(t) = (log H)'(t) = Σ_i x_i/(1 − t x_i) = Σ_{k≥1} p_k t^{k−1}`. (2) The coefficient of `t^{m−1}` gives `p_m = Σ_{k=0}^{m−1} (−1)^k (m−k) h_{m−k} e_k`. By Pieri (Corollary 5.4.6), `h_{m−k} e_k = s_{(m−k,1^k)} + s_{(m−k+1,1^{k−1})}` for `1 ≤ k ≤ m−1`, and the sum telescopes to `Σ_{k=0}^{m−1} (−1)^k s_{(m−k,1^k)}`. (3) Expanding `p_μ = Π_j p_{μ_j}` by (2) and multiplying in the Schur basis with Littlewood–Richardson coefficients, each counted as the number of factorisations `y_ν = t' t''` in `Pl(A)` (Theorem 5.4.5), gives the character tables of `S_n`, `n ≤ 6`. Check C12 confirms (1) and (2) as polynomial identities in up to 6 variables to degree 8, and the tables entry by entry against an independent Frobenius computation (coefficient of `x^{λ+δ}` in `a_δ p_ρ`), with column orthogonality `Σ_λ χ^λ_ρ χ^λ_σ = z_ρ δ_{ρσ}`. The `S_6` table is printed in that investigation's `check-output.txt`.

## What descends, and what this adds

- Theorem 5.4.3 is a statement about two quotients at once. The pair of restrictions to complementary *intervals* descends, so its fibres are saturated. For non-interval subalphabets restriction does not descend (`13`, `31` from `132 ≡ 312`; knuth-equivalence-cross-section). The interval hypothesis is therefore essential.
- Step 1 of the proof above is a self-contained fact about the free monoid: *coplactic classes multiply like a basis of a subring*. The concatenation `C_{t'} C_{t''}` is a disjoint union of coplactic classes, because `e_i` and `f_i` act on a concatenation through one factor at a time. Plactic classes do not behave like this. A product of two plactic classes is a single plactic class, since `≡` is a congruence. Coplactic classes are not congruence classes, yet their products still decompose exactly.
