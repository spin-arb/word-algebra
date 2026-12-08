# Solutions of rational systems by free-group potentials

```toml
id = "construction:rational-system-solution-potentials"
kind = "construction"
notation = "Ξ a finite set of unknowns; R ⊆ Ξ⁺ × Ξ⁺ a system; 𝒜 = (Q, q₀, F, Δ) a finite automaton whose edges e: p → q carry pairs (α_e, β_e) ∈ Ξ* × Ξ*, recognising R; trim = every state reachable from q₀ and co-reachable to F; G a group; σ: Ξ* → G a monoid morphism; for X = {x_1, …, x_n} ⊆ A⁺, ρ_X(ξ_i) = x_i and E(X) = ker ρ_X"
standing = "independently-proved (Theorems 1 and 2 and the kernel automaton, proofs below; no second reader); computationally-witnessed (agreement with brute force, research/equations-and-constraints/acow13-isomorphism-necessary-conditions/runs/); source-stated (Lemma 13.2.3 and Theorem 13.2.4 as printed, via the compactness theorem); novelty against the rational-system literature (Culik-Karhumäki 1983) unknown"
statement = "A morphism σ into a group solves a rational system R iff the states of a trim automaton for R carry a potential h: Q → G with h(q₀) = 1, h(f) = 1 for f ∈ F and h(q) = σ(β_e)⁻¹ h(p) σ(α_e) on every edge. Consequently R has an explicit finite subsystem R₀ of at most |Q| + |Δ| pairs equivalent to R in every semigroup that embeds in a group. With the overhang automaton of E(X), this decides and certifies isomorphism of X⁺ and Y⁺ for finite X, Y ⊆ A⁺."
hypotheses = ["𝒜 trim (necessity uses co-reachability)", "the target embeds in a group (free semigroups do, via the free group); the semigroup case uses only cancellation through that embedding", "Ξ finite only for the automaton to be finite; R ⊆ Ξ⁺ × Ξ⁺"]
sources = [
  "acow; acow-ms (gzip sha256 24d07369…); manuscript p. 397; ch. 13, sec. 13.2.2; Lemma 13.2.3 (effective finite subsystem of a rational relation, proof deferred to Problem 13.2.3) and Theorem 13.2.4 (decidable isomorphism of X⁺, Y⁺) with its proof by compactness; printed page unknown",
  "acow; acow-ms; manuscript p. 393; sec. 13.1, Theorem 13.1.3 (E(X) is a rational relation), cited only",
  "acow; acow-ms; manuscript p. 398; Theorem 13.2.5 (finite test sets); manuscript p. 413, Problem 13.2.3",
  "acow; acow-ms; manuscript p. 412; Problem 13.1.4 (classify three-generator subsemigroups, Spehner 1976): the census below is computational context only, Spehner's classification is not read",
]
dependencies = ["law:ehrenfeucht-compactness-matrix-embedding (library/laws/ehrenfeucht-compactness.md), for comparison only: nothing below uses it"]
evidence = [
  "research/equations-and-constraints/acow13-isomorphism-necessary-conditions/ratsys.py",
  "research/equations-and-constraints/acow13-isomorphism-necessary-conditions/runs/rational.txt",
  "research/equations-and-constraints/acow13-isomorphism-necessary-conditions/runs/group.txt",
  "research/equations-and-constraints/acow13-isomorphism-necessary-conditions/runs/census.txt",
  "research/equations-and-constraints/acow13-isomorphism-necessary-conditions/runs/census-classes.tsv",
]
```

## The construction

Reading a path of 𝒜 from q₀ accumulates a pair (u, v). Track the group element h = σ(v)⁻¹ σ(u). Along an edge labelled (α, β) it changes by the map

  f_e(h) = σ(β)⁻¹ · h · σ(α),

which is a bijection of G. A pair is a solution exactly when h = 1 at its end.

**Theorem 1 (potential criterion).** Let 𝒜 be trim. σ solves every pair of R iff there is h: Q → G with h(q₀) = 1, h(f) = 1 for all f ∈ F, and h(q) = f_e(h(p)) for every edge e: p → q.

*Proof.* If such an h exists, induction along any accepting path shows that the accumulated value equals h of the current state; at the final state it is 1, so σ(u) = σ(v). Conversely, assume σ solves R. Fix a state p and a path κ from p to some final state (trimness). For any two paths π, π′ from q₀ to p with accumulated values g, g′, the paths πκ and π′κ are accepting, so f_κ(g) = 1 = f_κ(g′), and f_κ, a composite of bijections, is injective: g = g′. So h(p) := the value of any path to p is well defined. Following an edge e from p gives a path to q, so h(q) = f_e(h(p)); h(q₀) = 1 (the empty path); h(f) = 1 because a path to f is accepting. ∎

**Certificates both ways.** Compute h along a breadth-first spanning tree and test every edge. A success is the table h, which a separate checker re-verifies by the identity h(p)σ(α) = σ(β)h(q) on each edge. A failure at an edge e: p → q gives two accepting pairs, π_q κ_q and π_p e κ_q (tree path, then a fixed co-path). Their values f_{κ_q}(h(q)) and f_{κ_q}(f_e(h(p))) differ by injectivity, so at most one is 1, and the other is an explicit pair of R that σ violates, checkable by concatenation. Cost: |Δ| group multiplications on words of length O(|Q| · max |σ(ξ)|).

