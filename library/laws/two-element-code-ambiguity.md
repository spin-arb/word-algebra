# Two-element codes: the ambiguity set is Pref(xy ∧ yx) (acow Problem 6.3.5)

```toml
id = "law:two-element-code-ambiguity"
kind = "law"
notation = "x, y ∈ A⁺; X = {x, y}; X^ω the infinite products of words of X; u ∧ v the longest common prefix of two (finite or infinite) words; Pref(L) the finite prefixes of words of L; Amb_X = Pref(xX^ω) ∩ Pref(yX^ω)"
standing = "statement source-stated as a Problem (acow ms p. 200, Problem 6.3.5); proof independently-proved here (no second reader); the stronger lemma checked by exhaustive computation on every binary pair with |x| + |y| <= 16 (917 037 non-commuting pairs) and every ternary pair with |x| + |y| <= 10 (376 149), zero failures"
statement = "If X = {x, y} is a two-element code, then every word of xX^ω begins with z c and every word of yX^ω begins with z d, where z = xy ∧ yx and c ≠ d are letters. Hence s ∧ t = xy ∧ yx for all s ∈ xX^ω, t ∈ yX^ω, and Amb_X = Pref(xy ∧ yx). This sharpens the known fact that X is an ω-code (acow Cor. 6.2.6; direct proof in law L3 of acow6-elementary-sets-and-decoding-delay) to an exact letter position: any two infinite products starting with x and with y first differ at position |xy ∧ yx| + 1 <= |x| + |y| - gcd(|x|, |y|), because xy ∧ yx = x^ω ∧ y^ω."
hypotheses = ["x, y nonempty", "X a code; for two-element sets this is equivalent to xy ≠ yx (acow Cor. 6.2.5, ms p. 182). If xy = yx the statement fails: Amb_X = Pref(r^ω) for the common primitive root r is infinite."]
sources = [
  "acow / acow-ms (gzip sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e), ch. 6, Problems for sec. 6.3, Problem 6.3.5, manuscript p. 200 (statement)",
  "acow / acow-ms, ch. 6, sec. 6.3.2, manuscript p. 186: notation u ∧ v and the definition Amb_X = Pref(xX^ω) ∩ Pref(yX^ω) (given there under Hypothesis 6.3.7)",
  "acow / acow-ms, ch. 6, sec. 6.2.3, Corollaries 6.2.5 and 6.2.6, manuscript p. 182 (two words satisfying a nontrivial relation are powers of one word; every two-element code is an ω-code, proved there through the ω-free hull)",
  "Printed (2002) page numbers unknown"
]
dependencies = ["library/laws/acow6-elementary-sets-and-decoding-delay.md (L3: the same Euclid-style induction, proving only that x{x,y}^ω and y{x,y}^ω are disjoint; L7: deciphering delay at most Lg − 2, a different, word-counted delay)", "law:omega-code-reversal (library/laws/omega-code-reversal.md): the general Amb_X and σ_X theory this case sits under", "library/laws/fine-wilf.md (only for the length bound on xy ∧ yx)"]
evidence = ["research/factorisation-and-periodicity/open-proofs-amb-and-recurrence/LOG.md", "research/factorisation-and-periodicity/open-proofs-amb-and-recurrence/amb2.py", "research/factorisation-and-periodicity/open-proofs-amb-and-recurrence/amb2.out", "research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/runs/s2-sweep.txt (earlier, independent check of the statement itself)"]
```

## What the statement says

For a general finite code, Amb_X collects the finite words that can be read both as the start of a product beginning with x and as the start of one beginning with y. Section 6.3 of acow shows that, under its Hypothesis 6.3.7, this set is either finite or the prefix set of a single infinite word σ_X. For two words there is nothing to choose: the ambiguity is always finite, and it is exactly the common prefix of the two products xy and yx. The whole infinite future is decided by the first |xy ∧ yx| + 1 letters.

## Proof (independently-proved)

**Lemma.** Let x, y ∈ A⁺ with xy ≠ yx. Then there are letters c ≠ d such that every word of x{x, y}^ω has prefix z c and every word of y{x, y}^ω has prefix z d, where z = xy ∧ yx. In particular |z| < |x| + |y|.

*Proof,* by induction on |x| + |y|. The statement is symmetric under exchanging x and y, so assume |x| ≤ |y|. Note x ≠ y, since equal words commute.

1. *x is not a prefix of y.* Then w = x ∧ y is a proper prefix of x and of y, and x, y continue w with different letters c, d. Every word of xX^ω begins with x, hence with w c; every word of yX^ω begins with w d. Applied to xy and yx this gives xy ∧ yx = w, so z = w.

