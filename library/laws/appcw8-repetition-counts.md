+++
id = "law.appcw8-repetition-counts"
kind = "law"
notation = "S(w): number of occurrences of primitively-rooted squares in w; R(w): set of maximal repetitions ([appcw8-maximal-repetitions](../structures/appcw8-maximal-repetitions.md)); E(w) = sum of exponents over R(w); f_0 = 0, f_1 = 1, f_n = f_{n-1} f_{n-2}; F_n = |f_n| (so F_0 = F_1 = 1); S_n = S(f_n), R_n = Card R(f_n)"
standing = "source-stated (Theorems 8.2.1, 8.2.4, 8.2.5, 8.2.7, 8.2.8, Lemmas 8.2.2, 8.2.3, 8.2.6, the Notes' strengthenings); computational-evidence (all finite statements below, c1.out); external (the 2017 runs theorem, cited, not pinned)"
statement = "Primitively-rooted square occurrences in a word of length n number O(n log n), because at most fewer than 2 log2 n of them can be prefixes of one word (three-squares lemma), and Fibonacci words attain the order (S_n >= F_n log2 F_n / 6 for n >= 5). Maximal repetitions are far fewer: in f_n there are exactly 2F_{n-2} - 3 of them (n >= 4), and in any word of length n both their number and the sum of their exponents are O(n)."
hypotheses = ["finite words over an arbitrary alphabet", "occurrences, not distinct factors, are counted unless 'distinct' is said", "Fibonacci indexing of this chapter: f_0 = 0, f_1 = 1"]
sources = [
  "appcw; appcw-ms; manuscript p. 402; ch. 8, sec. 8.2.1; Theorem 8.2.1, Lemma 8.2.2 (three squares) with proof",
  "appcw; appcw-ms; manuscript p. 403; ch. 8, sec. 8.2.1-8.2.2; proof of Theorem 8.2.1; Fibonacci words; Lemma 8.2.3 (i)-(iv), proofs of (i), (ii) only",
  "appcw; appcw-ms; manuscript pp. 403-404; ch. 8, sec. 8.2.2; Theorem 8.2.4 with proof; remark on non-extensible integer powers",
  "appcw; appcw-ms; manuscript pp. 404-405; ch. 8, sec. 8.2.2; the v$v$v remark",
  "appcw; appcw-ms; manuscript pp. 405-407; ch. 8, sec. 8.2.2; Theorem 8.2.5, Lemma 8.2.6 and the frontier case analysis (8.2.1), initial values R_0..R_7 and c(3..7)",
  "appcw; appcw-ms; manuscript p. 407; ch. 8, sec. 8.2.3; Theorem 8.2.7 (proof not given, referred to Kolpakov and Kucherov 2000b) and Theorem 8.2.8",
  "appcw; appcw-ms; manuscript pp. 439-440; ch. 8, sec. 8.9 Notes (Crochemore-Rytter |y|+|z| <= |x|, log_phi bound, palindromic common prefix, Fraenkel-Simpson square counts, exponents bounded by 2+phi, sum of exponents C F_n with 1.922 <= C <= 1.926, distinct squares <= 2n, three squares minimal in infinite binary words)",
]
dependencies = ["library/structures/appcw8-maximal-repetitions.md", "library/laws/fine-wilf.md"]
evidence = ["research/factorisation-and-periodicity/appcw8-periodic-structures/c1_combinatorics.py", "research/factorisation-and-periodicity/appcw8-periodic-structures/c1.out", "research/factorisation-and-periodicity/appcw8-periodic-structures/c1.run1.out"]
+++

# Counting squares and maximal repetitions

Manuscript pages of `appcw-ms`; printed locators unknown. All checks in `c1.out` unless stated.

## Squares: the three-squares lemma and the n log n bound

**Lemma 8.2.2 (source-stated, p. 402; proof attributed in the Notes to D. Hickerson).** Let z², y², x² be squares with z² a proper prefix of y² and y² a proper prefix of x², and z primitive. Then |z| < |x|/2. The argument: if |z| >= |x|/2, the overlap structure forces z² to occur again p = |y| − |z| letters in, which puts z inside zz at an internal offset, impossible for a primitive z ([appcw8-maximal-repetitions](../structures/appcw8-maximal-repetitions.md), Proposition 8.1.5).

