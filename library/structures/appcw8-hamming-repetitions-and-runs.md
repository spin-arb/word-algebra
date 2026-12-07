+++
id = "structure.appcw8-hamming-repetitions-and-runs"
kind = "structure"
notation = "h(u, v) Hamming distance; K-square: uv with |u| = |v| = p and h(u, v) <= K; K-repetition of period p: r with |r| >= 2p and h(r[1..|r|-p], r[p+1..|r|]) <= K; K-run of period p: r with |r| >= 2p all of whose length-2p factors are K-squares of period p; both taken maximal (not extendable inside the word) unless said otherwise; LP^(k)_{w,l}(p), LS^(k)_{w,l}(p) the k-mismatch extension functions (8.8.1)-(8.8.2)"
standing = "source-stated (appcw ch. 8, sec. 8.8, pp. 427-439); computational-evidence (c4.out, c4.run1.out); candidate errata in Theorem 8.8.3's end position and in Mismatch-Right-Repetitions (render-checked), with a repair that passes; hypothesis repair for Lemma 8.8.4 (unique last letter)"
statement = "The two exact characterisations of a repetition (shift agreement; every 2p-window a square) split under Hamming distance into K-repetitions (at most K shift mismatches overall) and K-runs (at most K in every 2p-window). Every K-repetition lies in a K-run of the same period and a K-run is the union of its K-repetitions; a K-run with s >= K mismatches contains exactly s - K + 1 maximal K-repetitions. Around a distinguished position, the K-repetitions with a root to the right are found by splitting the K mismatches as K - k to the left and k to the right of the position."
hypotheses = ["finite words; K >= 0 fixed; a lower period bound p_0 (e.g. K + 1) is optional and does not affect the method (p. 430)", "the source excludes words with fewer than K mismatches at the period in question (p. 429)", "Lemma 8.8.4 needs the last LZ-factor to be a genuine one (e.g. the last letter unique)"]
sources = [
  "appcw; appcw-ms; manuscript pp. 427-428; ch. 8, sec. 8.8 and 8.8.1; Hamming distance and the example h(baaacb, bcabcb) = 2; K-square, K-repetition, K-run; the two period-3 and period-4 examples; maximality and its consequences (exactly K mismatches in a maximal K-repetition)",
  "appcw; appcw-ms; manuscript p. 429; ch. 8, sec. 8.8.1; Figures 8.5-8.6; Example 8.8.1 (3-runs and 3-repetitions of period 6 in a Fibonacci prefix of length 34)",
  "appcw; appcw-ms; manuscript p. 430; ch. 8, sec. 8.8.1; inclusion of K-repetitions in K-runs, the (000100)^n example, Lemma 8.8.2",
  "appcw; appcw-ms; manuscript pp. 430-431; ch. 8, sec. 8.8.2; touching a position, (8.8.1)-(8.8.2) computable in O(nK) via suffix trees and lowest common ancestors, Theorem 8.8.3 and Mismatch-Right-Repetitions (p. 431, read on a 110 dpi render)",
  "appcw; appcw-ms; manuscript pp. 432-434; ch. 8, sec. 8.8.2; Lemma 8.8.4 with proof, blocks of K + 2 LZ-factors, Lemma 8.8.5, Process-Block, the third stage, Theorem 8.8.6, K-Repetitions",
  "appcw; appcw-ms; manuscript pp. 434-439; ch. 8, sec. 8.8.3; K-subruns, Mismatch-Right-Subruns (p. 435, render-checked), explored intervals and pointer lists, Runs-Third-Stage and its amortised analysis, Theorem 8.8.7, Corollary 8.8.8",
  "appcw; appcw-ms; manuscript p. 442; ch. 8, sec. 8.9 Notes (Landau and Schmidt 1993; Kolpakov and Kucherov 2003; the mreps software)",
]
dependencies = ["library/structures/appcw8-maximal-repetitions.md", "library/constructions/appcw8-longest-extension-frontier.md"]
evidence = ["research/factorisation-and-periodicity/appcw8-periodic-structures/c4_approximate.py", "research/factorisation-and-periodicity/appcw8-periodic-structures/c4.out", "research/factorisation-and-periodicity/appcw8-periodic-structures/c4.run1.out"]
+++

# Approximate repetitions under Hamming distance: K-repetitions and K-runs

Manuscript pages of `appcw-ms`; printed locators unknown. Checks in `c4.out`.

## Two generalisations of one exact notion (source-stated, p. 428)

Proposition 8.1.1 ([appcw8-maximal-repetitions](appcw8-maximal-repetitions.md)) gives two equivalent descriptions of an exact repetition of period p: the word agrees with its shift by p, or every window of length 2p is a square. With K letter substitutions allowed they separate:

- a **K-repetition** of period p allows at most K positions i with r[i] ≠ r[i+p] in total (the strongest notion);
- a **K-run** of period p allows at most K such positions inside every window of length 2p (the weakest).

Examples (p. 428), all reproduced: h(baaacb, bcabcb) = 2; abaa abba cbba cb is a 2-repetition of period 4; abc abc abc abd abd abd abd abd is a 1-repetition of period 3; abc abc abc abb abc abc abc abb is not (it has 3 shift mismatches), though it is a 1-run of period 3 — the pair of notions in one example.

