# Second reading: local cyclic-order realisability (L1–L10) and assembly constructions

- **Investigation:** `transformations-and-realisations--second-reader-local-cyclic-orders`; mechanism `review:local-cyclic-order-realisability`.
- **Reviewed at pin:** `origin/master` `88edcfa1d20f6848250c9e857fb626fcf32c0472`:
  `research/transformations-and-realisations/local-cyclic-orders-realisability/README.md` (proofs P1–P8),
  `library/laws/local-cyclic-order-realisability.md` (L1–L10), `library/constructions/local-cyclic-order-assembly.md` (Constructions 1–3).
- **Reader:** a participant other than the author (author recorded as `antigravity` in the original delta). Nothing in the original investigation directory is modified; corrections are applied to the two library records and recorded here.

## Frozen rule (fixed before reading)

1. Read every proof P1–P8 line by line against the hypotheses stated in the library records; for each, record **agree**, **agree after repair** (state the repair and whether the conclusion changes), or **objection**.
2. Check boundary cases (`n_j = 1, 2`, `k = 1`, `r = min(n_a, n_b)`), quantifier scope (universal versus existential claims), complexity claims and stated numbers.
3. Rerun the frozen checks C1–C10 and compare with the stored `results.txt`.
4. Write an independent checker from the definitions only (no imports from `local_cycles.py` / `verify_all.py`; local cycles computed by literally sorting rotations) and run frozen checks R1–R10 (listed in `independent_check.py`). A finite check is recorded as computational evidence only. It never counts as a proof.
5. Budget: one session. Open problems may be probed, but only with bounded, frozen probes.

## Verdicts by proof

