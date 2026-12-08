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
### Addendum before any run (2026-12-08T02:55Z)

H3 names a family F1 that the frozen text did not define. Fixed now, before any code was run: F1 = every base of two or three distinct words over {a, b} with total length at most 8. For H3 the brute force compares, for each X in F1, the set of pairs (u, v) of nonempty unknown-words with |u|, |v| ≤ 6 and ρ_X(u) = ρ_X(v) against the pairs the automaton accepts within the same bound (enumerated by bounded path search).

### Runs

- `runs/rational.txt` (run_rational.py, 135 s): H3 and H1/H2 on F1.
- `runs/sec135.txt` (run_sec135.py, 5 s): H6-H11.
- `runs/census.txt`, `runs/census-classes.tsv` (run_census.py): H4/H5. The script's last part (H1/H2 in the free group) was stopped by me at about 9 minutes, before it printed: it would have exceeded the frozen 10-minute CPU budget. The census part had completed and printed.
- `runs/group.txt` (run_group.py, 5 s): the free-group part rerun on a reduced family (deviation 1).

### Deviation 1 (budget)

The free-group cross-check inside run_census.py (every base of total length ≤ 7, 4096 assignments each, brute force to length 5) was too large for the frozen budget and was stopped without output. It was rerun as run_group.py on the 42 non-code bases of total length ≤ 7 (codes have only trivial kernel pairs and test nothing), with the brute force cut to |u|, |v| ≤ 4. The reduction was chosen after the stopped run, not before; it is labelled here as such.

### Verdicts

- **H1 holds** (proof in library/constructions/rational-system-solution-potentials.md). Finite agreement: on 206,604 assignments (every base in F1, unknowns to all words of length ≤ 2 over {a, b}), the potential verdict, the R₀ verdict and the independent edge-by-edge re-check agree; every negative verdict produced an accepted pair that fails by concatenation; brute force to length 6 found no violation that the potentials missed. In F(a, b): 172,032 assignments of reduced words of length ≤ 2 (with inverses) to 42 non-code bases, potential and R₀ verdicts agree in every case, and no potential-certified solution violates a kernel pair of length ≤ 4.
- **H2 holds** (proof in the same record). Every R₀ pair is accepted (asserted for all 2,209 bases). Largest R₀ on F1: 15 pairs; largest |Q| + |edges|: 38.
- **H3 holds on F1**: 2,209 bases, accepted pairs = brute-force kernel pairs with |u|, |v| ≤ 6 for every one.
- **H4 holds on the census**: 7,235 isomorphism tests, 6,729 positive (both potential tables re-checked by check_potentials), 506 negative (for each of the 6 bijections, a kernel pair that fails under the bijection, re-checked by concatenation).
- **H5**: 6,832 three-word bases over {a, b} with total length ≤ 10 fall into exactly 103 isomorphism classes. The 6,242 codes form one class (free of rank 3). Class sizes: 78 classes of size 2, one of 4, two of 6, nine of 8, five of 10, two of 22, one of 28, two of 30, one of 50, one of 114, one of 6,242. 24 non-code classes contain two bases not related by the letter swap. X⁺ is isomorphic to the semigroup of the reversed set for 6,544 bases and not for 288; the least example is X = {a, ab, baa} (relation xz = yxx) against {a, ba, aab} (relation xxy = zx): the two semigroups are anti-isomorphic, not isomorphic. A three-word base has a non-trivial kernel in only 590 of 6,832 cases here.
- **H6 holds for k ≥ 1** on T_3 and T_4 (k ≤ 4, m ≤ 4, j ≤ 12; 0 failures), and a proof is now written (the set {i : x^i = y^i} is closed under addition; see library/laws/acow13-compactness-necessary-conditions.md). **Printed boundary defect:** the problem allows k = 0, where the stated subsystem is empty and the claim is false (in T_3, 660-702 failing pairs for each m ≤ 4; x^0 is also undefined in a semigroup).
- **H7 holds**: φ is well defined; φ([a, b⁻¹]) = b; g = [a⁻¹ba, b] is Britton-reduced with four stable letters, so g ≠ 1, and φ(g) = 1; φ^i α ψ^j(u) = 1 iff j < i for 0 ≤ j ≤ i ≤ 5. Extra (beyond the frozen range): for j > i ≤ 5 none equals 1.
- **H8 holds** in the Munn-interval model for m, n, i, j ≤ 12 (relations of the presentation, idempotency, the order a^n b^n ≤ a^m b^m iff n ≥ m, and the solutions σ_j). That the interval model is the free monogenic inverse semigroup is external (Gluskin, Munn), not re-proved.
- **H9**: θ_k is a congruence on the family for k ≤ 3. **Printed slip** in the proof of Theorem 13.5.1(ii) (p. 406): with A^[k) the words of length at least k (as printed), the index k = max{|X|, |Y|} does not separate X ≠ Y under either reading of |X|: as largest word length, 954 unseparated pairs in the family, e.g. {ε} and {ε, a}; as cardinality, 84, e.g. {ε} and {ε, aa}. The index 1 + (largest word length of X ∪ Y) separates all pairs, and the embedding and the theorem stand.
- **H10 holds**: every commutation relation on 2, 3, 4 letters (2 + 8 + 64 relations), traces of length ≤ 7 (≤ 6 for 4 letters): the vectors τ_i commute exactly for commuting letters and the induced map is injective. Finite evidence; the general injectivity is source-stated (and follows from the projection lemma for traces, external).
- **H11**: for each of the three two-element subsets of {1, 2, 3}, all 16,296 binary solutions (lengths ≤ 6) of both equations also solve the third. Evidence for Problem 13.1.2, not proof.
