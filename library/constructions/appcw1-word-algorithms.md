+++
id = "construction.appcw1-word-algorithms"
kind = "construction"
notation = "A finite ordered alphabet; x, y words, |x| = m, |y| = n; x[i] the letter at 0-based position i; border(x) the longest proper prefix of x that is also a suffix (empty word allowed); overlap(x, y) the longest proper suffix of x that is a proper prefix of y; b[j] = |border(x[0..j-1])| with b[0] = -1; lcs(x, y) the set of longest common subwords (subsequences); d_S(x, y) = m + n - 2|lcs|; a Lyndon word is strictly smaller than all its proper conjugates in the alphabetic order"
standing = "source-stated (appcw ch. 1, secs. 1.1-1.2, 1.8.5, 1.9.2 and Problems 1.1.1, 1.1.2, 1.2.1, 1.8.3, appcw-ms pp. 3-15, 82-83, 90-95); computational-evidence (every procedure implemented as printed and compared with brute-force oracles on all binary words to length 12 and ternary to length 7, pairs to the bounds in words.out); counterexamples to nine printed statements, each with a repaired statement checked over the same range"
statement = "The border recursion border(xa) = ua if ua is a prefix of x, else border(ua), with u = border(x), gives the linear Border table (at most 2|x| letter comparisons) and the Knuth-Morris-Pratt search SearchFactor in time O(|x| + |y|); a greedy scan decides subwords; the quadratic dynamic programme on M[i+1, j+1] = M[i, j] + 1 or max(M[i+1, j], M[i, j+1]) computes LCS length and a witness; x and y are conjugate iff |x| = |y| and x is a factor of yy; every word has a unique non-increasing factorisation into Lyndon words, computed left to right by LyndonFactorization; CircularMin finds the least conjugate of a primitive word in linear time; the Ziv-Lempel (LZ78) factorisation is computed with a trie and decoded without transmitting the dictionary."
hypotheses = [
  "overlap requires proper suffix and proper prefix; the printed overlap recursion needs 'za a proper prefix of y' (fails for x = bbbbbb, y = b otherwise), and the final i of SearchFactor(y, x) is the longest suffix of x that is a prefix of y, proper or not, so it equals overlap(x, y) only when that word is not the whole of x (fails for x = a, y = aa)",
  "CircularMin returns only for primitive words: on every non-primitive word tested (190 of them, e.g. aa, abab) it leaves its loop without a return; the least conjugate of x^k is that of x",
  "the subword distance d_S = m + n - 2p is even for equal lengths; the captions of Figures 1.3 and 1.4 report m - p (2 and 6) where d_S is 4 and 12",
  "the naive matcher on x = a^m b, y = a^n makes (m+1)(n-m) + m comparisons as printed (not m(n-m-1)); the order Theta(mn) is right",
  "the longest-repeated-factor bound of p. 90 fails word by word (aabb has no repeated factor of length 2 = floor(log_2 4)); every word of length n over q letters has one of length floor(log_q n) - 1, by pigeonhole on the n - k + 1 factor positions",
  "Problem 1.8.3's transformation T (the Burrows-Wheeler last column) is constant on conjugacy classes and injective on them, not a bijection on words: T(ab) = T(ba), and the 16 binary words of length 4 have 6 images",
  "Problem 1.2.1's BorderSharp computes the sharp border table only without its line 11 (i <- b[i]); with it, abaa gives sb[4] = 0 instead of 1",
]
sources = [
  "appcw; appcw-ms; manuscript pp. 1-3; ch. 1, contents and sec. 1.0; the chapter's own statement that it gives no formal theorems and that the complexity of longest common subwords is open",
  "appcw; appcw-ms; manuscript pp. 3-7; ch. 1, sec. 1.1; words, conjugacy class sizes, radix and lexicographic orders, Hamming, subword and prefix distances, Figures 1.3 and 1.4",
  "appcw; appcw-ms; manuscript pp. 7-11; ch. 1, secs. 1.2.1-1.2.3; LongestCommonPrefix, overlap and border, formula (1.2.1), Border with its 2|x| comparison argument, NaiveStringMatching, SearchFactor and the overlap remark",
  "appcw; appcw-ms; manuscript pp. 11-13; ch. 1, sec. 1.2.4; IsSubword, the lcs recursion, LcsLengthArray (the abba/abab table), Lcs",
  "appcw; appcw-ms; manuscript pp. 13-15; ch. 1, sec. 1.2.5; conjugacy test via yy, CircularMin (Figure 1.6), the Lyndon factorisation, LyndonFactorization and the least conjugate via xx",
  "appcw; appcw-ms; manuscript pp. 81-83; ch. 1, sec. 1.8.5; Ziv-Lempel factorisation, the Fibonacci-word example, ZLencoding, ZLdecoding; the optimality statement m log m / n -> H is cited there without proof (not checked here)",
  "appcw; appcw-ms; manuscript pp. 89-91; ch. 1, sec. 1.9.2; runs, longest common factors and longest repeated factors (asymptotic statements with attributions in the Notes, pointed at only), Table 1.4 bounds for the Chvatal-Sankoff constants",
  "appcw; appcw-ms; manuscript pp. 91-95; ch. 1, Problems 1.1.1, 1.1.2, 1.2.1, 1.8.3; Notes pp. 95-96 for attributions (Knuth-Morris-Pratt 1977, Hirschberg 1977, Hunt-Szymanski 1977, Booth 1980, Fredricksen-Maiorana 1978, Duval 1983; not consulted)",
]
dependencies = ["library/structures/suffix-index-structures.md", "library/constructions/lyndon-descent-derivation.md", "library/laws/ebwt-multi-necklace-first-return.md", "library/laws/cycle-lemma.md", "library/laws/fine-wilf.md"]
evidence = ["research/transformations-and-realisations/appcw1-algorithms-on-words/LOG.md", "research/transformations-and-realisations/appcw1-algorithms-on-words/words.py", "research/transformations-and-realisations/appcw1-algorithms-on-words/words.out", "research/transformations-and-realisations/appcw1-algorithms-on-words/words.run1.out", "research/transformations-and-realisations/appcw1-algorithms-on-words/findings.tsv"]
+++

