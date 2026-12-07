# q-calculus, the MacMahon Verfahren and the insertion technique (acow ch. 10, sections 10.0-10.4)

Append-only investigation log. Claim: `word-structures--acow10-q-calculus-statistics`, mechanism `acow10-q-binomial-verfahren-insertion-equidistribution`. Draws on (provenance only) `research/transformations-and-realisations/biword-commutation-algorithm` at 9eff962, which already covers sections 10.5-10.11.

## 0. Bounded question, pins and budget (frozen 2026-12-07, before any measurement)

**Question.** Sections 10.1-10.4 of acow derive the (des, maj) generating polynomials A_c(t, q) of the rearrangement classes R(c) in three ways: a bijective rearrangement (the MacMahon Verfahren, giving (10.2.1)), a recurrence from inserting a marked letter (Proposition 10.3.1), and a q-difference argument showing the recurrence and the closed form are equivalent (section 10.4). The chapter's problems for these sections extend the Verfahren to a partition U of the alphabet into four kinds of letters (Problems 10.2.2-10.2.4, 10.3.1, 10.4.1, 10.4.2). Which constructions and laws hold as stated, under which hypotheses and with which arguments, and which finite statements admit exhaustive executable witnesses?

**Source pin.** `acow` / representation `acow-ms`: `livre.ps.gz` sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e, matching sources/representations.tsv; downloaded 2026-12-07 over plain HTTP. Chapter 10 begins at manuscript p. 291 = PostScript page 301 (sources/navigation.tsv); the offset of 10 was confirmed on the rendered headings of pp. 298, 299, 315 and 316. Text via Ghostscript `pdfwrite` and `pdftotext -layout`; formulas on pp. 298, 299, 315 and 316 were read on 120 dpi renders because the text layer garbles them. Material used: pp. 291-301 (10.0-10.4) and problems pp. 313-317 (10.1.1-10.4.4). Manuscript pages only; printed 2002 locators are **unknown**. No source text is transcribed beyond identifiers and formula shapes.

**Notation.** The manuscript writes c = (c_1, ..., c_r) for the multiplicity vector, ||c|| = c_1 + ... + c_r, R(c) for the rearrangement class of 1^{c_1} ... r^{c_r}, A_c(t, q) for the (des, maj) polynomial of R(c), A_{c,s}(q) for its t^s coefficient, c + 1_j for c with c_j increased by 1, [n]_q = 1 + q + ... + q^{n-1}.

