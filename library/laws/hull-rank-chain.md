# The hull rank chain r ≤ r_u ≤ r_ω ≤ r_f ≤ Card(X), its strictness and its transports

```toml
id = "law:hull-rank-chain"
kind = "law"
notation = "X ⊆ A⁺ finite; r(X) = min{Card(Y) : X ⊆ Y*} combinatorial rank; r_u, r_ω, r_ζ, r_f = Card of the base of the right-unitary, ω-free, ζ-free, free hull; H_u ⊇ H_ω ⊇ H_f the hull monoids (H_ω = finite words of the ω-free hull)"
standing = "mixed: rank definitions and the chain statement source-stated (as an exercise); proofs of the chain, r_ζ ≤ r_ω, the rank-one collapse, disjoint-alphabet additivity, the Card ≥ 6 bound for full strictness and coding-morphism transport independently-proved and second-reader checked (research/equations-and-constraints/free-hull-second-reading/log.md); the binary minimum total length 17 and its four minimisers computational-evidence (exhaustive)"
statement = "For finite X ⊆ A⁺: r ≤ r_u ≤ r_ω ≤ r_f ≤ Card(X) and r ≤ r_ζ ≤ r_ω, while r_ζ and r_u are incomparable. r = 1 forces all ranks to be 1, so the fully strict chain needs Card(X) ≥ 6; Card 6 is attained, and over a two-letter alphabet the least total length of a fully strict example is 17, attained by exactly four sets: {a, aa, aba, abb, baba, babb}, {a, aa, aba, abb, bbba, bbbb} and their images under a ↔ b."
hypotheses = "X finite, X ⊆ A⁺"
sources = ["acow / acow-ms (gzip sha256 24d07369…), ch. 6, Problem 6.2.5 (a) chain, (b) strict example, manuscript pp. 198–199; §6.2 Theorems 6.2.1, 6.2.4, Prop. 6.2.2, 6.2.3; §6.3 Theorems 6.3.2, 6.3.4, Example 6.3.5; printed pages unknown", "cow / cow-ch1-ms (sha256 8b0490eb…), manuscript p. 6, Theorem 1.2.5; printed page unknown"]
dependencies = ["construction:certified-hull-rewriting (library/constructions/certified-free-hull.md)", "acow Prop. 6.1.6, 6.1.12 (free ⇔ stable)"]
evidence = ["research/equations-and-constraints/certified-free-hulls/log.md", "research/equations-and-constraints/certified-free-hulls/verify_all.py", "research/equations-and-constraints/certified-free-hulls/results.txt", "research/equations-and-constraints/certified-free-hulls/search_chain6_exact.py", "research/equations-and-constraints/certified-free-hulls/search_chain6_exact.txt", "research/equations-and-constraints/certified-free-hulls/search_chain6_exact17.txt", "research/equations-and-constraints/certified-free-hulls/search_chain6.txt", "research/equations-and-constraints/certified-free-hulls/explore.txt", "research/equations-and-constraints/free-hull-second-reading/log.md"]
```

## Source statement (source-stated)

acow Problem 6.2.5 defines the free rank r_f, the ω-free rank r_ω, the right-unitary rank r_u and the
combinatorial rank r, and asks (a) to show r ≤ r_u ≤ r_ω ≤ r_f ≤ Card(X), (b) to find an example with
strict inequalities. No solution is given in the manuscript.

## The chain (independently-proved)

**Lemma 1 (nesting).** H_f ⊆ H_ω ⊆ H_u and H_ω ⊆ H_ζ (all as sets of finite words).
*Proof.* The finite words of a free finitary binoid form a free submonoid (an ω-code is a code), so
H_ω is a free submonoid containing X: H_f ⊆ H_ω. A prefix code P is an ω-code (decoding delay 0,
acow Prop. 6.1.9), so P^∞ is a free binoid containing X when P is the base of H_u: H_ω ⊆ P* = H_u.
A ζ-free binoid is in particular free, so the ω-free hull is contained in the ζ-free hull. ∎

