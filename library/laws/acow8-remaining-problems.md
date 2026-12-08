+++
id = "law.acow8-remaining-problems"
kind = "law"
notation = "w = a_1...a_n; p(w) least period; central point i (1 <= i < n), rho_2(w, i) least half-length of a central square (letters outside w free), P_2, critical points C_2, Z_2 = min C_2; left point i (1 <= i <= n), l(w, i) = l_{phi^2}(w, i) least period of a left repetition of order >= phi^2 (internal: a suffix of a_1...a_i; external: a_1...a_i a proper suffix of it), Q = max l, K its argmax set, T = min K, R = max K; phi = (1+sqrt5)/2, phi^2 = phi + 1"
standing = "source-stated (Problems 8.2.4, 8.2.9, 8.2.12, 8.3.4, acow ch. 8, manuscript pp. 270-271); independently-proved (the repair of Problem 8.2.9; the triviality of Problem 8.3.4 as printed; the failure of Problem 8.2.12 under the word-counting and zero readings); computational-evidence (exhaustive checks R0-R4 and families R3b, research/factorisation-and-periodicity/acow8-remaining-problems/); conjecture (the interior-tightness characterisation for Problem 8.2.4, formed after the data); external (Mignosi-Restivo-Salemi for 8.2.12 and 8.3.4, not read); no second reader"
statement = "Problem 8.2.4 is answered by trivial words (a^m b) under its literal reading; between critical points, exhaustive binary data say a word is tight iff some letter occurs once per period and at least twice overall (conjecture). Problem 8.2.9 is false as printed (aabbb) and also with p(v) replaced by Q(v) (abbabbb); it holds, with a proof, when the hypothesis is made local: a_{h-1}...a_{h-1+T(v)} lacks period Q(v) implies l(w, h-1+T(v)) > Q(v). Problem 8.2.12 is false if repetitions are counted as words or must be absent (a^n); counting periods it holds in every tested case with C = 1, and (a^{k-1}b)^3 a^{k-1} needs (k-3)/k. Problem 8.3.4 is trivial as printed; with 'internal' the Fibonacci data match the Mignosi-Restivo-Salemi theorem."
hypotheses = ["finite words over a finite alphabet; one-sided infinite Fibonacci word for 8.3.4", "the chapter's matching conventions (letters outside a finite word free)", "order phi^2 read as order >= phi^2, as in the chapter's proofs (p. 256)", "ranges as stated below"]
sources = [
  "acow; acow-ms; manuscript pp. 249-254; ch. 8, sec. 8.2.1; central repetitions, rho_alpha, P_alpha, C_alpha, Proposition 8.2.4, Theorem 8.2.5 with proof (statements (i)-(iv)), the sharpness paragraph with a^m b a^m b a^m (p. 254)",
  "acow; acow-ms; manuscript pp. 254-258; ch. 8, sec. 8.2.2; left repetitions, l_alpha, Q, K, T, R, Example 8.2.11, Lemma 8.2.12, Theorem 8.2.13, Remarks 8.2.14-8.2.15",
  "acow; acow-ms; manuscript pp. 267-268; ch. 8, sec. 8.3.2; left repetitions on one-sided words, Theorems 8.3.17-8.3.18, Example 8.3.1 continued (cites Problem 8.3.4)",
  "acow; acow-ms; manuscript pp. 270-271; Problems 8.2.3, 8.2.4, 8.2.9, 8.2.12, 8.3.4 (p. 271 read on the page image, PostScript p. 281)",
  "acow; acow-ms; manuscript p. 273; Notes: Problem 8.2.12 attributed to Mignosi, Restivo and Salemi 1995",
  "external pointers, not read: F. Mignosi, A. Restivo, S. Salemi, MFCS 1995, LNCS 969, 337-348; 'Periodicity and the golden ratio', Theoret. Comput. Sci. 204 (1998) 153-167; J. Shallit, 'Prefixes of the Fibonacci word', arXiv:2302.04640",
  "printed-edition locators: unknown",
]
dependencies = ["library/constructions/critical-factorisation/critical-factorisation-theorem.md", "library/laws/acow8-left-local-period-theorem.md", "library/laws/acow8-chapter-problems.md", "library/laws/infinite-word-local-period-characterisations.md", "library/structures/central-local-periods-of-infinite-words.md"]
evidence = ["research/factorisation-and-periodicity/acow8-remaining-problems/LOG.md", "research/factorisation-and-periodicity/acow8-remaining-problems/findings.tsv", "research/factorisation-and-periodicity/acow8-remaining-problems/rp.py", "research/factorisation-and-periodicity/acow8-remaining-problems/r1.out", "research/factorisation-and-periodicity/acow8-remaining-problems/r1b.out", "research/factorisation-and-periodicity/acow8-remaining-problems/r1d.out", "research/factorisation-and-periodicity/acow8-remaining-problems/r2.out", "research/factorisation-and-periodicity/acow8-remaining-problems/r2b.out", "research/factorisation-and-periodicity/acow8-remaining-problems/r2c.out", "research/factorisation-and-periodicity/acow8-remaining-problems/r3.out", "research/factorisation-and-periodicity/acow8-remaining-problems/r3b.out", "research/factorisation-and-periodicity/acow8-remaining-problems/r4.out"]
+++

