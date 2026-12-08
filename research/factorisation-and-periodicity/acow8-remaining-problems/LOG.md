# Investigation log: the four remaining Problems of Lothaire II ch. 8 (Periodicity)

Investigation `factorisation-and-periodicity--acow8-remaining-problems` (mechanism `acow8-problems-8-2-4-8-2-9-8-2-12-8-3-4`). Append-only. Opened 2026-12-08 by a scheduled take-one with a preference for factorisation and periodicity. Draws on the three earlier ch. 8 investigations in this programme (`acow8-chapter-problems`, `acow8-golden-ratio-squares-left-periods`, `acow8-infinite-words-local-periods`) for conventions; no file of theirs is changed.

## Why this range

The coverage ordering of the programme claim asks for the least-covered rows first. Within this programme the factorisation chapters of Lothaire I (cow-2, cow-5) have no free copy (research/explore/cow-free-sources), so they are obstructed. The `acow-8` row reads 45% but is stale: by the page-citation rule every manuscript page except p. 237 is now cited (delta 2026-12-08 acow8-chapter-problems). What remains unexecuted in ch. 8 are four Problems: a grep of library/ for each Problem number shows 8.2.9 and 8.2.12 explicitly "not checked" (library/laws/acow8-left-local-period-theorem.md), 8.2.4 never mentioned beyond the printed example a^m b a^m b a^m (library/constructions/critical-factorisation/critical-factorisation-theorem.md part (c)), and 8.3.4 named only as a pointer (library/laws/infinite-word-local-period-characterisations.md). The earlier log's grep counted these as "handled" because their numbers appear in source lists; they were not executed.

## Source pins

- `acow-ms` (sources/representations.tsv): `livre.ps.gz` sha256 `24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e`, re-downloaded and hash-matched 2026-12-08; decompressed `livre.ps` sha256 begins `8b0beed1c00ddd2a`. Ghostscript `pdfwrite` and `pnggray` (150 dpi), `pdftotext -layout`; none committed. Manuscript page = PostScript page − 10 in ch. 8.
- Range read: ms pp. 249-258 (central and left repetitions, Theorem 8.2.5 and its proof with statements (i)-(iv), the sharpness paragraph on p. 254, sec. 8.2.2, Lemma 8.2.12, Theorem 8.2.13, Remarks 8.2.14-8.2.15), pp. 267-268 (left repetitions on infinite words, Theorems 8.3.17-8.3.18, Example 8.3.1 continued), Problems 8.2.3, 8.2.4, 8.2.9, 8.2.12, 8.3.4 (pp. 270-271; p. 271 read on the page image, PostScript p. 281), Notes p. 273 (8.2.12 attributed to Mignosi, Restivo and Salemi 1995). Printed-edition locators: unknown.
- External pointers located by web search, not read in full: Mignosi, Restivo, Salemi, "A periodicity theorem on words and applications", MFCS 1995, LNCS 969, 337-348; journal form "Periodicity and the golden ratio", TCS 204 (1998) 153-167 (not freely available here). J. Shallit, "Prefixes of the Fibonacci word", arXiv:2302.04640, restates the MRS Fibonacci result (prefixes of length ≥ N end in a suffix of exponent ≥ φ² − ε).

## Bounded question

Do Problems 8.2.4, 8.2.9, 8.2.12 and 8.3.4 hold as printed under the chapter's definitions; where a statement is ambiguous, which readings hold; and what are the exact witnesses, constants or repairs?

## Conventions frozen for computation

