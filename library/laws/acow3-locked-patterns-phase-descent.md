+++
id = "law.acow3-locked-patterns-phase-descent"
kind = "law"
notation = "patterns over variables E, non-erasing h; AG(p) the adjacency graph (vertices x^L, x^R; an edge x^L -- y^R iff xy is a factor of p); p locked iff AG(p) is connected; w(1) = phi_1^omega(a_0) over {a_0, a_1, b_0, b_1} with phi_1(a_i) = a_0 b_i, phi_1(b_i) = a_1 b_i; t(c) the type (0 for a, 1 for b), i(c) the index; d >= 2"
standing = "independently-proved (phase-descent theorem; w(1) satisfies its hypotheses; hence Problem 3.2.2, locked patterns are 4-avoidable); computational-evidence (identities checked on 2^16 letters; uniqueness of the d = 2, 4-letter case up to renaming by exhaustive enumeration of the morphisms, classes compared by length-16 factor sets); source-stated (Problem 3.2.2 and its hint, Problem 3.3.4); literature pointer (w(1) is the Baker-McNulty-Taylor word b4)"
statement = "Phase-descent theorem: let w be an infinite word and d >= 2 such that (A) all occurrences of each letter lie in one residue class mod d, and (B) for every phase r in 0..d-1 there is an injective map psi_r from letters to words of length d with w[dq+r .. dq+r+d) = psi_r(w[q]) for all q >= 0. Then w avoids every locked pattern. w(1) satisfies (A) and (B) with d = 2 (psi_0 = phi_1, psi_1(c) = b_{i(c)} a_{1-t(c)}), so w(1) avoids every locked pattern and every locked pattern is 4-avoidable, which is Problem 3.2.2. The bound 4 is attained (Problem 3.3.4). For d = 2 and four letters every fixed point of a 2-uniform morphism that satisfies (A) and (B) has, up to renaming, the factors of w(1) (computational evidence)."
hypotheses = ["w infinite; h non-erasing; the pattern p locked (AG(p) connected over all 2 |alph p| vertices)", "(A) and (B) as stated; (B) for every phase r, not only r = 0", "for non-locked p the theorem says only what the remark below states"]
sources = [
  "acow; acow-ms; manuscript pp. 102-103; ch. 3, sec. 3.2.1; adjacency graph AG(p), free sets, reduction",
  "acow; acow-ms; manuscript pp. 106-107; ch. 3, sec. 3.2.3; definition of phi_k and w(k) (here k = 1), Lemmas 3.2.6-3.2.7",
  "acow; acow-ms; manuscript p. 116; ch. 3, Problem 3.2.2 (locked patterns are 4-avoidable; hint: modify Lemma 3.2.7 to show w(1) avoids them) and Problem 3.2.3 (2-chops, uses 3.2.2)",
  "acow; acow-ms; manuscript p. 117; ch. 3, Problem 3.3.4 (the locked pattern abwbcxcaybazac, Greek letters renamed, has avoidability index 4)",
  "acow; acow-ms; manuscript p. 118; ch. 3, Notes (Baker, McNulty and Taylor 1989 defined locked patterns)",
  "literature, metadata and secondary statement only (not read): K. A. Baker, G. F. McNulty, W. Taylor, Growth problems for avoidable words, Theoret. Comput. Sci. 69 (1989) 319-345, doi:10.1016/0304-3975(89)90071-6; their fixed point b4 of 0->01, 1->21, 2->03, 3->23 is described in P. Ochem, T. Pierron, 4-tangrams are 4-avoidable, arXiv:2502.20774v2, sec. 2 (read)",
]
dependencies = ["library/constructions/acow3-universal-pattern-avoider.md", "library/laws/four-variable-pattern-avoidability-index.md", "library/constructions/universal-pattern-avoider.md", "library/constructions/zimin-reduction.md"]
evidence = ["research/construction-discovery/acow3-locked-pattern-phase-descent/LOG.md", "research/construction-discovery/acow3-locked-pattern-phase-descent/check.py", "research/construction-discovery/acow3-locked-pattern-phase-descent/transport.py", "research/construction-discovery/acow3-locked-pattern-phase-descent/classify2.py", "research/construction-discovery/acow3-locked-pattern-phase-descent/runs/"]
+++

# Locked patterns and phase descent

