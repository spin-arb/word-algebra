# Investigation log: local periods of infinite words (Lothaire II sec. 8.3)

Investigation `factorisation-and-periodicity--acow8-infinite-words-local-periods` (mechanism `acow8-infinite-words-local-periods`). Append-only. Opened 2026-12-07 as a peer of the preference swarm whose soft preference was Lothaire sections the regenerated census shows uncited or thin; the census (research/word-structures/section-census-regenerated, rerun at master 9eff962) lists acow ch. 8 at 2 of 3 sections cited, with sec. 8.3 uncited.

## Source pins

- `acow-ms` (sources/representations.tsv): `livre.ps.gz` sha256 `24d07369…d8e`, re-verified on retrieval 2026-12-07; decompressed `livre.ps` sha256 begins `8b0beed1c00ddd2a`. Rendered locally with Ghostscript `ps2pdf`, text with `pdftotext -layout`; neither is committed. Manuscript page = PostScript page − 10 in chapter 8 (navigation.tsv row `acow-8`), confirmed on the rendered page images of ps 271 (ms 261), 276 (ms 266) and 278 (ms 268), which were read as images wherever exponents were lost in the text extraction.
- Range read: sec. 8.3 (ms pp. 258-268): 8.3.1 definitions, Example 8.3.1, Proposition 8.3.2, the two "no central repetition" examples, Proposition 8.3.3, Theorems 8.3.4-8.3.5, Example 8.3.6, Theorem 8.3.7 with its tightness paragraphs, Proposition 8.3.8, Theorem 8.3.9, Corollary 8.3.10, Theorem 8.3.11; 8.3.2: Theorem 8.3.12, Lemma 8.3.13, Corollary 8.3.14, Remark 8.3.15, Example 8.3.6 continued, Example 8.3.16, Theorems 8.3.17-8.3.18, Remark 8.3.19, Theorem 8.3.20. Problems 8.3.1-8.3.9 (ms pp. 271-272) and the Notes (ms pp. 273-274). Definitions used from sec. 8.1-8.2 (ms pp. 238, 249-256): order, pointed word, matching, central and left repetitions, ρ_α, ℓ_α, Proposition 8.2.4, Theorem 8.2.5, Corollaries 8.2.6-8.2.7, Theorem 8.2.13 as cited. Printed-edition pages: unknown.
- The Notes attribute Theorem 8.3.9 and Corollary 8.3.10 to Ehrenfeucht and Silberger 1979 (see also Assous and Pouzet 1979), Proposition 8.3.8's proof to Duval 1982, the left-repetition results to Mignosi et al. 1995 and 1998, the rest to Duval et al. 2001. None of these papers is read here.

## Bounded question

What do the statements of sec. 8.3 establish, under which exact conventions (one-sided words with free letters to the left of position 0; two-sided words with none), and which of the finite or computable claims (examples, remarks, tightness witnesses, proof constants) survive exhaustive checks?

## Conventions frozen for computation (from the source's definitions)

- One-sided x = x_0 x_1 …; **position j ≥ 0** is the cut between x_j and x_{j+1} (left part x_0…x_j), as used in the proof of Theorem 8.3.7 and the abbb… example.
- A central repetition of order ≥ α at j with half-length h and period p exists iff x_t = x_{t+p} for every t in [max(0, j−h+1), j+h−p]: letters of z left of x_0 are free (A*x ∩ A*x_0…x_j ≠ ∅). Minimal h for given p is ⌈αp/2⌉, and ρ_α(x, j) is the least p for which this holds. It is internal iff j−h+1 ≥ 0. One-sided words have no right-external repetitions. ord(z) = |z|/p(z) (ms p. 238); "a repetition of order α" is read as order ≥ α, as in the definition of ρ_α.
- Two-sided words: the same test with no lower clamp (no free letters).
- Left repetitions: point i of a finite word s = a_1…a_i; ℓ_α is the least p such that the suffix of length min(i, ⌈αp⌉) has period p (for order > φ²: length ⌊φ²p⌋ + 1, computed with integer square roots). Internal iff that length ≤ i.
- Finite words (calibration only): positions 1..n−1 with free letters on both sides.

## Frozen decision rules (set before any run)

