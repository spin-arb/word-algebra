# Avoidability index of patterns on four variables up to length 8 (acow ch. 3, beyond sec. 3.3)

Investigation `equations-and-constraints--acow3-four-variable-pattern-indices` (session 47e461d35255), entered 2026-12-08 from the swarm run 20261208T051135Z-882e57 routine "take one with preference for equations and constraints (for example avoidability questions beyond the now-settled ternary residual patterns)". Draws on (read-only, pinned at master 6d52b363): `research/equations-and-constraints/zimin-avoidability` (zimin.py reduction), `research/equations-and-constraints/acow3-ternary-pattern-indices` (final.tsv, avoid.c), `research/equations-and-constraints/ternary-residual-binary-avoiders` (the seven residual rows have index 2). Coverage note: acow-3 already reads 71% on the surface; this investigation reads no new pages and extends the chapter's classification computationally, as the launch preference directed.

## Question

For every pattern on exactly four variables of length 4 to 8 (normal forms; S(4,4)+...+S(8,4) = 1+10+65+350+1701 = 2127), what is its avoidability index mu in {2, 3, >=4, infinity}?

Literature status (searched 2026-12-08, one standard web search, not exhaustive): Clark (2001 thesis) found formulas on four or more variables of index 5, all long; every avoidable pattern on at most three variables has index at most 4 (in fact 2 or 3 for patterns). No published classification of short four-variable patterns was found. Absence of a hit is not proof of novelty.

## Inputs and their standing

- mu monotone under divisibility (acow-ms p. 108): q | p implies mu(p) <= mu(q). Source-stated.
- Theorem 3.2.1 (p. 102): unavoidable iff Zimin-reducible iff divides Z_n. Source-stated.
- Binary patterns (Theorem 3.3.3, pp. 110-111): 7 unavoidable, 22 of index 3, all others 2. Source-stated.
- Ternary table `final.tsv` (per-row standings) and the residual law: the 7 rows "2 or 3" have index 2.
- Thue: an infinite square-free ternary word exists, so any pattern containing a square XX (X a nonempty pattern word) has mu <= 3.
- Absorption law (law.ternary-pattern-avoidability-index, independently proved there): c isolated in p = u c v with v a factor of u (or u a factor of v) gives mu(p) = mu(u) (resp. mu(v)).

## Frozen rules (written before any computation)

R1 (unavoidable). p is unavoidable iff zimin.reducible(p); cross-check by divisibility into Z_4 = abacabadabacaba. A disagreement stops the run and is recorded.

R2 (upper bounds by divisibility). Processing lengths in increasing order, mu(p) <= min mu(q) over decided q dividing p, where q ranges over binary patterns (Theorem 3.3.3), ternary rows of final.tsv (residual seven taken as 2), and four-variable patterns of smaller length already decided with an exact index. Only divisors with fewer than |p| letters or fewer variables are needed: a three-variable divisor of p has length at most 7 (a length-8 image would be a letter-to-letter renaming of p, which has four variables), so the tables are complete for this family. Also: p contains a square gives mu <= 3; absorption gives mu(p) = mu(u).

R3 (lower bounds by exhaustive search). For irreducible p without an index-2 bound: binary exhaustive search with avoid.c (cap 2*10^6 nodes, depth 400). Termination proves mu >= 3. If it terminates and no upper bound 3 exists, ternary search (cap 10^7, depth 400); termination proves mu >= 4. Cap hit means `unknown` for that bound, never a verdict.

R4 (verdict). Exact index when lower and upper bounds meet: 2 if an index-2 upper bound exists (lower bound 2 is automatic for an avoidable pattern on >= 2 letters... every pattern is 1-unavoidable once it has length >= 1, since a^omega contains h(p) with every variable mapped to a); 3 when the binary search terminated and an upper bound 3 exists; otherwise a residual row with its known bounds. Any conflict (a terminated binary search with an index-2 divisor) stops the run.

R5 (cross-check). An independently written Python matcher re-runs the binary search on a fixed random sample of 60 rows with terminating searches (seed 882) plus every residual row, and re-checks 200 claimed divisibilities with a separate matcher. Disagreement is recorded as a finding, not repaired.

R6 (residuals). If any irreducible row remains without an exact index, try (a) a morphic binary candidate checked on a 2000-letter prefix (evidence only), and (b) within the remaining budget, Ochem's synchronising-morphism certificate using the existing cert.c of `ternary-residual-binary-avoiders`. Otherwise leave the row at its proven bounds.

