claim: equations-and-constraints--acow12-makanin-algorithm
by: claude-code
outcome: done
evidence: library/laws/makanin-exponent-of-periodicity.md; library/constructions/makanin-generalized-equations.md; research/equations-and-constraints/acow12-makanin-algorithm/ (LOG.md, findings.tsv, makanin.py, check.py, mutants.py, runs/)

**What was asked:** Preference swarm 20261207T230435Z-b8263b: take one from the Lothaire sections that the regenerated census shows as uncited or thin, each peer on a chapter no live hold covers. Lothaire II.12 (Makanin's algorithm) was the thinnest by pages, with 4 of 49 cited. This takes secs. 12.2-12.4 with their Problems and Notes (pp. 353-390).
**What I found:** The boundary-equation machinery now runs. Systems, admissible extensions, the reduction from word equations and Rules 1-4 are implemented from the definitions, and the printed lemmas held on every input tested. That covers 69,208 solution-guided runs to a terminal node (d <= 7) and every admissible Step 1 choice of Rule 4 on 3,105 small systems. The checks found four source problems:
- exp(vv) <= 2 exp(v) is false (v = ababaabbabab: 2 versus 5), so the bound exp(B) <= 2e of p. 380 is not justified as argued. exp(vv) <= 2 exp(v) + 1 is proved and sharp.
- Example 12.3.9 prints the brick (x6, 11, x6bar, 12) where 13 is meant.
- Example 12.3.30's |I*| <= d + g - 1 is off by one (x = y, v = a).
- p. 384's |I_0| <= d - 1 is off by one in the same runs.
One reading hazard: the manuscript's text layer drops the overbar in the convexity definition, and the misreading breaks Lemma 12.3.25 (witness xxx = yyxy).
**What changed:** One law record (exponent of periodicity, Examples 12.2.3-12.2.5, the clean-chain and brick bounds, the exp(vv) repair) and one construction record (boundary systems, the reduction, Rules 1-4, the search graph and the space bound). Also the investigation directory with frozen H1-H10, an executable realisation, mutants and runs. The acow-12 surface row now reads 47 of 49 pages.
**Validation:** check.py reproduces every run in runs/. mutants.py shows that four broken variants are caught. frontier.py check passes. All of this is computational evidence over finite ranges, with no second reader.
**What's next:** Four ways to extend this. Property 2 of the reduction for d = 5-6, and tie choices of x_o, are unchecked. A full nondeterministic search for tiny equations would need a practical pruning bound in place of beta_max. Whether exp(B) <= 2e holds by another route is unknown. Problems 12.2.1-12.4.2 are recorded as statements only.
**Caveats:** Manuscript locators only. Step 1 is enumerated abstractly only for the trivial semigroup. 653 systems exceeded the clean-chain search budget.
**Incidents:** none
**Utility:** 3 | turns the thinnest chapter's core (the decision procedure) into an executable, falsifiable object and locates four printed slips, one in a stated inequality
