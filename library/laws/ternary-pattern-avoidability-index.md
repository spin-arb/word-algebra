+++
id = "law.ternary-pattern-avoidability-index"
kind = "law"
notation = "Patterns are words over variables a, b, c; an instance of p is h(p) for a non-erasing morphism h; mu(p) is the avoidability index (least k such that some infinite word over k letters has no instance of p as a factor; infinity if none). p | q: q has a factor h(p). A variable is isolated in p if it occurs exactly once. A formula u.v is encountered by w if h(u) and h(v) are both factors of w for one non-erasing h."
standing = "independently-proved (absorption law; mu = 3 for the five patterns, with Lemma 3.3.1 / Theorem 3.3.3 as source-stated inputs); computational-evidence (exhaustive binary searches, exact; morphic prefixes, evidence only); literature-stated (Ochem 2006 Table 1; Ochem-Rosenfeld 2017 Theorem 1; Cassaigne 1994 via these); source-dependent (index-2 rows by divisibility, resting on Theorem 3.3.3); no second reader"
statement = "(i) Absorption: if c is isolated in p = u c v and v is a factor of u, then mu(p) = mu(u) (symmetrically with u a factor of v); in general mu(u c v) is the index of the formula u.v. (ii) The five 3-variable patterns aabac, aabaca, aabca, ababcb and abbcb, left unknown by the Zimin-reduction investigation and bounded only by 8 through the universal avoider, have index exactly 3. (iii) Of the 423 patterns on exactly three variables of length 3 to 7, 14 are unavoidable, 268 have index 2, 134 have index 3, and 7 (ababcbc, abacbbc, abbacbc, abbcabc, abbccab, abcabbc, abccaab) have index 2 or 3 not decided here. None has index 4 or more. abacbab is the only avoidable one that is square-free and 2-unavoidable."
hypotheses = ["finite alphabets; non-erasing morphisms; patterns up to renaming of variables (normal form by first occurrence); mu invariant under reversal", "(iii) is per-row: each row of research/equations-and-constraints/acow3-ternary-pattern-indices/final.tsv carries its own standing and basis"]
sources = [
  "acow; acow-ms; manuscript p. 108; ch. 3, sec. 3.3.1; definition of the avoidability index and monotonicity under divisibility",
  "acow; acow-ms; manuscript p. 109; ch. 3, sec. 3.3.2; Lemma 3.3.1 (aa, aab, aaba, abba, aabb, abab, aabaa, aabab have index 3) and its table",
  "acow; acow-ms; manuscript pp. 110-111; ch. 3, sec. 3.3.2; Lemma 3.3.2 and Theorem 3.3.3 (binary patterns: 7 unavoidable, 22 of index 3, all others index 2)",
  "acow; acow-ms; manuscript p. 102 and p. 116; ch. 3, Theorem 3.2.1 and Problem 3.2.1 (unavoidable iff reducible iff divides a Zimin word)",
  "acow; acow-ms; manuscript p. 115; ch. 3, Problem 3.1.2 (a simple formula is avoidable iff the pattern with fresh isolated separators is; exercise statement)",
  "acow; acow-ms; manuscript p. 118; ch. 3, Notes (ternary classification started by Nilgens and Cassaigne, not complete; no classification of binary formulas)",
  "P. Ochem, A generator of morphisms for infinite words, RAIRO Theoretical Informatics and Applications 40 (2006) 427-441, Numdam open access, sha256 a34a14dc0cb92a27bda93345c51a5f1beb4418e6fca056d2b47adae653b318f2; Theorem 3.2 and Table 1 (2-avoidable ternary patterns); sec. 4 (binary word whose only squares are 00, 11, 0101)",
  "P. Ochem and M. Rosenfeld, Avoidability of formulas with two variables, Electronic Journal of Combinatorics 24(4) (2017) P4.30; arXiv:1606.03955v2, sha256 82c98790c11b4d4f41fb0e267d307e8c43a52b826b22b0ae567d63601e4bc499; Theorem 1 (maximally 2-unavoidable binary formulas), introduction (ABA.BAB has index 3; the index of every pattern on at most 3 variables is determined)",
]
dependencies = ["library/laws/binary-pattern-avoidability.md", "library/laws/avoidability-index-bounds.md", "library/constructions/universal-pattern-avoider.md"]
evidence = ["research/equations-and-constraints/acow3-ternary-pattern-indices/LOG.md", "research/equations-and-constraints/acow3-ternary-pattern-indices/final.tsv", "research/equations-and-constraints/acow3-ternary-pattern-indices/findings.tsv", "research/equations-and-constraints/acow3-ternary-pattern-indices/runs/", "research/equations-and-constraints/acow3-ternary-pattern-indices/avoid.c", "research/equations-and-constraints/acow3-ternary-pattern-indices/crosscheck.py", "research/equations-and-constraints/acow3-ternary-pattern-indices/classify.py", "research/equations-and-constraints/acow3-ternary-pattern-indices/formulas.py", "research/equations-and-constraints/acow3-ternary-pattern-indices/merge.py"]
relates = "settles the five patterns recorded as unknown in research/equations-and-constraints/zimin-avoidability/findings.tsv and sharpens the bound 8 of research/equations-and-constraints/acow3-universal-avoider/findings.tsv to the exact value 3; no earlier verdict is withdrawn"
+++

