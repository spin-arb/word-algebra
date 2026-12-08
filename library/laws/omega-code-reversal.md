# One-sided ambiguity of finite codes: the word σ_X, the ζ-defect of two and three-element codes

```toml
id = "law:omega-code-reversal"
kind = "law"
notation = "X ⊆ A⁺ finite; X̃ its reversal; First/Last/Alph the sets of first letters, last letters, letters; u ∧ v the longest common prefix; Amb_X = Pref(xX^ω) ∩ Pref(yX^ω) (finite words); ω-code: every infinite word has at most one X-factorisation; ζ-code: X and X̃ are ω-codes; Y_ζ the base of the ζ-free hull (see law:hull-rank-chain)"
standing = "mixed: every numbered statement source-stated with a source proof (acow secs. 6.3.1-6.3.3, pp. 184-194); every finite statement and the source examples checked by computation (computational-evidence, exhaustive on stated domains, zero failures); the reduction of Devolder's conjecture and the minimal four-element counterexample to Prop. 6.3.15 beyond Card 3 are this investigation's (independently-proved reduction; exhaustive minimality); no second reader"
statement = "Let X be a finite code. If X has Card(First X) = Card X - 1 and is not an ω-code (Hypothesis 6.3.7) there is a unique infinite word σ_X with Amb_X = Pref(σ_X); X* is closed under ∧; σ_X = r s^ω = r' s'^ω with r, s, r', s' ∈ X* and different first X-factors, but σ_X is never t^ω with t ∈ X⁺; if X̃ also satisfies the hypothesis, σ_X and σ_X̃ are purely periodic. Consequently (Prop. 6.3.6) a finite code with Card Alph = Card X - 1 and Alph = First = Last has X or X̃ an ω-code; (Thm 6.3.4) a finite code with neither X nor X̃ an ω-code has Card Y_ζ ≤ Card X - 2; (Cor. 6.3.14) for every three-element code, X or X̃ is an ω-code; (Prop. 6.3.15) a three-element code has at most one infinite word with two factorisations that start differently. For three-element codes the uniqueness fails from Card 4 on, already at total length 9."
hypotheses = ["X ⊆ A⁺ finite and a code (all statements)", "Hypothesis 6.3.7 where stated: X not an ω-code and Card(First X) = Card X - 1", "Card X = 3 for Cor. 6.3.14 and Prop. 6.3.15"]
sources = [
  "acow / acow-ms, ch. 6, sec. 6.0 (introduction), manuscript p. 173: announces the defect theorems and the three-element consequence of Theorem 6.3.4",
  "acow / acow-ms (gzip sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e), ch. 6, sec. 6.3.1, Theorems 6.3.2, 6.3.4, Proposition 6.3.6, Example 6.1.2 (continued), proof of Theorem 6.3.4, manuscript pp. 184-186",
  "acow / acow-ms, ch. 6, sec. 6.3.2, Hypothesis 6.3.7 (p. 186); Lemma 6.3.8 with proof and Figures 6.8-6.9 (pp. 187-188); Proposition 6.3.9, Lemma 6.3.10, Lemma 6.3.11 (p. 188); proof of Lemma 6.3.11, Figures 6.10-6.11, Lemma 6.3.12 (p. 189); proof of Lemma 6.3.12, Figures 6.12-6.13, Remark 6.3.13 (p. 190); proof of Proposition 6.3.6, Figures 6.14-6.16, inequality (6.3.8) (pp. 190-193)",
  "acow / acow-ms, ch. 6, sec. 6.3.3, Corollary 6.3.14, Proposition 6.3.15 with proof and (6.3.9) (pp. 193-194), Examples 6.3.16-6.3.17 and Figures 6.17-6.18 (p. 194)",
  "acow / acow-ms, ch. 6, Problems 6.3.1-6.3.3 (p. 199), 6.3.4-6.3.6 (p. 200) as statements; Notes (pp. 200-202): Honkala 1988 for Theorem 6.3.4, Karhumäki 1985a, 1985b for sec. 6.3, Julia 1996 for Problem 6.3.6, Devolder 1993 conjecture (p. 201), bibliographic pointers only",
  "Printed (2002) page numbers unknown throughout"
]
dependencies = ["law:hull-rank-chain (library/laws/hull-rank-chain.md): ζ-free hull, r_ζ", "construction:free-hull (library/constructions/free-hull.md)", "acow Prop. 6.1.9 (finite ω-codes are the finite codes of bounded deciphering delay, p. 177)", "acow Props. 6.2.10-6.2.11 (composition of codes, p. 183)", "Fine and Wilf (acow Prop. 1.2.1)"]
evidence = ["research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/LOG.md", "research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/items.tsv", "research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/codes.py", "research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/runs/s1-examples.txt", "research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/runs/s2-sweep.txt", "research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/runs/s3-many4.txt", "research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/runs/s6-devolder.txt"]
```

## Why this is a periodicity law

