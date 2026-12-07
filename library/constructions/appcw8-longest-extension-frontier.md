+++
id = "construction.appcw8-longest-extension-frontier"
kind = "construction"
notation = "LP_v(i): longest prefix of v starting at position i of v (LP_v(1) = |v|, LP_v(n+1) = 0); LP_{v|w}(i): longest prefix of w starting at position i of vw (i <= |v|); LS_v(i), LS_{w|v}(i): the suffix analogues (LS_{w|v}(i) ends at position |w|+i of wv and is a suffix of w); x|y a frontier between consecutive factors; s-factorisation and Lempel-Ziv (LZ) factorisation, each with or without overlapping copies; b_i = |f_1...f_i|; quasi-square of (u, v): u[l..l+p-1] = v[l+p..l+2p-1]; delta-repeat: an occurrence of u g u with |g| = delta"
standing = "source-stated (appcw ch. 8, secs. 8.3-8.6, pp. 408-421); computational-evidence (exhaustive checks, c2.out and c3.out); candidate errata against the manuscript pseudocode and one formula (render-checked), with repairs that pass the same checks; independently-proved (the corrected d_k recurrence)"
statement = "A frontier splits the maximal repetitions touching it by period: for each period p there is at most one with a root on a given side, and it exists iff LS_{x|y}(p) + LP_y(p+1) >= p, in which case it is v[m-LS+1 .. m+p+LP]. All extension values come from one left-to-right pass (Longest-Prefix-Extension). Placing frontiers at the s-factors of w bounds how far a crossing repetition can reach back (|f_i| + 2|f_{i-1}|), and every repetition strictly inside an s-factor is a shifted copy of one already found; together these give all maximal repetitions in O(n). The same frontier test, with capped extension functions, finds quasi-squares and fixed-gap repeats."
hypotheses = ["finite words; constant-time letter comparison", "Maximal-Repetitions and the gapped-repeat algorithm assume that the last letter of w occurs nowhere else", "linear-time s- and LZ-factorisation via suffix tree or DAWG is assumed, not given (p. 411)"]
sources = [
  "appcw; appcw-ms; manuscript pp. 408-410; ch. 8, sec. 8.3.1; LP_v, the example v = 101101011011, Figures 8.1-8.2 and the two-case argument, Longest-Prefix-Extension, LP_{v|w}, LS_v, LS_{w|v}, Longest-Suffix-Extension",
  "appcw; appcw-ms; manuscript pp. 410-411; ch. 8, sec. 8.3.2; s-factorisation and LZ-factorisation, with and without overlapping copies; the example w = 1100101010000",
  "appcw; appcw-ms; manuscript pp. 411-413; ch. 8, sec. 8.4; frontier counting bound m+n; Theorem 8.4.1 with Figure 8.3 and proof; Right-Repetitions; Theorem 8.4.2 with proof",
  "appcw; appcw-ms; manuscript pp. 413-416; ch. 8, sec. 8.4; repetitions of type 1 and 2, the double bucket sort, Maximal-Repetitions (p. 415, pseudocode read on a 110 dpi render), Theorem 8.4.3, counting d_k(i) (p. 416, formula read on a 110 dpi render)",
  "appcw; appcw-ms; manuscript pp. 416-418; ch. 8, sec. 8.5; quasi-squares, QS_m^l, Lemma 8.5.1, Theorem 8.5.2",
  "appcw; appcw-ms; manuscript pp. 418-421; ch. 8, sec. 8.6; delta-repeats, the split (a)-(d), Lemma 8.6.1, Lemma 8.6.2, Theorem 8.6.3, the fixed gap word variant GR_v",
  "appcw; appcw-ms; manuscript pp. 441-442; ch. 8, sec. 8.9 Notes (Main and Lorentz 1984 for extension functions; Crochemore 1983 for the s-factorisation; Main 1989 for Theorems 8.4.1-8.4.2; the algorithm from Kolpakov and Kucherov 1999; secs. 8.5-8.6 from Kolpakov and Kucherov 2000a)",
]
dependencies = ["library/structures/appcw8-maximal-repetitions.md", "library/laws/appcw8-repetition-counts.md", "library/structures/suffix-index-structures.md"]
evidence = ["research/factorisation-and-periodicity/appcw8-periodic-structures/c2_algorithms.py", "research/factorisation-and-periodicity/appcw8-periodic-structures/c2.out", "research/factorisation-and-periodicity/appcw8-periodic-structures/c3_local.py", "research/factorisation-and-periodicity/appcw8-periodic-structures/c3.out", "research/factorisation-and-periodicity/appcw8-periodic-structures/words.py"]
+++

# Longest extensions at a frontier, and the maximal-repetition algorithm

Manuscript pages of `appcw-ms`; printed locators unknown. Checks in `c2.out` (secs. 8.3-8.4) and `c3.out` (sec. 8.5).

## 1. Longest extension functions (sec. 8.3.1, source-stated)

