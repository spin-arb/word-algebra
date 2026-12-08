# Rational systems, semigroup isomorphism and the necessary conditions for compactness (acow ch. 13, secs. 13.2.2 and 13.5)

Investigation `equations-and-constraints--acow13-isomorphism-necessary-conditions` (session 1abe4cc79d33, claimed 2026-12-08T02:42Z). Draws on `library/laws/ehrenfeucht-compactness.md` and `research/equations-and-constraints/independent-systems-denominator` at 7b8312c2.

## Source pin

acow, representation `acow-ms` (sources/representations.tsv): gzip sha256 `24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e`, re-verified on retrieval 2026-12-08. Chapter 13 = manuscript pp. 391-416 = PostScript pages 401-426 (sources/navigation.tsv). Working copy: Ghostscript `pdfwrite` of PS pages 401-426, then `pdftotext -layout`; sha256 of the text `cee44a89d20cd28b8bd7f12a2fbe647236acdf0745337c5a17ce8a711084786e`; not committed. The extraction drops the ligature letters (c, fi, ff) and most relation symbols, so manuscript pp. 399, 406, 412 and 413 were also rendered at 110 dpi and read visually. Printed-edition locators: unknown throughout.

## Source items in scope (paraphrased, not transcribed)

- p. 397, sec. 13.2.2: Lemma 13.2.3 (a rational relation, read as a system, has an effectively findable equivalent finite subsystem; proof deferred to Problem 13.2.3); Theorem 13.2.4 (isomorphism of X⁺ and Y⁺ is decidable for finite X, Y ⊆ A⁺), proved by reducing to bases of equal cardinality, enumerating bijections, and using compactness with Lemma 13.2.3; test sets defined.
- p. 398: Theorem 13.2.5 (finite test sets) with proof; Lemma 13.2.6 (deciding whether L₁ is a test set of L₂, via Makanin; Problem 13.2.4); Theorem 13.2.7 (agreement of two endomorphisms on a finitely generated monoid of endomorphisms applied to w is decidable).
- p. 399: the DT0L problem (13.2.2) and Corollary 13.2.8 (decidable); the DT0L language equivalence problem is undecidable (source-stated); start of sec. 13.3 (motivation, defect effect n - t).
- p. 406, sec. 13.5.1: Theorem 13.5.1 ((i) closure under isomorphic images, subsemigroups, finite direct products; (ii) failure for morphic images and infinite direct products) with the congruences θ_k on Fin(A*) (X θ_k Y iff X ∪ A^[k) = Y ∪ A^[k), A^[k) the words of length at least k) and the separation claim "Xθ_k ≠ Yθ_k for k = max{|X|, |Y|}"; Example 13.5.2 (a_i ↦ a^i b embeds a countably generated free semigroup).
- p. 407: Example 13.5.3 (trace monoids embed in a k-fold product of {a,b}*, coordinate j sending a_j to a, a commuting letter to the empty word, a non-commuting letter to b); Theorem 13.5.4 (embedding in matrices over a commutative Noetherian ring gives compactness). Already recorded in law:ehrenfeucht-compactness-matrix-embedding (Thm 13.5.4 only).
- p. 408, sec. 13.5.2: Example 13.5.5; chain condition on idempotents; Theorem 13.5.6 with proof (system w_i y = y); Example 13.5.7 (free inverse semigroups; the free monogenic inverse semigroup presentation and its idempotents a^n b^n).
- p. 409: nuclear congruences; Lemma 13.5.8; Theorem 13.5.9 (finitely generated subsemigroups satisfy the maximal condition on nuclear congruences); Theorem 13.5.10 (finitely generated subsemigroups are Hopfian); Example 13.5.11 (Baumslag-Solitar group ⟨a, b | b²a = ab³⟩).
- p. 410: Example 13.5.11 continued (φ: a ↦ a, b ↦ b², surjective since φ([a, b⁻¹]) = b; φ(g) = 1 for g = [a⁻¹ba, b] ≠ 1; ψ: x ↦ x, y ↦ [x, y⁻¹]; the system {ψ^i(u) = ε : i ≥ 1}, u = [x⁻¹yx, y], with no finite equivalent subsystem); sec. 13.5.3 varieties, Lemma 13.5.12, Theorem 13.5.13 (statement and first half of proof).
- p. 411: Theorem 13.5.13 proof completed; Redei's theorem; Corollary 13.5.14 (commutative monoids are compact).
- p. 412: Theorem 13.5.15 (groups: maximal condition on normal subgroups); Examples 13.5.16 (metabelian), 13.5.17 (nilpotent); Problems 13.1.1-13.1.4 and 13.2.1.
- pp. 413-414 Problems 13.2.2-13.5.5 as they bear on the above (13.2.3, 13.3.5, 13.4.1, 13.4.2, 13.5.2-13.5.4).

## Question

Can a fixed morphism be certified a solution, or a non-solution, of a rational system of word equations directly, and does that give Lemma 13.2.3 and Theorem 13.2.4 without the compactness theorem? What isomorphism classes do the small three-word bases over {a, b} fall into (the computational side of Problem 13.1.4)? Do the printed examples and necessary conditions of sec. 13.5 check exactly?

## Hypotheses (written before any code was run)