# Word algorithms of Lothaire III, chapter 1

Printed (2005) locators are unknown; pages are `appcw-ms` manuscript pages. The chapter states that it gives no formal theorems (p. 3), so the items here are its procedures, its inline assertions, examples and problems.

## Borders, overlaps and string matching (pp. 7-11)

**Construction.** The border table b of x has b[0] = -1 and b[j] = |border(x[0..j-1])|. It is filled left to right by the recursion (1.2.1): if u is the border of x, the border of xa is ua when ua is a prefix of x, and otherwise the border of ua. `Border` follows the chain i <- b[i] until x[j] = x[i] or i = -1. *Cost:* each comparison strictly increases 2j - i, which starts at 0 and stays at most 2|x|, so at most 2|x| comparisons (p. 9). Checked on every word in range, together with the worked table for abaababa (p. 8).

**String matching.** `SearchFactor(x, y)` runs the same chain against the text: on a mismatch at x[i] against y[j] the next candidate position in x is b[i] (Figure 1.5). It decides whether x is a factor of y in O(|x| + |y|). The same 2j - i argument bounds the comparisons by 2|y| (p. 11). The printed procedure returns the truth value i = m, although the text describes a starting position.

**Overlap.** The text computes overlap(x, y) as the final value of i in SearchFactor(y, x) for |x| < |y| (p. 11). That value is the longest suffix of x that is a prefix of y. When that suffix is all of x it is not an overlap: for x = a and y = aa the final i is 1, while overlap = 0. The overlap recursion on p. 8 has the same boundary defect. Both hold once "proper" is added to the prefix test.

**Sharp borders (Problem 1.2.1).** sb[j] is the largest i < j with x[0..i-1] = x[j-i..j-1] and x[j] != x[i], or -1 if there is none. The worked table for abaababa is correct. The printed `BorderSharp` contains a line `i <- b[i]` after its inner loop, and it computes sb only when that line is deleted. With sb in place of b, SearchFactor still decides factors.

## Subwords and longest common subwords (pp. 11-13)

`IsSubword` is the greedy scan. The table M[i, j] = |lcs(x[0..i-1], y[0..j-1])| satisfies M[i+1, j+1] = M[i, j] + 1 when x[i] = y[j], and the maximum of its two neighbours otherwise. `Lcs` walks back through M to output one longest common subword. Quadratic time; linear space for the length alone. The text says it is open whether a linear algorithm exists (p. 2, Notes p. 96). Checked against enumeration of subsequences.

