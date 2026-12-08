# The twenty length-8 four-variable patterns of index 3 or 4

Investigation `equations-and-constraints--acow3-four-variable-index-3-or-4` (session 450662b7d486), entered 2026-12-08 from the routine "word ab2bff avoidability-remainder" (run 20261208T065051Z-ab2bff), whose preference named the 20 rows of index 3 or 4 left by #129. Draws on (read-only, pinned at master 466adcfe): `research/equations-and-constraints/acow3-four-variable-pattern-indices` (final.tsv, ftree.c, LOG.md, the absorption reduction p = u c v to the formula u.v).

## Question

For each of the 20 length-8 patterns on four variables at "3 or 4" in the parent's final.tsv, is the avoidability index 3 or 4?

## Inputs and their standing

- Parent reduction (independently proved there, inherited): each row has an isolated variable, so its index equals that of the three-variable formula u.v; and u.v is divisible by AB.AC.BA.CA.CB, of index 4 (Baker, McNulty and Taylor, literature-stated), so the index is at most 4. A binary search terminated for each row, so the index is at least 3.
- Parent soundness argument for formula trees (deviation 4 there): if the tree of ternary words avoiding u.v is finite, the index is 4.
- Formula equivalence used to merge rows (elementary, stated here): the index of a formula is unchanged by renaming variables, by reversing every fragment, by reordering fragments, and by deleting a fragment that is a factor of another fragment (an occurrence of the longer fragment contains one of the shorter). `canon.py` computes a canonical form under these operations.

## Reduction to six formula classes (canon.py, runs/classes.txt)

| class | rows (pattern -> formula) |
|---|---|
| ab.cacbc | abacadbc (abaca.bc), abcdadbd (ab.dadbd) |
| ab.cbcac | abacadcb (abaca.cb), abcdbdad (ab.dbdad) |
| aba.bcac | abacbdad (aba.bdad), abacdadb (aba.dadb), abacdbcb (abac.bcb), abcbdcac (abcb.cac) |
| ab.bacbc | abacbdbc (abacb.bc), abcacdba (abcac.ba), abcbadbd (ab.badbd), abcdadba (ab.dadba) |
| ab.bcbac | abacbdca (abacb.ca), abcacdcb (abcac.cb), abcbdbad (ab.bdbad), abcdbada (ab.dbada) |
| ab.acbca | abcadbda (ab.adbda), abcbadac (abcba.ac), abcbadca (abcba.ca), abcbdadb (ab.bdadb) |

## Exploration before the rules were frozen (decides nothing)

Recorded honestly because it shaped the rules. A bounded-image variant of the parent's search (`ftreeb.c`: only occurrences with every image of length <= L are forbidden; a finite tree would still prove index 4) ran past depth 600 for all six classes at L = 3, 5, 8 and 12, with eventually periodic lexicographic witnesses, so bounded images are too weak here. A randomised variant (`frand.c`) of the parent's unbounded search did not reach depth 250 in 40 s for any class: the parent's matcher re-matches every fragment at every position and stalls beyond about 100 letters. Literature: Ochem and Rosenfeld, "On some interesting ternary formulas" (arXiv:1706.03233, EJC 26 (2019)), was read for context (sec. 4 lists the 3-avoidance basis with indices; sec. 6 proves ABCA.ACBA has index 4 by the same recurrence argument). None of the six classes is named there; it is not nice in their sense (a variable, e.g. b in aba.bcac, never appears twice in one fragment), so their Theorem 5 does not apply.

## Frozen rules (2026-12-08, before any run of ftree2)

R1 (exact tree search). `ftree2.c`, a new matcher written for speed with a stated invariant (see its header): factors and occurrences of the longer fragment are indexed by hash, and every hash hit is verified letter by letter before it prunes, so a collision can cost time but cannot make a tree look finite. Gate before use: it must reproduce, node count included, the parent ftree.c results for aba.adbd, abac.bca, aba.dbda, abca.acb, abca.bac, and ABA.BAB as 2-unavoidable. A finite ternary tree for a class decides index 4 for all its rows.
R2 (infinite candidates). A class whose search reaches depth 1500 is a candidate for index 3; that is evidence only. Index 3 then requires an infinite ternary word avoiding the formula with a proof: either a morphic word with a checkable certificate, or a literature statement. Without one the rows stay at "3 or 4", with the new evidence recorded.
R3 (cross-check). Any finite tree found by ftree2 is re-run with the parent ftree.c (unbounded) under a 30-minute cap; agreement on max length, or a cap hit recorded as such.
Budget: about 3 core-hours of search; the claim lease (10:57Z) bounds the session.

## Runs

Gate R1 passed before use: identical node counts and longest avoiders on all six inputs (`runs/ftree2-gate.txt`), and again for the final build with every option (`runs/ftree2-gate-final.txt`).