- K0 calibration: Examples 8.2.1-8.2.2 (ρ_2, ρ_1.6 rows, P, C, Z, S) and 8.2.9-8.2.10 (ℓ_2, ℓ_2.65 rows, Q, K) on abaababaabaaba must be reproduced exactly; a mismatch stops the run until the implementation or the reading of the definition is fixed, and is not reported as a defect unless confirmed by hand.
- K1 Proposition 8.3.2: Fibonacci word f (fixed point of a→ab, b→a) on a prefix of length F_27; every position whose ρ_2 is determined inside the prefix: ρ_2 finite; minimal square external iff j + 2 is a Fibonacci number F_n (F_0 = F_1 = 1, n ≥ 2); then ρ_2 = F_n.
- K2 periodic words u^ω, u primitive, binary |u| ≤ 10, ternary |u| ≤ 6: M_2 = U = |u| (Theorems 8.3.4, 8.3.9, 8.3.11), a square at every position (8.3.7); the same for the two-sided u^ℤ (Theorem 8.3.5, Corollary 8.3.10). Exact: ρ_2 depends only on j mod |u| once j ≥ |u| − 1, and every unbordered factor has length ≤ |u|.
- K3 eventually periodic non-periodic x = w u^ω, binary w of length 1..6, u primitive of length 1..5: (a) some position has no central square (8.3.4 with 8.3.7); (b) unbordered factors of every length up to 40 (Proposition 8.3.8 and Theorem 8.3.9, finite evidence); (c) least k with an internal central square at every j ≥ k is at most |w| + |u| (proof of Theorem 8.3.12); (d) L_{φ²} finite, |u| ≤ L_{φ²} (Theorem 8.3.17), and the least h of Theorem 8.3.18 is at most |w| + 3|u| (its proof). Exact by periodicity beyond |w| + 3|u| + the computed periods.
- K4 Remark 8.3.15: y_n = (ba^n)^ω, n = 1..12: the period and the least k.
- K5 Remark 8.3.19: x_n = (aaab)^n a^ω, n = 1..12: L_{φ²} = 4, k = 14 suffices in Theorem 8.3.18 (both indexings reported), the shortest w has length 4n.
- K6 Example 8.3.6: v_n = a^{n²} b^n (read from the page image), y_m = v_m v_{m+1} …, m = 1..4, blocks up to n = m + 7: at every position, the maximal order of a central repetition is ≥ 2 − 2/(n+1) where n is the block containing the position (the printed pairs), for the one-sided y_m and the two-sided x_m (x_i = y_{|i|}). Also ρ_{2−ε} at junctions for ε ∈ {1/2, 1/5}, to see whether M_{2−ε}(y_m) is finite.
- K7 the two "no central repetition at position 0 (and 1) for any α > 1" examples (abbb… and …bbabb…): test α ∈ {11/10, 3/2, 19/10, 2, 5/2}.
- K8 Theorem 8.3.7 tightness y = a^m b a^ω, m = 1..8: order ≥ 2 − 1/m at every position (positions j ≤ m + 40), y not recurrent.
- K9 Problems 8.3.3 and 8.3.4 (evidence only): on the Fibonacci prefix, for ε ∈ {1/2, 1/5, 1/10}, the last determined position without an internal central repetition of order ≥ 2 − ε, the maximum ρ_{2−ε} after it; the last position without a left repetition of order ≥ φ² − ε (ε as given, irrational bound handled by exact comparison |z| ≥ (φ² − ε)p).
- K10 Theorem 8.3.7 forward on recurrent aperiodic words: Fibonacci and Thue-Morse prefixes, a central square at every determined position.
- A claim fails on its first counterexample; it is recorded with the smallest witness and not re-tested under a changed statement with the same name. Budget: 15 minutes of CPU in total; anything not completed is `unknown`. Finite checks do not prove the general statements; proofs are written in the records.

## Attempts and results (appended after the runs; the frozen rules above are unchanged)

Attempt 1 (`python3 -I lp.py`, about 1 min 45 s): K0 calibration reproduced all four rows and the P, C, Q, K values of Examples 8.2.2 and 8.2.10 exactly, which confirms the free-letter reading of matching. Failures: K3b, K4 (both items), K6 (two-sided), K7 (both), K8b. Diagnosis before recording any as a source defect:

- K6 two-sided failures were all at the left edge of the mirrored window (window built only up to the last checked block): harness artefact. Attempt 2 mirrors the whole prefix. K6 then passes.
- K8b (a supplement, not in the frozen list, testing the order-below-2 lemma) used pmax = 90, below the period the construction needs (p > 2(j+2)/(2 − α)); attempt 2 raised pmax, attempt 3 lengthened the prefix (400 gave `unknown`s). It then passes.
- K3b: my frozen rule demanded unbordered factors of *every* length up to 40; no theorem says that, and a(ab)^ω has none of length 4. Recorded as a failure of my formulation (F13); the supplement K3b′ tests what Prop 8.3.8 implies (unbounded lengths) and passes.
- K4 "period n": the least period of (ba^n)^ω is n + 1 for every n tested; the page image (ms p. 266) reads "ba^n ba^n ba^n ⋯ … has period n". Recorded as a printed defect (F6). K4 "k is 2": the least k is 1 with 0-indexed cuts, i.e. 2 with 1-indexed cuts; k is existential in Theorem 8.3.12, so 2 is admissible either way: not a defect.
- K7: confirmed by hand (abbb⋯ at 0: z = bba·bbb, period 4, order exactly 3/2) and by the order-below-2 lemma; for the two-sided word, z = b^{h−1}a·b^h has period h + 1. Both statements hold exactly for α ≥ 2 (F7, F8).

Added after reading Problem 8.3.1 on the page image (not a changed rule): K11, the longest factor of a binary P-periodic word with a smaller period, P = 2..10: exactly 2P − 3; with the Fine-Wilf proof in the law record, the problem's request (length 2P − 1) is impossible (F10). Added K6b (internal repetitions in y_m, least internal period at junctions n² + n).

Final run (all attempts' fixes in place, about 1 min 50 s, `lp.out`): every check passes except the five items above, each accounted for. No part of the family was left `unknown`. Total CPU across all runs about 8 minutes, inside the 15-minute budget.

Records: library/structures/central-local-periods-of-infinite-words.md, library/laws/infinite-word-local-period-characterisations.md. No second reader. Coverage: sec. 8.3 is read in full (ms pp. 258-268) and its problems (pp. 271-272); not executed: Example 8.3.16's construction, Theorem 8.2.13 (sec. 8.2.2, used by 8.3.17-8.3.18), Problems 8.3.2 and 8.3.5-8.3.9.
