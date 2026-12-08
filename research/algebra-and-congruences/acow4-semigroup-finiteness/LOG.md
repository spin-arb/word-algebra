# Lothaire II sec. 4.5: finiteness conditions for semigroups

Investigation `algebra-and-congruences--acow4-semigroup-finiteness` (claude-code, session f1a1df7b5a72), opened 8 December 2026. It also enters `factorisation-and-periodicity`, because the section is the end of chapter 4 (Sesquipowers). Append-only.

Draws on (owns nothing there): research/factorisation-and-periodicity/sesquipower-unavoidability and library/laws/sesquipower-unavoidability.md at 04cc364. That record states sec. 4.5 as source-stated pointers and says that no semigroup computation was done. This investigation supplies the computation, the problem inventory and the necessity examples.

## Source pin

- acow / acow-ms: `livre.ps.gz`, sha256 `24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e` (matches sources/representations.tsv), fetched over plain HTTP on 8 December 2026 into a scratch directory outside the repository. It was converted locally with Ghostscript `ps2pdf` and `pdftotext -layout`. Neither the PDF nor the text is committed.
- Manuscript pp. 131-143 are PostScript ordinals 141-153 (offset 10, sources/navigation.tsv row acow-4). Sec. 4.5 occupies pp. 131-139, Problems 4.5.1-4.5.7 pp. 141-142, and the sec. 4.5 Notes pp. 142-143.
- acow-errata (`AlgCWErrata.pdf`, sha256 `6c43cd6e…cc7d4`, matches) was fetched to look for sec. 4.5 entries. It is keyed to printed pages, which are unknown here, so it is not used as a locator.
- Locators below are manuscript pages and the printed item numbers. Printed-edition pages are unknown and not claimed.

## Bounded question

Which of the finiteness conditions of sec. 4.5 can be given located, locally usable statements? Which of them can be witnessed, sharpened or delimited by exact computation on finite semigroups, together with explicit infinite examples that show a hypothesis cannot be dropped? The conditions are the permutation property (Theorems 4.5.4, 4.5.5), the iteration properties C(n,m) and D(n,m) (Proposition 4.5.6, Lemma 4.5.7, Theorem 4.5.8), strong periodicity (Theorem 4.5.9) and the minimal condition on principal bi-ideals (Theorem 4.5.10).

Hypotheses I bring: none beyond the source's definitions. A finite computation proves no theorem about infinite semigroups. It measures the quantitative invariants that the finiteness theorems guarantee to exist, and it tests the finite-semigroup claims of the section (Proposition 4.5.6's bound, the p. 138 remark on index and period, Theorem 4.5.9's Ramsey bound and Problems 4.5.2, 4.5.4, 4.5.5, 4.5.7).

## Frozen reading rule (set before writing any record, 8 December 2026)