| Proof | Claim(s) | Verdict | Notes |
|---|---|---|---|
| P1 | L1 (Θ bijection) | **agree** | The induction for `W(i) ≤ W(j)`, the primitivity argument (`ψ^q` is an order-preserving self-bijection of `E_0`, hence the identity, giving a short cycle) and the inverse are complete. |
| P2 | L2 / Theorem A | **agree after minor completion** | The claim that `G_x(w)` is primitive is used without proof. It is immediate: a period `q` of the gap sequence gives `w = (x u_0 ⋯ x u_{q-1})^{n_x/q}`. The comparison argument is correct because `u_0 x` and `v_0 x` cannot be prefixes of one another. In (3), primitivity of the reconstructed word follows from P1 applied to the gap alphabet. |
| P3 | L3 | **agree** | Shift sums check: `Σ_i #{j∈Des: j<i} = comaj`, `Σ_j #{i∈Des: i≥j} = maj`. The order isomorphisms `b^d ↔ d` (`<`) and `a^e ↔ e` (`>`) are correct. For `n_x = 1` the formula gives 1 (`a b^{n_b}`). |
| P4 | L4 / Theorem C | **agree** | The sub-block layout (`aa`-rows before `ab`-rows; `ba` before `bb`) and the lower bound are correct. All three cases of the equality argument close. Each shows that a proper nonempty interval is σ-invariant, which contradicts single-cycle-ness. The excluded case `n_a = n_b = r ≥ 2` is periodic, as stated. |
| P5 | L5 / Theorem D | **agree, with a convention made explicit** | The exit map τ must use the **zero-step convention**: τ(e) = e when e already lies in the exit set. The construction record's phrase "iterating … until first hitting X" allows this reading. The proof of necessity needs it, because `ψ(x) ∈ E_b ∩ B_ba` goes straight back to `B_a`. My independent implementation uses this convention and agrees exactly with the image (R1). Sufficiency: block monotonicity, first-return equality via equal standardisation, and the single-cycle argument are all complete. |
| P5 | L6 / Theorem E (injectivity, `R = L`) | **agree** | Injectivity is immediate from C + D. |
| P5 | L6 saturation set | **agree after repair of the argument** | **Objection to a step:** the proof asserts that the ratio `U/P` (`U = C(N,n_a)/N`, `P = (n_a−1)!(n_b−1)!`) "strictly decreases whenever either coordinate increases". This is **false**: raising the smaller coordinate of an unbalanced vector can increase it, e.g. `U/P(3,100) ≈ 9.2·10⁻¹⁵⁴ < U/P(4,100) ≈ 7.9·10⁻¹⁵³`. **Repair:** go from (3,3) to (m,m), m = min, along the diagonal, then raise the larger coordinate. Every step raises a coordinate j ≥ 3 with multiplier `(n_a+n_b)/(j+1) < 2 < 3 ≤ j` on U against `j` on P. So `U/P < 1` for all `n_a, n_b ≥ 3`, and the **conclusion stands**. The cases `n_b ∈ {1,2}`, `n_a ≥ 3/4` are covered by alphabet reversal (not stated, trivial). The saturation set was confirmed again independently for N ≤ 14 (R1). |
| P6 | L7 (Corollary F; (3,3) minimality) | **agree; presentation repaired** | The exit-map standardisations `(n−2, 0, …, n−3)` and `(1, …, n−2, 0)` were recomputed by hand. The minimality argument is correct (`|C_1| = |C_2| = 1` means any marginal-vs-joint gap needs `n_a, n_b ≥ 3`). But the log presents it inside a self-interrupted passage (`wait —`, a retracted `(2,4)` remark). The clean statement is: if `|C_{n_a}| = 1`, any marginally realisable `σ_b` is realised together with the unique `σ_a` by an element of its own fibre; symmetrically for `n_b`. Independently, R10 lists every binary gap vector with N ≤ 11: all have both coordinates ≥ 3, and (3,3) is the least. |
| P6 | L8 (Prop. 2, Christoffel) | **agree** | The "subtract `n_a` while in `B_b`" / "add `n_b` while in `B_a`" argument is correct for all coprime `n_a, n_b`. The BWT computation `L[i] = F(ψ^{-1}(i))` gives `b^{n_b}a^{n_a}`. That this necklace is the Christoffel class is source-stated (Mantaci et al. 2003). R4 confirms the pure-rotation pair for all 63 coprime pairs with N ≤ 14. |
| P7 | Prop. 3 (alphabet reversal) | **agree; proof supplied** | The log gives the statement and a `□` but no argument. Proof: rotations are distinct and of equal length, so reversing the letter order reverses their lexicographic order exactly (`i ↦ N−1−i`). Hence `ψ' = ρψρ` with `ρ(i) = N−1−i`, blocks are reversed, local ranks map by `u ↦ m−1−u`, and each first return becomes `rev(σ)`. R5 confirms this. |
| P8(1) | L9 non-injectivity for k ≥ 3 | **agree for the existential statement; universal reading not proved** | The proof establishes non-injectivity at (1,1,1), (2,2,2), (3,3,3). The library's phrase "For k ≥ 3, Φ_n is non-injective" can be read universally, but no proof is given for that. The second reader adds: (i) a proof for every `(1,1,m)`, m ≥ 1, since `abc^m` and `ac^mb` have gap necklaces `[ab, ε^{m−1}]`, `[ba, ε^{m−1}]` with the same order pattern (`ab, ba ≺_c ε`), hence equal `σ_c` by Theorem A(2); (ii) computational evidence (R7) that Φ is non-injective on **every** ternary Parikh vector with N ≤ 10. The universal statement remains a **conjecture** with that evidence. |
| P8(2) | `aabbcab` in (3,3,1) | **agree** | R6. |
| P8(3) | Asymptotic non-surjectivity | **agree after numerical correction** | The bound and the limit are correct. The stated value `L(6,6,6) = 953,216` is **wrong**: Möbius inversion gives `(17,153,136 − 1,680 − 90 + 6)/18 = 952,854`. The pigeonhole conclusion `952,854 < 1,728,000` is unchanged. |
| P8(4) | L10 / Theorem G | **agree after repair of the case split** | **Objection to a step:** the proof says the constraints leave "four cases" and lists (0,2,3), (3,1,1), (2,0,3), (3,0,2), (2,1,2). It **omits `(m_-, m_0, m_+) = (1,1,3)`**. Repair: then g_2, g_3, g_4 = c a^{k_i} with distinct k_i (≥ 0+1+2 = 3 extra a's) and g_0 = a^j with j ≥ 1, needing ≥ 4 a's out of 3, so the case is impossible. Cases with m_0 = 1, m_- = 0 (m_+ = 4) and m_0 = 0 with m_± > 3 are excluded by `m_± ≤ 3`. With the repair, the enumeration is complete and the 8 gap tuples match the exhaustive σ_b-fibre (R6: exactly 8 necklaces, 2 with σ_a = (0 1 2), both forcing σ_c = (0 1 2)). The second triple follows by Prop. 3. The N ≤ 10 part ("n_i ≤ 2 ⇒ pairwise = global") is correct. The minimality across N = 11 is computational evidence and is reproduced by R6 (gap vectors exactly (3,5,3), (5,3,3), (3,3,5), with 2, 6, 6 gaps; (4,4,4) surjective). |

**Construction record.** Construction 1's O(N) complexity is correct: τ-paths in `A_aa`, `B_bb` are disjoint and each index is visited a bounded number of times, and standardisation over values in `[0, N)` is a counting sort. For Construction 3, block-monotonicity of the candidate ψ follows from sub-block order plus the stay-block descent filter, and completeness holds because every realising ψ determines its `R` and entry partition. Its worst-case exponential runtime is stated, not proved optimal, which is correct. The boundary paragraph's `n_a = 1` case is right (r_lo = 1 + max Des(σ_b) ≤ 1 forces Des = {0}, the unique such cycle being `(0, n_b−1, …, 1)`).

## Frozen checks

- **C1–C10 rerun** at the pin: `ALL FROZEN CHECKS C1-C10 PASSED`. The output equals the stored `results.txt` apart from one blank line.
- **Independent R1–R10** (`independent_check.py` → `results.txt`, 0 failures):
  - R1/R2: binary N ≤ 14 (2,536 necklaces). Injectivity, `r = r_lo`, and Theorem D's criterion equal to the image on all pairs with N ≤ 11. Saturation set as stated. First (C1)/(C2) independence at (3,4). Single-block counts.
  - R3: Corollary F for 3 ≤ n ≤ 10.
  - R4: Christoffel pairs.
  - R5: alphabet reversal (binary N ≤ 12, ternary N ≤ 9) and the word-reversal witness.
  - R6: the ternary gap table for every vector with all n_i ≥ 3 and N ≤ 11, plus (4,4,4).
  - R7: ternary non-injectivity for every vector with N ≤ 10.
  - R8: (5,5,5).
  - R9: C1-only versus C2-only counts.
  - R10: binary marginal-vs-joint gap vectors.

## New results from the second reading

1. **Open question 3 settled at n = 5 (computational evidence, exhaustive):** (5,5,5) is **not surjective**. All `L(5,5,5) = 50,450` necklaces were enumerated. The image has **10,590 of 13,824** triples, and the largest fibre has size 90. The original module (`local_cycles.local_cyclic_orders`) gives the same image size 10,590 on the same enumeration. So for balanced ternary `(n,n,n)`, surjectivity holds for n ≤ 4 and fails for n = 5 and n = 6.
2. **(C1)-only = (C2)-only extended:** the equality holds for every `2 ≤ n_a ≤ n_b`, `n_a + n_b ≤ 13`, `(n_a−1)!(n_b−1)! ≤ 400,000` (R9; e.g. (6,7): 764 = 764; (5,8): 378 = 378). Status is still computational evidence.
3. **Scoped failure (probe S1, `symmetry_probe.py` → `symmetry_probe.txt`):** a natural sufficient explanation would be a per-block involution on the joint law of (std σ|exit block, std τ), stratified by block size, `r_x` and r. Swap, swap+invert and invert are each **not** symmetries (thousands of asymmetric strata for m ≤ 8). Any proof of the equality must therefore couple the two blocks through `r_lo = max(r_a, r_b)` or use a different bijection.

## Standing after this reading

- L1–L8: independent proofs **checked by a second reader** (this log), with the repairs above. L8's Christoffel identification remains source-stated.
- L9: asymptotic part and witnesses checked, with `L(6,6,6)` corrected. Universal non-injectivity for k ≥ 3 is **conjecture** with the R7 evidence, plus a proof for the `(1,1,m)` family.
- L10: proof checked after the case-split repair. The N = 11 minimality remains computational evidence, reproduced independently.
- Constructions 1–3: checked.
