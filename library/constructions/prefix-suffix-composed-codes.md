# Prefix-suffix composed codes: a decision procedure and Problems 6.2.10-6.2.11 of Lothaire II

```toml
id = "construction:prefix-suffix-composed-codes"
kind = "construction"
notation = "X ⊆ A⁺ finite code; X = X_1 ∘ … ∘ X_k composition (acow p. 182); a factor is trivial when it consists of letters only; m(X) = least number of nontrivial factors in a decomposition of X with every factor a prefix or a suffix code (∞ if none); Lg(X) = Σ |x|"
standing = "mixed: definitions and problem statements source-stated; the decision procedure's termination and completeness, every two-element code being P ∘ S, and closure of suffix codes under composition independently-proved; values of m on finite domains, non-composability of {a, aba, babaab} and the maximal completion computational-evidence (exhaustive under an implementation, no second reader); Problem 6.2.11(a) for n ≥ 3 only checked, not proved; 6.2.11(b) tight for n = 3, open here for n ≥ 4"
statement = "m(X) is computable: m = 0 on letter sets, 1 on nontrivial prefix or suffix codes, and otherwise 1 + min m(Y) over Y ∘ Z = X with Z prefix or suffix, Y a code, Y ≠ X, Lg(Y) < Lg(X). Every two-element code has m ≤ 2 (a prefix code composed with a suffix code). {a, aba, babaab} has m = ∞ and lies in the 11-word maximal code {a, bb, aba, bbba, babaaa, babaab, bababb, babaaaba, babaabba, babababa, bababbba}. On binary codes with 3 words and Lg ≤ 13, and with 4 words and Lg ≤ 12, m ≤ 3. For 3 words this is 2n − 3, attained by {a, aba, aabab}."
hypotheses = "finite codes; prefix-suffix composed as in Problem 6.2.10 (acow-ms p. 199)"
sources = ["acow / acow-ms (gzip sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e), ch. 6: composition, Prop. 6.2.10, (6.2.1)-(6.2.2), Prop. 6.2.11 (pp. 182-183); Problems 6.2.10, 6.2.11 (p. 199); sec. 6.4 maximal codes and Problem 6.4.1 (pp. 194-195, 200); Notes p. 201 (Restivo, Salemi and Sportelli 1989 conjecture that three-element codes are prefix-suffix composed; Derencourt 1996 counterexamples including {a, aba, babaab}, all includable in a finite maximal code; bibliographic pointers only); printed (2002) pages unknown"]
dependencies = ["law:acow6-elementary-sets-and-decoding-delay (library/laws/acow6-elementary-sets-and-decoding-delay.md)", "construction:free-hull (library/constructions/free-hull.md)", "acow Prop. 6.2.11 (X ⊆ Y*, Alph_Y X = Y, Y a code ⇒ X = Y ∘ Z)", "acow Problem 6.4.1 (rational code maximal ⇔ complete), used with codes.is_complete of research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/"]
evidence = ["research/word-structures/acow6-elementary-delay-composition/LOG.md", "research/word-structures/acow6-elementary-delay-composition/lib.py (ps_min, ps_witness)", "research/word-structures/acow6-elementary-delay-composition/runs/S5-*.txt", "research/word-structures/acow6-elementary-delay-composition/runs/S7-W8.txt", "research/word-structures/acow6-elementary-delay-composition/runs/S8-*.txt", "research/word-structures/acow6-elementary-delay-composition/findings.tsv"]
```

## Formation

A decomposition X = Y ∘ Z exists exactly when Y is a code with X ⊆ Y* and Alph_Y(X) = Y (Prop. 6.2.11). Then Z is the set of Y-factorisations of X, read over letters indexing Y. Two decompositions make no progress. Y = Alph(X) returns Z ≅ X, and Y = X returns Z = letters. Every other Y has Lg(Y) < Lg(X): each y is used, and some x splits into at least two Y-words. Because composition is associative ((6.2.1)), a decomposition X_1 ∘ … ∘ X_k can be peeled from the right, X = (X_1 ∘ … ∘ X_{k−1}) ∘ X_k. Trivial (letter) factors can be dropped. So the recursion of the statement is exhaustive, and it terminates by Lg. The candidate sets Y are unions of pieces of one factorisation of each x (`lib.candidate_Ys`), so the search is finite. `lib.ps_witness` returns a minimal decomposition, outermost factor first.

