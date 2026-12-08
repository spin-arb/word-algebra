+++
id = "law.acow8-left-local-period-theorem"
kind = "law"
notation = "w = a_1...a_n; a point i ranges over 1..n; a left repetition of order >= alpha at i is a word z with ord(z) >= alpha and A*z meeting A*a_1...a_i (letters before a_1 are free); it is proper if z is a suffix of a_1...a_i, external otherwise; l_alpha(w, i): least period of such z; Q_alpha(w) = max_i l_alpha(w, i); K_alpha(w): the points attaining Q_alpha; T_alpha = min K_alpha, R_alpha = max K_alpha; without subscript alpha = phi^2 = (3+sqrt5)/2; p(u): least period"
standing = "source-stated (acow ch. 8, sec. 8.2.2, manuscript pp. 254-258; Problems 8.2.5, 8.2.8-8.2.13, pp. 270-271); computational-evidence (exhaustive checks G0, G5-G8 and tight.py, research/factorisation-and-periodicity/acow8-golden-ratio-squares-left-periods/); three printed defects (two example tables, Problem 8.2.5) confirmed on page images and by hand; tightness for small epsilon unknown; no second reader"
statement = "The left local period l(w, i) depends only on the prefix a_1...a_i, and with order phi^2 its maximum Q(w) is the least period of the prefix ending at the last point attaining it: p(a_1...a_R) = Q. Consecutive points attaining Q are at most Q apart (at most max(1, Q-2), Problem 8.2.10, tight), and the first such point lies before phi^2 Q. phi^2 cannot be replaced by 2, and fails for phi^2 - 0.118 on a Fibonacci word of length 610."
hypotheses = ["w nonempty, finite, any alphabet", "order >= phi^2 and > phi^2 coincide (phi^2 irrational); for a left repetition of period q the minimal length is floor(phi^2 q) + 1", "an online reading: l(w, i) is a function of a_1...a_i only"]
sources = [
  "acow; acow-ms; manuscript p. 254; ch. 8, sec. 8.2.2; left repetitions, the convention 1 <= i <= |w|, external and proper; Example 8.2.9; l_alpha",
  "acow; acow-ms; manuscript p. 255; ch. 8, sec. 8.2.2; Example 8.2.10 table and continuation; Q_alpha, K_alpha, T_alpha, R_alpha; l_alpha(w, i) <= p(a_1...a_i) <= p(w); Example 8.2.11 table (read on the page image)",
  "acow; acow-ms; manuscript p. 256; ch. 8, sec. 8.2.2; Example 8.2.11 continued; the w' = a w table; the choice alpha = phi^2; Lemma 8.2.12 with proof",
  "acow; acow-ms; manuscript pp. 257-258; ch. 8, sec. 8.2.2; proof of Lemma 8.2.12 concluded; Theorem 8.2.13 (i)-(iii) with proof; Remarks 8.2.14 and 8.2.15",
  "acow; acow-ms; manuscript pp. 270-271; Problems 8.2.5, 8.2.8, 8.2.9, 8.2.10, 8.2.11, 8.2.12, 8.2.13",
  "Harju and Nowotka, extended Duval conjecture (STACS 2004; arXiv cs/0305039): pointer only, located by web search 2026-12-08, not read",
  "printed-edition locators: unknown",
]
dependencies = ["library/laws/acow8-golden-ratio-and-prefix-squares.md", "library/constructions/critical-factorisation/critical-factorisation-theorem.md", "library/structures/central-local-periods-of-infinite-words.md", "library/laws/infinite-word-local-period-characterisations.md", "library/laws/fine-wilf.md"]
evidence = ["research/factorisation-and-periodicity/acow8-golden-ratio-squares-left-periods/LOG.md", "research/factorisation-and-periodicity/acow8-golden-ratio-squares-left-periods/gr.py", "research/factorisation-and-periodicity/acow8-golden-ratio-squares-left-periods/gr.out", "research/factorisation-and-periodicity/acow8-golden-ratio-squares-left-periods/tight.py", "research/factorisation-and-periodicity/acow8-golden-ratio-squares-left-periods/tight.out", "research/factorisation-and-periodicity/acow8-golden-ratio-squares-left-periods/findings.tsv"]
+++

# The left-local-period theorem: a one-pass witness of the period of a prefix

