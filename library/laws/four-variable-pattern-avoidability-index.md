+++
id = "law.four-variable-pattern-avoidability-index"
kind = "law"
notation = "Patterns are words over variables a, b, c, d in normal form (renamed by first occurrence); an instance of p is h(p) for a non-erasing morphism h; mu(p) is the avoidability index (least k with an infinite k-letter word containing no instance of p; infinity if none). q | p: p has a factor h(q). A variable is isolated if it occurs once; p is doubled if it has no isolated variable. A formula u.v is encountered by w if h(u) and h(v) are both factors of w for one non-erasing h."
standing = "per row of research/equations-and-constraints/acow3-four-variable-pattern-indices/final.tsv, with the 20 rows of index 3 or 4 there superseded by research/equations-and-constraints/acow3-four-variable-index-3-or-4/final.tsv, and its four ab.bacbc rows by research/equations-and-constraints/acow3-bacbc-desubstitution/final.tsv: source-stated (Theorem 3.2.1, Theorem 3.3.3); independently-proved (absorption, Thue upper bounds); computational (exhaustive binary searches, exact when they terminate); literature-stated (lambda(AB.AC.BA.CA.CB) = 4 and the 3-avoidance basis, via Gamard-Ochem-Richomme-Seebold; Domenech-Ochem 2023 for square-free doubled patterns); independently-proved by a computer-checked desubstitution (index 3 for the ab.bacbc rows); rows decided by divisibility inherit the divisor's standing; no second reader"
statement = "(i) Every pattern on exactly four variables of length at most 7 has a decided index: 90 unavoidable, 79 of index 2, 257 of index 3. (ii) Eighteen patterns of length 8 have index exactly 4, in nine reversal classes: abacadbd/abacdcbc, abacdbca/abcdbaca, abacdbda/abcbdaca, abcadacb/abcdcbac, abcadbac/abcdbacb, abcadcba/abcdacba, abcbdbac/abcdcacb, abcadbda/abcbadca, abcbadac/abcbdadb. (iii) Of the 1701 length-8 normal forms, 89 are unavoidable, 732 have index 2, 797 index 3, 18 index 4, 12 index 3 or 4, and 53 index 2 or 3. (iv) abacbdbc, abcacdba, abcbadbd and abcdadba have index exactly 3: the ternary word h(b4), with b4 the fixed point of 0->01, 1->21, 2->03, 3->23 and h = 0->00112, 1->10122, 2->00221, 3->20211, avoids their formula ab.bacbc. (v) The 12 rows of index 3 or 4 fall into four formula classes (ab.bcbac, ab.cbcac, ab.cacbc, aba.bcac)."
hypotheses = ["finite alphabets; non-erasing morphisms; patterns up to renaming; mu invariant under reversal", "per-row standings and bases in final.tsv; exhaustive searches are exact only when they terminate (a wall or node limit is recorded as unknown)"]
sources = [
  "acow; acow-ms; manuscript p. 108; ch. 3, sec. 3.3.1; avoidability index, monotone under divisibility",
  "acow; acow-ms; manuscript p. 102; ch. 3, Theorem 3.2.1 (unavoidable iff Zimin-reducible iff divides a Zimin word)",
  "acow; acow-ms; manuscript pp. 110-111; ch. 3, Theorem 3.3.3 (binary patterns: 7 unavoidable, 22 of index 3, all others index 2)",
  "G. Gamard, P. Ochem, G. Richomme, P. Seebold, Avoidability of circular formulas, arXiv:1610.04439v1 (2016), sha256 f59fca2fa80cb10cbd5de37ae2e7d4595c57f379a8040a6249dae1e1b10f2d3e; sec. 1 (text extracted with pdftotext): Clark's 3-avoidance basis AA, ABA.BAB, ABCA.BCAB.CABC, ABCBA.CBABC, ABCA.CABC.BCB, ABCA.BCAB.CBC, AB.AC.BA.CA.CB; every formula in it has index at most 4 (Clark 2001); lambda(AB.AC.BA.CA.CB) = 4 (Baker, McNulty and Taylor 1989)",
  "P. Ochem and M. Rosenfeld, On some interesting ternary formulas, arXiv:1706.03233 (EJC 26 (2019)), sha256 97fc37048218f32e806f1fee4f90379585620de38daac9c1e165be8ece109c4f; sec. 3: b4, the fixed point of 0->01, 1->21, 2->03, 3->23, and two letter exchanges of it essentially avoid AB.AC.BA.CA.CB (citing Baker, McNulty and Taylor); sec. 4: nice formulas on at most 3 variables are 3-avoidable; sec. 6: ABCA.ACBA has index 4, by the same recurrent-word reduction",
  "A. Domenech and P. Ochem, Doubled patterns with reversal and square-free doubled patterns, Electronic Journal of Combinatorics 30(1) (2023) P1.50; abstract as read on the journal page 2026-12-08: square-free doubled patterns on at most four variables are 2-avoidable",
]
dependencies = ["library/laws/ternary-pattern-avoidability-index.md", "library/laws/ternary-pattern-residual-indices.md", "library/laws/binary-pattern-avoidability.md", "library/laws/avoidability-index-bounds.md"]
evidence = ["research/equations-and-constraints/acow3-four-variable-pattern-indices/LOG.md", "research/equations-and-constraints/acow3-four-variable-pattern-indices/final.tsv", "research/equations-and-constraints/acow3-four-variable-pattern-indices/findings.tsv", "research/equations-and-constraints/acow3-four-variable-pattern-indices/runs/", "research/equations-and-constraints/acow3-four-variable-pattern-indices/classify4.py", "research/equations-and-constraints/acow3-four-variable-pattern-indices/phase8.py", "research/equations-and-constraints/acow3-four-variable-pattern-indices/crosscheck.py", "research/equations-and-constraints/acow3-four-variable-pattern-indices/merge.py", "research/equations-and-constraints/acow3-four-variable-pattern-indices/formula_tree.py", "research/equations-and-constraints/acow3-four-variable-pattern-indices/ftree.c", "research/equations-and-constraints/acow3-four-variable-pattern-indices/basis_div.py", "research/equations-and-constraints/acow3-four-variable-index-3-or-4/LOG.md", "research/equations-and-constraints/acow3-four-variable-index-3-or-4/final.tsv", "research/equations-and-constraints/acow3-four-variable-index-3-or-4/findings.tsv", "research/equations-and-constraints/acow3-four-variable-index-3-or-4/ftree2.c", "research/equations-and-constraints/acow3-four-variable-index-3-or-4/canon.py", "research/equations-and-constraints/acow3-four-variable-index-3-or-4/runs/", "research/equations-and-constraints/acow3-bacbc-desubstitution/LOG.md", "research/equations-and-constraints/acow3-bacbc-desubstitution/final.tsv", "research/equations-and-constraints/acow3-bacbc-desubstitution/findings.tsv", "research/equations-and-constraints/acow3-bacbc-desubstitution/desub.py", "research/equations-and-constraints/acow3-bacbc-desubstitution/runs/"]
relates = "extends law.ternary-pattern-avoidability-index and law.ternary-pattern-residual-indices from three to four variables; no earlier verdict is changed"
+++