- H1 (potential criterion). Let 𝒜 be a trim finite automaton whose edges carry pairs (α, β) of words over the unknowns Ξ, recognising R ⊆ Ξ⁺ × Ξ⁺, and σ: Ξ⁺ → G a morphism into a group. σ solves R iff there is h: states → G with h(initial) = 1, h(final) = 1 for every final state, and h(q) = σ(β)⁻¹ h(p) σ(α) for every edge p → q labelled (α, β). Proof obligation: written proof (necessity uses trimness and the injectivity of g ↦ b⁻¹ g a).
- H2 (explicit finite subsystem). With a spanning tree of access paths π_p and a fixed co-access path κ_p for every state, the finite subsystem R₀ = {π_p κ_p} ∪ {π_p e κ_q : e: p → q an edge} (at most |Q| + |edges| pairs, all in R) is equivalent to R in every semigroup that embeds in a group. This is an effective Lemma 13.2.3 for free semigroups, uniform over all group-embeddable semigroups. Proof obligation: written proof; finite check that R₀ ⊆ R.
- H3 (kernel automaton). For finite X = {x_1, …, x_n} ⊆ A⁺ the overhang automaton (states: the pending surplus word and which side carries it; extend the lagging side, the upper side on a tie) recognises ker ρ_X exactly, where ρ_X(ξ_i) = x_i. Finite check: membership agrees with brute force on all pairs of unknown-words up to length 6 for every X in family F1.
- H4 (isomorphism decision). For bases X, Y with |X| = |Y| = n, X⁺ ≅ Y⁺ iff some bijection φ makes ρ_Y ∘ φ a solution of ker ρ_X and ρ_X ∘ φ⁻¹ a solution of ker ρ_Y. Every negative answer comes with an explicit pair (u, v) with ρ_X(u) = ρ_X(v) but ρ_Y(φu) ≠ ρ_Y(φv), re-checked by concatenation; every positive answer comes with a potential table re-checked edge by edge by a separate checker.
- H5 (census). Over A = {a, b}, the three-element bases (no element a product of the others) of total length at most 10 fall into finitely many isomorphism classes; counted exactly, with codes forming a single class (free of rank 3). No prediction for the count.
- H6 (Problem 13.2.1). For k ≥ 1 and m ≥ 1, in every semigroup, x^i = y^i for i ∈ {k + jm : j < k} implies it for all i ∈ {k + jm : j ≥ 0}. Finite check over the full transformation monoids T_3 and T_4 (all pairs x, y), k ≤ 4, m ≤ 4, j up to 12. Boundary: k = 0 is expected to fail (empty subsystem).
- H7 (Example 13.5.11). In BS = ⟨a, b | a⁻¹b²a = b³⟩: φ (a ↦ a, b ↦ b²) is well defined; φ([a, b⁻¹]) = b; g = [a⁻¹ba, b] ≠ 1 and φ(g) = 1; with α(x) = a, α(y) = b and ψ as printed, φ^i α ψ^j(u) = 1 iff j < i, for 0 ≤ j ≤ i ≤ 4. Decided exactly by Britton reduction for the HNN normal form.
- H8 (Example 13.5.7, Theorem 13.5.6). In the Munn-interval model of the free monogenic inverse semigroup the printed relations hold, the a^n b^n are idempotents, a^n b^n ≤ a^m b^m iff n ≥ m, and σ_j (x₁ ↦ a, x₂ ↦ b, y ↦ a^j b^j) solves x₁^i x₂^i y = y iff i ≤ j. Check n, m, i, j ≤ 12; relations of the presentation for n, m ≤ 12.
- H9 (Theorem 13.5.1(ii) separation). θ_k is a congruence of Fin(A*) and the quotient is finite; the printed separating index k = max{|X|, |Y|} is tested literally under both readings of |X| (largest word length; cardinality), against the correct index 1 + largest word length. Family: nonempty subsets of words of length ≤ 2 over {a, b}.
- H10 (Example 13.5.3). The vectors τ_i generate a copy of the trace monoid: τ_iτ_j = τ_jτ_i iff (a_i, a_j) ∈ R, and the induced map from traces is injective. Exhaustive check over every commutation relation on k ≤ 4 letters, traces of length ≤ 6 (k = 4) and ≤ 7 (k ≤ 3), traces compared by Foata normal form.
- H11 (Problem 13.1.2, evidence only). Over {a, b}, every solution of xy^iz = zy^ix for i in a two-element subset of {1, 2, 3} also solves the third equation, for at least one of the three subsets; assignments of nonempty words of length ≤ 6.

## Decision rules (frozen)

- A hypothesis fails on the first member of its family where the exhaustive check disagrees; the counterexample is recorded, and the hypothesis is not re-tested under the same name with a changed statement.
- Exact arithmetic only: free-group words are freely reduced strings; BS elements are compared by Britton normal form (no floating point, no random sampling for verdicts).
- Finite checks are computational evidence, never proof of a general law; H1 and H2 need written proofs to be called independently-proved.
- A statement whose extraction is garbled and not resolved by the render is recorded `unknown`, never guessed.
- Budget: 2 hours of wall time for computation and 10 minutes of CPU per run; any part of a family not completed is recorded `unknown` with the cut.

## Results

(appended below after the runs; the rules above stay unchanged)
