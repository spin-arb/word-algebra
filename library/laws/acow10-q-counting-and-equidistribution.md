```toml
id = "acow10-q-counting-and-equidistribution"
kind = "law"
notation = "(a;q)_n; [n]_q; Gaussian [n,k]; A_c(t,q) = sum_{R(c)} t^des q^maj; A_{c,s}(q); c+1_j; U = (S_<, S_<=, L_<, L_<=), des_U, maj_U, A^U_c"
standing = "independently-proved"   # sections 10.1-10.4 laws; exercise laws are source-stated + computational-evidence; one exercise refuted and corrected
statement = "(t;q)_{1+||c||}^{-1} A_c(t,q) = sum_s t^s prod_i [c_i+s, s]; equivalently sum_c A_c u^c/(t;q)_{1+||c||} = sum_s t^s/(u;q)_{s+1}; A_c satisfies (1-q^{c_j+1}) A_{c+1_j}(t,q) = (1-tq^{1+||c||}) A_c(t,q) - q^{c_j+1}(1-t) A_c(tq,q), which by itself determines the closed form. For a large letter j in Problem 10.3.1 the correct recurrence is (1-q^{-c_j-1}) A^U_{c+1_j} = -(1-tq^{1+||c||}) A^U_c(t,q) + q^{-c_j}(1-t) A^U_c(tq,q); the printed minus sign on the last term is wrong."
hypotheses = ["X = {1..r} totally ordered", "c a vector of nonnegative integers", "identities in Z[q][[t]] (and Z[q][[t,u_1..u_r]] for generating functions); Laurent in q where negative powers are written"]
sources = ["acow / acow-ms (livre.ps.gz sha256 24d07369...abd8e), manuscript pp. 291-301 (10.0-10.4: (10.1.1)-(10.1.9), Prop. 10.1.1, Thm 10.2.1, (10.2.1), (10.2.8)-(10.2.9), Prop. 10.3.1 (10.3.2)-(10.3.4), (10.4.1)-(10.4.6)); Problems 10.1.1, 10.2.2-10.2.4, 10.3.1, 10.4.1, 10.4.2 on pp. 313-317; printed 2002 locators unknown"]
dependencies = ["library/constructions/acow10-macmahon-verfahren-and-insertion.md", "library/laws/maj-den-equidistribution.md"]
evidence = ["research/word-structures/acow10-q-calculus-statistics/LOG.md", "research/word-structures/acow10-q-calculus-statistics/check.py", "research/word-structures/acow10-q-calculus-statistics/results.txt"]
```

# q-counting of rearrangement classes by (des, maj) (acow ch. 10, sections 10.1-10.4)

## Notation

- **q-Pochhammer and q-integers.** (a; q)_n = (1 − a)(1 − aq)⋯(1 − aq^{n−1}), and [n]_q = 1 + q + ⋯ + q^{n−1}. For negative n, [n]_q is taken as (1 − q^n)/(1 − q).
- **Gaussian polynomial.** [n, k] = (q; q)_n / ((q; q)_k (q; q)_{n−k}) for 0 ≤ k ≤ n, and 0 otherwise.
- **Rearrangement classes.** For c = (c_1, …, c_r), R(c) is the rearrangement class of 1^{c_1}⋯r^{c_r}, and ‖c‖ = Σ c_i.
- **Generating polynomials.** A_c(t, q) = Σ_{w ∈ R(c)} t^{des w} q^{maj w}, with A_{c,s}(q) the coefficient of t^s. c + 1_j raises c_j by one.

## L1. Gaussian polynomials (section 10.1)

[n, 0] = [n, n] = 1 and [n, k] = [n, n−k]. The two Pascal rules are [n, k] = [n−1, k] + q^{n−k}[n−1, k−1] = [n−1, k−1] + q^k [n−1, k], and [n, k] → C(n, k) as q → 1.

**Prop. 10.1.1.** [k+n, k] = Σ q^{a_1+⋯+a_n} over k ≥ a_1 ≥ ⋯ ≥ a_n ≥ 0, that is, over partitions in a box, and the same with k and n exchanged. Its strict companion (Problem 10.1.1) is q^{C(n,2)} [k, n] = Σ q^{a_1+⋯+a_n} over k−1 ≥ a_1 > ⋯ > a_n ≥ 0.

**Series.** 1/(t; q)_{1+n} = Σ_s t^s [n+s, s] (10.1.9).

*Standing:* source-stated. The source proves Prop. 10.1.1 by the recurrence; computational evidence for every k, n ≤ 10.

## L2. The closed form (section 10.2)