**Hypotheses to test (frozen list).**
- Q1 (10.1.2)-(10.1.4): boundary values, symmetry, and the two Pascal recurrences of the Gaussian polynomial defined by (10.1.1); (10.1.5) by evaluation at q = 1.
- Q2 Prop. 10.1.1 (10.1.6): [k+n, k] is the q-count of nonincreasing sequences in a k x n box, in both orientations; and Problem 10.1.1's strict-sequence form q^{C(n,2)} [k, n] = sum over k-1 >= a_1 > ... > a_n >= 0.
- Q3 (10.1.7)-(10.1.9): the t^s coefficient of 1/(t; q)_{1+n} is [n+s, s], equal to the q-count of nonincreasing sequences of length s bounded by n.
- V1 Theorem 10.2.1: A_c is symmetric in c; the bold-face swap map is a (des, maj)-preserving bijection R(c) -> R(tau c) for an adjacent transposition tau. Refinement to test: it is an involution.
- V2 (10.2.1): (t; q)_{1+||c||}^{-1} A_c(t, q) = sum_s t^s prod_i [c_i + s, s].
- V3 The Verfahren map (s, a^(1), ..., a^(r)) -> (s', a, w) of pp. 295-296 is a bijection between the two index sets with (10.2.2); Example 10.2.2 is reproduced; (10.2.4) holds.
- I1 Prop. 10.3.1: (10.3.2) and (10.3.3) for every c and j; their equivalence; the slot-labelling lemma (10.3.5)-(10.3.6) with maj* = maj + n_1; Example 10.3.2's table.
- I2 Section 10.4: the coefficient form of (10.2.9) and of the q-difference relations (10.4.3)-(10.4.4) on truncations.
- U1 Problem 10.2.2: the U-Verfahren identity for every partition U = (S_<, S_<=, L_<, L_<=) with S = {1..h}.
- U2 Problem 10.2.4 at t = 1, in coefficient form: A^U_c(1, q) equals the q-multinomial [||c||; c] times q^{sum_{S<=} C(c_i,2) + sum_{L<=} C(c_i+1,2) + sum_{L<} c_i}.
- U3 Problem 10.3.1: both recurrences, with S_<= = L_< = empty and 1 <= h < r.
- U4 Problem 10.4.2: the q-Eulerian specialisation, and its exponential generating function in coefficient form.
- U5 Problem 10.2.1: the column-aware swap is a bijection between semistandard tableaux of a fixed shape with contents c and tau c.

**Decision rules (frozen).**
1. A hypothesis is *computationally supported* only if it holds on every instance of its frozen range. One failure refutes it as stated; the counterexample is recorded and minimised (smallest ||c||, then smallest r).
2. `independently-proved` needs a complete argument written here, located against the source and consistent with the computation; otherwise the standing stays `source-stated` with `computational-evidence`.
3. A finite check never upgrades a general law to proved. Exact integer arithmetic only.

**Frozen ranges (budget).**
- RQ: 0 <= k, n <= 10 for Q1-Q2; n <= 8 and s <= 8 for Q3.
- RC: every vector c with r <= 4 and ||c|| <= 8, and r = 5 with ||c|| <= 6 (zero entries allowed, since R(c) is defined for them). Used for V1, V2, I1, U1-U3.
- RV: for V3, every r <= 3, every c with ||c|| <= 6 and every s <= 4, enumerating the full domain and codomain.
- RU: for U1-U3, every partition U of {1..r} into the four kinds compatible with h, for r <= 3 and ||c|| <= 6, and r = 4 with ||c|| <= 5.
- RT: for U5, every shape with at most 7 boxes and every c with r <= 4.
- Budget: one working session; no external computation; stop at the end of the ranges.

## 1. Runs (2026-12-07)

`check.py` (standard library, exact integers; helpers in `qpoly.py`) was written after section 0 was frozen. Output: `results.txt`, about 30 s on one core. Every frozen hypothesis was run on its whole range. Summary:

| hypothesis | result | range |
|---|---|---|
| Q1 (10.1.1)-(10.1.5) | holds | 0 <= k <= n <= 10 |
| Q2 Prop. 10.1.1 and Problem 10.1.1 strict form | holds | 0 <= k, n <= 10 |
| Q3 (10.1.7)-(10.1.9) | holds | n, s <= 8, series expanded by direct product |
| V1 Thm 10.2.1 and the swap map | holds; the swap is an involution and preserves the whole descent set | RC: 360 460 word instances |
| V2 (10.2.1) | holds | RC, every s <= ‖c‖ + 3 (11 448 instances) |
| V3 Verfahren bijection, (10.2.2), (10.2.4), Ex. 10.2.2 | holds; both composites are identities; example reproduced exactly | r <= 3, ‖c‖ <= 6, s <= 4 (91 805 domain elements) |
| I1 (10.3.2), (10.3.3) | hold; the bracket in (10.3.3) is never negative where A_{c,s-1} ≠ 0 | RC with ‖c + 1_j‖ <= 8 |
| I1 slot lemma (10.3.5)-(10.3.6), Ex. 10.3.2 | holds, with maj* in (10.3.6); (word, slot) -> marked word is a bijection; table reproduced | ‖c‖ <= 7 (325 750 instances) |
| U1 Problem 10.2.2 | holds | RU: 13 132 (c, U) instances, s <= ‖c‖ + 2 |
| U2 Problem 10.2.4 at t = 1 | holds | the same |
| U3 Problem 10.3.1, first recurrence | holds (also for every small j, not only j = h) | RU, 1 <= h < r |
| U3 Problem 10.3.1, second recurrence as printed | **refuted in all 574 instances** | minimal c = (0, 0), h = 1, r = 2 |
| U3 corrected second recurrence (section 2) | holds (also for every large j) | 574 / 2 072 instances |
| U4 Problem 10.4.2 | holds; h = r gives (des, maj) on S_r | r <= 7, every h |
| U5 Problem 10.2.1 tableau swap | holds; involutive | 7 269 tableaux, <= 7 boxes, r <= 4 |

## 2. Finding: the second recurrence of Problem 10.3.1 has the wrong sign on its last term

**As printed (p. 316).** With S_<= = L_< = ∅, small letters {1..h}, large letters {h+1..r}:
(1 − q^{−c_r−1}) A^U_{c+1_r}(t, q) = −(1 − t q^{1+‖c‖}) A^U_c(t, q) − q^{−c_r}(1 − t) A^U_c(tq, q).

**Counterexample (minimal).** r = 2, h = 1, c = (0, 0). R(0, 0) holds only the empty word, so A^U_{(0,0)} = 1. R(0, 1) holds the word 2. Under the problem's convention x_{m+1} = h + 1/2 = 3/2, position 1 is a U-descent because 2 > 3/2, so A^U_{(0,1)} = t q. The left side is (1 − q^{−1}) t q = t q − t. The printed right side is −(1 − t q) − (1 − t) = t q + t − 2. They differ.

**Correction.** Reverse the sign of the last term:
(1 − q^{−c_j−1}) A^U_{c+1_j}(t, q) = −(1 − t q^{1+‖c‖}) A^U_c(t, q) + q^{−c_j}(1 − t) A^U_c(tq, q), for every large letter j (not only j = r).
Multiplying by −q^{c_j+1} gives the sign-free form (1 − q^{c_j+1}) A^U_{c+1_j} = q^{c_j+1}(1 − t q^{1+‖c‖}) A^U_c(t, q) − q (1 − t) A^U_c(tq, q). On the counterexample: −(1 − t q) + (1 − t) = t q − t. ✓

**Derivation (from Problem 10.2.2 / 10.4.1).** Write F_c(t) = A^U_c(t, q)/(t; q)_{1+‖c‖} = Σ_s t^s B_s(c). With S_<= = L_< = ∅, Problem 10.2.2 gives B_s(c) = Π_{i small} [c_i + s, c_i] · Π_{i large} q^{C(c_i+1, 2)} [s, c_i]. For a large j the factor changes by [c_j + 1] B_s(c + 1_j) = q^{c_j+1} [s − c_j] B_s(c), i.e. (1 − q^{c_j+1}) B_s(c + 1_j) = (q^{c_j+1} − q^{s+1}) B_s(c). Summing against t^s: (1 − q^{c_j+1}) F_{c+1_j}(t) = q^{c_j+1} F_c(t) − q F_c(tq). Multiply by (t; q)_{2+‖c‖}, using (t; q)_{2+n}/(t; q)_{1+n} = 1 − t q^{1+n} and (t; q)_{2+n}/(tq; q)_{1+n} = 1 − t. This gives the sign-free form. For a small j the same computation, with [c_j + 1] B_s(c + 1_j) = [c_j + 1 + s] B_s(c), gives the printed first recurrence for every small j. Standing: derived from Problem 10.2.2, which is itself source-stated with computational evidence (U1), plus direct computational evidence on RU. The counterexample to the printed form needs nothing but the definitions.

The author's errata (`acow-errata`) were not re-read for this; the previous ch. 10 investigation recorded that they have no chapter 10 entry. Whether the 2002 printing has the same sign is **unknown**.

## 3. Arguments (independent proofs)

**P1. The swap map of Theorem 10.2.1 preserves the descent set and is an involution.** Fix i. Call a factor (i+1) i of w bold. Two bold factors cannot overlap, because a position cannot hold both i and i + 1. In a maximal run of non-bold letters from {i, i+1}, an (i+1) is never directly followed by i (that pair would be bold), so the run has the form i^a (i+1)^b; the map replaces it by i^b (i+1)^a. Descents:
- inside a run there are none, before or after;
- at a bold pair the letters are unchanged;
- left of a run stands a letter y outside {i, i+1} or a bold i. If y ∉ {i, i+1} then y > i ⇔ y > i + 1, so whether y is a descent does not depend on the first letter of the run. A bold i is never a descent before i or i + 1;
- right of a run stands z ∉ {i, i+1} or a bold i + 1. For z ∉ {i, i+1}, the last letter (i or i + 1) exceeds z ⇔ z < i. Before a bold i + 1 there is no descent.
So the descent set is unchanged, hence des and maj. After the swap no new factor (i+1) i appears: inside a run i^b (i+1)^a it cannot, and at a run boundary the neighbour is a bold i on the left (followed by i or i + 1) or a bold i + 1 on the right (preceded by i or i + 1), or a letter outside {i, i+1}. Hence the bold pairs of w' are those of w, and applying the map to w' undoes it. It is a bijection R(c) → R(τc) for τ = (i, i+1). Theorem 10.2.1 follows, since adjacent transpositions generate the symmetric group. The source says "clearly"; this is the omitted argument. Checked in V1.

**P2. The Verfahren is a bijection with (10.2.2).** Forward: sort the columns (a_{i,j} over i) into nonincreasing top order, keeping the original order among equal tops. The original column order has nondecreasing bottoms, so equal tops have nondecreasing bottoms. Hence x_k > x_{k+1} ⇒ y_k > y_{k+1}, which is (10.2.4). With z_k the number of descents of w at positions ≥ k, z_k − z_{k+1} = [x_k > x_{k+1}] <= y_k − y_{k+1}, so a = y − z is nonincreasing. Also a_m = y_m ≥ 0, and a_1 = y_1 − des w <= s − des w = s'. So (s', a, w) lies in the codomain. Since Σ_k z_k = Σ over descents d of #{k <= d} = maj w, the weights satisfy Σ y = ‖a‖ + maj w. Inverse: given (s', a, w), set y = a + z. Then y_k − y_{k+1} = (a_k − a_{k+1}) + [x_k > x_{k+1}] ≥ 0, with equality only when x_k <= x_{k+1}. So the columns (y_k, x_k) are already in the order the forward sort produces. Splitting y by bottom letter gives blocks a^(i) that are nonincreasing, bounded above by y_1 = a_1 + des w <= s' + des w = s and below by a_m ≥ 0. The sorted order of a multiset of columns (top decreasing, bottom increasing on ties) is unique, so the two maps are mutually inverse. The source says "completely reversible"; this is the verification. Checked in V3 on the full finite domains.

