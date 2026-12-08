# Elementary sets and decoding delay: Problems 6.1.2-6.1.4, 6.2.6-6.2.9 and 6.4.2 of Lothaire II

```toml
id = "law:acow6-elementary-sets-and-decoding-delay"
kind = "law"
notation = "X, Y ⊆ A⁺ finite unless stated; d(X) the decoding delay of a code X (∞ if unbounded); Lg(X) = Σ_{x∈X} |x|; r(X) = min{Card Y : X ⊆ Y*} (combinatorial rank); X elementary iff r(X) = Card X; X = Y ∘ Z composition (Z ⊆ B⁺, Alph Z = B, φ: B → Y a bijection, X = φ(Z))"
standing = "mixed: problem statements source-stated; solutions L1-L8 independently-proved (no second reader); finite checks computational-evidence; the exact maximum of d over two-element codes is proved, its uniqueness of extremals is not"
statement = "(L1) A submonoid M is stable iff u, uv, vu ∈ M ⇒ v ∈ M. (L2) Unbounded delay does not need infinite ambiguity once X is infinite: {a, b} ∪ ab*c is a rational ω-code with unbounded delay, and it is the base of ⋂_n X_n* for codes X_n of bounded delay. (L3) Two-element codes are ω-codes by a direct induction. (L4) A morphism-level and a set-level notion of elementary agree. (L5) d(Y ∘ Z) ≤ d(Y) + d(Z), sharp. (L6) An elementary X has d(X) ≤ Lg(X) − Card X, sharp for every Card X ≥ 1 that the alphabet allows. (L7) Over two-element codes the maximum delay at total length L is exactly L − 2. (L8) An elementary X ⊆ A* has Card X ≤ Card A, and it is maximal elementary iff Card X = Card A."
hypotheses = "A finite alphabet; codes, ω-codes and decoding delay as on acow-ms p. 177; composition as on p. 182; simplifiable and elementary as on p. 182 (finite sets); elementary morphism as in Problem 6.2.7 (p. 199)"
sources = ["acow / acow-ms (gzip sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e), ch. 6 'Codes': manuscript p. 176 (stability, Prop. 6.1.6), p. 177 (decoding delay, Example 6.1.8, Prop. 6.1.9), pp. 182-183 (Cor. 6.2.6, 6.2.7, Example 6.2.8, composition, Prop. 6.2.10-6.2.11, (6.2.1)-(6.2.2)); Problems 6.1.2, 6.1.3, 6.1.4 (p. 197), 6.2.6, 6.2.7, 6.2.8, 6.2.9 (p. 199), 6.4.2 (p. 200); Notes p. 201 (Problems 6.1.3 from Devolder et al. 1994; 6.1.4 and 6.2.1 attributed further, bibliographic pointer only); printed (2002) pages unknown"]
dependencies = ["construction:free-hull (library/constructions/free-hull.md)", "law:hull-rank-chain (library/laws/hull-rank-chain.md): r(X) and the rank chain", "law:omega-code-reversal (library/laws/omega-code-reversal.md)", "acow Prop. 6.1.9 (finite: bounded delay ⇔ ω-code)", "acow Cor. 6.2.7 (elementary ⇒ ω-code)", "Kraft-McMillan inequality for codes (standard theory of codes, outside the pinned source)"]
evidence = ["research/word-structures/acow6-elementary-delay-composition/LOG.md", "research/word-structures/acow6-elementary-delay-composition/findings.tsv", "research/word-structures/acow6-elementary-delay-composition/lib.py", "research/word-structures/acow6-elementary-delay-composition/runs/"]
```

## Definitions as used

A code X has *decoding delay* d (p. 177) when x y₁⋯y_d being a prefix of a word x′z (x, x′, y_i ∈ X, z ∈ X*) forces x = x′; d(X) is the least such d. Prefix codes have delay 0; {a, a^d b} has delay d (Example 6.1.8, reproduced). A finite X is *simplifiable* if X ⊆ Y* with Card Y ≤ Card X − 1, *elementary* otherwise (p. 182). Every Y realising r(X) may be cut down to the words actually used, so it consists of factors of words of X. This is what makes r computable by finite search (`lib.rank`).

## L1. Stability by two words (Problem 6.1.2): independently-proved