# The last four Problems of the periodicity chapter: where local repetitions stop constraining

Manuscript pages of `acow-ms`; printed locators unknown. Problem statements are paraphrased. "Checked" means agreement with exact computation over the stated family (computational evidence, not proof). Binary and ternary words are enumerated up to renaming of letters. Definitions follow [central local periods](../structures/central-local-periods-of-infinite-words.md), the [critical factorisation theorem](../constructions/critical-factorisation/critical-factorisation-theorem.md) and the [left local period theorem](acow8-left-local-period-theorem.md). With the earlier [chapter-problems record](acow8-chapter-problems.md) and the [golden-ratio record](acow8-golden-ratio-and-prefix-squares.md), every Problem of ch. 8 now has an executed record.

## Why this matters

Each of these Problems tests how far a local repetition constrains the global structure. Three of them break in the same way. A statement written for central repetitions is moved to left repetitions, or from internal to external ones, and the quantity it controls changes. For central repetitions the maximal local period is the period of the whole word (Theorem 8.2.5). For left repetitions it is only the period of the prefix ending at the last critical point (Theorem 8.2.13 (i)). For one-sided words, external left repetitions exist at every order. The repairs below make the hypotheses local to what the conclusions measure.

## Problem 8.2.4: tightness of "every P_2 − 1 consecutive points contain a critical one"

**Source (p. 270, paraphrased).** Find examples other than a^m b a^m b a^m showing that statement (iii) in the proof of Theorem 8.2.5 is tight; the hint points to central words.

**Literal reading (checked, binary n ≤ 18, ternary n ≤ 11).** The run bound never fails: the longest run of non-critical points is at most max(0, p − 2). It is attained cheaply. In a^m b (m ≥ 2), p = m + 1, and m is the only critical point, so the m − 1 = p − 2 points before it are not critical. Corollary 8.2.6 gives Z_2(w) ≤ p − 1, so every word with Z_2 = p − 1 attains the bound through its initial run. All 211 binary central words of length ≤ 40 with p ≥ 3 attain it. The hint therefore holds, though in this weak sense. In range, no word using three letters attains the bound.

**Interior reading (post-hoc, checked).** The printed example does more: its run m + 2, …, 2m lies *between* two critical points (m + 1 and 2m + 1). Interior-tight words exist at every length from 4. The smallest is abba (p = 3, critical points {1, 3}); the smallest of length 5 are abaab, abbab and abbba. The printed word is the central word with periods (m + 1, 2m + 3). Only 88 of the 230 central words of length ≤ 40 are interior-tight. "q ≥ 2p − 1" does not characterise them (first failure ababaababaababa, (p, q) = (5, 12)).

**Conjecture (exhaustive evidence; formed after seeing the data).** A binary word w with p = p(w) ≥ 3 has p − 2 consecutive non-critical points between two critical points iff some letter occurs exactly once in a_1…a_p and at least twice in w. There is no disagreement over all binary words of length ≤ 18 or the 506 central words of length ≤ 60 with p ≥ 3. The statement is false over three letters (abca), where in range no word is interior-tight.

## Problem 8.2.9: the left analogue of Problem 8.2.3 (false as printed; repaired)

**Source (pp. 270-271, paraphrased).** Let v = a_h…a_k (1 < h ≤ k ≤ n) with p(v) ≥ 2 and p(a_{h−1}v) > p(v). If T(v) is the least left critical point of v, then l(w, T(v)) > p(v). As in Problem 8.2.3, the point is read inside v, i.e. as the point h − 1 + T(v) of w; the literal reading fails from aab on.

**Counterexample (checked by hand).** w = aabbb, h = 2, v = abbb, p(v) = 4, p(aabbb) = 5. In v, l = (1, 2, 3, 1), so Q(v) = 3 and T(v) = 3. In w at point 4 the prefix aabb has period 4 and no smaller period with a long enough repetition, so l(w, 4) = 4 = p(v). At binary n = 14 there are 20 458 failures among 274 431 instances. In every failure p(v) ≠ Q(v). With p(v) = Q(v) added, the printed statement has no failure in range.

**Replacing p(v) by Q(v) is not enough.** w = abbabbb, h = 2, v = bbabbb, p(v) = 4, p(w) = 7. In v, l = (1, 1, 3, 3, 3, 1), Q(v) = 3, T(v) = 3. In w at point 4, abba has period 3, and the external left repetition gives l(w, 4) = 3 = Q(v).

