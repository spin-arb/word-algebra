# Compactness in general semigroups: closure, necessary conditions, varieties (acow sec. 13.5)

```toml
id = "law:acow13-compactness-necessary-conditions"
kind = "law"
notation = "S a semigroup; a system E ⊆ Ξ⁺ × Ξ⁺ over finite Ξ; S is compact (has the compactness property) if every such E has a finite subsystem with the same solutions σ: Ξ⁺ → S; idempotent order e ≤ f iff fe = e = ef; a congruence θ is nuclear if θ = ker φ for an endomorphism φ of S; S is Hopfian if every surjective endomorphism is injective; [g, h] = g⁻¹h⁻¹gh"
standing = "mixed: Theorems 13.5.1, 13.5.6, 13.5.9, 13.5.10, 13.5.13, 13.5.15, Lemmas 13.5.8, 13.5.12, Corollary 13.5.14 and Examples 13.5.2-13.5.17 source-stated with the printed arguments paraphrased; Theorem 13.5.1(i), Problem 13.2.1 (k ≥ 1) and the repaired separation index independently-proved below (no second reader); Examples 13.5.3, 13.5.7, 13.5.11 and the θ_k congruence computationally-witnessed on finite ranges (BS(2,3) exactly)"
statement = "Compactness is inherited by isomorphic images, subsemigroups and finite direct products, but not by quotients or infinite direct products. A finitely generated compact semigroup has the chain condition on idempotents. In a compact semigroup every finitely generated subsemigroup has the maximal condition on nuclear congruences and is Hopfian. A variety of monoids is compact iff its finitely generated members have the maximal condition on congruences; for groups, on normal subgroups. Commutative monoids and metabelian groups are compact. Free inverse semigroups and the Baumslag-Solitar group ⟨a, b | b²a = ab³⟩ are not compact."
hypotheses = ["Ξ finite throughout", "Thm 13.5.6 needs S finitely generated", "Thm 13.5.13 is about whole varieties; no characterisation is known for single semigroups (source-stated)"]
sources = [
  "acow; acow-ms (gzip sha256 24d07369…); manuscript p. 406; sec. 13.5.1; Theorem 13.5.1, Example 13.5.2; printed page unknown",
  "acow; acow-ms; manuscript pp. 407-408; Examples 13.5.3 (trace monoids), 13.5.5; Theorem 13.5.4 (recorded in library/laws/ehrenfeucht-compactness.md)",
  "acow; acow-ms; manuscript p. 408; sec. 13.5.2; Theorem 13.5.6 with proof; Example 13.5.7 (free monogenic inverse semigroup)",
  "acow; acow-ms; manuscript pp. 409-410; Lemma 13.5.8, Theorems 13.5.9, 13.5.10, Example 13.5.11 (Baumslag-Solitar)",
  "acow; acow-ms; manuscript pp. 410-412; sec. 13.5.3; Lemma 13.5.12, Theorem 13.5.13 with proof, Corollary 13.5.14 (via Redei), Theorem 13.5.15, Examples 13.5.16 (Hall; Albert-Lawrence), 13.5.17",
  "acow; acow-ms; manuscript pp. 397-399; sec. 13.2.2; Theorem 13.2.7, Corollary 13.2.8 (DT0L decidable; via Makanin and compactness), the undecidable DT0L language-equivalence problem; source-stated only",
  "acow; acow-ms; manuscript pp. 412-414; Problems 13.1.2, 13.2.1, 13.4.1, 13.4.2, 13.5.2-13.5.5",
]
dependencies = ["law:ehrenfeucht-compactness-matrix-embedding (library/laws/ehrenfeucht-compactness.md): free semigroups compact, Thm 13.5.4, the bicyclic system", "construction:rational-system-solution-potentials (library/constructions/rational-system-solution-potentials.md)", "external, not re-proved: Britton's lemma for HNN extensions; the Munn/Gluskin model of the free monogenic inverse semigroup; Redei's theorem; P. Hall's theorem on metabelian groups; the projection lemma for traces"]
evidence = [
  "research/equations-and-constraints/acow13-isomorphism-necessary-conditions/run_sec135.py",
  "research/equations-and-constraints/acow13-isomorphism-necessary-conditions/runs/sec135.txt",
  "research/equations-and-constraints/acow13-isomorphism-necessary-conditions/LOG.md",
]
```