A finite code can still be *ambiguous at infinity*: one right-infinite word may carry two X-factorisations. Section 6.3 of acow shows that when the ambiguity is as small as it can be (only one pair of code words share a first letter), all of it is concentrated in **one** infinite word σ_X, which is eventually periodic with a period lying in X⁺ but is never itself a power t^ω of a code word product. Running the same argument on the reversal and pitting the two periods against each other with Fine and Wilf gives a contradiction, so the ambiguity can live on at most one side. The pay-off is a defect theorem of order two (Theorem 6.3.4) and, for three words, a one-sided bounded-delay theorem (Corollary 6.3.14).

## The local machinery (source-stated, pp. 186-190; checked)

Fix a finite code X satisfying **Hypothesis 6.3.7**: X is not an ω-code and Card(First X) = Card X - 1. Because some infinite word has two factorisations that start differently, the two words sharing a first letter must be prefix-comparable: x < y (proper prefix). All other words start with distinct letters, so outside the pair {x, y} every factorisation is forced by its next letter.

1. **Lemma 6.3.8 (lcp control).** For prefix-incomparable u, v: if both are prefixes of xX^ω (resp. yX^ω) then u ∧ v ∈ xX* (resp. yX*); if one is a prefix of xX^ω and the other of yX^ω then u ∧ v ∈ X*.
   *Shape of the source proof.* Call A the bad same-side pairs and B the bad cross-side pairs. From a pair in A, cancel the common factorisation prefix: since the factorisations first diverge at the pair {x, y}, this yields a pair in B with strictly shorter lcp. From a pair in B, use an infinite ambiguous word to manufacture a pair in A whose lcp is no longer. A minimal-lcp element of A then descends to a shorter one in A. So A and B are both empty.
2. **Proposition 6.3.9.** There is a unique σ_X ∈ A^ω with Amb_X = Pref(σ_X). Two incomparable elements of Amb_X would contradict part 1 of the lemma, because X is a code.
3. **Lemma 6.3.10.** u, v ∈ X* ⇒ u ∧ v ∈ X*. A minimal counterexample is a cross-side incomparable pair, which part 2 of the lemma excludes.
4. **Lemma 6.3.11.** σ_X = r s^ω = r' s'^ω with r, s, r', s' ∈ X* and First_X(rs) ≠ First_X(r's'). Only finitely many dangling suffixes exist, so the two factorisations of σ_X repeat a dangling suffix, and uniqueness of σ_X closes them into periodic tails. Also σ_X ≠ t^ω for every t ∈ X⁺: otherwise, after equalising lengths, rs = tr with two different first factors, contradicting that X is a code.
5. **Lemma 6.3.12.** If X and X̃ both satisfy Hypothesis 6.3.7, σ_X and σ_X̃ are purely periodic. The argument uses Lemma 6.3.10 on X̃ to show that σ_X is a proper suffix of itself. **Remark 6.3.13**: with r, r' of minimal length, r is a suffix of s and r' of s'.

**Proposition 6.3.6** (proof pp. 191-193). Let X be a finite code with Card Alph X = Card X - 1 and Alph X = First X = Last X. Then X or X̃ is an ω-code. Assuming neither, both satisfy Hypothesis 6.3.7. With σ_X = p^ω and σ_X̃ = q̃^ω primitive (Lemma 6.3.12) and |p| ≥ |q|, the source bounds the reversed ambiguous prefix ũ by |ũ| < |p| + |q| (6.3.8). Otherwise Fine and Wilf would force σ_X̃ = s̃^ω with s̃ ∈ X̃⁺, which Lemma 6.3.11 forbids. Returning to X, it then shows |ũ| ≥ |q| + |p|. The hypothesis First = Alph is used to extend the maximal word ṽ.

**Theorem 6.3.4** (proof p. 185-186): take a counterexample of minimal total length. Proposition 6.2.11 writes X = Y ∘ X′ with Y = Y_ζ. Minimality and the composition rules force Y = Alph X and Card Y = Card X - 1, and Proposition 6.3.1 gives First = Alph = Last. Proposition 6.3.6 then contradicts the assumption.

## Three-element codes (source-stated, pp. 193-194; checked)

- **Corollary 6.3.14.** If X = {x, y, z} is a code, X or X̃ is an ω-code. Otherwise Theorem 6.3.4 would put X inside t* for a single word t, and a code cannot lie in t*. Read through Prop. 6.1.9, every three-element code has bounded deciphering delay in at least one direction.
- **Proposition 6.3.15.** A three-element code has at most one infinite word θ with two X-factorisations that start with different words. If Card First X = 1, set u = x^ω ∧ y^ω ∧ z^ω. Fine and Wilf gives |u| < min of the pairwise length sums. Every word of Pref(X^ω) at least as long as u has u as a prefix (6.3.9). So X′ = u⁻¹Xu is a three-element code with Card First X′ = 2 that is ambiguous exactly when X is, and θ = u σ_{X′}.
- **Example 6.3.16** {ba, bab, bb}: u = b, X′ = {ab, abb, bb}, σ_{X′} = ab^ω, θ = bab^ω. **Example 6.3.17** {ba, bab, abaa, aabaab}: a graph of infinite words with two factorisations, given to show that larger codes are more complex.

