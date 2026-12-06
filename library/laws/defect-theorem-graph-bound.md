# Defect along flattening: the dependency-graph bound, refined and delimited

```toml
id = "law:defect-graph-bound-refinement"
kind = "law"
notation = "X ⊆ A⁺ finite; G_X dependency graph (vertices X, edge x — x' iff xz = x'z' for some z, z' ∈ X*); c(X) its number of connected components; r(X) = Card base of the free hull; Y_0 = X, Y_1, … a flattening sequence (construction:free-hull-flattening)"
standing = "mixed: r(X) ≤ c(X) ≤ Card X − 1 for non-codes source-stated (acow Prop 6.2.3); monotonicity along flattening, equality for c ≤ 2 and Card X ≤ 3, minimal Lg 7 and the rank-function laws independently-proved and second-reader checked (research/equations-and-constraints/free-hull-second-reading/log.md); minimality of the strict example and absence of further patterns computational-evidence"
statement = "Along any flattening sequence c(Y_0) ≥ c(Y_1) ≥ … ≥ c(Y_end) = r(X). So every intermediate set gives a bound at least as sharp as acow Prop 6.2.3, and the last one is exact. r(X) = c(X) whenever c(X) ≤ 2, in particular when Card X ≤ 3. Strict inequality first occurs at X = {a, ab, ba, bb} (r = 2, c = 3), which over {a, b} has the least possible Lg = 7. The rank r is subadditive on unions but neither monotone nor submodular."
hypotheses = "X finite, 1 ∉ X"
sources = ["acow / acow-ms (gzip sha256 24d07369…abd8e), manuscript pp. 180–181, §6.2.1: definition of G_X, Prop 6.2.3 and proof, Example 6.1.1 (continued: G_{a,ab,ba} has two components); printed pages unknown", "cow / cow-ch1-ms (sha256 8b0490eb…4cb076), manuscript p. 6, Theorem 1.2.5 (defect); printed page unknown"]
dependencies = ["construction:free-hull-flattening (library/constructions/free-hull.md)", "acow Prop 6.2.2 (First_Y(X) = Y)", "cow Cor 1.2.6 (two words form a code unless they are powers of one word)"]
evidence = ["research/equations-and-constraints/defect-theorem-free-hull/README.md", "research/equations-and-constraints/defect-theorem-free-hull/check.py", "research/equations-and-constraints/defect-theorem-free-hull/results.txt", "research/equations-and-constraints/free-hull-second-reading/log.md"]
```

## What the source states

acow Prop 6.2.3 (source-stated): if X is not a code, r(X) ≤ c(X) ≤ Card X − 1. The proof sends
each component to the common first Y-factor of its elements, and this map is onto by Prop 6.2.2.
The same argument gives r(X) ≤ c(X) for codes too, where c(X) = Card X. Edges are computable:
x — x' with x' = xw holds iff wX\* ∩ X\* ≠ ∅, which the completion search of the free-hull
record decides.

## Monotonicity along flattening (independently-proved)

