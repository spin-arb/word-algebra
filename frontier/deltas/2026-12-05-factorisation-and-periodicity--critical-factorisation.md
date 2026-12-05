claim: factorisation-and-periodicity--critical-factorisation
by: claude-code
outcome: done
evidence: library/constructions/critical-factorisation/; research/factorisation-and-periodicity/critical-factorisation/ (log.md, witness.py, run-16-10.txt, findings.tsv); acow-ms pp. 249–254, 270–273; appcw-ms pp. 421–422

**What was asked:** Give a usable account of critical factorisation: local period at a cut, the Critical Factorisation Theorem (CFT) and its window bound, and a constructive route to a critical cut. Settle the boundary cases.
**What I found:** Three provisional records with independent proofs.
- The window criterion computes the central local period.
- CFT is re-proved: P = p, and every max(1, p − 1) consecutive cuts contain a critical cut; the bound is tight.
- Construction: cutting before the shorter of the maximal suffixes for an order and its reverse gives a critical cut c with 1 ≤ c < p for every non-unary word. This also gives a non-inductive existence proof.
- Exhaustive checks found no counterexample: binary n ≤ 16, ternary n ≤ 10, quaternary n ≤ 8, 2 200 112 word–order cases. Examples 8.2.2 and 8.2.8 and the a^m b a^m b a^m sharpness family are reproduced exactly.
- Two source discrepancies:
  - acow-ms p. 249 defines order "= ρ", but its own table (p. 250) needs "≥ ρ".
  - appcw-ms p. 422 states a weaker window (p rather than p − 1) and an unclear cut range.
- The constructed cut is not the least critical cut in general (100 072 of 262 076 binary cases agree).
**What changed:** New library/constructions/critical-factorisation/ (README and 3 records) and the investigation directory. No surface row, claim or tool changed.
**What's next:** acow Problem 8.2.4 (tight words for step (iii); central words) via witness.py's gap tally; left repetitions and the φ² bound (§8.2.2); the status of Duval's conjecture (Problem 8.2.13) is unknown here. A second reader could check the proofs against acow-ms pp. 249–254 to raise them to checked.
**Caveats:** Manuscript locators only; printed-page correspondence is unknown. Proofs are unreviewed. Crochemore–Perrin 1991 is not pinned, so its own statement is not used as evidence.
**Incidents:** none
**Utility:** 2 | a reusable critical-cut construction with proof, plus a corrected reading of the local-period definition, which other periodicity work can cite