Maximality means no extension inside the word keeps the property; consequently a maximal one is bounded on each side by a shift mismatch (or the word's end), and a maximal K-repetition contains exactly K shift mismatches unless the whole word has fewer.

## Structure laws

- **Inclusion (source-stated, pp. 429-430).** Every K-repetition is a factor of a K-run of the same period, and a K-run is the union of the K-repetitions it contains.
- **Lemma 8.8.2 (source-stated, p. 430).** A K-run of period p whose total number of shift mismatches is s contains s − K + 1 (maximal) K-repetitions of period p (explanation added here: each is determined by which K consecutive mismatches it contains, and there are s − K + 1 such runs of K consecutive mismatches). Checked on 77 032 (word, p, K) cases with s >= K, K = 1, 2, binary words up to 12 and ternary up to 8. The (000100)^n example (a 1-run of period 3 with 2n − 1 mismatches and 2n − 1 maximal 1-repetitions) checked n = 1..7. When s < K the count is 1, not s − K + 1; the source excludes that case.
- **Example 8.8.1 (source-stated, p. 429).** In the length-34 prefix of the Fibonacci word 0100101001…, the maximal 3-runs of period 6 are at positions 2-18, 15-31 (the same word 10010100100101001) and 23-34; each of the first two contains four maximal 3-repetitions (at 2-14, 3-15, 5-17, 6-18 and their shifts by 13), and the third is itself a 3-repetition. Reproduced exactly.

## Detecting K-repetitions at a position (sec. 8.8.2)

Fix a position l. LP^(k)_{w,l}(p) is the longest stretch starting at l + p that agrees with the stretch starting at l + 1 up to k mismatches; note the offset between them is p − 1, so the shift-p comparison to the right of l is LP^(k)(p + 1). LS^(k)_{w,l}(p) compares the stretches ending at l + p and at l (offset p). All are computable in O(nK) by repeated longest-common-extension queries.

**Theorem 8.8.3 (source-stated, p. 431).** A K-repetition of period p touching l (i − 1 <= l <= j + 1) with a root right of l exists iff for some k in 0..K, LS^(K−k)(p) + LP^(k)(p + 1) >= p; the repetition starts at l − LS^(K−k)(p) + 1.

**Candidate errata (render-checked), with repair.**

1. The theorem and line 10 of Mismatch-Right-Repetitions give the end as l + p + LP^(k)(p), i.e. with the offset p − 1 extension. With that end, the outputs disagree with brute force in 95 090 (w, l, K) cases tested, with both spurious and missing repetitions (smallest: w = 001, l = 2, K = 1 reports positions 1-4 of a word of length 3). The consistent end is l + p + LP^(k)(p + 1).
2. Line 9 of Mismatch-Right-Repetitions tests LP^(k)(p + 1) + LS^(k)(p) >= p, with the same k on both sides, while the theorem splits the budget as K − k and k. With the line 9 test (and the repaired end) the results again disagree (missing 113 316 repetitions in total). Line 5 also assigns the suffix function to the name LP, a typographical slip.
3. With the repaired end and the theorem's split, every true repetition is found (missing 0). The 125 886 surplus outputs all touch an end of w: when an extension runs into the word boundary before spending its share of mismatches, the formula returns a non-maximal sub-repetition for that k (smallest: w = 010, l = 2, K = 2 also reports 10 at positions 2-3, inside the maximal 010). Away from the ends the repaired formula is exact on the tested range (binary up to 11, ternary up to 7, K = 1, 2). Keeping, for each p, only the outputs that are not contained in another output for the same p removes them.

The printed edition was not consulted; whether it corrects these is unknown.

**Lemma 8.8.4 (source-stated, p. 432).** The last p letters of a K-repetition of period p contain at most K whole LZ-factors, because a factor with no shift mismatch would have an exact copy p letters earlier. As stated it fails when the final LZ-factor is cut short by the end of the word (that factor can have an earlier copy): w = 001101 = 0|01|10|1, K = 1, p = 3, where the 1-repetition w has last three letters 101 containing the factors 10 and 1. With a unique last letter (the hypothesis the chapter states for secs. 8.4 and 8.6 but not here) the lemma holds on all 411 980 cases tested (u# with u binary up to 12 or ternary up to 8, K = 1, 2).

## The algorithms (pointer level, not executed)

- **K-Repetitions (Theorem 8.8.6, O(nK log K + S)).** LZ-factorise, group factors in blocks of K + 2; first stage: repetitions touching block heads, reaching back at most |B_i| + 2|B_{i−1}| (Lemma 8.8.5); second stage: Process-Block splits each block in halves recursively and runs the position test at each split head (⌈log2 K⌉ levels); third stage: repetitions strictly inside an LZ-factor are copied from its earlier occurrence as in the exact algorithm.
- **K-runs (Theorem 8.8.7, O(nK log K + S)) and K-squares (Corollary 8.8.8).** The same three stages compute subruns (intervals of end positions of K-squares), merged across k and across adjacent explored intervals; the third stage (Runs-Third-Stage) copies subruns forward from non-overlapping LZ copies, scanning backwards, and maintains per-period active runs and start lists, with an amortised O(n + S) analysis. Mismatch-Right-Subruns (p. 435) carries the same line 5 slip and line 9 test as Mismatch-Right-Repetitions; its bounds were not checked.

All of this is used in the mreps software (Notes p. 442).
