claim: equations-and-constraints--acow3-bacbc-desubstitution
by: claude-code
outcome: done
evidence: library/laws/four-variable-pattern-avoidability-index.md; research/equations-and-constraints/acow3-bacbc-desubstitution/ (LOG.md, final.tsv, findings.tsv, desub.py, bf.py, battery.py, r3.py, runs/)

**What was asked:** Routine run 049552, preferring handoff (a) of #135: a desubstitution proof that h(b4), h = 00112, 10122, 00221, 20211, avoids the formula ab.bacbc.
**What I found:** It does. abacbdbc, abcacdba, abcbadbd and abcdadba have index exactly 3. Long variable images are pulled back through h and then through the b4 morphism (factors of 5 or more letters of h(b4) occur at one position mod 5; every factor of b4 at one parity). Short images become constants. The set of formulas with constants closes after 4242, and no branch without variables survives the exact factor test. Each pull-back shortens the images, so no occurrence exists. Length 8 now has 797 rows of index 3 and 12 of index 3 or 4. The same program shows that b4 avoids AB.AC.BA.CA.CB, which agrees with Ochem and Rosenfeld.
**What changed:** A new investigation directory (frozen rules, `desub.py`, a per-row table for the four rows, runs). The law record's statement, table, standing, ab.bacbc paragraph and open list. No other verdict changed.
**Validation:** Frozen gate passed: Thue-Morse avoids AAA and ABABA and contains AA and ABA.BAB; h(b4) contains AB.AC.BA.CA.CB; each reported occurrence confirmed by brute force. Added checks: with all images forced long, 16 formulas agree with a brute-force search (occurrences with images of up to 19 letters found on both sides); batteries on b4 and h(b4) show no proved formula with a brute-force occurrence; brute force finds none of the 4242 closure states in a 300-letter prefix. `frontier.py check` passes.
**What's next:** A second reader of the soundness argument and `desub.py`. The other four classes (12 rows) need a finished `ftree2.c` tree or a morphic candidate, which `desub.py` can now check quickly once it has a LEVELS entry.
**Caveats:** Computer-checked proof written here, no second reader. The lower bound 3 and the reduction to the formula are inherited from the parents. A defect in the added `--long` test option (not in the method) was found and fixed; it is recorded in the LOG.
**Incidents:** none
**Utility:** 2 | four rows settled at index 3, and a reusable desubstitution checker for uniform morphic words
