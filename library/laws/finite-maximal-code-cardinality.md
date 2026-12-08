# Cardinality of finite maximal codes that are neither prefix nor suffix

```toml
id = "law:finite-maximal-code-cardinality"
kind = "law"
notation = "A alphabet, k = |A| ≥ 2; X ⊆ A⁺ finite; maximal and complete as in law:bounded-delay-maximal-code-prefix; π_k(X) = Σ_{x∈X} k^{−|x|}; m = (|X| − 1)/(k − 1); neither-code: a finite maximal code that is neither prefix nor suffix; positive factorisation: X − 1 = P(A − 1)S with P, S polynomials with nonnegative integer coefficients"
standing = "mixed: 'finite maximal ⇒ complete' source-stated (acow sec. 6.4); Kraft characterisation, four-element theorem, m = 2 theorem, composite-m construction and the conditional prime-m theorem independently-proved (written proofs, no second reader); exhaustive computational-evidence for binary n ≤ 10, ternary n ≤ 9, quaternary n ≤ 13; the prime-m converse in general is conjecture"
statement = "A finite code is maximal iff π_k(X) = 1, so m is an integer and every word has length ≤ m. Every four-element finite maximal code is prefix or suffix. Neither-codes exist for every composite m and every k; none exist for m ≤ 2; and if X is positively factorising with m prime, X is prefix or suffix. Hence the least cardinality of a neither-code is 4k − 3 for k ≤ 4, and in general unless some m = 3 code is a neither-code."
hypotheses = ["X finite (ab* is an infinite maximal code, acow Example 6.4.3)", "k ≥ 2", "the prime-m statement assumes a positive factorisation (Schützenberger's factorisation conjecture asserts one always exists; it is open)"]
sources = [
  "acow / acow-ms (gzip sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e), ch. 6, sec. 6.4, proof of Theorem 6.4.1 part 1 (a finite maximal code is complete), pp. 195-196, as recorded in law:bounded-delay-maximal-code-prefix",
  "C. De Felice, Some conjectures on codes, arXiv:1611.04580v1 (2016): context on the factorisation conjecture only, read by text search; nothing here is attributed to it",
  "Printed (2002) page numbers unknown"
]
dependencies = ["law:bounded-delay-maximal-code-prefix (library/laws/bounded-delay-maximal-code-prefix.md)"]
evidence = ["research/factorisation-and-periodicity/maximal-code-cardinality/LOG.md", "research/factorisation-and-periodicity/maximal-code-cardinality/findings.tsv", "research/factorisation-and-periodicity/maximal-code-cardinality/maxcodes.py", "research/factorisation-and-periodicity/maximal-code-cardinality/factor.py", "research/factorisation-and-periodicity/maximal-code-cardinality/compose.py"]
```

## The counting invariant

A finite code has Kraft sum at most 1 (McMillan), a finite complete set has Kraft sum at least 1, and a code with Kraft sum 1 admits no extension. With the source's "finite maximal ⇒ complete", **a finite code is maximal exactly when its Kraft sum is 1**. Such lengths are the leaf depths of a full k-ary tree, so the number m = (|X| − 1)/(k − 1) of internal nodes is an integer, and no word is longer than m. Both bounds make the question finite for each (k, n).

## Four elements (independently-proved)

If |X| = 4 then k − 1 divides 3, so k = 2 or 4. Over four letters m = 1 and X = A. Over two letters the lengths are {2,2,2,2} (X = A²) or {1,2,3,3}, and exhausting the latter finds four codes, up to swapping the letters: {a, ab, abb, bbb} and {a, bb, aab, bab} (suffix) and their reversals (prefix). This settles the item left open by the ω-code investigation, which had only observed it.

## Where neither-codes live

- **m ≤ 2 forbids them** (proof in the LOG). With m = 2 the code is k − 1 letters, aa, and k − 1 words ac or ca. A mixture ac, da makes dac ambiguous, so the code is (A∖a) ∪ aA or its reversal.
- **Every composite m = rs allows them.** Compose the prefix code Y = {a^i c : i < r, c ≠ a} ∪ {a^r} with the suffix code Z = {c z^j : c ≠ z, j < s} ∪ {z^s} over an alphabet in bijection with Y, sending z to a^r. The result {y a^{rj} : y ∈ Y∖a^r, j < s} ∪ {a^{rs}} has Kraft sum 1. It contains c and c a^r, so it is not prefix, and c and ac, so it is not suffix. Its size is 1 + rs(k − 1).
- **Prime m forbids them whenever X factorises positively.** A factorisation X − 1 = P(A − 1)S evaluated at every letter equal to 1 gives P(1)·S(1) = m, and the constant terms are 1. So for prime m, P = 1 or S = 1. S = 1 makes P prefix-closed and X = PA ∖ P a prefix code; P = 1 gives a suffix code.

So a neither-code with prime m would be a counterexample to Schützenberger's factorisation conjecture. Neither-codes are the codes whose factorisations need two nontrivial sides, and a prime m leaves no room for two.

## Computational evidence (exhaustive, up to letter permutation)

| k | n (m) with neither-codes | n (m) without |
|---|---|---|
| 2 | 5 (4): 5, 7 (6): 36, 9 (8): 180, 10 (9): 85 | 2, 3, 4, 6, 8 (m = 1, 2, 3, 5, 7) |
| 3 | 9 (4): 5 | 3, 5, 7 (m = 1, 2, 3) |
| 4 | 13 (4): 5 | 4, 7, 10 (m = 1, 2, 3) |

The full counts per class are in the LOG. All 316 neither-codes have positive factorisations with both |P| and |S| at least 2. The smallest is {a, ab, bba, bbab, bbbb} = 1 + {ε, bb}(a + b − 1){ε, b}. The pattern was read off the binary runs to n = 7, and the remaining runs then confirmed it. The binary n ≤ 5 counts agree with an independent brute-force enumeration.

## Open

Whether prime m ≥ 3 excludes neither-codes without assuming the factorisation conjecture. Data: m = 3 for k ≤ 4, and m = 5, 7 for k = 2. Whether these statements are in the literature is unknown.