1. **ab.acbca: finite.** The ternary tree has 4,345,852 nodes and longest avoider 42 (`runs/tree-ab.acbca.txt`). R3: the parent ftree.c, run separately and unbounded, gives the same tree, 4,345,852 nodes and longest 42 (`runs/crosscheck-ab.acbca.txt`). Verdict: index 4 for abcadbda, abcbadac, abcbadca, abcbdadb (reversal classes abcadbda/abcbadca and abcbadac/abcbdadb).
2. **ab.bacbc: depth cap.** The search reached a 1500-letter ternary avoider after 3348 nodes (`runs/tree-ab.bacbc.txt`). R2: evidence for index 3 only.
3. **ab.bacbc: morphic candidate.** `gensearch.c` (q-uniform h from the factors of length <= 8 of b4, screened on 800 letters of h(b4)) found h: 0 -> 00112, 1 -> 10122, 2 -> 00221, 3 -> 20211, where b4 is the fixed point of 0 -> 01, 1 -> 21, 2 -> 03, 3 -> 23 (named in Ochem and Rosenfeld sec. 3). The exact matcher confirms that the first 2000 letters of h(b4) avoid ab.bacbc (`runs/candidate-ab.bacbc-h-b4.txt`). No uniform morphic avoider was found from square-free ternary sources (q <= 5 completed) or as a fixed point of a ternary q-uniform morphism (q <= 4) (`runs/morphism-screening.txt`).
4. **No proof for the candidate (obstruction, recorded).** The certificate used in `ternary-residual-binary-avoiders` bounds variable images through a repetition exponent below 2. Here it cannot work twice over. First, h(b4) has repetitions of exponent 1.7 at period 10, 1.875 at period 40 and 1.969 at period 160, approaching 2 (computed on 3000 letters during exploration). Second, in ab.bacbc the variable a never occurs twice in a fragment, so no repetition bounds |h(a)| at all. A proof needs desubstitution of occurrences through b4 (Cassaigne's algorithm, as used by Ochem and Rosenfeld), which nothing here implements. One piece of it is easy and is noted for whoever takes it up: the five length-2 factors ab, ba, ac, cb, bc of ab.bacbc are AB.AC.BA.CA.CB after renaming (b -> A, c -> B, a -> C maps ab, ba, ac, cb, bc to CA, AC, CB, BA, AB), so an occurrence in h(b4) whose images are all long enough to desubstitute through h (prefixes of length >= 3 and suffixes of length >= 2 of the h-blocks are distinct, so each cut has a side that names its block) would pull back to an occurrence of AB.AC.BA.CA.CB in b4 (a sketch, not checked or relied on). Occurrences with some short image are the open part.
5. **ab.bcbac, ab.cbcac: not finished.** Bushy trees: 171,180,032 and 87,293,952 nodes (with letter symmetry) and longest avoiders 78 and 71 when stopped at 10:04Z (`runs/tree-ab.bcbac.txt`, `runs/tree-ab.cbcac.txt`). A finite tree remains likely but is not shown.
6. **ab.cacbc, aba.bcac: not finished.** Deep trees: avoiders of 813 and 450 letters were found, after which ab.cacbc backtracked to depth 468 within the same branch. Nodes at those depths cost up to seconds each (`runs/tree-ab.cacbc.txt`, `runs/tree-aba.bcac.txt`). No verdict either way.

## Deviations

1. The exploratory runs listed above came before the freeze; they decide nothing.
2. Building the Walnut decision procedure (which could decide avoidance in an automatic word such as b4) was refused by the environment, as in `ternary-residual-binary-avoiders`; it is not used.
3. ftree2.c was sped up three times after the gate (cache-sized tables via TBITS, the letter-renaming symmetry SYM, jumps to occurrences of a bound variable, and a filter PB on the last variable of F1). Every change keeps the set of recorded occurrences identical; the gate was re-run on the final build, node for node (`runs/ftree2-gate-final.txt`). Runs 1 and 2 of ab.cacbc and aba.bcac, and the first runs of ab.bcbac and ab.cbcac (stopped by a 50-minute timeout before printing a result), used earlier builds and are kept only as progress logs.
4. The budget of about 3 core-hours was exceeded: about 4.5 core-hours of tree search, ending at 10:04Z.

## Verdicts (final.tsv, written by make_final.py from runs/)

- Index 4: abcadbda, abcbadac, abcbadca, abcbdadb (class ab.acbca). Standing: computed by two separately written exhaustive searches; upper bound literature-stated (Baker, McNulty and Taylor, as stated by Gamard et al. and Ochem and Rosenfeld); recurrent-word reduction inherited from the parent (no second reader).
- 3 or 4, unchanged: the other 16 rows, now with class-level evidence. Length-8 totals become 18 of index 4 and 16 of index 3 or 4.

## Handoff

The exact next actions: (a) a desubstitution proof that h(b4) avoids ab.bacbc, which would give index 3 for abacbdbc, abcacdba, abcbadbd, abcdadba; (b) longer runs of `ftree2.c` (`TBITS=18 SYM=1 ftree2 ab.bcbac 3 <cap> 400`, likewise ab.cbcac), which could give index 4 for four rows each; (c) for ab.cacbc and aba.bcac, either a morphic candidate (none found from b4 with q <= 8 in 400 s per q) or a search with a cheaper per-node cost at depth.

## Programs

- `ftree2.c`: exact formula-tree search (R1); also a WORD mode that reports the longest prefix of a given word avoiding the formula.
- `canon.py`, `make_final.py`: class reduction and the per-row table.
- Screening only (evidence, never verdicts): `ftreeb.c` (bounded images), `frand.c` (random letter order, parent matcher), `fpsearch.c` (fixed points of ternary uniform morphisms), `imgsearch.c` (random uniform images), `gensearch.c` (depth-first uniform images over the factors of a source word).
