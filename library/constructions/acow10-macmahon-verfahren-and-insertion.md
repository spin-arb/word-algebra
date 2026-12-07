```toml
id = "acow10-macmahon-verfahren-and-insertion"
kind = "construction"
notation = "R(c) rearrangement class of 1^{c_1}...r^{c_r}; ||c|| = c_1+...+c_r; des, maj; z_k = descents at positions >= k; maj* = maj + n_1; tau = (i, i+1)"
standing = "independently-proved"   # swap, Verfahren and slot lemma; see 'Standing by part'
statement = "Three bijections compute the (des, maj) distribution on rearrangement classes: a descent-set-preserving involutive swap R(c) -> R(tau c); the MacMahon Verfahren between (s, a^(1..r)) and (s', a, w) with s = s' + des w and sum ||a^(i)|| = ||a|| + maj w; and marked-letter insertion, in which the slot labelling turns maj* into maj + label."
hypotheses = ["X = {1..r} totally ordered", "c a vector of nonnegative integers (zero entries allowed)", "s, s' nonnegative integers; all sequences nonincreasing and bounded as stated below"]
sources = ["acow / acow-ms (livre.ps.gz sha256 24d07369...abd8e), manuscript pp. 294-299: Theorem 10.2.1 and its proof, the Verfahren of section 10.2 with (10.2.2)-(10.2.7) and Example 10.2.2, Proposition 10.3.1's proof with (10.3.5)-(10.3.6) and Example 10.3.2; Problem 10.2.1, pp. 314-315; printed 2002 locators unknown"]
dependencies = ["library/laws/acow10-q-counting-and-equidistribution.md", "library/laws/maj-den-equidistribution.md"]
evidence = ["research/word-structures/acow10-q-calculus-statistics/LOG.md", "research/word-structures/acow10-q-calculus-statistics/check.py", "research/word-structures/acow10-q-calculus-statistics/results.txt"]
```

# MacMahon's Verfahren, the symmetry swap and marked insertion (acow ch. 10, sections 10.2-10.3)

These are the three combinatorial devices behind the closed form and the recurrence for A_c(t, q) = Σ_{w ∈ R(c)} t^{des w} q^{maj w}. The resulting laws are in [acow10-q-counting-and-equidistribution](../laws/acow10-q-counting-and-equidistribution.md). The second half of the chapter, which builds bijections that transport (exc, den) to (des, maj), is in [biword-commutation-algorithm](biword-commutation-algorithm.md).

## Objects

- **Words.** A word w = x_1 ⋯ x_m over X = {1, …, r}. Its descents are the places i < m with x_i > x_{i+1}; des w counts them and maj w sums them. R(c) is the set of rearrangements of 1^{c_1} 2^{c_2} ⋯ r^{c_r}, and m = ‖c‖.
- **Suffix descent counts.** z_k is the number of descents of w at places ≥ k, so z_1 = des w and Σ_k z_k = maj w (each descent d is counted once for each k ≤ d).

## 1. The symmetry swap S_i : R(c) → R(τc), τ = (i, i+1)

**Construction.** Mark every factor (i+1) i of w as *bold*. Bold factors never overlap. The remaining letters equal to i or i + 1 form maximal runs, each of shape i^a (i+1)^b, since an (i+1) followed directly by i would be bold. Replace each run i^a (i+1)^b by i^b (i+1)^a, then forget the marks.

**Properties** (proof P1 in the [log](../../research/word-structures/acow10-q-calculus-statistics/LOG.md)).
- S_i preserves the whole descent set, hence des and maj. This is stronger than the (des, maj) claim of Theorem 10.2.1. The neighbours of a run are letters outside {i, i+1}, which compare the same way with i and with i + 1, or bold letters, which never form a descent with the run.
- S_i is an involution. A swapped run creates no new bold factor, so S_i applied to S_i(w) uses the same bold pairs and undoes the swap. S_i is therefore a bijection R(c) → R(τc).
- Consequence (Theorem 10.2.1): A_c(t, q) is a symmetric function of (c_1, …, c_r), since adjacent transpositions generate all permutations.
- **Tableau analogue (Problem 10.2.1).** On semistandard tableaux of a fixed shape, pair each i with an i + 1 directly beside it in the same column. Swap the counts of the free i's and (i+1)'s in each row. This gives a bijection between the tableaux of contents c and τc, which is the Bender–Knuth involution. It is checked here on all shapes with ≤ 7 boxes and r ≤ 4, but not proved.

**Boundary.** If c_i = c_{i+1} = 0 then S_i is the identity. If w has no letter i or i + 1 outside bold pairs, S_i(w) = w.

## 2. The MacMahon Verfahren