# Avoidability index of patterns on three variables (acow ch. 3, beyond sec. 3.3.2)

Manuscript pages of `acow-ms`; printed locators unknown. The chapter classifies binary patterns completely (Theorem 3.3.3) and says the ternary classification is incomplete. This record closes the five cases the earlier Zimin investigation left open, and places every pattern on three variables up to length 7. It also states the elementary law that does most of the work.

## The absorption law

**Lemma (absorption).** Let c occur exactly once in p = u c v, where u and v do not contain c. If v is a factor of u, then mu(p) = mu(u).

*Proof.* Since u is a factor of p, u divides p, so mu(p) <= mu(u) by monotonicity (p. 108). For the reverse inequality let w be an infinite word over k letters that avoids p. Its orbit closure (the set of infinite words all of whose factors are factors of w) is a nonempty closed shift-invariant set. It contains a minimal such set, and every point w' of a minimal set is uniformly recurrent: each of its factors occurs in it with bounded gaps. Every factor of w' is a factor of w, so w' also avoids p. Suppose w' contained an instance h(u) at position i. Then h(v) is a factor of h(u), hence a factor of w', and by recurrence it occurs at some position j >= i + |h(u)| + 1. Setting h(c) to the nonempty word between positions i + |h(u)| and j gives the instance h(u) h(c) h(v) of p in w', a contradiction. So w' is an infinite word over k letters avoiding u, and mu(u) <= k. ∎

The same argument, without the factor hypothesis, shows that mu(u c v) is the index of the formula u.v. This is the one-separator case of Problem 3.1.2 (p. 115). With v empty or u empty no recurrence is needed: any occurrence of h(u) in an infinite word is followed by a letter.

The hypothesis that v is a literal factor of u matters. If v only divides u, then h(v) need not be a factor of h(u). The general case is the formula u.v, which is not always equivalent to u.

## The five patterns

| pattern | isolated | absorbed into | index of the core | index |
|---|---|---|---|---|
| aabac | c | aaba (v empty) | 3 (Lemma 3.3.1) | 3 |
| aabaca | c | aaba (v = a) | 3 (Lemma 3.3.1) | 3 |
| aabca | c | aab (v = a) | 3 (Lemma 3.3.1) | 3 |
| ababcb | c | abab (v = b) | 3 (Lemma 3.3.1) | 3 |
| abbcb | c | abb (v = b) | 3 (Theorem 3.3.3; mirror of aab up to renaming) | 3 |

Each also contains the square aa, bb or abab, so it is avoided by any square-free ternary word (Thue; Proposition 3.1.1). That gives the upper bound 3 directly.

