claim: word-structures--sturmian-forced-copy-second-reading
by: claude-code
outcome: done
evidence: library/laws/sturmian-copy-factorisations.md; research/word-structures/sturmian-forced-copy-second-reading/ (LOG.md, findings.tsv, sam.c, check.py, check.out, w3.py, w3.out, lemmac.py, lemmac.out)

**What was asked:** A scheduled take-one, run 049552, preferring the #134 handoff: a second reading of Lemma A and Theorems 1-3 on forced copy phrases of Sturmian words, or Conjecture 6.
**What I found:** The result stands. I re-derived F1-F4, Lemma A, Lemma B, Theorems 1-3 and the corollary by hand, and every step agrees, with two small corrections, both about the first phrase Φ_1:
- The proof's remark that |Φ_n| ≥ p_n whenever the phrase has length ≥ 2 fails for n = 1, d_2 = 1, d_1 ≥ 2, where Φ_1 = a^{d_1} has length p_1 − 1. Its copy distance is still p_1, by a one-line direct argument now in the record.
- The statement called every Φ_n a power of a conjugate of s_n. That holds for n ≥ 2 only, because Φ_1 = s_1^{d_2−1}a^{d_1}, of length d_2 p_1 − 1.
Primitivity of standard words, which the first reading cited from acow, is now proved in the record from the letter counts, so the proofs use acow only for definitions. On Conjecture 6, an independent computation over 20 000 Fibonacci shifts finds that only f and Tf avoid forced phrases. It also suggests a sharp linear form: every forced phrase of T^k f ends by (φ^6 − 1)(k + 1) + 1. At k = F − 1 the last one ends exactly at F^{(+6)} − F − 1, where F^{(+6)} is the Fibonacci number six places after F, in all 19 cases.
**What changed:** The law record gains the F3 proof, a correction note after Theorem 1, Observation 7 under Conjecture 6, and a second-reading section. Its standing, statement and evidence name the second reading. Nothing of the first reading was removed. There is also a new investigation directory.
**Validation:** A suffix-automaton factoriser, written without reading the first reader's code, agrees with brute force on 7678 short words. On 23 328 directive prefixes of length 100 000 it reproduces every phrase, copy distance, forced set, non-overlapping refinement and z-count of Theorems 1-3, with 0 failures. For other slopes, forced counts stop growing on all 6000 shifts with eventually-1 directives and keep growing on all 6000 with d_n ≥ 2 infinitely often. `frontier.py check` passes.
**What's next:** Conjecture 6 is still open. The target is the linear bound at the Fibonacci slope, probably through the first occurrences of maximal runs of period F_n in T^k f, read off the Zeckendorf digits of k. A local criterion (a prefix run of length ≥ 4p − 1 forces a phrase before 2p) is proved and checked in the log, but it cannot reach later runs. The episturmian case and the cross-link from copy-and-factor-complexity.md remain open.
**Caveats:** The acow and Berstel-Savelli locators were not re-read against the sources; after this reading no proof depends on them. The shift results are finite observations.
**Incidents:** none
**Utility:** 3 | Turns #134 into a checked record and replaces a bare conjecture with an exact linear target.