**P3. Slot lemma (10.3.5)-(10.3.6).** Let w ∈ R(c) have s descents. Let g(k) be the number of green slots strictly to the right of slot k, that is, the number of descents d > k plus the number of positions p > k with x_p = 1. Green slots are labelled right to left, so a green slot k gets label g(k). Insert a marked 1 at slot k (between x_k and x_{k+1}), giving v, and let n_1 be the number of 1s of w at positions > k. Descents of w at positions > k move one place right, so they add #(descents > k) to maj. Then:
- slot 0, or x_k = 1, or x_k > x_{k+1}: no descent is created or destroyed (at a descent slot x_k > 1 still exceeds the new 1, and 1 <= x_{k+1}). So des v = s and maj* v = maj v + n_1 = maj w + g(k);
- red slot k ≥ 1 (x_k > 1 and x_k <= x_{k+1}, or k = m): a new descent appears at k. So des v = s + 1 and maj* v = maj w + k + g(k). There are 1 + s + c_1 green slots, and slot 0 is green, so the number of red slots among 1..k−1 is (k − 1) − (c_1 + s − g(k)). The red label is therefore c_1 + s + 1 + (k − 1) − (c_1 + s − g(k)) = k + g(k).
So maj* v = maj w + label in every case, and des increases exactly at labels > c_1 + s. Deleting the marked letter inverts the insertion, so (w, slot) ↦ v is a bijection onto the 1-marked words. The source says "it may be verified"; this is the verification. Checked in I1c.