LP_v(i) is the length of the longest factor of v starting at i that is also a prefix of v (the "Z-function" of later string-algorithm texts). Example (p. 408): for v = 101101011011 the values at i = 1..13 are 12, 0, 1, 3, 0, 6, 0, 1, 4, 0, 1, 1, 0 — reproduced.

**Construction.** Scan i left to right, remembering the k < i whose match reaches furthest right, to k + LP(k). If i is inside that reach, with l = k + LP(k) − i letters of it remaining, the letters from i to the reach repeat those from i − k + 1; so LP(i) = min(l, LP(i − k + 1)) whenever LP(i − k + 1) ≠ l, by the two mismatch arguments of Figures 8.1 and 8.2. Only when LP(i − k + 1) = l (or i is beyond the reach) are new letters compared, and then i becomes the new k. Each letter is compared successfully at most once, so the pass is linear.

- The procedure as printed (p. 410, with the guard l >= 0) equals LP_v on every one of 241 486 words: binary up to length 16, ternary up to 10, four letters up to 7. The boundary case l = 0 with LP(i − k + 1) ≠ 0 is correctly answered 0 (the remembered mismatch at the reach is against v[LP(k)+1] = v[1]).
- The two-word variants LP_{v|w} and LS_{w|v} run the same scan on the concatenation and are linear in |v| + |w| (source-stated; used, not separately timed).

## 2. Factorisations (sec. 8.3.2, source-stated)

The **s-factorisation** takes each next factor to be a fresh letter, or else the longest factor beginning there that already occurs earlier (overlapping the factor itself allowed, or, in the non-overlapping variant, wholly inside the prefix already factored). The **LZ-factorisation** instead takes the shortest factor with no earlier occurrence, i.e. the longest copied word plus one letter. Example (p. 411), w = 1100101010000: s-factorisation 1|1|0|0|10|1010|000, without overlaps 1|1|0|0|10|10|100|00; LZ 1|10|01|010100|00, without overlaps 1|10|01|010|1000|0. All four reproduced by direct implementations of the definitions (`words.py`). The final LZ factor can be cut short by the end of the word (00 and 0 above); this matters in [appcw8-hamming-repetitions-and-runs](../structures/appcw8-hamming-repetitions-and-runs.md).

## 3. The frontier test (sec. 8.4)

**Counting bound (source-stated, p. 412).** In v = xy (|x| = m, |y| = n) the maximal repetitions containing the frontier are at most m + n: by Corollary 8.1.4 there is at most one per period with a root in y, and one per period with a root in x.

**Theorem 8.4.1 (source-stated, p. 412).** For 1 <= p <= n there is a maximal repetition of period p containing the frontier with a root in y iff LS_{x|y}(p) + LP_y(p+1) >= p; it is then v[m − LS_{x|y}(p) + 1 .. m + p + LP_y(p+1)]. The left extension measures how far the suffix of x is copied p letters later, the right one how far y is copied from position p + 1 of y.

- Checked on all 244 200 splits x|y of binary words up to 13 and ternary up to 8: the inequality holds exactly when such a run exists, the interval is that run, and Right-Repetitions together with its mirror Left-Repetitions return exactly the set of maximal repetitions containing the frontier.
- **"Period p" here means a period, not the least one.** 54 890 of the intervals reported have a least period that is a proper divisor of p (e.g. x = a, y = aaaa reports aaaaa at p = 2 as well as p = 1). As a set of intervals, Right-Repetitions is still correct because the union deduplicates; a consumer that keeps (interval, p) pairs must keep only the least p.

**Theorem 8.4.2 (source-stated, p. 413; due to Main 1989 per the Notes).** If a maximal repetition r crosses the frontier between s-factors f_{i−1} and f_i and ends inside f_i, the part of r before f_i is shorter than |f_i| + 2|f_{i−1}|. The proof's two steps: the suffix cyclic root of r is copied one period to the left, so it cannot start before f_{i−1} (else f_{i−1} would have been longer), giving p(r) < |f_{i−1}| + |f_i|; and r cannot reach a full period before f_{i−1} for the same reason. Checked on 180 480 (word, repetition, frontier) cases, binary up to 14 and ternary up to 9, in the strict form; the worst case meets the non-strict bound exactly.

## 4. All maximal repetitions in linear time (secs. 8.4, Theorem 8.4.3)

With the last letter of w unique, every maximal repetition ends either at the last position of some f_{i−1} or strictly inside some f_i, and is of **type 1** (crosses the frontier into f_i, ending before the end of f_i) or **type 2** (strictly inside f_i). Type 1 is found by the frontier test on t_i f_i, where t_i is the last 2|f_{i−1}| + max(2|f_{i−2}|, |f_i|) letters before f_i (Theorem 8.4.2 says nothing reaches further), at cost O(|f_{i−2}| + |f_{i−1}| + |f_i|). Type 2 repetitions are copies, shifted by Δ_i, of repetitions inside the earlier occurrence of f_i; after bucket-sorting the type 1 output by end and then by start, each position j inside f_i copies the prefix of the list at j − Δ_i whose members end inside the copy. Each copied item is a new output, so with Theorem 8.2.7 the whole runs in O(n).