Manuscript pages of `acow-ms`; printed locators unknown. Statements paraphrased. "Checked" means exact computation on every binary word of length ≤ 20 and every ternary word of length ≤ 12 (first letter fixed; renaming preserves everything), unless stated.

## The quantity

At a point i, a left repetition of order ≥ α and period q exists iff the suffix of a_1…a_i of length min(i, need) has period q, where need = ⌈αq⌉ (for α = φ²: ⌊φ²q⌋ + 1). It is proper when need ≤ i, external when the whole prefix a_1…a_i has period q and is shorter than need. So ℓ_α(w, i) ≤ p(a_1…a_i), and ℓ_α(w, i) is determined by the prefix alone: a left-to-right scanner can maintain ℓ, Q, K, T and R as it reads, without lookahead. The central local period of the Critical Factorisation Theorem ([critical-factorisation-theorem](../constructions/critical-factorisation/critical-factorisation-theorem.md)) needs letters on both sides of the cut.

Calibration (G0): Example 8.2.10's two rows (orders 2 and 2.65), Q, K, T, R are reproduced exactly.

## Why the central constant 2 does not work on the left

For central repetitions, order 2 gives P_2(w) = p(w) at some point. For left repetitions no fixed order makes Q_α(w) equal to p(w): Example 8.2.11, w = ba^t, has p(w) = t + 1 but Q_α(w) = k := ⌈α⌉ (see the defect below). What does survive is a statement about a prefix, and it needs order φ²: at α = 2, w' = a·abaababaabaaba has Q_2 = 5, R_2 = 11, and the prefix of length 11 has period 8 (source-stated, p. 256; checked). Exhaustively, aabaababaab (that prefix) is the shortest binary word violating p(a_1…a_R) = Q at α = 2 (tight.py).

## Lemma 8.2.12 (source-stated, pp. 256-257; checked G5)

If the minimal left repetition of order ≥ φ² at i is proper, then ℓ(w, i − ℓ(w, i)) ≥ ℓ(w, i).

Argument (paraphrased). Let z = x^γ be that repetition, |x| = ℓ(w, i), γ > φ². Then x^{γ−1} is a suffix of a_1…a_j, j = i − |x|, with γ − 1 > φ. Suppose the minimal left repetition t at j had p(t) < |x|. Either t is a suffix of x^{γ−1}, hence of z, and is a left repetition at i with smaller period than z; or x^{γ−1} is a suffix of t, so x^{γ−1} has the two periods p(t) < |x| and order > φ in both, and Theorem 8.1.12 ([acow8-golden-ratio-and-prefix-squares](acow8-golden-ratio-and-prefix-squares.md)) yields a suffix of x^{γ−1} of order ≥ φ² and period < |x|, again a left repetition at i with smaller period. Both contradict minimality. This is the only place φ enters.

## Theorem 8.2.13 (source-stated, pp. 257-258; checked G5)

For every nonempty w, with order φ²:

1. p(a_1 … a_{R(w)}) = Q(w);
2. consecutive points r < s of K(w) satisfy s − r ≤ Q(w);
3. T(w) < φ² Q(w), i.e. the minimal left repetition at the first critical point is external.

Arguments (paraphrased). (3): if the repetition at T were proper, Lemma 8.2.12 would make T − Q critical. (2): if the repetition at s is proper, s − Q is critical, so r ≥ s − Q; if external, a_1…a_s has period Q, hence so do a_1…a_r and a_1…a_{r+Q}, and then the left repetition at r transfers to r + Q, which is critical, contradicting consecutiveness if s − r > Q. (1): induction on |K|; for |K| = 1 it is (3); otherwise the prefix ending at the previous critical point R̂ has period Q by induction, the minimal repetition at R (length > φ²Q ≥ R − R̂ + Q) gives period Q on a_{R̂−Q+1}…a_R, and two words with period Q overlapping in Q letters glue (Lemma 8.1.2 of the source).

**Sharper gap (Problem 8.2.10, source-stated exercise; checked).** Consecutive critical points satisfy s − r ≤ max(1, Q − 2). Remark 8.2.14 shows this is attained: for w = a^{m−1}ba^mba^mb (m > 3), T = 2m + 1, Q = m + 1 and the last two critical points are 2m + 3 and 3m + 2, at distance m − 1 = Q − 2 (checked m = 4..30; for m = 4, K = {9, 10, 11, 14}). Statement 3 is not improvable to T ≤ Q: the same family has T = 2m + 1 > Q.