**Theorem.** For every c,

  (t; q)_{1+‖c‖}^{−1} A_c(t, q) = Σ_{s≥0} t^s Π_{i=1}^{r} [c_i + s, s]   (10.2.1)

and, summed over c with u^c = Π u_i^{c_i},

  Σ_c A_c(t, q) u^c / (t; q)_{1+‖c‖} = Σ_{s≥0} t^s / (u; q)_{s+1}, where (u; q)_{s+1} = Π_i (u_i; q)_{s+1}   (10.2.9).

**Proof.** The left side of (10.2.1) enumerates triples (s', a, w) by t^{s'+des w} q^{‖a‖+maj w}, using L1. The right side enumerates tuples (s, a^(1), …, a^(r)). The MacMahon Verfahren of the [construction record](../constructions/acow10-macmahon-verfahren-and-insertion.md) is a weight-preserving bijection between them. (10.2.9) is (10.2.1) summed with (10.1.9).

**Symmetry (Thm 10.2.1).** A_c is invariant under permuting c, and the swap S_i gives this bijectively, preserving the descent set.

**Specialisations.**
- c = 1^r gives Carlitz's q-Eulerian identity (t; q)_{1+r}^{−1} Σ_{σ ∈ S_r} t^{des σ} q^{maj σ} = Σ_s t^s [s+1]_q^r.
- At t → 1 (multiply by 1 − t, as in Problem 10.2.4), A_c(1, q) is the q-multinomial [‖c‖; c_1, …, c_r]. The q-multinomial is also the distribution of inv (MacMahon), which is context and was not checked here.

*Standing:* independently-proved; computational evidence on every c with r ≤ 4 and ‖c‖ ≤ 8, and on r = 5 with ‖c‖ ≤ 6.

## L3. The insertion recurrence (Prop. 10.3.1) and its equivalence with L2 (section 10.4)

For every c and j:

  (1 − q^{c_j+1}) A_{c+1_j}(t, q) = (1 − t q^{1+‖c‖}) A_c(t, q) − q^{c_j+1} (1 − t) A_c(tq, q)   (10.3.2)

  [c_j + 1]_q A_{c+1_j, s} = [c_j + 1 + s]_q A_{c,s} + q^{s+c_j} [1 + ‖c‖ − s − c_j]_q A_{c,s−1}   (10.3.3)

(10.3.3) is the coefficient of t^s in (10.3.2) divided by 1 − q. The bracket in (10.3.3) is never negative where A_{c,s−1} ≠ 0; this was checked, not proved.

**Proof.** Insert a marked letter 1 into the labelled slots of the construction record, §3. This gives (10.3.4), the j = 1 case. The symmetry of L2 transfers it to every j.

**Equivalence with L2 (section 10.4).** The coefficient of u^c in the q-difference relation A(t,q,u) − A(t,q,…,u_i q,…) = u_i A(t,q,u) − u_i q A(tq,q,…,u_i q,…) is exactly (10.3.2) at c − 1_i. A solution of these relations normalised by A(t, q, 0) = 1/(1 − t) is unique: F_s = G_s (u; q)_{s+1} is invariant under every u_i ↦ u_i q, so F_s is constant. So the recurrence alone yields (10.2.9), with no bijection. Every step of the source's argument was rechecked; no defect was found.

*Standing:* independently-proved (proofs P3-P5 in the [log](../../research/word-structures/acow10-q-calculus-statistics/LOG.md)). Computational evidence on every (c, j) with ‖c + 1_j‖ ≤ 8.

## L4. Four-kind letters (Problems 10.2.2-10.4.2)

**Setting.** Partition X into small letters {1..h} = S_< ∪ S_≤ and large letters {h+1..r} = L_< ∪ L_≤. Put x_{m+1} = h + 1/2. Place i ≤ m is a U-descent if x_i > x_{i+1}, or if x_i = x_{i+1} is of a ≤-kind. des_U counts U-descents and maj_U sums them.

**Identity (Problem 10.2.2).**

  (t; q)_{1+‖c‖}^{−1} A^U_c = Σ_s t^s Π_{S<} [c_i+s, c_i] · Π_{S≤} q^{C(c_i,2)} [s+1, c_i] · Π_{L<} q^{c_i} [c_i+s−1, c_i] · Π_{L≤} q^{C(c_i+1,2)} [s, c_i].

Checked for every U, on r ≤ 3 with ‖c‖ ≤ 6 and on r = 4 with ‖c‖ ≤ 5: 13 132 (c, U) pairs.

**At t = 1 (Problem 10.2.4, coefficient form).** A^U_c(1, q) = [‖c‖; c] · q^{Σ_{S≤} C(c_i,2) + Σ_{L≤} C(c_i+1,2) + Σ_{L<} c_i}. Checked on the same range.

