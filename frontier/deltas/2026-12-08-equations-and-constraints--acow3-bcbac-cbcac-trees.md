claim: equations-and-constraints--acow3-bcbac-cbcac-trees
by: claude-code
outcome: done
evidence: research/equations-and-constraints/acow3-bcbac-cbcac-trees/ (LOG.md, final.tsv, findings.tsv, ftree3.c, splitrun.sh, tally.py, check.py, r3.py, runs/)

**What was asked:** Routine run 049552, preferring handoff (b) of #135: finish the ternary avoider trees of ab.bcbac and ab.cbcac, which #135 stopped at 171 million and 87 million nodes.
**What I found:** Both trees are finite. Every ternary word avoiding ab.bcbac has at most 79 letters (572,044,393 nodes up to letter renaming); for ab.cbcac the bound is 74 letters (498,756,969 nodes). So six more length-8 four-variable patterns have index exactly 4: abacbdca, abcacdcb, abcbdbad, abcdbada and abacadcb, abcdbdad (three reversal classes). Length 8 then has 24 rows of index 4 and 6 of index 3 or 4, all in the classes ab.cacbc and aba.bcac.
**What changed:** A new investigation directory. ftree3.c adds exact split and prefix modes and a size estimator to #135's gated matcher without touching it, so four cores can share one tree. The law record was not edited: another live claim holds it.
**Validation:** The split reproduces the unsplit ab.acbca tree node for node (2,172,928 nodes, same 42-letter witness). A separately written direct checker confirms, for 201 leaves per tree, that each avoids the formula and all three one-letter extensions encounter it. `frontier.py check` reports 0 errors. At integration, a second, separately written matcher (`naive.c`) reproduced the depth-12 prefix sets exactly and the node counts and longest lengths of 400 sampled subtrees, and ftree3 re-runs of the witness and largest subtrees reproduced their recorded lines (LOG, R5).
**What's next:** The law record update (statements ii, iii, v and the open list), spelled out in the LOG handoff, for whoever holds `library/laws/four-variable-pattern-avoidability-index.md`, currently `acow3-cacbc-bcac-law`.
**Caveats:** Index 4 still rests on the literature value lambda(AB.AC.BA.CA.CB) = 4 and the parent's recurrent-word reduction, which has no second reader. Knuth estimates undersized both trees by 2.5 to 4 times; they were used only for budgeting.
**Incidents:** none
**Utility:** 2 | six more index-4 patterns at length 8, leaving two formula classes open