## Tightness of φ² (Remark 8.2.15 and Problem 8.2.11)

The remark asserts that for α = φ² − ε the maxima Q_α(f_n) on Fibonacci words are eventually bounded while the critical points and the periods of the prefixes of length R_α(f_n) are not, so statement 1 fails.

- **Confirmed for α = 5/2 (ε ≈ 0.118; tight.py).** Q_{5/2}(f_n) = 144 for n = 14..18 while p(prefix of length R) = 233, 377, 610, 987: statement 1 fails on f_15 (length 610) and beyond. The first failure is late: no binary word of length ≤ 18 violates statement 1 for α ∈ {9/4, 12/5, 5/2, 13/5, 34/13}.
- **Not observed for ε ≤ 1/10.** For α = φ² − 1/10, φ² − 1/20, 13/5 and 55/21, Q_α(f_n) keeps growing with the Fibonacci numbers and statement 1 holds for every n ≤ 18-19. Whether D(ε) exists for these ε is `unknown` here; the observed pattern is consistent with a threshold that grows as ε shrinks.

## Problems (statements source-stated; verdicts as found)

- **Problem 8.2.8 (checked, α ∈ {2, 5/2, 3, φ²}).** A non-critical point after a critical one has a proper minimal left repetition.
- **Problem 8.2.5 is false as printed.** "If p(w) ≤ ⌈α⌉, every point is left critical": ab at α = 2 (ℓ = 1, 2; Q = 2) and aab at α ∈ {5/2, 3, φ²} are counterexamples, and point 1 (ℓ = 1) is never critical once Q ≥ 2. Requiring only the points ≥ p(w) to be critical also fails (abaa, α = φ²: K = {4}, p = 3). The weaker statement "p(w) ≤ ⌈α⌉ implies Q_α(w) = p(w) and the last point is critical" holds on the whole checked range for all four orders (computational evidence only; a candidate repair, not a reading of the source's intent).
- **Problem 8.2.13 (stated as open).** If v has length 2n, its prefix of length n is unbordered, and every unbordered factor of v has length ≤ n, then v is a square. Checked exhaustively: binary n ≤ 12 (1 138 words satisfy the hypotheses, all squares), ternary n ≤ 7 (625 words). It is the case |v| = 2μ(v) of Duval's conjecture, whose extended form (unbordered prefix of length μ(w), |w| ≥ 2μ(w) − 1 implies p(w) = μ(w)) Harju and Nowotka announce as proved in 2004 (pointer, not read).
- Problems 8.2.9 and 8.2.12 are not checked.

## Printed defects (confirmed on page images rendered at 250 dpi and by hand)

- **w' table, ms p. 256.** ℓ_2(w', 2) is printed 2; the prefix aa is itself a proper left repetition of order 2 and period 1, so the value is 1. Nothing else in the table, nor Q_2 = 5, R_2 = 11, period 8, changes.
- **Example 8.2.11, ms pp. 255-256.** For w = ba^t the ℓ_α row is printed 1, 2, …, k − 1 at points 1..k − 1, then 1 from point k, and the text concludes Q_α = R_α = k − 1 with prefix ba^{k−2} of period k − 1. A period-1 left repetition of order ≥ α needs a^k inside ba^{i−1}, so only from i = k + 1; at i ≤ k the minimal repetition is external with period i. Correct: row 1, …, k, then 1; Q_α = R_α = k; the prefix ba^{k−1} has period k = Q_α (checked α ∈ {2, 5/2, 3, φ²}, t = k + 1..k + 6). The example's purpose, Q_α(w) < p(w) = t + 1, survives. (The central row of the same table has its switch at ⌈α/2⌉ + 1, which equals k for α ≤ 3 but not in general, e.g. 3 for α = 4; recorded as a remark.)
- **Problem 8.2.5**, above.

## Use

Statement 1 turns a stream of local measurements into a global certificate: once the scanner has seen the last point where ℓ attains its running maximum Q, the whole prefix up to that point is Q-periodic, with no separate period computation. Statements 2 and 3 bound where those points can be. With the right-to-left mirror, the analogous right local periods give the same for suffixes; the source treats only the left version explicitly.