## Computational evidence (exhaustive, zero failures)

Two independent ω-code procedures (dangling-suffix graph; product of the prefix automata of xX^ω, yX^ω) and the certified-free-hulls implementation agree on every code tested. Domains are every set of the given cardinality over the alphabet with total length ≤ L (`runs/s2-sweep.txt`):

| check | domain | codes tested | cases under hypothesis |
|---|---|---|---|
| Cor. 6.3.14, Prop. 6.3.15 | Card 3, {a,b}, L ≤ 15; {a,b,c}, L ≤ 10 | 750 694; 431 074 | 8 174; 1 410 non-ω-codes |
| reduction X′ = u⁻¹Xu, θ = uσ_{X′} (proof of 6.3.15) | same | | 1 874; 174 |
| Prop. 6.3.9 (Amb_X a single infinite chain), Lemmas 6.3.10 (to length 12), 6.3.11, 6.3.12 | Card 3 as above; Card 4, {a,b,c}, L ≤ 8 | | 6 300; 1 236; 336 under Hyp. 6.3.7 |
| Prop. 6.3.6 | Card 3 as above; Card 4, {a,b,c}, L ≤ 8 | | 444 374; 12 282; 1 182 |
| Thm 6.3.4 (Card Y_ζ ≤ Card X - 2) | Card 4, {a,b}, L ≤ 13 | 23 941 | 558 |
| Problem 6.3.5: Card 2 ⇒ Amb_X = Pref(xy ∧ yx) | Card 2, {a,b}, L ≤ 16 | 917 037 | all |

Every source example of pp. 184-195 checks (`runs/s1-examples.txt`), including the factorisations quoted for Examples 6.3.3 and 6.3.5 and the path of Figure 6.18 in the dangling-suffix graph of Example 6.3.17.

## Beyond Card 3 (computational-evidence, exhaustive minimality)

Proposition 6.3.15 fails for four words, and already at **total length 9**, against total length 15 for Example 6.3.17. Over {a, b} there are exactly 8 four-element codes of total length 9 with at least two infinite words having two factorisations that start differently, and none of smaller total length (`runs/s3-many4.txt`): {a, aab, bab, bb}, {aa, aba, b, bba}, {aa, ab, abb, ba}, {aa, ab, aba, bb}, {aa, ab, bb, bba}, {aa, aab, ba, bb}, {aa, ba, bab, bb}, {ab, ba, baa, bb}. In every one the reversal is an ω-code. The number of length-n prefixes of such words grows like the Fibonacci numbers for {a, aab, bab, bb} (144, 233, 377, 610 at n = 13-16) and for Example 6.3.17 (2, 3, 8, 21, 34, 89 at n = 5, 10, …, 30), and linearly for four others (11, 12, 13, 14). This is observed growth only; whether exponential growth here always means uncountably many ambiguous words is not proved here.

## Devolder's conjecture (Notes p. 201): a reduction and finite evidence

The Notes record a conjecture of Devolder 1993: a three-element code X with w^n ∈ X* ⇒ w ∈ X* has no periodic word with two X-factorisations. Here "periodic word" is read as a right-infinite p^ω; the source does not define it at this point.

*Reduction (independently-proved).* For a three-element code that is not an ω-code, some p^ω has two X-factorisations **iff** the word θ of Prop. 6.3.15 is purely periodic. If two factorisations of p^ω first diverge after a common prefix z ∈ X*, then z⁻¹p^ω has two factorisations that start differently, so it equals θ by Prop. 6.3.15. A suffix of a purely periodic word is purely periodic. Conversely, θ = q^ω is itself such a word. ∎ (The equivalence was also cross-checked directly on every code in the domain, `runs/s6-devolder.txt`.)

*Evidence.* Over {a, b} at total length ≤ 14 (307 990 codes) and {a, b, c} at ≤ 9 (106 528 codes), 144 and 6 codes have θ purely periodic. Every one has an impurity witness w^n ∈ X*, w ∉ X*, already among the conjugates of θ's primitive period. So the conjecture holds on these domains. Its status after 2001 was not established; one web search found no resolution. This is unknown, not settled.

## Located only

Problems 6.3.1 (a two-sided finitary code is a ζ-code), 6.3.2 (ζ-defect examples for non-codes), 6.3.3 (uniqueness of the minimal pair in Lemma 6.3.11), 6.3.4 (Honkala's variant of Theorem 6.3.4 via elementary morphisms) and 6.3.6 (Julia 1996: no ω-code Y ⊆ X* with X^ω = Y^ω for a non-ω three-element code) are located as statements, with no solution here. The open problems in the Notes are located only: deciding X^ω = Y^ω for a finite ω-code Y, and whether every three-element code embeds in a finite maximal code (with the Restivo–Salemi–Sportelli prefix-suffix-composed conjecture and Derencourt's counterexamples).