**Distances.** d_S(u, v) = |u| + |v| - 2|lcs| equals the least number of single-letter insertions and deletions (BFS check on binary words of length at most 4). Problem 1.1.2's edit distance specialises to Hamming distance (substitution cost 1, indels infinite) and to d_S (substitution infinite, indels 1). The figure captions use |u| - |lcs| instead of d_S: Figure 1.3 has 6 links, so d_S = 4 (the caption says 2), and the two Thue-Morse blocks of Figure 1.4 have lcs length 26, so d_S = 12 (the caption says 6).

**Problem 1.1.1.** For a fixed subword of length k, the words of length n over q letters that contain it number sum_{i=0}^{n-k} C(n-i-1, k-1) q^i (q-1)^(n-i-k). The count does not depend on the subword. The proof idea is the deterministic automaton that reads the subword greedily, with i the number of letters read after it is completed. Checked for q = 2, n <= 8 and q = 3, n <= 5, against every subword.

## Conjugacy and Lyndon words (pp. 13-15)

**Conjugacy test.** x and y are conjugate iff |x| = |y| and x is a factor of yy. The source proves this by comparing lengths in yy = uxv. With SearchFactor this is a linear test. A word of length n with least period p has p conjugates when p divides n, and n otherwise (p. 5).

**Lyndon factorisation.** Every word is uniquely a non-increasing product l1^n1 ... lr^nr of Lyndon words (p. 14). `LyndonFactorization` returns (|l1|, n1) in linear time. Its invariant is x = l^n p y with p a proper prefix of the Lyndon word l, and it compares a = x[i] with b = x[j]. If a < b, l^n p b is Lyndon and becomes the new candidate. If a = b, p grows. If a > b, (l, n) is final. The least conjugate of a primitive x is the only Lyndon factor of length |x| in the factorisation of xx (p. 15). Existence, uniqueness and the procedure were checked against an exhaustive search over factorisations; the least-conjugate statement on primitive binary words of length at most 9.

**CircularMin (p. 14).** This is a modification of Border on xx. It keeps a candidate start k and maintains x[k..k+i-1] = border(x[k..k+j-1]). On primitive words it returns a start of the least conjugate, checked for all of them in range. On non-primitive words it never meets its return test j - i = m and falls out of the loop. A wrapper that returns k after the loop, or that reduces x to its primitive root first, repairs it.

## Ziv-Lempel coding (pp. 81-83)

x_i is the shortest prefix of the remaining text that is not among x_0 = eps, x_1, ..., x_{i-1}, and the tail u is a prefix of some x_i. Each x_i = x_{n_i} a_i is coded as the pair (n_i, a_i). `ZLencoding` keeps the dictionary in a trie; `ZLdecoding` rebuilds it as an array. The round trip and agreement with the definition were checked on all words in range. The Fibonacci-word factorisation (a)(b)(aa)(ba)(baa)(baab)(ab)(aab)(aba) printed on p. 82 is correct. The claim that m log m / n tends almost surely to the entropy of an ergodic source is cited from Ziv and Lempel (1977) and was not checked.

## Repeated factors (p. 90)

The text says the longest repeated factor of a word of length n over q letters has length at least floor(log_q n). As a statement about every word this is false. aabb has no repeated factor of length 2, and a de Bruijn word of length q^k + k - 1 has none of length k. The pigeonhole argument (n - k + 1 positions, q^k possible factors) gives a repeated factor of length floor(log_q n) - 1 in every word of length n >= 2 (independently proved: with k = floor(log_q n) - 1, q^k <= n/q < n - k + 1); exhaustive search agrees for q = 2, n <= 14 and q = 3, n <= 8. The average-case statements of the section (Erdos-Renyi longest runs (1.9.4), Arratia-Morris-Waterman (1.9.5), the limit 2 for longest common factors, the Chvatal-Sankoff constants) are cited there and only pointed at here. For n <= 8, exact E[lcs]/n for uniform binary words rises from 0.50 to 0.684 (probability.out). This is consistent with, but no test of, the Table 1.4 interval [0.76, 0.86] for c_2.

## The Burrows-Wheeler map (Problem 1.8.3)

T(w) is the last column of the sorted conjugates of w. T(abracadabra) = rdarcaaaabb is correct. Problem 1.8.3 asks to show that T is a bijection, which is false: T is constant on conjugacy classes, so T(ab) = T(ba), and it is not onto either (6 images for the 16 binary words of length 4). What holds, and was checked for binary n <= 10, is injectivity on conjugacy classes. That is the usual reading with the rank of w among its conjugates added; the extended transform (library/laws/ebwt-multi-necklace-first-return.md) is the bijective form.
