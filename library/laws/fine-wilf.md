+++
id = "law.fine-wilf"
kind = "law"
notation = "w = w[0] w[1] ... w[n-1]; p is a period of w when 1 <= p and w[i] = w[i+p] for 0 <= i < n - p; d = gcd(p, q); p' = p/d, q' = q/d; G(n; p, q) the period graph below; c(n; p, q) its number of components"
standing = "source-stated (bound); independently-proved (bound, exact count, forest structure, extremal characterisation); computational-evidence (frozen ranges in the investigation)"
statement = "If w has periods p and q and |w| >= p + q - gcd(p, q), then gcd(p, q) is a period of w. Exactly: the words of length n over a k-letter alphabet having periods p and q number k^c(n;p,q), where c is given by the closed formula below; at the threshold the period graph is a forest of exactly gcd(p, q) trees."
hypotheses = ["p, q >= 1", "n >= 0", "any alphabet of k >= 1 letters"]
sources = [
  "cow; cow-ch1-ms; manuscript p. 9; ch. 1, sec. 1.3; Proposition 1.3.5 (two-power form, attributed to Fine and Wilf 1965)",
  "acow; acow-ms; manuscript p. 61; ch. 2, sec. 2.2.1; paragraph preceding Theorem 2.2.11 (period form and sharpness question)",
]
dependencies = ["library/constructions/central-words.md (extremal words in the coprime case)"]
evidence = ["research/factorisation-and-periodicity/fine-wilf-extremal/LOG.md", "research/factorisation-and-periodicity/fine-wilf-extremal/check.py"]
+++

# Fine–Wilf: the period graph and the exact count of doubly periodic words

Printed-edition locators are unknown. Manuscript pages are the manuscripts' own running-head numbers.

## The source statements

**Source-stated.** cow-ch1-ms p. 9, Proposition 1.3.5. If powers of words x and y, with |x| = n and |y| = m, share a left factor of length at least n + m − gcd(n, m), then x and y are powers of one word. acow-ms p. 61 gives the period form, which says that a word with periods k and ℓ and length at least k + ℓ − gcd(k, ℓ) has period gcd(k, ℓ), and calls the bound sharp.

The two forms are equivalent. A common left factor u of x^∞ and y^∞ has periods |x| and |y|. Conversely, a word with periods p and q is a common left factor of the powers of its own prefixes of lengths p and q. For the period form, w has period d. Its length-p prefix is then (w[0..d−1])^{p/d}, and the same holds for its length-q prefix.

## The period graph

**Construction.** G(n; p, q) has vertices 0, …, n − 1 and an edge {i, i + s} for every s ∈ {p, q} with i + s ≤ n − 1. When p = q the edges coincide, so they are counted once. A word w of length n has periods p and q exactly when w is constant on every connected component of G. Words of length n over k letters with both periods are therefore the k-colourings of the component set, k^{c(n;p,q)} in number. This is a bijection between such words and maps from components to letters, natural in the alphabet. Each component carries one letter, so w ↦ (letter on each component) and its inverse, painting each component, are mutually inverse.

**Transport and boundaries.** G(n; p, q) is the induced subgraph of G(n + 1; p, q) on the first n vertices. When n = 0 the graph is empty, so c = 0 and only the empty word counts. When n ≤ min(p, q) there are no edges and c = n. The map i ↦ n − 1 − i is an automorphism of G, since it preserves both edge lengths, so reversal preserves the solution set.

## Coprime case (independently proved)

Let gcd(p, q) = 1 and p < q.

**Connectivity at n = p + q − 1.** Consider σ(i) = (i + p) mod q on {0, …, q − 1}. It is a single q-cycle because p is a unit modulo q. For i < q − p, σ is the edge {i, i + p}. For q − p ≤ i ≤ q − 2, σ(i) = i + p − q is reached through the edges {i, i + p} and {i + p, i + p − q}. This works because i + p ≤ p + q − 2 = n − 1. Only the step leaving i = q − 1 may be unavailable. Removing one step from a single cycle leaves a path through all of {0, …, q − 1}, so those vertices lie in one component. Every j with q ≤ j ≤ n − 1 is joined to j − q ≥ 0. G(p + q − 1; p, q) is therefore connected.