**Theorem 2 (explicit finite subsystem).** Fix tree paths π_p and co-paths κ_p. Then R₀ = {π_p κ_p : p ∈ Q} ∪ {π_p e κ_q : e: p → q ∈ Δ}, a subset of R with at most |Q| + |Δ| pairs, has the same solutions as R in every group, hence in every semigroup that embeds in a group (each pair has nonempty sides, being in R).

*Proof.* Let σ solve R₀ and set h(p) = value of π_p. From π_p κ_p: f_{κ_p}(h(p)) = 1. From π_p e κ_q: f_{κ_q}(f_e(h(p))) = 1 = f_{κ_q}(h(q)), so f_e(h(p)) = h(q) by injectivity. A final f may take κ_f empty, giving h(f) = 1; h(q₀) = 1. Theorem 1 applies. ∎

This is acow Lemma 13.2.3 made explicit for free semigroups. Unlike the printed route, it is independent of the compactness theorem and uniform over all group-embeddable semigroups. It also explains why the non-compact examples of acow sec. 13.4 must fail to be group-embeddable or must use non-rational systems. The Fin(A*) system xyⁱx = xzⁱx is rational, and Fin(A*) is not cancellative. The bicyclic system xⁱyⁱz = z is not rational. As a sanity check, the arithmetic system {xⁱ = yⁱ : i = k + jm} of Problem 13.2.1 gives R₀ = {x^k = y^k, x^{k+m} = y^{k+m}} in groups, which is correct there because cancelling x^k gives x^m = y^m.

## The kernel automaton of a finite set

For X = {x_1, …, x_n} ⊆ A⁺, E(X) = {(u, v) ∈ Ξ⁺ × Ξ⁺ : ρ_X(u) = ρ_X(v)}. The states are: the initial state I, the balanced state E (final), and (T, d) or (B, d) when the upper or lower image leads by the nonempty word d. From I or E, append an unknown on top: edge (ξ_i, ε) to (T, x_i). From (T, d), append on the bottom: edge (ε, ξ_j). If x_j = d, go to E. If x_j is a proper prefix of d, go to (T, x_j⁻¹d). If d is a proper prefix of x_j, go to (B, d⁻¹x_j). Otherwise there is no edge. (B, d) is symmetric, with top appends. Every pair of E(X) has exactly one path, because the lagging side always moves and the top moves on a tie. The leads are suffixes of words of X, so there are at most 2 Σ|x_i| + 2 states. Trim it. With σ = ρ_X the potential is h(T, d) = d and h(B, d) = d⁻¹.

Finite agreement: for all 2,209 bases of 2 or 3 words over {a, b} of total length ≤ 8, the accepted pairs with |u|, |v| ≤ 6 equal the brute-force kernel pairs (runs/rational.txt).

## Isomorphism of finitely generated subsemigroups (acow Thm 13.2.4)

Replace X and Y by their bases (the indecomposable elements; any isomorphism maps base to base). If the cardinalities differ, they are not isomorphic. Otherwise X⁺ ≅ Y⁺ iff for some bijection φ of the unknowns, ρ_Y∘φ solves E(X) and ρ_X∘φ⁻¹ solves E(Y): the induced map X⁺ → Y⁺ is then well defined with a well-defined inverse. Apply Theorem 1 twice per bijection. The answer comes with a certificate: two potential tables, or one violating kernel pair per bijection.

## Census (computational context for Problem 13.1.4)

There are 6,832 three-word bases over {a, b} with total length ≤ 10. They generate exactly 103 isomorphism types. Every verdict is certified: 6,729 positive tests with both tables re-checked, and 506 negative tests with six witnesses each.

- The 6,242 codes form the free type of rank 3. Only 590 bases have a non-trivial kernel, and these split into 102 types.
- The largest non-free types are represented by {a, bb, bbb} (114 bases; y, z commute and y³ = z²), {a, ab, ba} (50; xz = yx) and {a, ab, baa} / {a, ba, aab} (30 each).
- {a, bb, bbb}, {a, bb, bbbbb}, {a, bbb, bbbb} and {a, bbb, bbbbb} are pairwise non-isomorphic (certified). Their b-parts generate the numerical semigroups ⟨2, 3⟩, ⟨2, 5⟩, ⟨3, 4⟩ and ⟨3, 5⟩. That each X⁺ is the free product of a⁺ with that numerical semigroup is a plausible reading and is not checked here.
- Reversal: for 288 bases, X⁺ is not isomorphic to the semigroup generated by the reversed words, though always anti-isomorphic to it. The least example is X = {a, ab, baa}, with defining relation a·baa = ab·a·a (xz = yxx) against xxy = zx for the reversal.
- 24 non-free types contain two bases not related by exchanging a and b, so isomorphism is not just the visible symmetry.

The full class table, with representatives, the shortest minimal relations and members, is runs/census-classes.tsv.

## Boundaries

- Theorem 1 needs a group (or a group-embeddable target). In Fin(A*) or the bicyclic monoid the maps f_e are not injective, and acow sec. 13.4 shows that compactness fails there.
- The census is exact for the stated finite family only. Spehner's classification (Problem 13.1.4) is not read, so no comparison is claimed.
- Novelty: the argument is elementary and may be folklore in Culik-Karhumäki's work on rational systems. Not checked: unknown.
- Printed page locators are unknown; all are manuscript pages of acow-ms dated 30 May 2001.