**Finite certificate, independent of the proof.** The binary avoider trees are finite. The maximal avoider lengths are 10, 17, 11, 25 and 10, and the avoider counts, empty word included, are 183, 1059, 211, 4921 and 183. Two separately written matchers give the same numbers (`runs/r2.txt`, `runs/crosscheck.txt`). The earlier searches had found no avoider of length 60 on up to five letters. That came from their search method, not the patterns, since any square-free ternary word avoids all five.

## Every pattern on three variables up to length 7

All 423 normal forms on exactly three variables of length 3 to 7 (1, 6, 25, 90 and 301 by length) are in `final.tsv` with a verdict, a standing and a basis.

| index | rows | basis |
|---|---|---|
| infinity | 14 | reducible (Theorem 3.2.1). The reduction agrees with divisibility into abacaba, and the counts by length (1, 3, 5, 4, 1) match the Zimin investigation's enumeration |
| 3 | 123 | the binary avoider tree is finite (exhaustive search) and the pattern contains a square: independently proved |
| 3 | 8 | absorption into a binary pattern of index 3: independently proved. Two of them (ababcab, abcabab) also have a finite binary tree at depth 4000, with 2,197,711 avoiders |
| 3 | 2 | binary formulas aa.ccac and abaa.bb, placed by Ochem and Rosenfeld's Theorem 1 |
| 3 | 1 | abacbab: finite binary tree (maximum 33, 90,935 avoiders), so index at least 3, proved; index 3 because the formula aba.bab has index 3 (literature). A 1000-letter ternary avoider was found as a check |
| 2 | 198 | divisible by a binary pattern of index 2 under Theorem 3.3.3 (source-dependent) |
| 2 | 64 | divisible by a pattern of Ochem's (2006) Table 1 or its reversal |
| 2 | 5 | divisible by abcabc. Every instance is a square of period at least 3, and Ochem (2006, sec. 4) builds an infinite binary word whose only squares are 00, 11 and 0101 |
| 2 | 1 | abcbabc (Ilie, Ochem and Shallit 2005, cited by Ochem 2006) |
| 2 or 3 | 7 | ababcbc, abacbbc, abbacbc, abbcabc, abbccab, abcabbc, abccaab: doubled patterns containing a square, absent from Ochem's table, so settled in Cassaigne's thesis, which was not found freely available. Five have binary morphic candidates that pass 200-letter prefixes (evidence only) |

**Consistency with the literature.** No computed verdict contradicts a published one. Every pattern of length at most 7 whose normal form or reversal is in Ochem's Table 1 (41 normal forms) was left unresolved by the binary search, and none was certified 2-unavoidable. The sharp lower bounds (index 3) all come from finite binary trees, which are exact.

**Shape of the answer.** No pattern on three variables of length at most 7 has index 4 or more. That agrees with the literature: every pattern on at most three variables has index 2, 3 or infinity. Among the avoidable ones, only abacbab is square-free. Its index-3 lower bound is the only one here that does not come from containing a square: the binary tree dies at length 33.

## What the chapter's Notes now need

The Notes (p. 118) say that the ternary classification "is not yet complete" and that there is no classification of binary formulas. Both statements were true in 2001 and are now superseded. Ochem (2006) settled the last open ternary patterns, and Ochem and Rosenfeld (2017) classified all binary formulas. This is a historical status, not a printed error.

Lemma 3.3.1's table gives 13 binary avoiders for aab. There are 15: ε, a, b, aa, ab, ba, bb, aba, abb, baa, bab, abaa, abab, baba, babb. [law.binary-pattern-avoidability](binary-pattern-avoidability.md) reports the same correction, found independently.

## Open here

- The seven doubled patterns in the last row. A proof of 2-avoidability for each would need a morphism with an argument in Ochem's style, or a reading of Cassaigne's thesis. A terminating binary search would show index 3, but none terminated within the caps.
- No morphic candidate was checked at the frozen 3000 letters. The prefix checks are evidence, and no verdict depends on them.