- Central: as frozen in acow8-chapter-problems (ρ_α, P_α, critical points C_α for points 1 ≤ i < n, letters outside w free). Here only α = 2.
- Left (ms p. 254): w = a_1…a_n, point i with 1 ≤ i ≤ n; z is a left repetition of (w, i) if A*z ∩ A*a_1…a_i ≠ ∅; internal if z is a suffix of a_1…a_i, external if a_1…a_i is a proper suffix of z. "Order α" in definitions of ℓ_α is read as order ≥ α (as the source's proofs use it, p. 256). A left repetition of order ≥ α and period q exists at i iff the suffix of a_1…a_i of length min(i, ⌈αq⌉) has period q (for α = φ²: ⌈φ²q⌉ = q + ⌊φq⌋ + 1, ⌊φq⌋ = (q + isqrt(5q²)) div 2). ℓ_α(w, i) = least such q; Q_α, K_α, T_α, R_α as on p. 255. Calibration against Example 8.2.10 (both rows) and the w' table (with the earlier finding that ℓ_2(w', 2) is 1, not 2).
- Internal left repetitions of order ≥ φ² at point i: suffixes z of a_1…a_i with |z| ≥ φ² p(z).

## Hypotheses and frozen decision rules (set before any run)

- R0 calibration: Example 8.2.2 (ρ_2 row, P_2, C_2) and Example 8.2.10 (ℓ_2, ℓ_2.65 rows, Q, K, T, R). Mismatch stops the run; not a defect.
- R1 Problem 8.2.4 ("find examples different from a^m b a^m b a^m that show that statement (iii) in the proof of the critical factorisation theorem is tight; hint: central words"). Statement (iii): every run of at least P_2(w) − 1 consecutive points contains a critical one. Tightness means a run of P_2(w) − 2 ≥ 1 consecutive non-critical points. For every binary word of length 2..18 and ternary 2..11: g(w) = longest run of consecutive non-critical points; check g(w) ≤ max(0, p(w) − 2) (Theorem 8.2.5); list the words with p(w) ≥ 3 and g(w) = p(w) − 2 ("tight"), count them by length, and report the smallest tight words not of the form a^m b a^m b a^m (up to renaming letters). Central words: generate every binary central word of length ≤ 40 (palindromes with coprime periods p < q and length p + q − 2; built by the Fine-Wilf extremal construction, checked to be palindromes with both periods), and report for each whether it is tight. Decision: the Problem is answered if tight words outside the printed family exist; the hint is confirmed if central words supply an infinite family (stated with its exact range) and refuted if no central word of length ≥ 3 is tight.
- R2 Problem 8.2.9 (left analogue of 8.2.3). Every binary word of length ≤ 14 and ternary ≤ 9; every factor v = a_h…a_k with 2 ≤ h ≤ k ≤ n, p(v) ≥ 2 and p(a_{h−1}v) > p(v): ℓ_{φ²}(w, i) > p(v), with i read (T) translated, i = h − 1 + T_{φ²}(v), and (L) literal, i = T_{φ²}(v). The printed "1 < h, k ≤ n" is read as 1 < h ≤ k ≤ n. First failure under a reading refutes that reading; then report the smallest witness, the weaker inequality ℓ(w, i) ≥ Q_{φ²}(v) (which must be checked, not assumed), and whether ℓ(w, i) > p(v) holds when additionally p(v) = Q_{φ²}(v).
- R3 Problem 8.2.12. The words "at most one internal left repetition of (w, |v|) of order φ²" admit three readings, all computed: (W) at most one distinct word z that is an internal left repetition of order ≥ φ² at point |v|; (P) at most one distinct least period among such z; (Z) none. For every binary word of length 1..18 and ternary 1..11, with v nonempty (|v| = i, 1 ≤ i ≤ n, u possibly empty): C(w) = min over admissible i of (n − i)/p(a_1…a_i); C* = max over words. Decision: the Problem holds under a reading iff C* ≤ 2 in range (finite evidence only); report C* exactly with its extremal words per length, and whether the bound 2 is approached. Also report for each reading the least C that works, and note any reading that makes the statement trivial.
- R4 Problem 8.3.4 (Fibonacci word f, a → ab, b → a). As printed "there exists a left repetition of order φ² − ε at position n". First, record whether external left repetitions make the printed statement trivial on any one-sided word (a proof, checked on f for n ≤ 2000 by direct search). Then the intended internal form (the tightness of Theorem 8.3.18 that Example 8.3.1 continued cites): e(n) = max over suffixes z of f_1…f_n of |z|/p(z) (exact rationals), for n ≤ 20 000. Report: whether e(n) ≥ φ² holds for infinitely many n in range and the positions where e(n) < φ² (Theorem 8.3.18 forces infinitely many, as f is not eventually periodic); for ε in {0.5, 0.2, 0.1, 0.05, 0.02} the least n̄(ε) such that e(n) ≥ φ² − ε for all n̄ ≤ n ≤ 20 000; and the subsequence of the n with e(n) < φ² with their e(n), to see whether it tends to φ². Evidence, not proof; the proof is MRS 1998 (external).

Budget: 30 minutes CPU in total; no re-run with widened ranges without a new frozen rule.

## Results R0-R1 (2026-12-08)

- R0: calibration exact (Example 8.2.2 ρ_2 row, P_2 = 8, C_2 = {7}; Example 8.2.10 ℓ_2 and ℓ_2.65 rows, Q, K; the w' table gives ℓ_2(w', 2) = 1 as already recorded by the golden-ratio investigation; ⌈φ²q⌉ formula agrees with floating point for q < 2000).
- R1: Theorem 8.2.5's run bound g(w) ≤ max(0, p(w) − 2) has no violation (binary n ≤ 18, ternary n ≤ 11). Tight words (p ≥ 3, g = p − 2) are plentiful and trivial: a^m b (p = m + 1, the run 1..m − 1 before the only critical point m) is tight for every m ≥ 2, and the smallest tight words are aab, abb. Every tight word in range uses exactly two letters (ternary counts equal binary counts at every n ≤ 11). Every binary central word of length ≤ 40 with p(w) ≥ 3 is tight (211 of 230; the other 19 are (ab)^k a with p = 2, where p − 2 = 0); the 230 generated words were checked to be palindromes. So the hint is confirmed under the literal reading, but in these examples the long run is the boundary run before Z_2 (Corollary 8.2.6 gives Z_2 ≤ p − 1, so Z_2 = p − 1 alone makes a word tight), not a gap between critical points.

## Post-hoc reading R1b (added after R1, before running it; not a frozen-before-data rule)

The literal reading makes Problem 8.2.4 trivial, while the printed example a^m b a^m b a^m (critical {m, m+1, 2m+1, 2m+2}) attains p − 2 = m − 1 at an interior gap (m+2..2m), between two critical points. R1b: same ranges; g_int(w) = longest run of non-critical points with a critical point on both sides. Report: violations of g_int ≤ p − 2 (none can exist by R1); the words with p ≥ 3 and g_int = p − 2 ("interior-tight"), with the smallest ones not of the printed form; interior-tightness of the central words of length ≤ 40. Evidence only.

## Results R1b and follow-ups (2026-12-08)

- R1b (r1b.out): no violation of the interior bound. Interior-tight words (p ≥ 3, an interior gap of exactly p − 2) exist at every length 4..18; the smallest is abba (p = 3, critical {1, 3}); smallest of length 5: abaab, abbab, abbba. None uses three letters (ternary n ≤ 11). Of the 230 binary central words of length ≤ 40, 88 are interior-tight (the printed a^m b a^m b a^m is central with (p, q) = (m+1, 2m+3)).
- r1c.py (post-hoc guess, refuted): "a central word is interior-tight iff q ≥ 2p − 1" fails on 155 of 506 central words of length ≤ 60 (first ababaababaababa, (p, q) = (5, 12)).
- r1d.py (post-hoc conjecture H2, formed from the r1b/r1c listings, then tested): a binary word with p = p(w) ≥ 3 is interior-tight iff some letter occurs exactly once in the root a_1…a_p and at least twice in w. Agrees on every binary word of length 3..18 (all 262 128 with p ≥ 3 at n = 18 summed over lengths: zero disagreements) and on all 506 central words of length ≤ 60 with p ≥ 3. It is false over three letters (abca: a once in the root abc, twice in w, critical {1, 2, 3}, not interior-tight), where in range no word is interior-tight at all. Standing: conjecture with exhaustive finite evidence; no proof here.

## Results R2 (2026-12-08)

- Reading L (literal point T(v) of w) fails from aab on, as for 8.2.3; it is not the meaning.
- Reading T **fails**: smallest witness w = aabbb, h = 2, v = abbb (p(v) = 4, p(a·abbb) = 5 > 4). In v: ℓ = (1, 2, 3, 1), Q(v) = 3, T(v) = 3; in w at point 1 + 3 = 4 (prefix aabb) ℓ(w, 4) = 4 = p(v), not > p(v). Checked by hand. Failures in range: 20 458 of 274 431 binary instances at n = 14; ternary similar. In every failure ℓ(w, h−1+T(v)) ≥ Q(v) and p(v) ≠ Q(v); with the extra hypothesis p(v) = Q(v) the printed statement has no failure.
- Cause: in the central case P_2(v) = p(v) (Theorem 8.2.5), so 8.2.3's bound "> p(v)" is "> P_2(v)"; in the left case Q(v) = p(a_1…a_{R(v)}) (Theorem 8.2.13 (i)), which can be smaller than p(v) (Example 8.2.11). The faithful left analogue replaces p(v) by Q_{φ²}(v).

## Post-hoc rule R2b (added after R2, before running it)

Same ranges and instances as R2, reading T: test (a) ℓ_{φ²}(w, h−1+T(v)) > Q_{φ²}(v) (repair by replacing p(v) with Q(v)); (b) ℓ ≥ p(v) in the failures of the printed form (how far the printed form misses). Report first failures.

## Results R2b (2026-12-08)

- (a) The Q-repair "ℓ(w, h−1+T(v)) > Q(v)" also **fails**: smallest w = abbabbb, h = 2, v = bbabbb (p(v) = 4, p(abbabbb) = 7 > 4). In v: ℓ = (1, 1, 3, 3, 3, 1), Q(v) = 3, K(v) = {3, 4, 5}, T(v) = 3; in w at point 4 (prefix abba) ℓ = 3 (abba has period 3 and length 4 ≥ ⌈φ²·3⌉ = 8 is not needed: the repetition is external). Checked by hand. 2 703 failures of 274 431 at binary n = 14.
- (b) Failures of the printed form with ℓ < p(v) exist (first at binary n = 6), so "≥ p(v)" is no repair either.
- Note: ℓ(w, h−1+i) ≥ ℓ(v, i) for every i (a left repetition of (w, h−1+i) restricts to one of (v, i) with the same period), so ℓ(w, h−1+T(v)) ≥ Q(v) always; strictness is the content.

## Repair R2c (proved before computing; computation is confirmation)

Statement: let v = a_h…a_k, h ≥ 2, T = T_{φ²}(v), Q = Q_{φ²}(v). If a_{h−1}a_h…a_{h−1+T} does not have period Q, then ℓ_{φ²}(w, h−1+T) > Q.
Proof. ℓ(w, h−1+T) ≥ Q by the restriction remark. Suppose a left repetition z of (w, h−1+T) of order ≥ φ² has period Q. By Theorem 8.2.13 (iii) applied to v, T < φ²Q ≤ |z|, so z (internal or external) covers a_{h−1}…a_{h−1+T} as its suffix (or that word is a suffix of z), and that word would have period Q. Contradiction.
The printed hypothesis p(a_{h−1}v) > p(v) controls the whole of v at its period p(v), while the left critical position only sees the prefix of v of length T at period Q; the repair makes the hypothesis local to what the conclusion is about. R2c computation: same ranges, every factor v with h ≥ 2 satisfying the repaired hypothesis; failure would mean an implementation error.

## Results R3 (2026-12-08)

- Readings W ("at most one word") and Z ("none") are **false**: on a^n every point i ≥ 4 (W) or i ≥ 3 (Z) carries internal left repetitions a^3, a^4, … of order ≥ φ² (all of period 1), so the only admissible cuts have |v| ≤ 3 (W) or ≤ 2 (Z) with p(v) = 1, and C(a^n) = n − 3 (W), n − 2 (Z): unbounded. So the Problem can hold only if repetitions are counted by period.
- Reading P ("at most one period among the internal left repetitions of order ≥ φ² at the cut") holds in range with a much smaller constant: C*(n) = 0 for n ≤ 10, 1/4 for n = 11..14 (first aaabaaabaaa), 2/5 for n = 15..17, 1/2 at n = 18 (abbbbbabbbbbabbbbb); binary n ≤ 18, ternary n ≤ 11 (ternary maxima equal binary ones). 11 s CPU.
- The ranges are too short to locate the supremum; the maximisers are prefixes of (a b^k)^ω-type words.

## Post-hoc rule R3b (added after R3, before running it)

Reading P only. C_P(w) for: every prefix of length ≤ 120 of x^ω for every binary primitive x with |x| ≤ 10; prefixes of the Fibonacci and Thue-Morse words of length ≤ 300; 20 000 uniformly random binary words of length 60 (Python random, seed 1). Report max C_P, the maximisers, and whether any value exceeds 2. Evidence only: these are chosen families, not exhaustive.

## Results R3b (2026-12-08; r3b.out, 34 s CPU)

- Reading P on the chosen families: maximum C_P = 7/10, at w = (a^9 b)^3 a^9 (length 39). The family x = a^{k−1}b gives exactly (k−3)/k for k = 7..10 (4/7, 5/8, 2/3, 7/10) and, with the exhaustive maxima at n = 11, 15, 18 (1/4, 2/5, 1/2: k = 4, 5, 6), for every k = 4..10. Reason, by inspection of the cuts: inside the last block a^{k−1} a cut with three or more trailing a's sees periods 1 and k, so the last admissible cut leaves k − 3 letters while p(v) = k. This suggests sup C* ≥ 1 (approached, not attained in range), not proved here.
- Fibonacci prefixes ≤ 300: max 5/36; Thue-Morse prefixes ≤ 300: 0; 20 000 random binary words of length 60: max 1/28. No value exceeds 1 anywhere, so C ≤ 2 holds with room on every tested word. Whether the optimal constant is 1 is unknown.

## Results R4 (2026-12-08; r4.out, 4 s CPU)

- (a) As printed, Problem 8.3.4 is trivial: on any one-sided word, at every position n the prefix a_1…a_n has period q = p(a_1…a_n) ≤ n, and extending it to the left with period q gives an external left repetition of any order. Checked on the Fibonacci word for n ≤ 2000 at order 100. The Problem only has content with "internal" (a suffix of a_1…a_n), which is how Example 8.3.1 continued (p. 268) uses it, as the tightness witness for Theorem 8.3.18. Same pattern as the order-below-2 remark of the sec. 8.3 investigation.
- (b) Internal reading, e(n) = largest order of a suffix of f_1…f_n, n ≤ 20 000: e(n) ≥ φ² − ε for all n ≥ n̄(ε) with n̄ = 16, 131, 356, 1563, 10857 for ε = 0.5, 0.2, 0.1, 0.05, 0.02. There are 264 n ≤ 20 000 with e(n) < φ² (as Theorem 8.3.18 forces infinitely many, since f is not eventually periodic); they cluster just below Fibonacci numbers, and min e(n) over n ≥ 100, 1000, 5000, 10000 is 12/5, 781/305, 44/17, 10856/4181 (2.4, 2.5607, 2.5882, 2.5965), increasing towards φ² = 2.6180. At n = 17711 = F_22 (indexing F_1 = F_2 = 1), e = 10946/4181 < φ². Consistent with the Mignosi-Restivo-Salemi theorem as restated by Shallit (arXiv:2302.04640); evidence, not a proof.