**Domain.** Tuples (s, a^(1), …, a^(r)) with s ≥ 0, where each a^(i) is a nonincreasing sequence of c_i integers in [0, s].
**Codomain.** Triples (s', a, w) with s' ≥ 0, w ∈ R(c), and a a nonincreasing sequence of ‖c‖ integers in [0, s'].

**Forward map.** Write the two-row array whose columns are (a_{i,j} over i), taken in order of i and then j. Sort the columns so the top row is nonincreasing, keeping the original order among equal tops (a stable sort). Call the top row y and the bottom row w. Then set a_k = y_k − z_k and s' = s − des w.

**Inverse.** Set y_k = a_k + z_k (z computed from w) and s = s' + des w. Then a^(i) is the subsequence of y at the places where w has the letter i.

**Theorem** (the Verfahren, with the omitted verification as proof P2). The two maps are mutually inverse bijections. They satisfy s = s' + des w and Σ_i ‖a^(i)‖ = ‖a‖ + maj w, which is (10.2.2).
- Equal tops keep nondecreasing bottoms, so x_k > x_{k+1} forces y_k > y_{k+1} (10.2.4). Hence y_k − y_{k+1} ≥ z_k − z_{k+1}, which makes a nonincreasing.
- a_1 = y_1 − des w ≤ s − des w = s', and a_m = y_m ≥ 0.
- In the reverse direction, y = a + z falls only where w has a descent, or where the bottoms do not decrease. So the columns are already in sorted order, and the sorted order of a multiset of columns is unique.

**Worked example (Example 10.2.2).** Take s = 7, a^(1) = 6 5 1 1 0 0, a^(2) = 5 4 1 1, a^(3) = 3 1. Then:
- w = 1 1 2 2 3 1 1 2 2 3 1 1 and z = 2 2 2 2 2 1 1 1 1 1 0 0;
- a = 4 3 3 2 1 0 ⋯ 0, des w = 2 and s' = 5;
- the weight is 28 = 13 + 15.

All of these are reproduced by `check.py`.

**Information.** The forward map forgets nothing. The top row y records the multiset of all the a_{i,j}. The bottom row w records which block each value came from, and the sort order is canonical.

**Variants (Problem 10.2.2).** Split the letters into four kinds: weak or strict, small or large. For each kind the bounds change: weak or strict decrease, and a lower bound of 0 or 1. Then *U-descents* also count equal adjacent letters of the weak kinds, and a final descent occurs at m when x_m is large. The source says the same Verfahren carries over "almost verbatim". That bijection is not constructed here; the resulting identity is checked exhaustively (law record).

## 3. Marked insertion and slot labels (proof of Proposition 10.3.1)

**Slots.** w ∈ R(c) with s descents has m + 1 slots k = 0, …, m, where slot k lies between x_k and x_{k+1}, x_0 = 0 and x_{m+1} = ∞. Slot k is *green* if k = 0, x_k = 1, or x_k > x_{k+1}. There are exactly 1 + s + c_1 green slots. They are labelled 0, 1, …, c_1 + s from right to left, and the red slots c_1 + s + 1, …, m from left to right.

**Insertion.** w^(i) is w with a marked 1 inserted into the slot labelled i. maj* w^(i) = maj w^(i) + n_1, where n_1 counts the 1s to the right of the marked one.

**Lemma** ((10.3.5)-(10.3.6), proof P3). des w^(i) = s for i ≤ c_1 + s and s + 1 otherwise, and maj* w^(i) = maj w + i. The map (w, slot) ↦ w^(i) is a bijection onto 1-marked words of R(c + 1_1). Note that (10.3.6) is about maj*, not maj. Example 10.3.2's table (w = 2 2 1 3 2 1 2 3 3, maj* = 11, …, 20) is reproduced.

**Use.** Marking each of the c_1 + 1 ones of a word of R(c + 1_1) multiplies its contribution by [c_1 + 1]_q. Counting the same marked words through the lemma gives (10.3.4) and hence Proposition 10.3.1 (law record).

## Standing by part

| part | standing | evidence |
|---|---|---|
| Swap S_i: descent set preserved, involutive, bijective | independently-proved (P1) | all c with r ≤ 4, ‖c‖ ≤ 8 and r = 5, ‖c‖ ≤ 6: 360 460 word instances |
| Verfahren bijection and (10.2.2), (10.2.4) | independently-proved (P2) | full domains for r ≤ 3, ‖c‖ ≤ 6, s ≤ 4: 91 805 elements, both composites identity |
| Slot lemma and marked-word bijection | independently-proved (P3) | ‖c‖ ≤ 7: 325 750 (word, slot) instances |
| Tableau swap (Problem 10.2.1) | source-stated (exercise), computational-evidence | 7 269 tableaux, ≤ 7 boxes, r ≤ 4 |
| U-Verfahren (Problem 10.2.2) as a bijection | source-stated, not constructed here | — |

No second reader has checked P1-P3.

## Second reading (independent, 7 December 2026)

A concurrent investigation, `research/transformations-and-realisations/acow10-q-calculus/` (separately written code, `check.py`, results in `results.txt`), re-derived all three devices from the manuscript without reading this record. It agrees: the swap preserves the descent set and is an involution (282,336 word-transposition pairs, r <= 4, |c| <= 8); the Verfahren is a weight-preserving bijection with inverse (245,889 inputs, r <= 3, |c| <= 6, s <= 5); the slot lemma and the bijection onto 1-marked words hold (26,433 insertions), and Examples 10.2.2 and 10.3.2 reproduce. Two source points it adds:

- **The Verfahren as worded is underdetermined.** The source says only that columns with the same bottom keep their order and that the top row becomes nonincreasing, then derives (10.2.4) from this. The order of equal tops with *different* bottoms is left free in 169,309 of those 245,889 inputs. The stable sort used above, from the order by letter, is exactly the extra convention "equal tops, bottoms nondecreasing" that (10.2.4) needs. Every other order of a tied block puts a descent under equal tops and makes a fail to be nonincreasing.
- **Prose slip, p. 299.** The text introducing Example 10.3.2 says its word has "eight green slots and two red slots". It has 6 and 4, which is 1 + s + c_1 and m − s − c_1 with c_1 = 2, s = 3, m = 9. The printed labels 5 6 4 3 2 1 0 7 8 9 agree with 6 and 4.

Standing of the second reading: computational evidence over the ranges given, not proof.
