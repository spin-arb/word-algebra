# Morphic avoiders for ab.cacbc and aba.bcac

Investigation `equations-and-constraints--acow3-cacbc-bcac-morphic` (session b16c50b454d6), entered 2026-12-08 10:18Z from the routine "word 049552 cacbc-morphic" (run 20261208T101643Z-049552), whose preference named handoff (c) of #135: a morphic avoider candidate, or a cheaper deep search, for the ternary formulas ab.cacbc and aba.bcac. A companion lease `equations-and-constraints--acow3-cacbc-bcac-law` (session 346bded3eb1f) reserves the law record `library/laws/four-variable-pattern-avoidability-index.md` for the write-up. Draws on (read-only): `research/equations-and-constraints/acow3-four-variable-index-3-or-4` (pinned at 94c25d2d: classes, ftree2.c, gensearch.c, runs) and, after it merged during this session, `research/equations-and-constraints/acow3-bacbc-desubstitution` (pinned at 6b3fa78c: desub.py, bf.py, their frozen method and gates).

## Question

The rows abacadbc and abcdadbd reduce to the formula class ab.cacbc; abacbdad, abacdadb, abacdbcb and abcbdcac reduce to aba.bcac (parent `runs/classes.txt`). All six are at "3 or 4": a binary search terminated (lower bound 3) and AB.AC.BA.CA.CB divides each formula (upper bound 4). Is the index 3 (an infinite ternary avoider) or 4 (a finite ternary tree)?

## Inputs and their standing