- Checked on all 160 admissible triples inside binary x² up to length 16 and ternary up to 10.
- The primitivity of z cannot be dropped: in 0⁸ (|x| = 4) the prefixes 0⁶ and 0⁴ violate the conclusion.
- **Crochemore–Rytter strengthening (Notes p. 439, source-stated, attributed):** under the same hypotheses |y| + |z| <= |x|. No counterexample in the same range; equality occurs (29 triples), so it is sharp there.

**Prefix count.** Lemma 8.2.2 applied to every other primitively-rooted square prefix gives: if w has i such prefixes then |w| > 2^{i/2}, so fewer than 2 log2 |w|; the Crochemore–Rytter form improves this to fewer than log_φ |w| (Notes p. 440). The exact maxima over binary words of length 1..18 are 0,1,1,1,1,2,2,2,2,2,2,2,2,3,3,3,3,3, under both bounds.

**Theorem 8.2.1 (source-stated).** Summing the prefix bound over the n starting positions: a word of length n has O(n log n) occurrences of primitively-rooted squares. Without primitivity, 1ⁿ has quadratically many.

## Fibonacci words

**Lemma 8.2.3 (source-stated, p. 403).** (i) For n >= 2, f_n and f_{n−2} f_{n−1} share a prefix of length F_n − 2; (ii) every f_n is primitive (the proof uses |f_n|₁ = F_{n−1} and gcd(F_n, F_{n−1}) = 1); (iii) every repetition in a Fibonacci word has least period some F_k with a cyclic root conjugate to f_k; (iv) no exponent reaches 4. (iii) and (iv) are pointers to Séébold's thesis and Karhumäki 1983 (Notes).

- (i) checked n = 2..25, and the common prefix is **exactly** F_n − 2 for n >= 3 (the next letters differ); it is a palindrome (Notes, p. 440), n = 2..25. (ii) and its counting step checked n = 0..25. (iii), (iv) checked on f_0..f_16; the largest exponent seen is 3.6094, below 2 + φ = 3.6180, the supremum stated in the Notes (Mignosi–Pirillo).

**Theorem 8.2.4 (source-stated, pp. 403-404).** S_n = Θ(F_n log F_n). The lower bound S_n >= F_n log2 F_n / 6 (n >= 5) is proved by splitting f_{n+1} = f_n f_{n−1} at the frontier: S_{n+1} = S_n + S_{n−1} + (squares crossing the frontier), and the crossing squares number at least F_{n−1}, coming from the near-square prefix of (i) and the suffix f_{n−2} f_{n−2} f_{n−3}.

- S_0..S_15 = 0, 0, 0, 0, 1, 4, 11, 26, 57, 118, 235, 454, 857, 1588, 2899, 5228; the bound holds n = 5..15, with equality at n = 5 (F_5 = 8, 8 · 3 / 6 = 4 = S_5); the ratio S_n/(F_n log2 F_n) climbs 0.167, 0.229, …, 0.533 at n = 15.
- The crossing counts S_{n+1} − S_n − S_{n−1} are 1, 3, 6, 11, 20, 35, 60, 101, … and dominate F_{n−1} for n = 6..14.
- The Notes' Fraenkel–Simpson asymptotics for square occurrences (≈ 0.7962 F_n log2 F_n) is a pointer; the ratio at n = 15 (0.533) is still far from it, consistent with slow convergence but not a check.
- **Distinct squares (Notes, Fraenkel–Simpson 1999).** f_n contains exactly 2(F_{n−2} − 1) distinct squares in this chapter's indexing: checked n = 5..15 (752 at n = 15). It fails at n = 4 (f_4 = 10110 has one distinct square, the formula gives 2), so the formula needs n >= 5 here. The general 2n bound on distinct squares and the conjecture that n suffices are pointers.

