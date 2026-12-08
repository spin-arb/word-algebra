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