2. *x is a prefix of y.* Write y = x y'. Then y' ≠ ε (otherwise x = y), and xy' ≠ y'x, because xy = x·xy' and yx = x·y'x, so xy = yx would force xy' = y'x. Every word of {x, y}^ω is a product of blocks x and xy', each of which begins with x; so it lies in x{x, y'}^ω. Hence
   - s ∈ xX^ω gives s = x s₁ with s₁ ∈ {x, y}^ω ⊆ x{x, y'}^ω;
   - t ∈ yX^ω gives t = x t₁ with t₁ = y' t₂, t₂ ∈ {x, y}^ω ⊆ {x, y'}^ω, so t₁ ∈ y'{x, y'}^ω.

   Since |x| + |y'| < |x| + |y|, the induction hypothesis for (x, y') gives letters c ≠ d with s₁ beginning with z' c and t₁ beginning with z' d, where z' = xy' ∧ y'x. So s begins with x z' c and t with x z' d. Finally xy ∧ yx = (x·xy') ∧ (x·y'x) = x (xy' ∧ y'x) = x z', so z = x z'.

The base of the induction is contained in case 1: when |x| + |y| = 2, x and y are distinct letters. ∎

**Problem 6.3.5.** Let X = {x, y} be a code, so xy ≠ yx. With z = xy ∧ yx and c, d as in the lemma:

- *Pref(z) ⊆ Amb_X.* xy x^ω ∈ xX^ω and yx x^ω ∈ yX^ω both begin with z, so every prefix of z lies in both prefix sets.
- *Amb_X ⊆ Pref(z).* If u ∈ Pref(s) ∩ Pref(t) with s ∈ xX^ω and t ∈ yX^ω, then u is a common prefix of s and t. By the lemma s and t agree on z and differ at the next letter, so u is a prefix of z.

Hence Amb_X = Pref(xy ∧ yx). ∎

**Consequences.**

1. *Every two-element code is an ω-code* (acow Cor. 6.2.6, ms p. 182, proved there through the defect theorem for the ω-free hull). A direct proof by the same Euclid-style induction is already recorded as L3 of [acow6-elementary-sets-and-decoding-delay](acow6-elementary-sets-and-decoding-delay.md). L3 shows that x{x, y}^ω and y{x, y}^ω are disjoint. The lemma here adds where they separate: always at the same letter, position |z| + 1, whatever follows the first factor.
2. *Letter-level decision point.* The lemma decides the first factor of an infinite product from its first |z| + 1 letters. This counts letters. It is not the deciphering delay d of acow sec. 6.1, which counts code words; that delay is at most Lg − 2 by L7 of the same record. Taking s = x^ω and t = y^ω in the lemma gives z = x^ω ∧ y^ω. A common prefix of x^ω and y^ω has periods |x| and |y|. By Fine and Wilf, a common prefix of length |x| + |y| - gcd(|x|, |y|) would have period gcd(|x|, |y|), so x and y would be powers of one word and would commute. Hence |z| ≤ |x| + |y| - gcd(|x|, |y|) - 1. The bound is attained on the checked domains, for example by x = a, y = b, z = ε. The Fine–Wilf step is a pointer to [the Fine–Wilf record](fine-wilf.md) and is not re-proved here.
3. *Relation to σ_X.* Under Hypothesis 6.3.7 with Card X = 2 we would need X not to be an ω-code. Consequence 1 shows that this never happens. So two-element codes sit entirely outside the σ_X regime of [omega-code-reversal](omega-code-reversal.md), and their ambiguity is the finite set Pref(xy ∧ yx).

## Checks (computational-evidence)

`amb2.py` was written independently of the acow6 investigation's `codes.py`. For every pair (x, y) with xy ≠ yx, it computes the exact set of length-(|z| + 1) prefixes of xX^ω and of yX^ω by frontier search. It asserts that each set is a singleton, that the two singletons differ, and that both extend z. On a subsample (all pairs with |x| + |y| ≤ 12, and those with |x| + |y| ≡ 0 mod 3 beyond), it also enumerates Amb_X at every length up to |xy| + 2 and compares the result with Pref(z). There were no failures: 917 037 binary pairs with |x| + |y| ≤ 16 and 376 149 ternary pairs with |x| + |y| ≤ 10 (`amb2.out`). The maximum of |z| - (|x| + |y| - gcd) was -1, as consequence 2 says.

No second reader.