## Closure (Theorem 13.5.1)

**(i), proved here.** A solution into a subsemigroup T ⊆ S is a solution into S, so a finite subsystem that works for S works for T. An isomorphism transports solutions. For S × T, σ solves E iff both projections do; if E_S and E_T are finite subsystems that work for S and T, then E_S ∪ E_T works for S × T.

**(ii), source argument, with a repaired index.** Quotients fail: {a, b}⁺ is compact but maps onto the bicyclic monoid, which is not. For infinite products, take F = Fin(A*), the nonempty finite subsets of A* under setwise concatenation, which is not compact (acow Example 13.4.1). Define X θ_k Y iff X and Y contain the same words of length < k (as printed: X ∪ A^[k) = Y ∪ A^[k), with A^[k) the words of length ≥ k). This is a congruence, because a product zx is shorter than k only if z and x both are. Each quotient F/θ_k is finite, and finite semigroups are compact. The diagonal map F → ∏_k F/θ_k is injective, so F embeds in an infinite product of compact semigroups.

The printed separating index k = max{|X|, |Y|} does not work under either reading of |X|. Read as the largest word length, {ε} and {ε, a} are not separated (954 such pairs among subsets of words of length ≤ 2). Read as cardinality, {ε} and {ε, aa} are not separated (84 pairs). Take k = 1 + the largest word length in X ∪ Y instead; then every word of X and Y is shorter than k, so θ_k separates X ≠ Y. This was checked exhaustively on that family and the proof is immediate. The theorem stands.

**Further cases, source-stated.** Countably generated free semigroups are compact (Example 13.5.2, through a_i ↦ aⁱb). Trace monoids are compact (Example 13.5.3), because the vectors τ_i embed them in a finite product of {a, b}*: coordinate j sends a_j to a, a letter commuting with a_j to ε, and any other letter to b. Checked: for every commutation relation on 2, 3 and 4 letters and all traces of length ≤ 7 (≤ 6 for 4 letters), the τ_i commute exactly when the letters do, and the map is injective on traces compared by lexicographic normal form. Finitely generated free groups are compact (Example 13.5.5).

## Necessary conditions

- **Chain condition on idempotents (Thm 13.5.6).** Let e_1 > e_2 > … be idempotents with e_i e_j = e_max(i,j), and let w_i be words naming them. Then σ_j (generators fixed, y ↦ e_j) solves w_i y = y exactly when i ≤ j. So no finite subsystem of {w_i y = y} works. Ascending chains are symmetric.
- **Free inverse semigroups (Ex. 13.5.7).** In the monogenic one, the idempotents aⁿbⁿ form an infinite chain. Witnessed in the interval model (l, r, t), where a = (0, 1, 1), b = (−1, 0, −1) and (l₁, r₁, t₁)(l₂, r₂, t₂) = (min(l₁, t₁+l₂), max(r₁, t₁+r₂), t₁+t₂). Here aⁿbⁿ = (0, n, 0), aⁿbⁿ·aᵐbᵐ = a^max b^max, and aⁿbⁿ ≤ aᵐbᵐ iff n ≥ m. The printed relations a = aba, b = bab and aᵐb^{m+n}aⁿ = bⁿa^{n+m}bᵐ hold (m, n ≤ 12), and x₁ⁱx₂ⁱy = y is solved by y ↦ aʲbʲ iff i ≤ j (i, j ≤ 12).
- **Kernel chains (Lemma 13.5.8).** In a compact S, every chain of morphisms Ξ⁺ → S with strictly growing kernels is finite. Pick a new kernel pair at each step; the resulting system has no finite equivalent subsystem. Hence the following.
- **Nuclear congruences and the Hopf property (Thms 13.5.9, 13.5.10).** Finitely generated subsemigroups of a compact semigroup have the maximal condition on nuclear congruences. They are also Hopfian: a non-injective surjective φ gives the strictly ascending chain ker φⁱ. Infinitely generated compact semigroups need not be Hopfian, for example the countably generated free semigroup.
- **Baumslag-Solitar (Ex. 13.5.11), checked exactly.** Take G = ⟨a, b | a⁻¹b²a = b³⟩ and φ: a ↦ a, b ↦ b². φ respects the relation and φ([a, b⁻¹]) = b, so φ is surjective. g = [a⁻¹ba, b] = a⁻¹b⁻¹ab⁻¹a⁻¹bab admits no Britton pinch, so g ≠ 1, while φ(g) = [b³, b²] = 1. With ψ: x ↦ x, y ↦ [x, y⁻¹] on F(x, y), u = [x⁻¹yx, y] and α: x ↦ a, y ↦ b, we have φ∘α∘ψ = α. Hence φⁱαψʲ(u) = φ^{i−j}(g), which is 1 iff j < i. This was decided by Britton reduction for i, j ≤ 5 (and for j > i none is 1). So {ψⁱ(u) = 1 : i ≥ 1} has no finite equivalent subsystem in G.