## Closure: suffix codes compose to suffix codes (independently-proved)

Let Y and Z be suffix codes and X = Y ∘_φ Z. Suppose φ(z₁) is a proper suffix of φ(z₂). Both words lie in Y*. A suffix code parses deterministically from the right, so the Y-factorisation of φ(z₂) ends with that of φ(z₁). Pulling back by the injective φ, z₁ is a proper suffix of z₂, which contradicts Z being suffix. The same holds for prefix codes, read from the left. So in a minimal decomposition the factors alternate between prefix and suffix.

## Two-element codes (Problem 6.2.10(a)): independently-proved, with m ≤ 2

Let {x, y} be a code. If neither word is a prefix of the other, it is a prefix code (m ≤ 1). Otherwise y = xy′, and y′ ≠ x because {x, xx} is not a code. Then Y = {x, y′} is a code, since xy′ = y′x would make x and y commute, and {x, y} = Y ∘ {β, βγ} with β ↦ x, γ ↦ y′. The factor {β, βγ} is a suffix code. Recursing on the shorter Y ends at a prefix code after a run of suffix factors, and these compose to one suffix code by the closure above. So {x, y} = P ∘ S. *Check:* every two-element binary code with Lg ≤ 12 has m ∈ {1, 2} (S5, 0 failures). m = 2 first occurs at {a, aba} = {a, ba} ∘ {a, ab}.

## {a, aba, babaab} (Problem 6.2.10(b, c)): computational-evidence

The exhaustive procedure gives m = ∞: no decomposition into prefix and suffix codes exists. *Not prefix-suffix composed* is thus decided by a finite search. Its correctness rests on the completeness argument above and on the implementation, with no second reader.

Among binary three-word codes this is not isolated. The non-composable codes number 4, 4, 10 and 22 at Lg = 10, 11, 12 and 13 (S5). The first in search order are {a, aba, ba^k bab} for k = 2, …, 5. The source's example is one of the four at Lg 10.

*Maximal completion (6.2.10(c)):* a randomised greedy completion with words of length ≤ 8 (S7, seed 7, 400 tries) gives the 11-word code of the statement. Its Kraft sum is 1/2 + 1/4 + 1/8 + 1/16 + 3/64 + 4/256 = 1, it passes the code test, and it is complete (`codes.is_complete`). By Problem 6.4.1 it is therefore a finite maximal code containing {a, aba, babaab}. This agrees with the Notes' remark that Derencourt's counterexamples embed in finite maximal codes (source-stated, p. 201). Minimality of this completion was not sought.

## Number of factors (Problem 6.2.11): checked, tight for n = 3 only

*(a), bound 2n − 3 for n ≥ 3:* binary codes with 3 words and Lg ≤ 13 have m ≤ 3 = 2·3 − 3 (S5). Those with 4 words and Lg ≤ 12 have m ≤ 3 < 5. There are 0 violations, but no proof is given here.

*(b), tightness:* for n = 3, {a, aba, aabab} has m = 3, as ({a, ab}, suffix) ∘ ({a, ba, bb}, prefix) ∘ ({a, ac, b}, suffix). It first occurs at Lg 9 and is the least such Lg. For n = 4 a seeded random search over alternating chains of small prefix and suffix codes (S8, Lg ≤ 22) found m = 3 at most, for example m({aab, aabab, aababaa, ababaab}) = 3. Whether 5 is attained for n = 4 is unknown here.

The exclusion of n = 2 in the problem is consistent with the two-element section above: two-element codes can need 2 factors, which is more than 2·2 − 3 = 1.