- The parent reductions (isolated variable, renaming, reversal, fragment order) and the lower bound 3: inherited, independently proved there, no second reader.
- `desub.py` and its soundness argument (acow3-bacbc-desubstitution, LOG "Method"): merged at 3df2f1bf, independently proved (computer-checked) there, no second reader. Used unchanged; only two LEVELS entries are added, by the wrapper `desub_run.py`.
- b4 is the fixed point of 0 -> 01, 1 -> 21, 2 -> 03, 3 -> 23 (named in Ochem and Rosenfeld, arXiv:1706.03233, sec. 3; read again here for its sec. 4, Clark's 3-avoidance basis, which settles nothing for these two formulas: only AB.AC.BA.CA.CB divides them).

## Rules (as applied; see Deviation 1)

R1 (proof, the merged rule R1 of acow3-bacbc-desubstitution). `desub.py` on a candidate level: a finite closure with no surviving terminal state proves that the level word avoids the formula, hence index 3 for the formula's rows.
R2 (gate for each new level, before R1 counts). (a) The same program on the same level must report surviving terminal states for AB.AC.BA.CA.CB, which every infinite ternary word encounters (index 4; literature-stated, used only as a test). (b) A brute-force search of every closure state in a prefix of its level word must find no occurrence (`r3_run.py`, after the merged r3.py; run with a 200-letter prefix and images up to 5 letters, see Deviation 3). (c) The two exact matchers (`fdeep.c` here and the parent's `ftree2.c`) must find no occurrence of the formula in a long prefix of the candidate, all image lengths included.
R3 (search, evidence only). A screened candidate is only a candidate. A deep exhaustive tree with no end decides nothing; a finished tree would decide index 4.
R4. If R1 or R2 fails, the rows stay at "3 or 4" with the evidence recorded.
Budget: about 6 core-hours within the lease (to 14:18Z).

## Runs

1. **The parent's screening program does not run.** The committed `gensearch.c`, compiled against the committed `ftree2.c`, segfaults (exit 139) on every input tried, including the parent's own successful input (`SRCW=b4 gensearch ab.bacbc 5 8 800 1`). It never initialises the PB table that `ftree2.c` gained in a later speed-up, and it never sets `lastv`. So the parent's "no candidate for ab.cacbc (q = 5..8) and aba.bcac (q = 4..7) from b4 within 400 s" is not evidence of absence (`runs/screening.txt`). `gensearch2.c` is the same program with those three lines fixed; it reproduces the parent's ab.bacbc candidate at once.
2. **Screening without b4 (evidence only).** `gensearch2.c` over q-uniform images of b3 (q 3..10), a 7/5+-free 4-letter word and a 5/4+-free 5-letter word found by backtracking (`gensrc.py`; q 2..8 and 2..7) and Thue-Morse (q 4..10): no candidate for either formula (q up to 6 exhausted on most sources, larger q cut at 150 s). Fixed points of ternary morphisms with images of 1 to 5 letters (`fpgen.c`, 14.1 million morphisms): none avoids either formula on 600 letters (`runs/screening.txt`).
3. **Avoider counts (evidence only).** Exhaustive counts of ternary avoiders up to letter renaming, lengths 1..16, agree between `fdeep.c` and `ftree2.c` (`runs/fdeep-gate.txt`). They grow by about 2.0 (ab.cacbc) and 1.86 (aba.bcac) per letter at length 16.
4. **A cheaper exact search, `fdeep.c`.** `ftree2.c` records, for every occurrence of the long fragment, the images of the short fragment's variables: O(n^3) entries, because C may be a single letter. `fdeep.c` stores instead every occurrence of C A C (O(n^2) entries) and answers the short-fragment side by looking up A; for ab.cacbc only the nearest first C needs a test, because a longer A has the shorter one as a suffix. Its header states the invariant and why each step is exact. Gate: identical node counts per depth to 16 for both formulas; the lexicographic runs to depth 300 stop at the same node with the same word (ab.cacbc: node 129,521 in both programs; aba.bcac: node 2393, which matches the parent's logged run of ftree2.c; the re-run of ftree2.c here was cut at 900 s on a loaded machine) (`runs/fdeep-gate.txt`). Cross-check in WORD mode: 420 words (random and mutated avoiders), the same avoiding prefix length in both programs, 0 mismatches (`runs/xcheck.txt`).
5. **Deep trees (evidence only).** With `fdeep.c`, the lexicographic tree of aba.bcac reaches its depth cap of 8000 letters after only 71,646 nodes (`runs/trees.txt`). The tree of ab.cacbc reached 1139 letters (2.2 million nodes) and was stopped once R1 had settled it.
6. **Candidates from b4.** `ngensearch.c` (as `gensearch2.c`, with the matcher of `fdeep.c` and optional non-uniform images) found, within seconds, 5-uniform images of b4 avoiding ab.cacbc on 800 letters and 4- to 8-uniform images avoiding aba.bcac (`runs/screening.txt`). Chosen: h_c = 0 -> 00110, 1 -> 02102, 2 -> 01220, 3 -> 22112 for ab.cacbc and h_a = 0 -> 0011, 1 -> 0022, 2 -> 0121, 3 -> 0212 for aba.bcac (the first found at the smallest q).
7. **R2(c) passed.** `fdeep.c`: h_c(b4) avoids ab.cacbc on 3000 and 5000 letters; h_a(b4) avoids aba.bcac on 4000 and 8000 letters. `ftree2.c`: h_c(b4) avoids ab.cacbc on 800 letters and h_a(b4) avoids aba.bcac on 300; longer runs of `ftree2.c` did not finish within their time limits (`runs/confirm.txt`).
8. **R1: both proved.** `desub_run.py hb4a aba.bcac`: synchronisation length 3 at level h_a(b4) (q = 4, L = 7), closure of 7508 states and 15,968 edges, no surviving terminal state, 17 s. `desub_run.py hb4c ab.cacbc`: synchronisation length 4 at level h_c(b4) (q = 5, L = 9), closure of 5612 states and 9948 edges, no surviving terminal state, 29 s (`runs/desub.txt`; closures in `runs/closure-hb4a-aba.bcac.txt` and `runs/closure-hb4c-ab.cacbc.txt`).
9. **R2(a) passed.** On both levels `desub.py` reports surviving terminal states for AB.AC.BA.CA.CB (closures of 309,698 and 309,879 states), and brute force confirms an occurrence (a = b = c = 0; 00 is a factor) (`runs/gate-bmt.txt`). The test is weak in the same way as the merged gate: the occurrence has one-letter images.
Added cross-check (evidence only): with every image forced long at the start state (`--long`), the program and a brute-force search with every image of at least L letters agree on both levels: AA is proved avoided and has no long occurrence; ABA gives a surviving terminal state and has long occurrences (for example a = 0121002, b = 200110212 in h_a(b4)), so the pull-back branch is exercised on these levels (`runs/longtest.txt`).
10. **R2(b) passed.** Brute force finds none of the 7508 and 5612 closure states in a 200-letter prefix of its level word, images of 1 to 5 letters (`runs/r3.txt`).

## Deviations

1. The rules above were not written down before the runs. Runs 1-7 are screening and search, evidence only under any rule. The R1 runs (run 8) were made as soon as `desub.py` appeared on master, before the R2 gate for the new levels; R1 itself is the merged, frozen rule of acow3-bacbc-desubstitution, applied unchanged to new inputs, and the verdict is recorded only because the R2 gates, run afterwards, passed.
2. `fdeep.c` was gated with a build that capped its tables at a fixed size; the final file sizes the tables by option (TBITS, EBITS) and stops with an error if one is half full. The gate was re-run with the final file (`runs/fdeep-gate.txt`). Two deep runs stopped on that error and were re-run with larger tables; nothing else changed.

3. The brute-force sanity check R2(b) was first run with the merged setting (300 letters, images up to 8); it had not finished after about 35 minutes and was stopped. It was re-run with 200 letters and images up to 5, which finished. The weaker setting is what was checked.

## Verdicts (final.tsv)

h_c(b4) avoids ab.cacbc and h_a(b4) avoids aba.bcac. So abacadbc and abcdadbd (ab.cacbc), and abacbdad, abacdadb, abacdbcb and abcbdcac (aba.bcac), have avoidability index exactly 3. Standing: independently-proved by the computer-checked desubstitution of acow3-bacbc-desubstitution, gated here on the new levels; lower bound and reductions inherited; no second reader. Length 8 then has 803 rows of index 3 and 6 of index 3 or 4 (the classes ab.bcbac and ab.cbcac, which the live investigation acow3-bcbac-cbcac-trees is searching).

## Handoff

- A second reader of `desub.py` (shared with acow3-bacbc-desubstitution) and of `fdeep.c`.
- ab.bcbac and ab.cbcac: their trees are bushy rather than deep, which suggests index 4; if that investigation stops without a finite tree, `ngensearch.c` with b4 and `desub_run.py` are the quick test for the other side.