**Theorem.** If Y' = (Y ∖ {y'}) ∪ {w} is one flattening step (y' = yw, wq = r with q, r ∈ Y\*),
then c(Y') ≤ c(Y). At the end of flattening c = r(X).

*Proof.* Let f: Y → Y' fix every element except y', which goes to y. Extend f to the morphism
Y\* → Y'\* that replaces each factor y' by the two factors y·w. This is word-preserving, so it
maps relations to relations.

(a) *Images of components stay connected.* Take an edge u — v of G_Y, witnessed by uz = vz'.
After substitution the two sides begin with f(u) and f(v). If these differ, the substituted
relation is an edge f(u) — f(v) of G_{Y'}. If they coincide, nothing needs joining. So f maps
each component of G_Y into a single component of G_{Y'}.

(b) *The new vertex w is attached.* If w ∈ Y ∖ {y'}, then w is already in the image of f. If
w = y', then y = 1, which is impossible. Otherwise w is new. Apply the substitution to wq = r,
where r has first factor r₁ ∈ Y. The new relation w·f(q) = f(r) begins with w on the left and
f(r₁) ∈ {r₁, y} on the right. Neither equals w, because w ∉ Y. So w — f(r₁) is an edge of G_{Y'}.

The vertices of G_{Y'} are f(Y) ∪ {w}. By (a) they lie in at most c(Y) components and by (b) w
adds none. At the end Y is a code, so G_Y has no edges and c = Card Y = r(X). ∎

Each step therefore never loosens the acow 6.2.3 bound. On X = {a, ab, ba, bb} the sequence of
c values along the recorded trace is 3, 2, 2, 2. Corroboration: no step increased c in any
non-code of the exhaustive range (1 286 non-codes).

## When the source bound is exact (independently-proved)

**Proposition.** r(X) = 1 iff c(X) = 1. Hence r(X) = c(X) whenever c(X) ≤ 2, and in particular
whenever Card X ≤ 3.

*Proof.* If r = 1, then X ⊆ t\* and any two elements commute. So xx' = x'x, which is an edge, and
c = 1. If c = 1, then 1 ≤ r ≤ c = 1. Now suppose c ≤ 2. If c = 1, then r = 1. If c = 2, then
r ≥ 2, since r = 1 would force c = 1, and r ≤ c = 2. If Card X ≤ 3, either X is a code, so
c = Card X = r because an edge would be a nontrivial relation, or c ≤ Card X − 1 ≤ 2. ∎

## Where it is strict (computational-evidence with a counting argument)

X = {a, ab, ba, bb}: G_X has components {a, ab}, {ba}, {bb}, so c = 3, while the free hull is
{a, b}\* and r = 2. The pair ba, bb has no edge (neither word is a prefix of the other), yet
both lie in the hull. A flattening step that uses a and ab produces b. Together with the
proposition, this explains why acow's Example 6.1.1, X = {a, ab, ba}, is still exact
(c = r = 2): the fourth word bb is needed for strictness.

*Minimality over {a, b}.* A strict example needs c ≥ 3 > r ≥ 2 with X not a code, so Card X ≥ 4.
With Card X = 4 and Lg ≤ 6, the only length profile over two letters is (1, 1, 2, 2). That forces
a, b ∈ X, and then each remaining word is joined to its first letter, so c = 2. Card X ≥ 5 needs
Lg ≥ 8. Every binary set with Card 4 and Lg = 7 has all lengths ≤ 3 and lies in the exhaustive
range. Exactly two strict sets have Lg 7: {a, ab, ba, bb} and its image {b, aa, ab, ba} under
a ↔ b. In total 148 strict sets occur in the range. (Second-reader correction: the first version
also listed {a, ab, ba, bba}, which is strict but has Lg 8; it was the third entry of a truncated
print, not a least example. Independent rerun: every flattening order, not just the recorded trace,
keeps c non-increasing in the range and in all 26 404 binary 4-sets with a word of length 4.)

## Rank-function laws

- *Subadditive (independently-proved):* r(X ∪ X') ≤ r(X) + r(X'). Indeed H(X ∪ X') =
  H(Y ∪ Y') for the bases Y, Y', and the defect theorem bounds the base of the latter by
  Card(Y ∪ Y').
- *Not monotone (counterexample):* {aa, ab, ba, bb} ⊂ {a, aa, ab, ba, bb}, with ranks 4 and 2.
  A random-search instance is X = {a, abb, ba} (a code, rank 3) inside
  X ∪ {aa, bab, bbb} (rank 2).
- *Not submodular (counterexample):* with I = {aa, ab, ba, bb}, X₁ = I ∪ {a} and
  X₂ = I ∪ {b}, we get r(X₁ ∪ X₂) + r(X₁ ∩ X₂) = 2 + 4 > 2 + 2 = r(X₁) + r(X₂). So r is not a
  matroid rank, unlike linear rank. (3 000 random pairs of small sets missed this; the frozen
  random range was too small. It is recorded as an explicit witness.)