**Recurrences (Problem 10.3.1, S_≤ = L_< = ∅).**
- *Small letters.* The printed recurrence for j = h, which has the same shape as (10.3.2), holds. It holds for every small j.
- *Large letters, as printed.* The recurrence (1 − q^{−c_r−1}) A^U_{c+1_r} = −(1 − t q^{1+‖c‖}) A^U_c(t, q) − q^{−c_r}(1 − t) A^U_c(tq, q) is **false**. The smallest case is r = 2, h = 1, c = (0, 0). There A^U_{(0,0)} = 1 and A^U_{(0,1)} = tq, because the single large letter 2 exceeds x_2 = 3/2. The left side is tq − t and the right side is tq + t − 2. It fails in all 574 instances checked.
- *Large letters, corrected.* The correct law reverses the sign of the last term, and holds for every large j:

  (1 − q^{−c_j−1}) A^U_{c+1_j} = −(1 − t q^{1+‖c‖}) A^U_c(t, q) + q^{−c_j}(1 − t) A^U_c(tq, q),

  equivalently (1 − q^{c_j+1}) A^U_{c+1_j} = q^{c_j+1}(1 − t q^{1+‖c‖}) A^U_c(t, q) − q (1 − t) A^U_c(tq, q).

  It follows from the Problem 10.2.2 identity, because a large factor changes by [c_j+1] B_s(c+1_j) = q^{c_j+1}[s − c_j] B_s(c) (derivation in the log, section 2). Whether the 2002 printing has the same sign error is unknown.

**q-Eulerian (Problem 10.4.2).** For c = 1^r with h small letters: (t; q)_{1+r}^{−1} A^h_r = Σ_s t^s [s+1]^h q^{r−h} [s]^{r−h}. The exponential form in x, y follows by the binomial theorem. Checked for r ≤ 7 and every h.

*Standing:* source-stated exercises, each with computational evidence. The printed large-letter recurrence is refuted. The correction is derived from Problem 10.2.2, which is checked but not proved here. Problems 10.4.3-10.4.4 (tableaux, the Schur-function method) were not examined.

## Boundary cases

- c = 0: A_0 = 1, and (10.2.1) reads 1/(1 − t) = Σ t^s.
- c with zero entries: R(c) ignores absent letters, and every identity holds with factor [s, s] = 1.
- r = 1: A_c = 1, since a constant word has no descents, and (10.2.1) is (10.1.9).

## Relation to the rest of the chapter

L2 gives A^{des,maj}_c in closed form. The chapter's second half builds the bijection Ψ with (exc, den) w = (des, maj) Ψ(w), so (exc, den) has the same closed form. The source stresses that no direct derivation of A^{exc,den} is known, which is why Ψ is needed; see [maj-den-equidistribution](maj-den-equidistribution.md).

## Second reading (independent, 7 December 2026)

Separately written code in `research/transformations-and-realisations/acow10-q-calculus/` (`check.py`, `check_problems.py`; results in `results.txt`, `results_problems.txt`) re-checked sections 10.1-10.4 and Problems 10.1.1-10.4.2 from the manuscript without reading this record. It reproduces every result above, including the refutation of Problem 10.3.1's large-letter recurrence and its sign correction (826 failing cases in its range, the repaired form holding in all). It also re-derives the correction from the factor (−q u_r; q)_s: (1 − q^{k+1}) g_{k+1} = (q^{k+1} − q^{s+1}) g_k for g_k = q^{C(k+1,2)}[s, k]. Beyond those, it checked the q-difference derivation of section 10.4 directly ((10.4.3) for each i, and F_s = G_s (u;q)_{s+1} = 1 to t-degree 6) and the q-binomial theorem of Problem 10.1.1 in Z[a][[u, q]].

**A boundary point in Problem 10.2.2.** The L< factor is q^{c_i}[c_i + s − 1, c_i]. At c_i = 0, s = 0 it is [−1, 0], which is 0 under the chapter's own definition (10.1.1), though the sequence count it stands for is 1 (the empty sequence). Read with (10.1.1), the closed identity fails in exactly the 105 of 21,364 checked cases with s = 0 and some L< letter absent; the simplest is r = 1, letter 1 of kind L<, c = 0, where both sides should be 1. It holds everywhere once [−1, 0] is read as 1. The factorial form of 10.2.3 is unaffected.

Problems 10.4.3, 10.4.4 and 10.5.1, not examined above, are recorded in [acow10-euler-mahonian-statistics](acow10-euler-mahonian-statistics.md).