**Candidate errata in the pseudocode (p. 415, render-checked), with repairs.** The prose and the pseudocode disagree in two places, and only the prose is correct:

1. The prose restricts type 1 to repetitions that do not reach the last letter of f_i; lines 4-8 of the pseudocode add every repetition found in t_i f_i. A repetition reaching the end of f_i may continue into f_{i+1}, so the reported interval is not maximal. Smallest example: in 001000# (factors 0|0|1|00|0|#) the pseudocode reports the 00 at positions 4-5, which is inside the maximal 000 at 4-6.
2. The prose copies type 2 repetitions at the "internal positions" of f_i; line 16 starts at j = b_{i−1} + 1, the first position of f_i. A repetition at the start of the earlier copy may be preceded by a different letter there than before f_i, so its copy need not be left-maximal. Smallest example: in 00100001# (factors 0|0|1|00|001|#) the copy of 00 to positions 6-7 is reported, though 0000 at 4-7 is the maximal repetition.

Over all words u# with u binary up to 13 or ternary up to 8 (26 222 words): the pseudocode as printed disagrees with brute force on 3 342 words; with only fix 1, on 1 024; with both fixes, on none. The 2005 printing was not consulted, so whether it corrects these is unknown.

**Counting k-powers per position (p. 416).** From R(w), for each maximal repetition w[l..m] of period p the primitively-rooted k-powers it induces start exactly on [l .. m − kp + 1]; adding 1 to b(l) and to c(m − kp + 1) and scanning gives d_k(i), the number of such powers starting at i. The recurrence printed is d_k(i+1) = d_k(i) + b(i) − c(i−1) (render-checked), which is off by one: the interval opens at its first position and closes after its last, so the correct scan is d_k(1) = b(1), d_k(i+1) = d_k(i) + b(i+1) − c(i) (independently proved: d_k(i) counts intervals with start <= i minus those with end < i). The printed form fails already on w = 00, k = 2 (it gives d(2) = 2; the truth is 0); the corrected form agrees with brute force for k = 2, 3 on all binary words up to 12 and ternary up to 7, both for primitively-rooted powers and for the variant counting all k-powers (b(l) += floor(e/k), one decrement after each m − t·kp + 1, t = 1..floor(e/k)).

## 5. Quasi-squares and gapped repeats (secs. 8.5-8.6)

**Quasi-squares (source-stated, p. 416).** For equal-length u, v, a quasi-square of period p at l is u[l..l+p−1] = v[l+p..l+2p−1]; with u = v these are the squares. For n = 2m, those whose left root touches the middle (m + 1 − p <= l <= m + 1) are detected by the same test with capped extensions: LS^(p) = min(LS_{u[1..m]|v[m+1..n]}(p), p) and LP^(i) = min(LP_{v[m+1..n]|u[m+1..n]}(i), m − i + 1).

- **Lemma 8.5.1:** such a quasi-square of period p exists iff LS^(p) + LP^(p+1) >= p, and its start positions are exactly the interval [m + 1 − LS^(p) .. m + 1 + min(LP^(p+1) − p, 0)]. Checked as an equality of sets of starts for every pair (u, v) of binary words of equal even length up to 10 (1 118 480 pairs), with LP^(m+1) = 0.
- **Theorem 8.5.2** (all quasi-squares in O(n log n + output) by halving) is source-stated; not executed.

**Fixed-gap repeats (pointer level, pp. 418-421).** A δ-repeat is an occurrence of u g u with |u| >= 1 and |g| = δ. On the LZ-factorisation (last letter unique), repeats crossing a frontier are split into four cases by where the frontier falls (left copy, right copy, gap with the right copy crossing the cut after δ letters of the next factor, or gap otherwise); the first three are frontier tests (Lemma 8.6.1 gives the start interval in case (a)), and the fourth reduces to quasi-squares of two auxiliary words built from the neighbourhood of the frontier, one padded with a fresh letter (Lemma 8.6.2). Repeats strictly inside a factor are copied as in type 2 above. Theorem 8.6.3: all δ-repeats in O(n log δ + output); with a fixed gap word g, the frontier families (intervals with a fixed copy length) are filtered by a next-occurrence table of g, same bound. None of sec. 8.6 was executed here; the index arithmetic of Lemma 8.6.2 is the natural next check.

## Transport and reuse

The frontier test is the reusable core: [local periods](appcw8-local-periods.md) restrict its interval of square centres to those centred at one side of a frontier, and the Hamming version replaces each extension function by one allowing k mismatches ([appcw8-hamming-repetitions-and-runs](../structures/appcw8-hamming-repetitions-and-runs.md)). The s-factorisation's role is purely to cap how far back a crossing object can reach; any factorisation with the "longest earlier copy" property would serve.
