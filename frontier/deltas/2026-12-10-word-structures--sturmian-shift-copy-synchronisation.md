claim: word-structures--sturmian-shift-copy-synchronisation
by: codex
outcome: done
evidence: PR #170 original head 64ef09cb0173ca01037bb72652c1cb7b0afaaa9f; library/laws/sturmian-shift-copy-synchronisation.md; research/word-structures/sturmian-shift-copy-synchronisation/LOG.md; review_check.py; review_check.out; review_check.run1.out; review_check_producer.out; review_check2_producer.out; review_check3_producer.out

Second-read Theorems 1–5 against their pinned dependencies, agreeing with their
arguments. Corrected the surrounding false global-run bound: Fibonacci
f[5:14]=abaabaaba has least period 3 and length 9 > i_3=6, which only marks the
prefix run's end. The useful copy-finding hypothesis is an actual interior run
break. A Christoffel phase alone does not select the exact source offset.

Theorem 5 now explicitly consumes T with exact letter access and a complete
least-period maximal-run table, enumerates all same-side/same-period break
pairs, and extends candidates. It does not need the unknown source, shift or
chosen period, promises inclusion rather than uniqueness, and claims no speedup.
Theorems 1–4 instead describe a supplied directive and shift; Theorem 4 also
assumes the boundary and phase defect. Worked example: breaks 7 and 28 of
period 4 extend left 2/right 16 to T[5:23]=T[26:44] (18 letters).

Independent exhaustive checks: all binary texts through length 9, 23,524 copy
pairs, 792 interior breaks, 678 eligible copies, zero invariance/recovery
failures. All three printed examples and the corrected conditional Mersenne
witness reproduce. Original-suite historical failures (K3=269, K8=8, guessed
K10 boundary=1) remain preserved and explained; they do not refute the revised
conditional theorems. A typo in the new counterexample's expected endpoint was
recorded and corrected, with the first output preserved.

Acquired through the ordinary programme-investigation path, carrying existing
PR #170; take-review's absent claim-card error was not bypassed. Scope stayed on
the original investigation's research and library paths. No #55 review or live
claim duplication. Original log/rules/verdicts unchanged; review appended.

Incidents: none.
