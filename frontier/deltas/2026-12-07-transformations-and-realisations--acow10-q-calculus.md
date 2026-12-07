claim: transformations-and-realisations--acow10-q-calculus
by: claude-code
outcome: done
evidence: research/transformations-and-realisations/acow10-q-calculus/ (LOG.md, qcalc.py, check.py, check_problems.py, results.txt, results_problems.txt, findings.tsv); library/laws/acow10-macmahon-q-calculus.md; library/constructions/acow10-macmahon-verfahren.md

**What was asked:** A preference-swarm take on Lothaire sections the regenerated census shows uncited. acow ch. 10 secs. 10.1-10.4 (q-binomials, the MacMahon Verfahren, insertion, q-difference equations, manuscript pp. 293-301) and their problems had no record anywhere; secs. 10.5-10.11 were already recorded.
**What I found:** Every numbered identity, theorem and example of secs. 10.1-10.4 holds under exhaustive exact checks. The Verfahren's stated sorting rule does not determine the matrix (open in 69% of inputs); the tie-break the proof assumes is forced and makes it a bijection. Five printed defects: p. 299 miscounts its example's slots (6 green and 4 red, not 8 and 2); Problem 10.2.2 fails at c_i = 0, s = 0 for "<" large letters under the chapter's own binomial convention; Problem 10.3.1's second recurrence has a wrong sign (repaired and derived); Problem 10.5.1 swaps the roles of f and g three times; and its (exc, den) insertion map, which reproduces both worked examples, is neither injective nor Euler-Mahonian (psi_4(123,1) = psi_4(213,3) = 4123), though the conclusion survives by joint equidistribution.
**What changed:** One law record and one construction record; acow-10 surface row 53% -> 97% of pages.
**Validation:** check.py and check_problems.py reproduce results*.txt in about 17 s; frontier.py check passes.
**What's next:** A correct (exc, den) insertion for Problem 10.5.1 4) (Han 1990b, not among the pinned free sources); the recoil convention of Problem 6.5.1 to confirm L9's orientation.
**Caveats:** Finite exact checks, not proofs, no second reader; manuscript locators only.
**Incidents:** none
**Utility:** 3 | fills the last unrecorded part of acow ch. 10 with five located printed defects