**Theorem 8.2.5 and Lemma 8.2.6 (source-stated, pp. 405-407).** R_n = 2F_{n−2} − 3 for n >= 4. The proof sets R_n = R_{n−1} + R_{n−2} + c(n), where c(n) counts *composed* repetitions: maximal repetitions crossing the frontier f_{n−1} | f_{n−2} whose parts on each side have length below twice the period (a crossing repetition with a square on one side is the extension of a maximal repetition of that side, and cannot have squares on both sides since exponents stay below 4). A case analysis of periods F_{n−2}, …, F_{n−5} in the decomposition (8.2.1) gives c(n) = c(n−2) for n >= 8; with c(3..7) = 0, 1, 2, 3, 3 this gives c = 3 from n = 6, and the substitution R_n = 2R'_{n−2} − 3 turns the recurrence into the Fibonacci one.

- R_0..R_20 = 0, 0, 0, 0, 1, 3, 7, 13, 23, 39, 65, 107, 175, 285, 463, 751, 1217, 1971, 3191, 5165, 8359: the printed initial values and the closed form hold n = 4..20; c(n) = 3 for n = 6..20.
- The composed repetitions counted directly (both parts shorter than twice the period) equal c(n) for n = 3..20. A first run that measured each part's exponent by the part's *own* least period instead of the repetition's period gave 2 instead of 3 for n >= 7 (c1.run1.out, kept unchanged); that was an error in the check, not the source: the part of a crossing repetition can have a smaller least period than the repetition.
- The Lemma calls R_n "the number of occurrences of maximal repetitions" while the Theorem says "number of maximal repetitions"; since maximal repetitions are occurrences, these are the same count.
- **Sum of exponents in f_n (Notes).** E(f_n)/F_n for n = 4..18: 0.400, 0.813, 1.182, 1.413, 1.580, 1.693, 1.769, 1.822, 1.856, 1.879, 1.894, 1.904, 1.911, 1.915, 1.918, increasing towards the interval [1.922, 1.926] stated in the Notes, and below the crude (2 + φ)(2F_{n−2} − 3) throughout. Consistent with, not a check of, the limit.

## Arbitrary words: linearity

**Theorems 8.2.7 and 8.2.8 (source-stated, p. 407).** For a word of length n over any alphabet, E(w) = O(n), hence Card R(w) = O(n). The chapter gives no proof (Kolpakov–Kucherov 2000b, "very technical") and calls a simple proof an open problem.

- Exact maxima of Card R(w) over all binary words, n = 1..16: 0, 1, 1, 2, 2, 3, 4, 5, 5, 6, 7, 8, 8, 10, 10, 11; ternary n = 1..9: 0, 1, 1, 2, 2, 3, 4, 5, 5 (no gain from the third letter in this range). Maximum sum of exponents, binary n = 1..16: 0, 2, 3, 4, 5, 6, 8, 10, 11, 12.5, 14.5, 16, 17.37, 20.33, 21.33, 23.
- **After the source (external, not pinned here):** Bannai, I, Inenaga, Nakashima, Takeda and Tsuruta, "The 'Runs' Theorem", SIAM J. Comput. 46 (2017), proved Card R(w) < n with a short argument via Lyndon roots, which answers the chapter's open problem for the count (the exponent-sum bound they give is < 3n). The maxima above are all below n, consistent with it. Standing of this paragraph: bibliographic recollection, not checked against a pinned copy (unknown beyond that).

## Why maximal repetitions, not powers

Counting non-extensible integer powers does not help: Fibonacci words have only exponents below 4, so their non-extensible primitively-rooted powers are still Θ(F_n log F_n) (p. 404). Conversely a word can have many powers but one run: for v square-free over three letters and $ a new letter, v$v$v has |v| + 1 non-extensible squares and a single maximal repetition (pp. 404-405); checked for |v| = 3, 6, 10. This is the case for R(w) as the linear-size encoding of all repetitions.

## Unrecorded

Notes p. 440-441: the minimal number of squares in infinite binary words (three distinct squares suffice, Fraenkel–Simpson 1995; limiting density 0.55080… of square occurrences, Kucherov et al. 2003) are pointers only.