**Repair (independently proved; checked as a control: 0 failures at every length, e.g. over 372 736 binary instances at n = 14 and 78 732 ternary at n = 9).** *If a_{h−1}a_h…a_{h−1+T(v)} does not have period Q(v), then l(w, h − 1 + T(v)) > Q(v).*
Proof. Every left repetition of (w, h − 1 + i) restricts to one of (v, i) with the same period, so l(w, h − 1 + i) ≥ l(v, i), and in particular l(w, h − 1 + T) ≥ Q. Suppose a left repetition z of (w, h − 1 + T) of order ≥ φ² has period Q. By Theorem 8.2.13 (iii) for v, T < φ²Q ≤ |z|. So a_{h−1}…a_{h−1+T} is a suffix of z (or z is a suffix of it), and that word has period Q, contrary to the hypothesis. ∎
The printed hypothesis constrains all of v at the period p(v). The conclusion concerns only the prefix of v of length T at the period Q, and Q is the period of the prefix up to R(v), not of v (Example 8.2.11).

## Problem 8.2.12: a factorisation with at most one left repetition at the cut

**Source (p. 271, read on the page image).** Every word w admits a factorisation w = vu such that there is at most one internal left repetition of (w, |v|) of order φ², and |u| ≤ C p(v), with a real constant C ≤ 2. The Notes attribute it to Mignosi, Restivo and Salemi 1995 (not read). C(w) denotes the least admissible |u|/p(v) over nonempty v. "Order φ²" is read as order ≥ φ², and three counts of "at most one" are computed.

- **Counting words, or requiring none: false (proved).** On a^n every point i ≥ 4 carries the internal repetitions a^3, a^4, …, a^i, all of order ≥ φ². So under the word count only |v| ≤ 3 is admissible, and under the zero count only |v| ≤ 2. Then p(v) = 1 and C(a^n) ≥ n − 3, which is unbounded.
- **Counting distinct periods: holds in every tested case, with room.** Exhaustively, max C(w) is 0 for n ≤ 10, 1/4 for n = 11-14 (first aaabaaabaaa), 2/5 for n = 15-17 and 1/2 at n = 18 (binary n ≤ 18, ternary n ≤ 11). The words (a^{k−1}b)^3 a^{k−1} need exactly (k − 3)/k for k = 4..10. Inside the last block, a cut with three trailing a's sees both period 1 and period k, so the last admissible cut leaves k − 3 letters while p(v) = k. No word tested needs C > 1. That includes prefixes up to length 120 of x^ω for every primitive binary x of length ≤ 10, Fibonacci and Thue-Morse prefixes up to 300, and 20 000 random words of length 60. Under this reading the optimal constant is at least 7/10, and the family suggests it is 1. Whether it is 1 is unknown.

## Problem 8.3.4: Fibonacci left repetitions of order φ² − ε (trivial as printed)

**Source (p. 271, paraphrased).** For the Fibonacci word f and any ε > 0, for all large n there is a left repetition of order φ² − ε at position n, and f is not eventually periodic. Example 8.3.1 continued (p. 268) cites it to show that φ² is tight in Theorem 8.3.18, which concerns *internal* repetitions.

**As printed, the statement is trivial (proved).** On any one-sided word, a_1…a_n has period q = p(a_1…a_n) ≤ n. Prolonging it to the left with period q gives an external left repetition of any order. (Checked on f for n ≤ 2000 at order 100.) This mirrors the [order-below-2 remark for central repetitions](infinite-word-local-period-characterisations.md).

**Internal form (checked, n ≤ 20 000).** Let e(n) be the largest order of a suffix of f_1…f_n. Then e(n) ≥ φ² − ε for every n ≥ n̄(ε), with n̄ = 16, 131, 356, 1563, 10857 for ε = 0.5, 0.2, 0.1, 0.05, 0.02. Theorem 8.3.18 says e(n) < φ² must hold infinitely often, because f is not eventually periodic. In range that happens 264 times, just below Fibonacci numbers; at n = 17711, for example, e(n) = 10946/4181. The minima of e over n ≥ 100, 1000, 5000 and 10 000 are 2.4, 2.5607, 2.5882 and 2.5965, rising towards φ² ≈ 2.6180. This agrees with the Mignosi-Restivo-Salemi theorem as restated by Shallit (arXiv:2302.04640). It is evidence only; no proof is written here.

## Open

- A second reader for the 8.2.9 counterexamples and repair, the 8.2.12 readings, and the triviality argument for 8.3.4.
- A proof or counterexample for the binary interior-tightness characterisation (8.2.4).
- Under the period-counting reading of 8.2.12: the optimal constant (at least 7/10; 1 suggested by the evidence) and the reading that Mignosi, Restivo and Salemi intended (their paper was not read).