Stable means u, wv, uw, v ∈ M ⇒ w ∈ M (p. 176). (⇒) Given u, uv, vu ∈ M, apply stability to the quadruple (u, w = v, v′ = u): u ∈ M, vu ∈ M, uv ∈ M and u ∈ M, so v ∈ M. (⇐) Given u, wv, uw, v ∈ M, put U = vu ∈ M. Then Uw = v(uw) ∈ M and wU = (wv)u ∈ M, so the two-word condition with (U, w) gives w ∈ M. ∎

## L2. Delay against ω-ambiguity for infinite codes (Problems 6.1.3(b), 6.1.4): independently-proved

Let X = {a, b} ∪ {ab^n c : n ≥ 0}, a rational set. *Code:* every c ends a block ab^n c that starts at the nearest a to its left. The block is forced, and the rest is letters. *ω-code:* the same argument applies to every c. A word with no c has only its letter factorisation. *Unbounded delay:* a·b^d (the upper word a followed by d copies of b) is a prefix of ab^d c, with a ≠ ab^d c. So this answers 6.1.3(b). It agrees with 6.1.3(a), because a·ab^ω ∈ X^ω ∩ X·Adh(X).

For 6.1.4 take X_n = {a, b, b^n c} ∪ {ab^k c : k < n}. *Code:* a c is preceded by a run b^m. If m ≥ n, the block must be b^n c, because ab^k c needs k < n but the a would sit m − k > 0 letters further left. If m < n, it must be ab^m c. *Bounded delay:* an upper word a followed by d copies of b is a prefix of x′X* with x′ ≠ a only through ab^k c with k ≥ d, so d(X_n) ≤ n. *Intersection:* X ⊆ X_n* for every n, since ab^k c = a·b^{k−n}·b^n c when k ≥ n. Conversely, if w ∈ X_n* for some n > |w|, the word b^n c is too long to occur in w, so w ∈ X*. Hence ⋂_n X_n* = X*, whose base X is a code without bounded delay. Contrast Cor. 6.1.7: freeness passes to intersections, bounded delay does not.

## L3. Two-element codes are ω-codes, directly (Problem 6.2.6(a)): independently-proved

Claim P(x, y): if x ≠ y and x{x, y}^ω ∩ y{x, y}^ω ≠ ∅, then xy = yx. Induct on |x| + |y|, with |x| ≤ |y|. A common word starts with both x and y, so y = xy′ with y′ nonempty. If y′ = x then y = x², and the words commute. Otherwise write w = xs = ys′. Every word of {x, y}^ω lies in {x, y′}^ω and begins with x there. Hence s = y′s′ ∈ x{x, y′}^ω ∩ y′{x, y′}^ω. By induction xy′ = y′x, so x commutes with y = xy′. A two-element code cannot commute, since xy = yx gives two factorisations, so it is an ω-code. The defect theorem is not used. Problem 6.2.6(b) (unbounded delay) is Example 6.1.8, and L7 makes it exact.

## L4. Elementary sets and elementary morphisms (Problem 6.2.7): independently-proved

Let φ: B* → A* be a morphism and X = φ(B). If φ is not injective on B, or erases a letter, it factors through an alphabet with one letter fewer, so it is simplifiable. If Card B = Card X, then φ = α∘β with Card C ≤ Card B − 1 gives X ⊆ α(C)* with Card α(C) ≤ Card X − 1. Conversely, X ⊆ Y* with Card Y ≤ Card X − 1 gives β(b) = some Y-factorisation of φ(b), read over letters C ↔ Y, and α(C) = Y. Hence X is elementary iff the morphism induced by a bijection B → X is elementary. Every other morphism onto X is simplifiable.

## L5. Delay under composition (Problem 6.2.9): independently-proved, sharp

Let X = Y ∘ Z with d_Y = d(Y) and d_Z = d(Z) finite, and put d = d_Y + d_Z. Suppose φ(ζη₁⋯η_d) is a prefix of φ(ζ′w), where ζ, ζ′, η_i ∈ Z and w ∈ Z*. Over Y the upper side is a product of N ≥ |ζη₁⋯η_d| words of Y. Applying the delay of Y repeatedly (cancel the first Y-word and repeat) gives agreement on the first N − d_Y of them. Since every |η_i| ≥ 1, N − d_Y ≥ |ζη₁⋯η_{d_Z}|. Because φ is injective on B* (Y is a code), ζη₁⋯η_{d_Z} is a prefix of ζ′w in B*. The delay of Z then gives ζ = ζ′. So d(X) ≤ d_Y + d_Z.