**P4. Proposition 10.3.1.** By P3, the words of R(c) with s descents contribute q^{maj w}[c_1 + s + 1] to the marked count with s descents. Those with s − 1 descents contribute q^{maj w} q^{c_1+s} [m − c_1 − s + 1] through their red labels c_1 + s, ..., m. Marking each of the c_1 + 1 ones of a word of R(c + 1_1) gives n_1 = 0, ..., c_1, so the marked count is [c_1 + 1] A_{c+1_1,s}. This is (10.3.4), the j = 1 case of (10.3.3); Theorem 10.2.1 moves any j to position 1. (10.3.2) and (10.3.3) are equivalent: the t^s coefficient of (10.3.2) is (1 − q^{c_j+1}) A_{c+1_j,s} = (1 − q^{c_j+1+s}) A_{c,s} − (q^{1+‖c‖} − q^{c_j+s}) A_{c,s−1}; divide by 1 − q. Two cross-references in the manuscript proof are loose: p. 298 says "only (10.3.4) is to be proved" before (10.3.4) is displayed as the j = 1 case, and p. 299 ends "This now proves relation (3.4)" for (10.3.4). They are typographical; the mathematics is unaffected.

**P5. Section 10.4.** In the coefficient of u^c, the q-difference relation (10.4.3) with respect to u_i reads (1 − q^{c_i}) A_c(t)/(t; q)_{1+‖c‖} = A_{c−1_i}(t)/(t; q)_{‖c‖} − q^{c_i} A_{c−1_i}(tq)/(tq; q)_{‖c‖} for c_i ≥ 1. Multiplying by (t; q)_{1+‖c‖} gives (10.3.2) for c − 1_i, so (10.3.2) for all c and j is equivalent to (10.4.3) for all i. The rest of the section is the uniqueness argument. F_s = G_s (u; q)_{s+1} is invariant under u_i ↦ u_i q; a coefficient F_{s,c} with some c_i > 0 then satisfies F_{s,c} = q^{c_i} F_{s,c}, so it is 0; and F_{s,0} = 1 because A(t, q, 0) = 1/(1 − t). Each step was rechecked; the (10.4.4) step uses (u_i; q)_{s+1} = (1 − u_i)(u_i q; q)_s and (u_i q; q)_{s+1} = (u_i q; q)_s (1 − u_i q^{s+1}). Section 10.4 therefore proves (10.3.2) ⇒ (10.2.9) without the Verfahren, as claimed. No defect was found.