**Lemma 2 (hull of a smaller hull's base).** If H_m ⊆ H_{m′} are two hulls in Lemma 1, then the
m′-hull of Y_m equals the m′-hull of X. *Proof.* Y_m ⊆ H_m ⊆ H_{m′}, so the m′-hull of Y_m is
contained in that of X; and it contains Y_m* ⊇ X, so it contains the m′-hull of X. ∎

**Theorem.** r ≤ r_u ≤ r_ω ≤ r_f ≤ Card(X), and r ≤ r_ζ ≤ r_ω.
*Proof.* r_f ≤ Card(X): the free-mode rewriting never increases Card (certified-hull theorem,
part (i)). For r_ω ≤ r_f: by Lemma 2 the ω-free hull of X is the ω-free hull of Y_f, whose base is
obtained from Y_f by the ω-mode rewriting, which never increases Card. The same argument with
(ru, Y_ω) and (ζ, Y_ω) gives r_u ≤ r_ω and r_ζ ≤ r_ω. Finally X ⊆ Y_u* and X ⊆ Y_ζ* give r ≤ r_u, r_ζ. ∎

The argument uses only the cardinality monotonicity of rewriting, not First-surjectivity, which
fails for right-unitary hulls ({a, ab} has Y_u = {a, b} but First = {a}).

**Incomparability of r_ζ and r_u** (computational-evidence, exact on the examples):
{a, ba, bb} has r_ζ = 2 < r_u = 3 (a prefix code whose reversal {a, ab, bb} is not an ω-code);
{a, ab, abb} has r_ζ = 3 > r_u = 2 (a ζ-code that is not prefix). Both are the shortest such
sets over {a, b} among sets of ≤ 4 words of length ≤ 3.

## Strictness

**Rank-one collapse.** If r(X) = 1 then every rank is 1. *Proof.* X ⊆ z* and {z} is a prefix
code, a ζ-code and a code, so every hull lies in z*; a base with two elements inside z* would
consist of two commuting words and not be a code (cow Cor. 1.2.6). ∎
Hence a fully strict chain has r ≥ 2 and Card(X) ≥ r + 4 ≥ 6.

**Additivity over disjoint alphabets.** If X = X₁ ⊔ X₂ with Alph(X₁) ∩ Alph(X₂) = ∅, each of
r, r_u, r_ω, r_ζ, r_f is the sum of its values on X₁ and X₂. *Proof.* For a hull H of X, H ∩ A_i*
is again free / stable / unitary (each condition is closed under intersection with A_i*, because the
premises and conclusion of stability or unitarity are factors of words in A_i*) and contains X_i, so
it contains the hull of X_i (for the binoid hulls intersect with A_i^∞: a free finitary binoid Y^∞
meets A_i^∞ in (Y ∩ A_i⁺)^∞, since a factorisation of a word over A_i uses only words over A_i); the
union of the two bases is of the required type (a double
factorisation splits along letters) and contains X, so it generates H. For r, the words used in
factorising X_i are factors of X_i. ∎ (126 unions checked, 0 failures.)
Each single gap is realised (shortest binary examples, rank vectors (r, r_u, r_ω, r_f, Card)):
{a, ba, bb} (2,3,3,3,3); {a, ab, abb} (2,2,3,3,3); {a, ab, bb} (2,2,2,3,3); {a, aa} (1,1,1,1,2).
Adding a word of X* to X raises Card by one and changes no hull.

**Full strictness, exact binary minimum (computational-evidence, exhaustive).**
`search_chain6_exact.py` enumerates every set of 6 distinct binary words with total length ≤ 16
(120 039 sets; any word lengths, since lengths above 8 cannot occur): none has
r < r_u < r_ω < r_f < Card. At total length ≤ 17 (415 431 sets) exactly four do, with ranks
(2, 3, 4, 5, 6):

| X | Y_f | Y_ω | Y_u |
|---|---|---|---|
| {a, aa, aba, abb, baba, babb} | {a, aba, abb, baba, babb} | {a, abb, ba, babb} | {a, ba, bb} |
| {a, aa, aba, abb, bbba, bbbb} | {a, aba, abb, bbba, bbbb} | {a, aba, bb, bbba} | {a, ba, bb} |

and their images under the exchange a ↔ b. Each row answers acow Problem 6.2.5(b); combined with
the Card ≥ 6 bound, the minimum cardinality (6, any alphabet) and the binary minimum total length
(17) are exact.

## Related defect facts (computational-evidence unless stated)

- acow Prop. 6.2.3 (Card(Y_f) ≤ c(X)) is strict for {a, ab, ba, bb}: c = 3 (components {a, ab},
  {ba}, {bb}) and Y_f = {a, b}. In the frozen domain it is strict for 148 of 1455 non-codes.
- acow Theorem 6.3.4 is sharp with Card(X) = 4, which is forced (Card 3 would put X in z*): the
  shortest binary codes with neither X nor X̃ an ω-code have total length 9, and there are exactly
  four: {aa, ab, bb, aab} and its images {aa, ab, bb, abb}, {aa, ba, bb, baa}, {aa, ba, bb, bba} under
  reversal and a ↔ b (ζ-hull {a, b} in each case); this is shorter than acow Example 6.3.5 (total
  length 10). Total length 9 is minimal over {a, b}:
  every 4-set of total length ≤ 8 has words of length ≤ 4 and was searched, a 5-set of total
  length ≤ 8 contains both letters and is therefore not a code, and larger sets exceed total length 8.

## Transport (independently-proved)

Let φ: B* → A* be an injective morphism with φ(B) a code. Then H_f(φ(Z)) = φ(H_f(Z)) for finite
Z ⊆ B⁺, so r_f is invariant. *Proof.* φ(B*) is free and contains φ(Z), so H_f(φ(Z)) ⊆ φ(B*); free
submonoids of φ(B*) correspond under φ to free submonoids of B* (acow Prop. 6.1.4). ∎ The same holds for
r_ω when φ(B) is an ω-code (acow Prop. 6.1.11), and for r_u when φ(B) is a prefix code (then φ maps
right-unitary submonoids to right-unitary submonoids and φ(B*) is right-unitary). r can only
decrease under φ. Thus a strict example over any alphabet is carried to a two-letter alphabet by a
prefix-code coding (r stays below r_u).

## Boundary cases

Card(X) = 1: all ranks 1. X ⊆ z*: all ranks 1 (rank-one collapse). Card(X) = 2: all four hull
ranks coincide — r_u = 1 would put X in p* for the single base element p and collapse everything,
so r_u = r_ω = r_f, equal to 2 for a code and 1 otherwise; and r ≥ 2 unless X ⊆ z*.
