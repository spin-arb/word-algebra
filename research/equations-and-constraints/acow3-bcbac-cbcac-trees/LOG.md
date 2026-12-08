# Finishing the ternary trees of ab.bcbac and ab.cbcac

Investigation `equations-and-constraints--acow3-bcbac-cbcac-trees` (session 294f9afbb449), entered 2026-12-08 10:25Z from the routine run 20261208T101643Z-049552, whose preference named handoff (b) of #135. Draws on (read-only, pinned at master 94c25d2): `research/equations-and-constraints/acow3-four-variable-index-3-or-4` (ftree2.c, its gate, the class reduction and final.tsv).

## Question

Are the ternary avoider trees of the formulas ab.bcbac and ab.cbcac finite? Each class holds four length-8 four-variable rows (ab.bcbac: abacbdca, abcacdcb, abcbdbad, abcdbada; ab.cbcac: abacadcb, abcdbdad), and a finite tree gives index 4 for its rows by the parent's argument. #135 stopped both single-core runs at 171,180,032 and 87,293,952 nodes (longest avoiders 78 and 71).

## Inputs and their standing

Inherited unchanged from #135 and its parent #129: the reduction of each row to its formula class (canon.py), the soundness of the formula-tree argument (finite ternary tree implies index 4; recurrent-word reduction, no second reader), and the gated matcher ftree2.c.

## Frozen rules (10:35Z, before any run on ab.bcbac or ab.cbcac)

R1 (exact search, split for parallelism). `ftree3.c` is ftree2.c with three driver modes added and the matcher unchanged: SPLIT=d prints every surviving word of depth d instead of descending; PREFIX=w runs the identical DFS below w. Tree nodes = nodes above depth d + sum of subtree counts; longest avoider = max over the parts. `splitrun.sh` runs the subtrees on 4 cores; `tally.py` combines them and reports `terminated` only if every prefix's subtree terminated. Gate (passed before use, `runs/gate-split-ab.acbca.txt`): the split at depth 12 of ab.acbca under SYM=1 gives 9,982 prefixes and exactly 2,172,928 nodes, longest 42, the same witness as ftree2's SYM=1 run recorded in #135.
R2 (verdict). A terminated split for a class gives index 4 for its rows, with the parent standing. A run stopped by the budget is unknown, with its progress recorded.
R3 (independent check of a finite tree). The longest avoider is re-checked by an independent brute-force checker (`check.py`, written here, direct definition: every non-erasing assignment of the three variables) to avoid the formula, and each of its three one-letter extensions, and the one-letter extensions of the longest avoiders of 200 randomly drawn subtrees (each is a leaf of the tree), to encounter it.
R4 (estimates). Knuth random-path estimates (EST mode) only size the budget; they decide nothing.
Budget: 4 cores until 13:45Z (about 12 core-hours); the lease ends 14:25Z.