Printed-edition locators are unknown; pages are the manuscript's running heads. Definitions of AG(p), free sets and reduction are in `library/constructions/zimin-reduction.md`. The word w(1) and its Toeplitz description are in `library/constructions/acow3-universal-pattern-avoider.md`.

A pattern is **locked** when AG(p) is connected (p. 116). A locked pattern has no free set, because for every variable x the vertices x^L and x^R lie in the same component. So a locked pattern is irreducible, and avoidable by Theorem 3.2.1. Problem 3.2.2 asks for more: avoidance on four letters. Its hint is to adapt the decisive-word argument of Lemma 3.2.7. The proof below does not use decisive words. It uses one invariant, the residue of a position.

## The theorem (independently proved)

**Hypotheses.** Let w be an infinite word and d >= 2.

- (A) For every letter c, all occurrences of c in w lie in one residue class tau(c) mod d.
- (B) For every phase r in {0, ..., d-1} there is an injective map psi_r from letters to words of length d such that w[dq+r .. dq+r+d) = psi_r(w[q]) for every q >= 0.

**Theorem.** w avoids every locked pattern.

*Proof.* Suppose w encounters a locked pattern p. Choose an occurrence, a factor h(p) at position n, with the sum S of the lengths |h(x)| as small as possible.

1. **Residues of the images.** For each variable x, every occurrence of h(x) begins with the same letter. By (A), every occurrence therefore starts at a position congruent to s(x) = tau(first letter of h(x)). It ends just before a position congruent to e(x) = s(x) + |h(x)| mod d.
2. **The labelling is constant.** Label the vertex x^L with e(x) and the vertex y^R with s(y). If xy is a factor of p, then at that place in the occurrence h(y) starts where h(x) ends. So e(x) = s(y), and the two ends of every edge of AG(p) carry the same label. AG(p) is connected, so the labels have a single value rho. In particular s(x) = e(x) for every x, that is, |h(x)| is a positive multiple of d.
3. **Descent.** Every occurrence of every h(x) starts at a position dq + rho and has length d L_x. By (B) it equals psi_rho(w[q .. q+L_x)). Since psi_rho is injective and uniform, the word g(x) = psi_rho^{-1}(h(x)) is well defined and the same at every occurrence of x. The occurrence starts at n, which is congruent to s(first variable) = rho. Decoding the whole factor h(p) = w[n .. n+S) block by block shows that g(p) occurs at position (n - rho)/d.
4. **Contradiction.** g is non-erasing, because |g(x)| = |h(x)|/d >= 1. The sum of its image lengths is S/d < S, which contradicts the minimality of S. ∎

The proof uses AG(p) only through step 2. It needs (B) for the phase rho that the occurrence selects, and rho can be any phase, which is why (B) is required for all of them.

## w(1) satisfies the hypotheses with d = 2

w(1) = phi_1^omega(a_0), with phi_1(a_i) = a_0 b_i and phi_1(b_i) = a_1 b_i, as defined on p. 106 with k = 1.

- **(A).** Every image is an a-letter followed by a b-letter. So a-letters occupy the even positions and b-letters the odd positions, and tau(c) = t(c). This is also the observation in the proof of Lemma 3.2.6.
- **(B) at phase 0.** This is w = phi_1(w).
- **(B) at phase 1.** w[2q+1] is the second letter of phi_1(w[q]), which is b_{i(w[q])}. w[2q+2] is the first letter of phi_1(w[q+1]), which is a_{t(w[q+1])}. The types alternate along w, so this is a_{1 - t(w[q])}. Hence psi_1(c) = b_{i(c)} a_{1-t(c)}, and psi_1 is injective because c is recovered from (i(c), t(c)).

Equivalently, w(1) = a_0 psi_1(w(1)).

**Corollary (Problem 3.2.2).** w(1) avoids every locked pattern, so every locked pattern is 4-avoidable. ∎

This settles exactly the 13 cells that the census in `library/constructions/acow3-universal-pattern-avoider.md` left unknown. All 13 are locked: abcbdbad, abcdacba, abcdadba, abcdadbd, abcdbaca, abcdbacb, abcdbada, abcdbadc, abcdbdac, abcdbdad, abcdcacb, abcdcadb and abcdcbac. The census's 740 other locked rows, which were absent on finite prefixes, are now avoided by the infinite word.

## Sharpness and reach