# Avoidability index of patterns on four variables (acow ch. 3, beyond sec. 3.3)

Manuscript pages of `acow-ms`; printed locators unknown. The chapter classifies binary patterns (Theorem 3.3.3), and the two ternary records place every pattern on three variables up to length 7, none of index above 3. This record does the same for four variables up to length 8. The main finding is that index 4 already occurs at length 8, for example in abacadbd.

## How each row is decided

Lengths are processed in increasing order, so shorter four-variable rows are available as divisors for longer ones.

1. **Unavoidable.** Zimin reduction (Theorem 3.2.1), cross-checked against divisibility into Z_4 = abacabadabacaba. They agree on all 2127 rows.
2. **Absorption.** If a variable c occurs once in p = u c v and v is a factor of u (or u of v), then mu(p) = mu(u) (resp. mu(v)), proved in [law.ternary-pattern-avoidability-index](ternary-pattern-avoidability-index.md). This settles 1390 rows, most of them at length 8, from rows already decided.
3. **Divisibility.** mu(p) <= mu(q) for any decided q dividing p. A three-variable divisor of a length-8 pattern on four variables has length at most 7, so the ternary table is complete for this purpose.
4. **Lower bound by search.** An exhaustive search of binary words avoiding p that terminates proves mu(p) >= 3. The node cap was 2*10^6, the depth cap 400, and the wall limit 300 s.
5. **Upper bound 3.** p contains a square XX, so a square-free ternary word (Thue) avoids it.