## Varieties (sec. 13.5.3, source-stated)

Lemma 13.5.12 gives three equivalent forms of the maximal condition on congruences: every set of congruences has a maximal element; every ascending chain is finite; every congruence is finitely generated. Theorem 13.5.13: a variety of monoids is compact iff its finitely generated members satisfy the maximal condition on congruences. One direction factors a solution through the relatively free monoid V_n and picks a finite generating set of the induced congruence. The other places an infinite ascending chain of quotients inside one product, which is still in V. The proof never uses closure under submonoids, so it also applies to groups (Thm 13.5.15, with normal subgroups). Consequences: commutative monoids are compact (Corollary 13.5.14, through Redei), as are metabelian groups (Ex. 13.5.16, through Hall; this is the Albert-Lawrence route to the free case) and nilpotent groups, class by class (Ex. 13.5.17). Free and commutative semigroups are the two compact extremes. Arbitrarily large independent systems in n unknowns exist in commutative semigroups (Problem 13.3.3). Whether they exist in free semigroups is open as printed.

## Problems touched

- **Problem 13.2.1, proved for k ≥ 1 and refuted for k = 0.** Let k ≥ 1 and m ≥ 1. If xⁱ = yⁱ for i ∈ {k + jm : j < k}, then the set G = {i ≥ 1 : xⁱ = yⁱ} is closed under addition, since x^{p+q} = x^p x^q = y^p y^q. Given J ≥ k, put s = ⌊J/k⌋ and r = ms + 1. Then k + Jm = rk + (J − sk)m, and J − sk ≤ k − 1 ≤ r(k − 1). So k + Jm is a sum of r terms k + j_t m with 0 ≤ j_t < k, and it lies in G. This was checked over all pairs in T₃ and T₄ for k, m ≤ 4, j ≤ 12. As printed, the problem allows k = 0. Then the subsystem is empty (and x⁰ is meaningless in a semigroup), and the claim fails, for example in T₃ for every m ≤ 4.
- **Problem 13.1.2, evidence only.** For every two-element subset of the equations xyⁱz = zyⁱx (i = 1, 2, 3), all 16,296 binary solutions with |x|, |y|, |z| ≤ 6 of both equations also solve the third. This is consistent with dependence. A proof is not written.
- Problems 13.4.1 (an inverse pair with ba < ab generates a bicyclic monoid), 13.4.2 (the bicyclic monoid has the maximal condition on congruences, and all its proper quotients are compact), and 13.5.2-13.5.5 (adjoining an identity; kernel-chain characterisation; uniform compactness of varieties; finite two-generated semigroups are compact but not uniformly so): statements only, source-stated.

## Boundaries

- Theorem 13.2.7 and Corollary 13.2.8 (DT0L) rest on Makanin and are recorded as statements only. The D0L and HD0L agreement problems (Problems 13.2.5, 13.2.6) belong to another investigation.
- All finite checks are evidence on the stated ranges, not proofs of general laws. The Baumslag-Solitar computations are exact element identities.
- Printed page locators are unknown; all are manuscript pages of acow-ms.