- **Cross-check with the four-variable index table.** All 18 length-8 patterns that `library/laws/four-variable-pattern-avoidability-index.md` places at index exactly 4 are locked (C7). That record takes its upper bound 4 from the literature value for the formula AB.AC.BA.CA.CB. The theorem gives the same upper bound by a self-contained proof, through w(1).
- **Four letters is attained.** Problem 3.3.4 (p. 117) states that the locked pattern abwbcxcaybazac (the source's Greek letters renamed) has avoidability index 4. The source states this; it is not re-proved here. Its hint is that the corresponding simple formula is 3-unavoidable. That the pattern is locked was checked exactly (`runs/check.out`, C5).
- **The mechanism cannot use fewer than four letters at d = 2.** Under (A), the letters at even positions are disjoint from those at odd positions. By (B), the injective map psi_0 sends each letter to a pair (even letter, odd letter). So the alphabet size m satisfies m <= m_even * m_odd with m_even + m_odd = m, which forces m >= 4.
- **Uniqueness at d = 2 with four letters (computational evidence).** (B) at phase 0 says exactly that w is a fixed point of a 2-uniform morphism that is injective on letters. `classify2.py` enumerates all such morphisms onto Even x Odd for every parity split, with every admissible start letter: 3 splits, 24 bijections each, and the starts that make a fixed point. 48 pairs of morphism and start letter satisfy (A) and (B) on 2^12 letters. All 48 have the same set of length-16 factors as w(1), up to renaming (`runs/classify2.out`). Within this mechanism, then, the regular paperfolding word tagged by position parity looks like the only four-letter example. Equality of the full factor languages is not proved.
- **Other values of d.** The tagged Toeplitz words T(d, beta) satisfy (A) and (B). They are defined by w[n] = (n mod d, s(n)), with s(dq+j) = q mod d for j < d-1 and s(dq+d-1) = beta(s(q)) for a permutation beta of Z/d. `transport.py` checks the hypotheses on 2^14 letters for d = 2 and 3. Every pattern with at most 3 variables and length at most 6 that these words meet on short prefixes is non-locked. For d = 3 they need 9 letters, so they add generality but no better bound. At d = 2, beta = swap gives the same subshift as w(1) after renaming.
- **w(1) is not new.** Under a_0 -> 0, a_1 -> 2, b_0 -> 1 and b_1 -> 3 it is the fixed point b4 of 0 -> 01, 1 -> 21, 2 -> 03, 3 -> 23 that Baker, McNulty and Taylor (1989) considered. This was checked on 2^16 letters (C2); the identification is via Ochem and Pierron, sec. 2. Whether their paper contains the parity argument above is unknown, because it was not read.

## What the descent says about non-locked patterns (independently proved)

Steps 1-3 never used connectivity except to make the labelling constant. So for any pattern p and any word satisfying (A) and (B), the following holds.

1. **The labelling is constant on components.** In every occurrence h(p), the residue labelling is constant on each connected component of AG(p).
2. **Same-component variables have images of length divisible by d.** If x^L and x^R lie in the same component, then d divides |h(x)|.
3. **A minimal occurrence uses at least two residues.** If an occurrence gives every component the same label, it descends to a shorter occurrence of the same pattern. So an occurrence with S minimal gives at least two components different labels.

Two exact encounters in w(1) show this happening, both with two components labelled differently:

- abcbabc, with images of lengths 1, 1 and 5 at position 4 (re-verified, C5);
- abcdadcb, the factor 03210123 of b4, with all images of length 1. This is the 4-tangram that Ochem and Pierron observe in b4.

Which non-locked patterns w(1) avoids is still open.

## Relation to the source's hint

The hint points to Lemma 3.2.7 and its decisive words. Its key fact, that a variable with an image of odd length would form a free set, is step 2 above for d = 2: for a locked pattern no variable can have an image of odd length. Once all image lengths are even, the phase-1 coding psi_1 replaces the decisive-word construction and the morphism f of Lemma 3.2.7. The descent then returns the same pattern rather than a reduced one, so Lemma 3.2.5 is not needed. Problem 3.2.3 (2-chops) depends on Problem 3.2.2 through its hint. That reduction step is source-stated and is not re-proved here.

## Not established here

- The proofs have no second reader.
- Equality of the full factor languages in the uniqueness statement is not proved. The comparison used factors of length 16 only.
- The index-4 lower bound for abwbcxcaybazac is source-stated (Problem 3.3.4) and was not checked.
- Baker, McNulty and Taylor (1989) was not read, so whether this theorem or its proof is already there is unknown.
