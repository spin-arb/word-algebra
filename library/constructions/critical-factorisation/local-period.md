```toml
id = "central-local-period"
kind = "operator"
notation = "π_ρ(w, i) for a word w = a_1⋯a_n, a cut 1 ≤ i < n and a real ρ > 1; π(w, i) := π_2(w, i)"
standing = "source-stated definition (acow-ms p. 249–250), with the 'order at least ρ' reading justified below; window criterion independently proved; tables computationally checked"
statement = "π_ρ(w, i) is the least period of a word z = xy with |x| = |y|, ord(z) ≥ ρ, x suffix-comparable with a_1⋯a_i and y prefix-comparable with a_{i+1}⋯a_n. Equivalently, it is the least q ≥ 1 such that w restricted to positions [i − ⌈ρq/2⌉ + 1, i + ⌈ρq/2⌉] ∩ [1, n] has period q."
hypotheses = ["n ≥ 2", "1 ≤ i ≤ n − 1", "ρ > 1 real"]
sources = ["acow, acow-ms p. 249 (§8.2, pointed word, matching pair; §8.2.1 central repetition), p. 250 (π_ρ, Example 8.2.2), p. 251 (P_ρ, C_ρ, Z_ρ, S_ρ)", "appcw, appcw-ms p. 421–422 (§8.7, MLP_w(i), same notion for ρ = 2)"]
dependencies = ["research/factorisation-and-periodicity/critical-factorisation/witness.py"]
```

# Central local period

**Formation.** Let w = a_1⋯a_n and 1 ≤ i < n, and call (w, i) the cut after a_i. Two words are *suffix-comparable* when one is a suffix of the other. A pair (x, y) *matches* (w, i) when x is suffix-comparable with a_1⋯a_i and y is prefix-comparable with a_{i+1}⋯a_n. A *central repetition* at i is a word z = xy with |x| = |y| and (x, y) matching. The pair places z with its midpoint on the cut, and z may overhang either end of w. The *order* of a non-empty word is ord(z) = |z|/p(z), where p is the least period.

**Two readings of "order ρ" (observed discrepancy).** The definition on acow-ms p. 249 says ord(z) = ρ, and a rendered image of the page confirms the equality sign. That reading is incompatible with the rest of the section:
- For irrational ρ no word has order exactly ρ, yet π_ρ is used for every real ρ > 1 (p. 251, Proposition 8.2.3, ρ ≥ 2|w|).
- Under equality, an order of exactly 8/5 forces the period to be a multiple of 5. The printed π_1.6 row of Example 8.2.2 contains the values 1, 2 and 3. The computed exact-reading row is [5,5,5,5,5,5,5,15,15,15,10,5,5]; the computed "at least" row reproduces the printed one.

This record therefore uses ord(z) ≥ ρ. For ρ = 2 the two readings agree, because a minimal central square has a primitive root (see below). The critical factorisation theorem is stated only at ρ = 2.

**Window criterion (independently proved).** Fix q ≥ 1 and h ≥ 1. Place a candidate z of length 2h on the virtual positions i − h + 1, …, i + h. Matching then says exactly that z agrees with w at every position of that window that lies in [1, n]. Hence a central repetition with |x| = h and period q exists if and only if the clipped window W = [i − h + 1, i + h] ∩ [1, n] of w has period q:
- (⇒) Agreeing letters inherit the period q of z.
- (⇐) Extend w|W periodically with period q to the whole window.

The condition ord(z) ≥ ρ needs 2h ≥ ρ · p(z). If such a z exists it has period q with 2h ≥ ρq. Conversely, the periodic extension has p(z) ≤ q and so order at least 2h/q ≥ ρ. Enlarging h only enlarges W, which adds constraints. So the least admissible q is attained with h = ⌈ρq/2⌉, which proves the stated equivalence.

**Basic bounds (independently proved).**
- 1 ≤ π_ρ(w, i) ≤ p(w), since w itself has period p(w) on every window.
- π_ρ is non-decreasing in ρ under the "at least" reading, because ⌈ρq/2⌉ is non-decreasing.
- π_ρ(w, i) = 1 if and only if the clipped window for h = ⌈ρ/2⌉ is unary. For ρ = 2 this means a_i = a_{i+1}.

**ρ = 2.** The criterion becomes the following: π(w, i) is the least r such that a_j = a_{j+r} whenever i − r + 1 ≤ j ≤ i, j ≥ 1 and j + r ≤ n. The root x of a minimal central square is unbordered. A border t of x would give a shorter central square with root t, because t is a suffix and a prefix of x and so inherits both comparabilities. This is acow-ms p. 252, Proposition 8.2.4, re-proved here. Hence p(xx) = |x| and ord(xx) = 2 exactly. In appcw-ms p. 422 notation this is MLP_w(i), and its footnote fixes the period of the square xx as |x|.

**Boundary cases.**
- For n ≤ 1 there is no cut and the operator has an empty domain.
- At the end cuts i = 0 or i = n, if admitted (appcw leaves this open), every r ≥ 1 is admissible for ρ = 2 on one side, so the value is 1.
- For a unary word every π_ρ is 1.

**Transport.** π_ρ is invariant under injective letter renaming. Reversal maps the cut i of w to the cut n − i of the reversed word and preserves π_ρ, because the window criterion is symmetric about the cut.

**Evidence.**
- Example 8.2.2 and its continuation on p. 251 are reproduced exactly by `witness.py`: π_2 = [2,3,1,5,2,2,8,1,3,3,1,3,2], π_1.6 = [2,3,1,5,2,2,5,1,3,3,1,3,2], P_2 = 8, C_2 = {7}, P_1.6 = 5, C_1.6 = {4, 7}.
- The research log gives full results.