## Results

| length | normal forms | inf | 2 | 3 | 4 | 2 or 3 | 3 or 4 |
|---|---|---|---|---|---|---|---|
| 4 | 1 | 1 | | | | | |
| 5 | 10 | 6 | | 4 | | | |
| 6 | 65 | 22 | 4 | 39 | | | |
| 7 | 350 | 61 | 75 | 214 | | | |
| 8 | 1701 | 89 | 732 | 797 | 18 | 53 | 12 |
| total | 2127 | 179 | 811 | 1054 | 18 | 53 | 12 |

The unavoidable counts 1, 6, 22, 61 and 89 are the Zimin-reducible normal forms on exactly four variables.

**Lengths up to 7 are complete.** Every one of the 426 rows has an exact index, and only 41 needed a search. Each search terminated, and each of those rows contains a square.

**Length 8: 17 doubled square-free patterns have index 2.** They have no isolated variable and no square, and no decided divisor bounds them. Domenech and Ochem (2023) prove that square-free doubled patterns on at most four variables are 2-avoidable. The binary searches for these rows all ran to the wall limit, which is consistent with that.

**Length 8: 53 rows of index 2 or 3.** Each contains a square, so the index is at most 3. The binary search hit its wall limit, so the lower bound 3 is not shown, and no index-2 divisor was found.

**Length 8: index 4 in 14 rows, and 3 or 4 in 20 more.** Thirty-four rows share one profile: square-free, exactly one isolated variable, a finite binary avoider tree (longest avoiders 25 to 39 letters), and no decided divisor of index at most 3. Take abacadbd = aba c adbd.

- *Lower bound 3.* The binary tree is finite, as shown by exhaustive search.
- *Reduction to a formula.* By the general form of absorption, mu(u c v) is the index of the formula u.v. For abacadbd that formula is aba.adbd.
- *Upper bound 4.* aba.adbd is divisible by AB.AC.BA.CA.CB: map A to b, B to d and C to a, which gives bd, ba, db, ab and ad. That formula has index 4 (Baker, McNulty and Taylor). For all 34 rows it is the only formula of Clark's 3-avoidance basis dividing u.v (`basis_div.py`). This fits: a divisor of index at most 3 would contradict index 4.
- *Lower bound 4.* Every ternary word avoiding aba.adbd has at most 32 letters. Two separately written exhaustive searches agree (`ftree.c`, `formula_tree.py`). Suppose an infinite ternary word avoided abacadbd. Its orbit closure would contain a uniformly recurrent word avoiding it. By the absorption argument, that word avoids aba.adbd, so it has arbitrarily long prefixes avoiding aba.adbd, a contradiction.

So mu(abacadbd) = 4. The same holds for 13 other rows, with longest ternary formula avoiders of 21 to 32 letters. For the remaining 20 rows the ternary formula search did not finish within its limits in the first investigation.

**The 20 rows reduce to six formulas.** The index of a formula does not change under renaming variables, reversing every fragment, reordering fragments, or deleting a fragment that is a factor of another. Under these operations the 20 formulas u.v fall into six classes (`canon.py`): ab.cacbc, ab.cbcac, aba.bcac, ab.bacbc, ab.bcbac and ab.acbca, with two to four rows each.

**ab.acbca: index 4 for four more rows.** Every ternary word avoiding ab.acbca has at most 42 letters. The faster search `ftree2.c` and the original `ftree.c` give the same tree, 4,345,852 nodes, run separately. So abcadbda, abcbadac, abcbadca and abcbdadb have index 4, by the argument above. They form two reversal classes, abcadbda/abcbadca and abcbadac/abcbdadb. That brings the length-8 rows of index 4 to 18 in nine reversal classes.