Budget: 60 minutes of compute and the 07:11Z custody deadline for the run; whatever is not settled by then is recorded with its bounds.

## Deviations (recorded as they happened)

1. **Absorption applied as an equality before searching.** R2 says absorption gives mu(p) = mu(u), but the first pass of classify4.py used it only as an upper bound, so abccabd (absorbed into abccab, index 3) came out as a residual after its binary search hit the 300 s limit. The partial first pass is kept as `runs/r4-first-pass-partial.tsv`. classify4.py was changed to apply R2 as frozen and rerun from scratch (`runs/r4.tsv`, lengths 4 to 7). No verdict of the first pass is contradicted.
2. **Length 8 run separately.** In the full run each length's searches complete before any row is written, and 420 searches at length 8 would have overrun the custody deadline. `phase8.py` applies the same definitions (imported from classify4.py) and writes each search as it completes. It runs one search per reversal class (223) and has a wall deadline of 06:42Z. All 420 rows were searched before the deadline. It also fixes classify4.nf, which fails on four-variable words. classify4.py never applied nf to one.
3. **Cross-check scope.** crosscheck.py re-runs a seeded sample of 60 terminated searches per run, plus every finite-tree row whose upper bound is missing. It does not re-run searches that hit the wall limit, because their result is `unknown` either way.
4. **R6 extended to lower bound 4.** R3 planned a ternary pattern search. In the 34 square-free rows with a finite binary tree, the lexicographic ternary pattern search (`avoid.c`, 10^7 nodes and more) did not finish. A finite ternary tree for the formula u.v (p = u c v, c isolated) is a sound substitute. If an infinite ternary word avoided p, its orbit closure would contain a uniformly recurrent word avoiding p. That word avoids u.v, by the argument of the absorption law in law.ternary-pattern-avoidability-index, so the tree of ternary words avoiding u.v would be infinite. `ftree.c` (C) and `formula_tree.py` (Python, separately written) implement this search. Both reproduce AA and ABA.BAB as 2-unavoidable and AB.AC.BA.CA.CB as 3-unavoidable with longest avoider 7, and both agree on four of the terminated formulas (`runs/formula-tree-sanity.txt`, `runs/formula-python-check.txt`).

## Results

- Lengths 4 to 7: all 426 rows exact. 90 unavoidable, 79 of index 2, 257 of index 3 (`runs/r4.tsv`; the cross-check `runs/crosscheck-r4.txt` found 0 disagreements in 39 searches and 200 divisibilities).
- Length 8: 1701 rows (`runs/r8.tsv`). 89 unavoidable, 732 of index 2 (17 of them by Domenech and Ochem 2023 for square-free doubled patterns), 793 of index 3, 14 of index **4**, 20 of index 3 or 4, and 53 of index 2 or 3.
- **Index 4 at length 8.** In each of the 34 square-free rows with an isolated variable and a finite binary tree, the formula u.v is divisible by AB.AC.BA.CA.CB and by no other formula of Clark's 3-avoidance basis (`basis_div.py`, `runs/basis-divisors.txt`). That formula has index 4 (Baker, McNulty and Taylor, stated by Gamard et al.), so mu <= 4. For 14 rows (7 reversal classes) the ternary formula tree is finite, with longest avoiders of 21 to 32 letters, so mu = 4. For abacadbd, the formula is aba.adbd and its ternary tree has longest avoider 32 (`runs/formula-ternary.txt`). The other 20 rows are 3 or 4: their ternary formula searches ran past the limits (`runs/formula-ternary-long.txt`).
- Evidence only: a ternary pattern search in random letter order (`ravoid.c`, `runs/ternary-random-depth100.txt`) reached length 100 for several rows that have index 4. Finite words can avoid a pattern much longer than any word can avoid its formula, so this does not conflict with the result.
- Long ternary formula runs (400 s each, stopped at 06:31Z for the custody deadline, `runs/formula-ternary-long.txt`): aba.bdad (from abacbdad) reached the 400-letter depth cap. That is evidence for index 3, not a proof. abacb.bc, abaca.cb and abaca.bc gave no result within 400 s. The other 16 rows of the set were not run.
- Cross-check of length 8 (`runs/crosscheck-r8.txt`): the regex re-search is slow on the finite-tree rows. The rows it completed before commit all agree, and the file records where it stopped.