**Not proved here.** Problem 10.2.2 (U1) is checked but not proved: the source says the Verfahren carries over "almost verbatim" and cites Foata–Krattenthaler 1995. U2 then follows by the t → 1 limit of Problem 10.2.4, and U4 is U1 at c = 1^r. Its exponential form follows by the binomial theorem, since Σ_h C(r, h) x^{r−h} y^h [s+1]^h (q[s])^{r−h} = (x q [s] + y [s+1])^r. Problem 10.2.1 (U5) is the Bender–Knuth involution; its argument parallels P1 but is not written out here.

## 4. Standing (frozen 2026-12-07)

| statement | standing |
|---|---|
| Q1-Q3, Prop. 10.1.1, Problem 10.1.1 forms | source-stated (proof in source for 10.1.6), computational-evidence |
| Thm 10.2.1 and the swap map (descent set preserved, involutive) | independently-proved (P1), computational-evidence |
| (10.2.1), (10.2.9) and the Verfahren bijection | independently-proved (P2), computational-evidence |
| Slot lemma, Prop. 10.3.1 | independently-proved (P3, P4), computational-evidence |
| Section 10.4 equivalence | independently-proved (P5) |
| Problems 10.2.2, 10.2.4 (t = 1), 10.3.1 first recurrence, 10.4.1, 10.4.2 | source-stated (exercise), computational-evidence |
| Problem 10.3.1 second recurrence as printed | **refuted** (section 2; minimal counterexample by hand) |
| Corrected second recurrence | derived from Problem 10.2.2 (section 2), computational-evidence |
| Problem 10.2.1 tableau swap | source-stated (exercise), computational-evidence |
| Problems 10.4.3, 10.4.4 (tableaux, Schur-function method) | not examined: they depend on Problem 6.5.1 and chapter 6 |

No second reader has scrutinised P1-P5 or the correction.