- **Range:** pp. 131-139 from the start of sec. 4.5, Problems 4.5.1-4.5.7 (pp. 141-142), and the paragraphs of the Notes on sec. 4.5 (pp. 142-143).
- **Completeness:** every numbered item (4.5.1-4.5.10, the displayed definitions of factor, canonical representative, bi-ideal sequence, n-sequence, order/index/period, permutable, C(n,m), D(n,m), Green's R, L, H, D, strongly m-periodic, principal bi-ideal) and every problem 4.5.1-4.5.7 gets a row in `items.tsv` with its page, re-expressed hypotheses, where it is recorded and its standing here. "Stated only" is allowed; silent omission is not.
- **Accuracy:** re-expressed in my own words. No sentence of the manuscript is transcribed. A statement whose proof I do not re-derive keeps standing `source-stated`.
- **Budget:** this lease (≤ 6 h), one library record (library/laws/semigroup-finiteness-conditions.md), one computation script with its outputs.

## Frozen computation rule (set before the first run)

Definitions used by the code (`finiteness.py`). S¹ is S with an adjoined identity 1 when S has none (p. 131).

- **c_n(S)**: least m ≥ 1 such that every sequence of m elements is n-iterable in the sense of (4.5.3), with i ≤ j. **d_n(S)**: the same for right iteration D(n,m) (p. 137). **sp(S)**: least m such that S is strongly m-periodic (p. 137). **π(S)**: least n ≥ 2 such that S is n-permutable (p. 134). **π_seq(S)**: least n ≥ 2 such that every n-sequence (4.5.1) is permutable (the hypothesis of Theorem 4.5.5).
- **Search method for c_n, d_n, sp.** Right-extension depth-first search over sequences whose every prefix is bad, memoised on an exact state. The value is (longest bad length) + 1. The search is exact because bad sequences are closed under taking prefixes: an n-iterable window of a prefix remains n-iterable after right multiplication by the rest. For C the state is the current product, the set of right-hand sides of closed windows and the set of open windows (P_{i−1}, s_i⋯s_k). For D it is the set of open windows. For sp it is the set of suffix products. A cycle in the state graph would mean unbounded bad sequences. That is impossible for finite S by Proposition 4.5.6 and Theorem 4.5.9, so a detected cycle is recorded as a failure, not suppressed.
- **π and π_seq** by enumeration of all sequences of length n and all permutations, with early exit, capped at n = 6 for |S| ≤ 4 and at n = 5 for the named groups. If the cap is reached, the value is `> cap` (unknown), never guessed.
- **Families.** (F1) every semigroup of order 1-4, enumerated by backtracking on the multiplication table with associativity pruning and reduced to isomorphism classes. The enumerator is accepted only if its labelled counts are 1, 8, 113, 3492 (OEIS A023814) and its isomorphism-class counts are 1, 5, 24, 188 (OEIS A027851), both fetched 8 December 2026. (F2) named semigroups: monogenic ⟨a | a^{i+p} = a^i⟩ for i + p ≤ 7; the full transformation monoids T_2 and T_3; the groups S_3, D_4, Q_8, A_4; the free bands on 2 and 3 generators.
- **Tests (each passes only if every instance in its family passes; failures are recorded).**
  - T1 (Prop. 4.5.6) c_n(S) ≤ |S| + 1 for n ∈ {0, 2, 3}, and likewise d_n(S) ≤ |S| + 1. Also tabulate how often the bound is attained.
  - T2 (p. 137) d_n ≥ c_n; (p. 138) c_2 ≤ sp and d_2 ≤ sp; index and period of every element ≤ sp.
  - T3 (Thm 4.5.9 proof) sp(S) ≤ R(3;p+1) − 1, where p = |S ∖ E(S)|, only where the multicolour Ramsey number is known: p = 0 (R = 3), p = 1 (R(3,3) = 6), p = 2 (R(3,3,3) = 17). Otherwise the comparison is not made.
  - T4 (Thms 4.5.4-4.5.5, 'only if' direction) every finite semigroup in F1 has finite π. Tabulate π and π_seq, and whether π_seq < π ever occurs.
  - T5 (Problem 4.5.2) for the named groups, π(G) ≤ 2m for an abelian subgroup of index m.
  - T6 (Problem 4.5.4) the free band on k ≤ 3 generators, computed as the closure of the generators under right multiplication with equality decided by the Green–Rees word-problem criterion. Accept only if it is a finite set closed under products, associative and idempotent. Its sizes are compared with the closed formula, which I recall from the literature and have not checked against a pinned source.
  - T7 (Problem 4.5.5) on F1 and T_3: R∘L = L∘R; H-classes in one D-class are equinumerous; the H-class of an idempotent is a group; a D-class is regular iff it has a regular element iff it has an idempotent; maximal subgroups in one D-class have equal order and equal element-order multiset. The last is a necessary condition for isomorphism, not a proof of it.
  - T8 (Problem 4.5.7, third part) on F1: S is a group iff S has no proper bi-ideal iff S has no proper quasi-ideal. Also every quasi-ideal is a bi-ideal, and a subset is a quasi-ideal iff it is the intersection of a right and a left ideal.
  - T9 (Lemma 4.5.1) for T_3 with its standard generators and for every semigroup in F1 with its full generating set in radix order: the canonical representatives of every factorial subset of the form S ∖ I (I an ideal or empty) are closed under factors.
- Infinite necessity examples (bicyclic monoid, ℤ, ℕ) are argued by hand. A bounded numerical check is only a sanity check of the hand argument.

## Addendum to the computation rule (8 December 2026, after the first order 1-4 run and before any order-5 run)

The first run of T1-T4 on orders 1-4 took under a second and had no failures. Family F1 is extended to order 5 with the same tests. The enumerator is accepted at order 5 only if it gives 183732 labelled tables (A023814) and 1915 isomorphism classes (A027851). Isomorphism classes are found by adding all relabellings of each new table to a seen set, which is equivalent to the lexicographic canonical form used for orders 1-4. The run also prints, for each order, the maximum of each invariant and one table attaining it. Rule T1-T4 is unchanged.

## Addendum 2 (8 December 2026, after the order 1-5 run, before these runs)

Orders 1-5 had no failures in T1-T4 (runs/order1-5.txt). The maximum of sp per order was 1, 2, 4, 6, 9 for orders 1-5. The extremal tables at orders 4 and 5 are a cyclic group Z_q together with a nilpotent chain a, …, a^r whose overflow a^{r+1} is the group identity, with a acting as the identity on the group. I name this family K(q, r), of order q + r, and the run adds it for q + r ≤ 8 to the named family. Hand prediction, frozen before the run: sp(K(q,r)) = q(r+1). T_3 is too large for the memoised search of c_n and d_n within the budget, because the first attempt did not finish in 10 minutes. For T_3, each of sp, d2 and c2 is therefore run under a 300 s limit, and a limit hit is recorded as unknown.

## Results (8 December 2026)

All frozen tests T1-T9 pass with no failures (runs/order1-4.txt, runs/order1-5.txt, runs/named.txt, runs/groups-band.txt, runs/green-ideals-canon-bicyclic.txt, runs/extremal.txt). The order 1-5 enumerator met its acceptance counts: labelled 1, 8, 113, 3492, 183732 and classes 1, 5, 24, 188, 1915.

- **Iteration.** The maxima per order of c_2, c_3, d_2 and d_3 equal the order, never order + 1. This prompted a short proof that D(n,|S|), and hence C(n,|S|), hold for every n ≥ 1: either two prefix products coincide, or the prefix products exhaust S and one of them is idempotent. The nilpotent monogenic semigroups make the bound sharp. For n = 0 the source's |S| + 1 is attained by the same semigroups.
- **Strong periodicity.** The maxima per order are 1, 2, 4, 6, 9. The extremal tables suggested the family K(q,r), with the prediction sp = q(r+1) frozen before its run. It was confirmed for q + r ≤ 8 and then proved by hand (record). The conjecture that max sp at order N is ⌊(N+1)²/4⌋ rests on orders ≤ 5 only. T_3: sp = c_2 = d_2 = 6.
- **Permutability.** π_seq < π occurs for 1, 6, 62 and 782 classes at orders 2-5. Groups: S_3 has π = 4, attaining Problem 4.5.2's 2m; D_4 and Q_8 have 3; A_4 has 4.
- **Free bands.** Sizes 1, 6, 159, matching the recalled formula.
- **Problems.** Solutions of 4.5.1, 4.5.6 and 4.5.7 are written out in the record; in 4.5.6, t ∈ tS¹t is not automatic, and the argument uses the chain element itself. Problem 4.5.3 was not attempted. Problem 4.5.2 is checked on four groups but not proved. Problem 4.5.5 is checked on finite instances only.
- **Necessity examples.** These are the bicyclic monoid and ℤ (Theorem 4.5.10), (ℕ_{>0}, +) (periodicity in 4.5.4) and an infinite left-zero semigroup (finite generation in 4.5.9).

Deviation from the plan: the first named run computed every invariant of T_3. Its c_0, c_3 and π searches were too slow, and it was stopped after 10 minutes with no output recorded. Addendum 2 limited T_3 to sp, d_2 and c_2, which finished.

Stop: within budget. The frozen reading range is fully inventoried in items.tsv (33 rows).