*Sharp:* Y = Z = {a, ab} gives X = {a, aab} with delays 1 + 1 = 2. *Check (S3):* 630 555 composable pairs (binary Y of 2-3 words with Lg ≤ 7, Z of 1-4 words with Lg ≤ 6, both of bounded delay): 0 failures. The slack d_Y + d_Z − d_X takes the values 0-5, and 0 for 430 397 pairs (computational-evidence).

## L6. Delay of elementary sets (Problem 6.2.8): independently-proved, sharp

*Proof, by induction on Lg(X).* An elementary X is a code (Cor. 6.2.7). If X is prefix, d = 0 ≤ Lg − Card. Otherwise take x, y = xu ∈ X with u nonempty. Then u ∉ X ∖ {y}, since otherwise X ⊆ (X ∖ {y})*, which is simplifiable. So Y = (X ∖ {y}) ∪ {u} has Card Y = Card X and X ⊆ Y*. Y is elementary, because Y ⊆ W* would give X ⊆ W*. Also Lg(Y) = Lg(X) − |x|, and Alph_Y(X) = Y. By Prop. 6.2.11, X = Y ∘ Z with Z = (B ∖ {β_y}) ∪ {β_x β_u} in the obvious lettering. No word of Z begins with β_u, so d(Z) = 1. By L5 and induction, d(X) ≤ d(Y) + 1 ≤ Lg(X) − |x| − Card X + 1 ≤ Lg(X) − Card X. ∎

*Sharp:* {a, a^{L−2}b} attains L − 2, and over three letters {a, b, a^{L−3}c} attains L − 3. *Check (S2):* every elementary set of 2 binary words with Lg ≤ 14 (196 357 sets), and of 3 ternary words with Lg ≤ 8 (22 834 sets): 0 failures. The maximum delay at each Lg equals Lg − Card exactly. Binary sets of 3 or 4 words are never elementary (L8), so those sweeps are vacuous, as they must be.

## L7. Two-element codes: maximum delay L − 2: independently-proved

A two-element code is elementary, because rank 1 would make the words commute. By L6 its delay is at most Lg − 2, and Example 6.1.8 attains it. *Check (S4):* all two-element binary codes with Lg ≤ 14 (196 357 codes) and ternary two-element codes with Lg ≤ 10 (376 149 codes) are ω-codes with d ≤ Lg − 2. The bound is attained at every Lg (computational-evidence). Whether {a, a^{L−2}b} and its images under symmetry are the only extremals is not settled here: unknown.

## L8. Maximal elementary sets (Problem 6.4.2): independently-proved

If X ⊆ A* then r(X) ≤ Card Alph(X) ≤ Card A, so an elementary X has Card X ≤ Card A. If Card X = Card A, any elementary X′ ⊋ X would exceed this, so X is maximal.

Conversely, let Card X = n < k = Card A. If X ∪ {w} is simplifiable, then X ∪ {w} ⊆ Y* with Card Y ≤ n. Since X is elementary, Card Y = n and every word of Y is used by X. So Y belongs to the finite family S(X) of n-sets of factors of X with X ⊆ Y*. Each such Y is elementary, hence a code. Each has Σ_{y} k^{−|y|} ≤ n/k < 1, so Σ_m Card(Y* ∩ A^m) k^{−m} = 1/(1 − Σ_y k^{−|y|}) is finite (Kraft-McMillan reasoning). Then Card(Y* ∩ A^m)/k^m → 0. A finite union of such sets misses some word w of every large enough length. For that w, X ∪ {w} is elementary, so X is not maximal. ∎

*Check (S6):* for every elementary set of 1-2 ternary words (Lg ≤ 6 and ≤ 9) and 2-3 quaternary words (Lg ≤ 7 and ≤ 8), an extending word of length ≤ 3-4 was found. In every case erasing some letter c also kept X elementary of the same cardinality, a route the proof above does not need (computational-evidence).

## What is not settled here

Problems 6.1.5, 6.2.3, 6.3.1 (two-sided infinite words), 6.3.3, 6.3.4 and 6.3.6 remain pointers. The prefix-suffix composed Problems 6.2.10-6.2.11 are in construction:prefix-suffix-composed-codes (library/constructions/prefix-suffix-composed-codes.md).