**It is a tree, so all shorter graphs are forests.** G(p + q − 1) has (n − p) + (n − q) = p + q − 2 = n − 1 edges and is connected, so it is a tree. Each G(n′) with n′ ≤ p + q − 1 is an induced subgraph, hence a forest, and has vertices minus edges components:

> c(n; p, q) = n − max(0, n − p) − max(0, n − q)  for 0 ≤ n ≤ p + q − 1,  and c = 1 for n ≥ p + q − 1.

For n ≥ p + q, every new vertex j is joined to j − q, so connectivity persists. The formula is also valid for p = 1 and for q < p by symmetry.

**Consequences.**
- *Fine–Wilf, coprime form.* When n ≥ p + q − 1, c = 1 and w is a power of one letter.
- *Sharpness.* For 2 ≤ p < q and n = p + q − 2, c = 2. Over k letters there are k² words with both periods. k of them are unary and k(k − 1) use exactly two letters. If p = 1, then c = 1 already at every n ≥ 1, so no non-unary word exists.
- *At most two letters.* Any word with coprime periods p, q and length p + q − 2 uses at most two letters, because c ≤ 2. acow-ms p. 61 states this in the remark after Theorem 2.2.11.

## General case: reduction by residue columns (independently proved)

Let d = gcd(p, q). Both edge lengths are multiples of d, so every component lies inside one residue class r mod d. Relabelling r + jd ↦ j identifies the subgraph on column r with G(n_r; p′, q′), where n_r = ⌈(n − r)/d⌉ is the column's length. Hence

> c(n; p, q) = Σ_{r=0}^{d−1} c(n_r; p′, q′),

with the coprime formula above applied to each column. In particular c = d exactly when every column has length at least p′ + q′ − 1. Since column d − 1 is the shortest, this happens exactly when n ≥ d(p′ + q′ − 1) = p + q − d. Having period d means being constant on every column, which is having one colour per column. This yields the period form of the Fine–Wilf theorem with the sharp bound.

**Extremal words.** Take n = p + q − d − 1 = d(p′ + q′ − 1) − 1 and suppose neither of p, q divides the other, so p′, q′ ≥ 2. Then columns 0, …, d − 2 have length p′ + q′ − 1, so they are connected and constant. Column d − 1 has length p′ + q′ − 2 and two components. The word has period d exactly when that last column is constant. Therefore:

> The words of length p + q − d − 1 with periods p and q but not period d are exactly those whose first d − 1 residue columns are constant (arbitrary letters) and whose last column is a non-unary word of length p′ + q′ − 2 with periods p′ and q′. There are k^d (k − 1) of them over k letters. If p | q or q | p, there are none, since the period d is already one of the given periods.

The last column is, up to an injective renaming {0, 1} → alphabet, the central word z_{h, p′+q′} with h ≡ p′^{−1} (mod p′ + q′). [central-words.md](../constructions/central-words.md) explains why. Choosing the d − 1 column letters and the injective renaming gives a bijection with the extremal words. Its inverse reads each column.

## Computational evidence

`check.py` in the investigation directory passed every check over the frozen range. It confirmed the component formula for 1 ≤ p, q ≤ 24 and n ≤ p + q + 2, and the forest property up to p + q − d for p ≠ q. It matched k^c against brute-force counts in 1176 cases (k = 2, 3; p, q ≤ 7; n ≤ 11). It confirmed that the sharp threshold exists exactly when neither period divides the other. It confirmed the extremal shape and the count k^d(k − 1) by brute force (k = 2, 3; p, q ≤ 8) and by exact component colouring (44 cases, p < q ≤ 16). These finite checks can refute; the proofs above carry the general claims.

## Open threads

- The closed formula makes the generating function Σ_n |{w : periods p, q}| t^n immediate. Extending the count to three or more periods, where the period graph is no longer a forest below the threshold, is **unknown** here. A known generalisation exists, the Castelli–Mignosi–Restivo bound for three periods, but it is not located in the pinned sources and has not been checked.
- Relating the tree G(p + q − 1; p, q) to the Christoffel path of slope q/p and to the Euclidean algorithm is a natural derivation, not attempted here.
