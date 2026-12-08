# Second reading: forced copy phrases of Sturmian words

Investigation `word-structures--sturmian-forced-copy-second-reading`, mechanism `sturmian-forced-copy-second-reading`, session 0ba71335ba45, opened 2026-12-08T10:18Z, run 20261208T101643Z-049552. Draws on `library/laws/sturmian-copy-factorisations.md` at 94c25d2 (first reading, #134, session 5fc2440fd9f4). I am a different participant from the first reader.

## Frozen before reading the first reader's code (2026-12-08T10:25Z)

**Question.** (R) Do F1-F4, Lemma A, Lemma B, Theorem 1, Theorem 2 with its corollary, and Theorem 3 of the law record hold as stated, with proofs that are complete? Record agreement, gaps and corrections. (C) A bounded attempt at Conjecture 6: prove any part, or extend the evidence with a method independent of `shifts.py`.

**Accuracy rule.** Every step of every proof is re-derived by hand from the definitions in law.copy-and-factor-complexity (appcw pp. 410-411 through that record) and the standard-word facts the record cites; a step is "agreed" only if re-derived, "corrected" if the statement or its argument needed a change, with the change written into the record, never silently. Nothing of the first reading is deleted. Finite computation never upgrades a general claim.

**Independent witness.** `sam.c`, written without reading `sfc.py` or `shifts.py`: a suffix automaton of the whole prefix with first-end positions gives, by monotone walks, the overlapping s-factorisation (longest prefix with an occurrence starting before x), the non-overlapping one (first end <= x) and forcedness (first end of the phrase > x). `pred.py` computes the record's closed forms. Frozen ranges:
- W1 cross-check of `sam.c` against a quadratic brute force on all binary words of length <= 14 (both variants, forcedness).
- W2 Theorems 1-3 (phrase lengths, forced set, non-overlapping refinement, z-counts) on every directive prefix (d_1..d_5) in {1..6}^5 followed by tails of 1s, 2s and 3s, prefix length 100 000, complete phrases only.
- W3 Conjecture 6 evidence: all shifts T^k f, 0 <= k < 20 000, of the Fibonacci word on prefix length 400 000; and shifts k < 2000 for eventually-1 directives (1,1,2,1,1,...), (3,1,1,...), (1,2,2,1,1,...) and for directives with d_n >= 2 infinitely often (2,2,2,...), (1,2,1,2,...), (1,1,1,2,1,1,1,2,...), prefix length 400 000; record the position of the last forced phrase and whether the count keeps growing with the prefix.

**Budget.** About 2.5 h wall time; no single computation over 10 minutes. Stop on budget with an exact handoff.

## Results (2026-12-08T11:20Z)

**Hand re-derivation (R).** Every step of F1-F4, Lemma A, Lemma B, Theorems 1-3 and the corollary re-derived from the definitions. Agreed throughout, with two corrections and one strengthening, now written into the law record's new *Second reading* section and a correction note after Theorem 1:
- Theorem 1's closing sentence "|Phi_n| >= p_n whenever Phi_n has length >= 2" is false for n = 1, d_2 = 1, d_1 >= 2 (Phi_1 = a^{d_1}, length p_1 - 1; e.g. directive (2, 1, ...), Phi_1 = aa, p_1 = 3). The distance claim it supports still holds, by a direct argument (c[0, p_1) = a^{d_1} b).
- The statement's "Phi_n a power of a conjugate of s_n" holds for n >= 2 only; Phi_1 = s_1^{d_2-1} a^{d_1}, of length d_2 p_1 - 1.
- F3 (primitivity) proved from the letter-count determinant, so no proof depends on acow beyond definitions.

**Witness (W1, W2).** `sam.c` (suffix automaton; written without reading sfc.py/shifts.py), `check.py` -> `check.out`: W1 7678 words, 0 failures; W2 23 328 directive prefixes of length 100 000, 0 failures, 161 139 forced phrases. A first run of W1/W2 failed because the least-distance scan started at x - L, which misses copies at distance > L of unforced phrases; fixed by scanning from 0 (the fix only touched the distance column). W1's sample for lengths 12-14 was made deterministic (binary value 0 mod 8) after that run.

**Conjecture 6 (C).** `w3.py` -> `w3.out` (about 3.5 min), as frozen. Fibonacci shifts k < 20 000 at prefix 400 000: only k = 0, 1 without forced phrases; last forced end <= (phi^6 - 1)(k + 1) + 1 for all k >= 1, attained in the limit along k = F - 1 with last end exactly F^{(+6)} - F - 1 (19 cases). Eventually-1 directives: counts stable from 100 000 to 400 000 on all 6000 shifts; d_n >= 2 infinitely often: counts grow on all 6000. Recorded as Observation 7 under Conjecture 6.

A proof route tried and set aside: a local criterion (`lemmac.py`, `lemmac.out`). Any word with a prefix of period p and length >= 4p - 1 has a forced phrase starting before 2p (short proof: the phrase containing position p - 1 is either longer than its start, hence forced, or ends at y < 2p, and the phrase at y copies at distance p to the end of the run, so it is longer than y). Exhaustive check p <= 6 with 6-letter tails, 0 failures; the length is sharp only for p = 1. It cannot reach Conjecture 6, because later runs in a shifted word are not prefixes and their content may already have occurred, so forcedness needs a novelty argument about first occurrences of the maximal runs of period p_n. Not added to the law record.

**Handoff.** Conjecture 6 remains open. The data point to a concrete target: for the Fibonacci slope, every forced phrase of T^k f ends by (phi^6 - 1)(k + 1) + 1, and the extremal shifts are k = F - 1. A proof probably needs the positions of first occurrences of the maximal runs of period F_n in T^k f, i.e. the Ostrowski (Zeckendorf) digits of k. The episturmian case and the cross-link from copy-and-factor-complexity.md's "Open" list remain as in the first reading's handoff.
