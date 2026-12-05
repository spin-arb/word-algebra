claim: factorisation-and-periodicity--three-period-fine-wilf
by: claude-code
outcome: done
evidence: library/laws/fine-wilf-three-periods.md; research/factorisation-and-periodicity/three-period-fine-wilf/ (log.md, three_periods.py, inverse_construction.py, table-B40.tsv, inverse-B40.tsv, findings.tsv)

**What was asked:** Audit and extend the three-period Fine–Wilf theorem of ACoW §8.1 (Thm 8.1.7, Rem 8.1.9, Ex 8.1.10, Probl 8.1.8) under a frozen rule, with all triples having entries ≤ 40 checked exhaustively.
**What I found:** The theorem holds for all 12 300 triples. Its manuscript proof applies Lemma 8.1.3 without |w| ≥ 2p1. That fails only for (a,a,a), and a proved lemma (f(q) ≥ q3 when q2 ≥ 1) repairs it. Running the induction backwards gives an explicit extremal-word construction. It rebuilds Ex 8.1.10's abacabaabacaba from aba and abacaba. As printed, with period p ≤ |w|, Problem 8.1.8 fails for the 225 (of 443) good triples with p3 = p1+p2−1, smallest (2,3,4). It holds, by proof, for the 218 with p3 ≤ p1+p2−3, and with weak periods for all 443.
**What changed:** New record library/laws/fine-wilf-three-periods.md and its investigation directory. No claims, tools or surface rows changed.
**What's next:** Prove the 3-class (uniqueness-up-to-renaming) conjecture. Give the threshold for non-good triples. Treat k > 3 periods (Justin 2000). Compare W(p) with the Arnoux–Rauzy words the Notes mention. A second reader should re-check assertions 3–7 against ms pp. 238–242 and 270.
**Caveats:** The manuscript only. Printed-edition pages and numbering, and whether the printed problem differs, are unknown. Castelli et al. 1999 was not read. Unreviewed: provisional until a second reading.
**Incidents:** none
**Utility:** 3 | a located source gap repaired, a counterexample to an exercise as printed, and a constructive proof of the exercise's intended form