**ab.bacbc: index 3 for four rows.** An exact search reaches a ternary avoider of 1500 letters for ab.bacbc, and a 5-uniform image of b4 avoids it on 2000 letters. Here b4 is the fixed point of 0 -> 01, 1 -> 21, 2 -> 03, 3 -> 23 and the image is taken under h: 0 -> 00112, 1 -> 10122, 2 -> 00221, 3 -> 20211. The usual certificate, which bounds variable images through repetition exponents below 2, cannot prove that h(b4) avoids the formula: b4 has repetitions of exponent close to 2, and the variable a is never repeated inside a fragment. A desubstitution argument does (`desub.py` of acow3-bacbc-desubstitution). Any factor of h(b4) of 5 or more letters occurs at one position mod 5 only, and every factor of b4 occurs at one parity. So a variable image of at least 9 letters in h(b4), or 3 in b4, is a fixed partial block, a run of whole blocks and a fixed partial block, the same at every occurrence. The program enumerates the short images as constants and pulls the long ones back through h, then through the b4 morphism, recording each resulting formula with constants. The set of such formulas closes after 4242, and every branch that leaves no variable fails a factor test on the exact factor sets. Every pull-back strictly shortens the images, so an occurrence of minimal total length cannot exist, and h(b4) avoids ab.bacbc. Hence abacbdbc, abcacdba, abcbadbd and abcdadba have index exactly 3. The program was gated on Thue-Morse (it proves AAA and ABABA avoided and finds AA and ABA.BAB) and agrees with brute force on every test formula, including occurrences whose images all have 9 to 19 letters. It also proves that b4 avoids AB.AC.BA.CA.CB, as Ochem and Rosenfeld state.

**The other four classes stay at 3 or 4.** The other four trees did not finish. ab.bcbac and ab.cbcac are bushy: 171 million and 87 million nodes, with longest avoiders of 78 and 71 letters, so far. ab.cacbc and aba.bcac are deep: avoiders of 813 and 450 letters were found, but nodes at that depth were too slow to exhaust (`runs/tree-*.txt` of the investigation).

The shortest pattern of index 4 in this table has 8 letters on 4 variables. The well-known index-4 pattern of Baker, McNulty and Taylor, abvacwbaxbcyacbzca, has 18 letters on 9 variables. Here the five fragments of AB.AC.BA.CA.CB are packed into the two fragments of u.v, with one isolated variable as separator. The sources read here do not say whether this was known. No novelty is claimed.

A ternary search of the pattern itself, in random letter order, reaches 100 letters avoiding abacadbd. This is evidence only, and it does not conflict with the result: finite words can avoid a pattern for much longer than any word can avoid the associated formula, because h(v) may occur only before h(u).

## Consistency

No row was found 2-unavoidable by search while also having an index-2 bound. Such a conflict would have stopped the run. A separately written backtracking search, based on backreference regular expressions, re-checked binary searches: a seeded sample of terminated searches, then the finite-tree rows. For lengths 4 to 7 the check is complete: 39 searches and 200 divisibilities, with no disagreement (`runs/crosscheck-r4.txt`). For length 8 the slower regex search was stopped at the custody deadline after 32 of 94 planned re-searches. All 32 agree, and the length-8 divisibility re-check was not reached (`runs/crosscheck-r8.txt`). The formula-tree program reproduces the known values on its sanity inputs: AA and ABA.BAB are 2-unavoidable, and AB.AC.BA.CA.CB is 3-unavoidable with longest avoider 7.

## Open here

- The 12 rows of index 3 or 4, in four formula classes (research/equations-and-constraints/acow3-four-variable-index-3-or-4/final.tsv). Longer exhaustive runs of `ftree2.c` could still give index 4; a uniform morphic candidate found by screening would give index 3 once `desub.py` closes on it.
- A second reader of the desubstitution soundness argument and of `desub.py`.
- A second reader of the formula-tree soundness argument, and of the two search programs.
- The 53 rows of index 2 or 3. These need longer binary searches or binary morphic avoiders.
