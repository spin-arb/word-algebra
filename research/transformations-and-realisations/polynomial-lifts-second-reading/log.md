# Second reading: polynomial lifts, finite-rank observation spaces and stable envelopes

- **Investigation:** `transformations-and-realisations--polynomial-lifts-second-reading` (claude, second reader; not an author of the reviewed record)
- **Reviewed record:** `library/laws/polynomial-lifts-and-stable-envelopes.md` as of master `88edcfa1`, sha256 `dee8650a3a086f1cd34f40822f15a893199e3bbe4963a69244902197f7ae1470`; proofs P1–P8 in `research/transformations-and-realisations/polynomial-lifts-and-stable-envelopes/README.md`, sha256 `ad6ed090a1f5b96ef611d24f14058165ccd331268796a801ff1ae97727a0b5e5` (last changed at `2d0c7931`).
- **Frozen rule (set before reading).** Read every proof P1–P8 line by line against the hypotheses of the law it supports (L1–L8). For each law record one verdict: *accepted* (the argument proves the statement under its stated hypotheses), *accepted with correction* (the conclusion stands but the statement or argument needs a stated repair), or *objection* (a step does not prove the statement; the original wording is kept and the objection recorded). Finite checks are evidence, never proof; a law is not accepted because its tests pass. Rerun the frozen V1–V10 unchanged; write independent checks sharing no code with the original, where they give evidence the frozen checks do not. Budget: one session, no more than two hours of computation.

## 0. Frozen checks rerun

`python3 verify_all.py` at `88edcfa1`: exit 0, all ten checks pass, and every count in `results.txt` reproduces exactly (only timings differ). The independent checks R1–R7 (`independent_checks.py` → `independent_checks.txt`; standard library only, no import from the original code) all pass. They are described under each law.

## 1. Verdicts by law

### L1 — sharp return/hitting bounds, exterior grading, Key's bound: **accepted with correction (NFSR contrast)**

- Part (a) is correct over any field. The recurrence of the orbit sequence divides X^ord(T) − 1, so its constant term is nonzero, and evaluating at t = 0 gives τ_B(x) ≤ deg μ_x ≤ L. The initial-window argument gives the hitting test. The boundary cases B = ∅ and B = X are right.
- Part (b) is correct. T* is a degree-preserving ring automorphism of P(F_2^d), and gr P ≅ Λ•V* because ℓ² = ℓ drops degree. Translations act trivially on the graded pieces, so the graded action is Λ^j A*. The −1 drop is valid because evaluation at 0 is A*-invariant for linear A. The F_q remark is right: the leading-form ideal of (x_i^q − x_i) is (x_i^q) = (v^q : v ∈ V*) by Frobenius linearity over F_q, and ∏(1 − ℓ_i^{q−1}) has reduced leading form ∏ℓ_i^{q−1}.
- **Objection to the stated proof of the NFSR contrast.** The record calls "Ω(φ^d) NFSR de Bruijn gaps" independently proved. P1 supports it only with V10, a greedy search for d = 7…10, and gives no general argument. Before this reading the asymptotic claim had finite evidence only. The V10 ratios (36/34, 55/55, 83/89, 126/144 against F_{d+2}) fall with d and do not suggest a rate on their own.
- **Repair (second reader's proof).** Let g*(d) be the largest gap between visits to B = {x_0 = x_1 = 0} on a cycle of a nonsingular span-d FSR. Then **L_d + 1 ≤ g*(d) ≤ F_{d+2} + d − 1**, where L_d is the d-th Lucas number. So g*(d) = Θ(φ^d) and the claim Ω(φ^d) holds.
  - *Extension lemma.* Every simple cycle C of the de Bruijn graph B(2,d) lies in a nonsingular FSR x ↦ (x_1, …, x_{d−1}, x_0 ⊕ g(x_1 … x_{d−1})). Conjugate states 0y and 1y share the successors y0 and y1. If ay → yb lies on C, set g(y) = a ⊕ b. If (1−a)y also lies on C, its successor must be y(1−b), because yb already has its unique C-predecessor. Define g arbitrarily elsewhere.
  - *Upper bound.* A gap-g cycle is a cyclic word with exactly one cyclic occurrence of 00 and g distinct d-windows. Exactly d − 1 windows contain that 00. The rest are 00-free d-words, of which there are F_{d+2}.
  - *Lower bound.* Let H be the subgraph of the order-(d−1) golden-mean Rauzy graph whose edges are the 00-free d-words not of the form 0…0. For each vertex, out-degree = in-degree = 1 + [vertex = 1^{d−1}], so H is balanced. Appending 1s reaches 1^{d−1} from every vertex, so H is weakly connected and therefore Eulerian. It has F_{d+2} − F_{d−2} = L_d edges. An Euler circuit of H is a closed trail, hence a simple cycle of length L_d in the order-d graph, and its emitted word U is cyclically 00-free. Insert one 0 before some 0 of U, which is necessarily preceded by 1. The new window ending at the inserted 0 replaces the old window ending at the displaced 0. Every window starting at the inserted 0 contains 00. Every other window is unchanged. So the windows stay distinct, B is visited exactly once, and the gap is L_d + 1. By the extension lemma this cycle belongs to an NFSR. ∎
  - *Evidence.* R3a builds this cycle for d = 3…22: windows distinct, one visit, gap L_d + 1 (for example 15,128 at d = 20 against D_RM(20,2) = 211). R3b finds the exact g*(d) by exhaustive search for d ≤ 8: 7, 11, 16, 24, 36, 55, which lie inside the proved bounds. V10's values at d = 7 and 8 (36 and 55) are therefore optimal.
  - *Standing.* This repair is independently proved by the second reader and has not itself been second-read.

### L2 — five-level hierarchy and separation family: **accepted with a proof-text correction**

- The general chain is correct: μ_{A*,1_B} = lcm_x μ_x, together with invariance of RM(k,d).
- The family computation is correct, but P2 justifies the interleaved term with a false identity, Σ s_{2m}X^{2m} = (Σ s_m X^m)². Over F_2 the right-hand side equals Σ s_m X^{2m}.
- Correct argument: u_t = v_{t/2} for even t and 0 for odd t, where v has minimal polynomial f_d (a 2-decimation of an m-sequence is a shift of it). Writing v_m = Σ c_i ρ_i^m, we get u_t = Σ c_i (1+t) σ_i^t with σ_i² = ρ_i. The factor (1+t) needs double roots, so μ_u = ∏(X − σ_i)² = f_d(X)², of degree 2d. The conclusion is unchanged.
- I checked the generalized-eigenspace argument for deg μ on RM(2, d+2). The eigenvalue-1, α^{2^i} and α^{2^i+2^j} parts are separately invariant and have nilpotency 2, 2 and 1, as stated. The itinerary count 3·2^d − 1 is correct.
- R4 recomputes all five invariants with independent code for d = 3…7, extending V2 by one dimension: (14, 15, 37, 46, 383) at d = 7.

### L3 — three collapses: **accepted with corrections (one boundary counterexample, two non-strict cases)**

- (1) Block rotation is correct, including the independence argument through the witnesses v^{(t)}.
- (2) The Jordan block result is correct. I checked x_i(A^t e_{d−1}) = C(t, d−1−i) and the Lucas evaluation; the odd binomial sum gives (A* − I)^{2^r−1}f ≠ 0.
- (3) The subfield law is correct for d ≥ 3. The weight-2 coefficient in P3 omits a nonzero factor γ1^{2^{r2}−2^{r1}}, which does not change the vanishing criterion.
- **Counterexample at d = 2.** The hypotheses do not exclude d = 2. Then e = 2 = d and B_00 = {0}, so 1_B = 1 + x³ lies in the eigenvalue-1 space and dim O_lin = 1, while the formula gives 1 + d²/4 = 2. The weight-2 exponent 3 coincides with 2^d − 1. Repair: add the hypothesis d ≥ 3. At d = 2 the three affine cosets happen to agree with the formula: each is a nonzero point, with dimension 3 = 2^d − 1. R1a checks every (d, e, coset) for d = 2…6, and this is the only mismatch.
- **"Strictly inside Key's bound" is not always strict.** For B_00, d²(e−1)/(2e) = C(d,2) exactly when e = d, so dim O_lin = D_RM(d,2) with no collapse (R1b: (d,e) = (3,3), (4,4), (5,5), (6,6)). The affine cosets then attain D_RM − 1, which is the linear-map bound of L1. For F_{2^k}-hyperplanes with k = 1, 1 + (d/k)^k = 1 + d = D_RM(d,1). The collapse is strict exactly when e < d, and when k ≥ 2 respectively (for k ≥ 2, (d/k)^k < C(d,k) because d > k). The exact formulas are unaffected; only the heading overstates.

### L4 — algebraic duality of guarded selection: **accepted with a clarification**

- Finite Stone duality, the factor correspondence, guard membership, T_B* acting as an automorphism, and dim O_alg = |ι_B(X)| are all correct. The primitive-hyperplane blow-up is correct because ℓ(A^t x) is injective in x when d_obs = d.
- *Clarification.* "Minimal guarded-stable algebra" must mean the minimal T*-invariant unital algebra containing 1_B. Equivalently, on B it is the minimal T_B*-invariant algebra *containing the guards g_t*. For x ∈ B the bi-infinite B-itinerary and the bi-infinite sequence of T_B return times determine each other, so the atoms coincide. Without "containing the guards", the minimal T_B*-invariant algebra containing 1_B|_B = 1 is just F.
- R7 checks dim O_alg = #itineraries by product closure on 30 random systems.

### L5 — maximal degree d − 2 for companion inductions: **accepted (one trivial hypothesis)**

- The monomial-witness argument is correct, including the d = 3 case (M = x_2). So is the balancedness upper bound, which needs m = d − 1 ≥ 2. The x̃ change of variables for B_1 is valid.
- The reduction to the observable quotient is valid: the quotient is in companion form in the coordinates y_i = ℓ(A^i x), and precomposing with the surjective affine map π preserves degree.
- *Hypothesis.* The general bound deg T_{B_c} ≥ max(1, m − 2) needs d ≥ 2. At d = 1, B_c is a point and T_{B_c} has degree 0.
- R5 computes the degree directly from the ANF of the induced map for all 1,016 (invertible companion polynomial, c) cases with d = 3…9, extending V5 from d ≤ 7. Every case gives d − 2.

### L6 — exponential linear-complexity blowup: **accepted (bounds proved); objection to the Blackburn attribution**

- The proof of 2^{d−2} + 1 ≤ dim O_lin(T_{B_1}, B') ≤ 2^{d−1} − 1 is correct. The run 1^{d−1} occurs once in u, so the least period is 2^{d−1}, the minimal polynomial is (X+1)^L with L > 2^{d−2}, and the even weight 2^{d−2} gives the upper bound.
- **Objection.** P6 asserts that Frobenius conjugacy makes u (output s_{t+1} whenever s_t = 1) a phase-shifted self-shrinking sequence, so that Blackburn's (1999) bound 2^{d−1} − (d−2) "also applies". This is false in general. The self-shrinking generator pairs s_i with s_{i+2^{d−1}}, not with s_{i+1}.
- R2b compares u with every self-shrinking sequence of every degree-d m-sequence, up to cyclic shift. They coincide for d = 3 and 5 (all primitive polynomials) and for no primitive polynomial when d = 4, 6, 7 or 8.
- u is a *generalized* self-shrinking sequence in the sense of Hu–Xiao (2004), with G = the shift-by-one of the m-sequence. The bound 2^{n−1} − (n−2) is stated for generalized self-shrinking keystreams as Theorem 1 of Zhang, Wu, Feng and Bao (ICICS 2004), but that paper omits the proof. A 2013 arXiv paper by Fúster-Sabater (arXiv:1309.1319) gives only a cruder bound for the generalized family. Both were located by web search and not read in full.
- **Standing of the sharper bound.** Computational evidence: R2a checks every primitive polynomial for d = 3…13 (630 at d = 13) using Games–Chan, cross-checked with Berlekamp–Massey up to d = 8. LC(u) ≤ 2^{d−1} − (d−2) holds throughout and is attained at every d. The bound is also source-stated for the generalized family with an omitted proof. It does **not** follow from Blackburn's self-shrinking theorem as P6 claims.

### L7 — exact classification of affine hyperplane inductions: **accepted**

- The block decomposition A = (Ā, A_K, φ) is valid because K = W^⊥ is A-invariant. So is the joint-affinity criterion (i)–(iii): any y-dependence of L(y) creates y·k monomials.
- I checked by hand: m ≥ 4 is excluded via L5; the two degree-2 polynomials and both c give the stated Δt; for m = 3 both τ = 1 and τ = 2 occur, so A_K = id is forced; the excursion-partition argument shows Σ Φ = Σ over the unvisited fixed point; and the cocycle condition does not depend on the lift.
- The O(d³) complexity claim is right; τ ≤ 4 holds for m ≤ 3.
- R6 implements the criterion independently (Krylov basis, brute-force fixed-point lift) and compares it with a direct affinity test of the induced map: all of GL_4(F_2) with ℓ = e_0 and both c (40,320 cases, which covers all pairs up to conjugacy), 1,800 random cases in GL_5–GL_7, and 1,500 structured small-m cases in GL_5–GL_7 (971 affine). There are no mismatches.

### L8 — constant-on-orbits stability and cost separation: **accepted (item 1); items 2–3 qualitative**

- Item 1 is correct: B_r is T_B-invariant, so g_r is T_B*-fixed, and T_B* acts on g_r(V|_{B_r}) as (T*)^r.
- Item 2 is immediate: given τ, both T_B and the emitted word are linear.
- The quantitative obstruction ⌈(3/2)^{m−1}⌉ it "dissolves" is Theorem 6 of an external journal note (lmmx/mibz2@8ada2f4d). That theorem was not re-read here and remains source-stated at that pin.
- Item 3 compares costs. It is a correct observation rather than a theorem.

## 2. Summary of standing changes

| law | second-reader verdict | change to record |
|---|---|---|
| L1 | accepted with correction | NFSR contrast now carries the proved bounds L_d+1 ≤ g* ≤ F_{d+2}+d−1 (second-reader proof, not second-read) |
| L2 | accepted (proof-text slip corrected) | none to statement |
| L3 | accepted with corrections | (3) codim-2 law needs d ≥ 3 (d = 2 counterexample); strictness fails at e = d and at k = 1 |
| L4 | accepted, clarified | "minimal guarded-stable" means containing the guards |
| L5 | accepted | general bound needs d ≥ 2 |
| L6 | bounds accepted; attribution objection | 2^{d−1}−(d−2): computational evidence d ≤ 13 + source-stated for GSS (proof omitted in source); not via Blackburn |
| L7 | accepted | none |
| L8 | item 1 accepted; Theorem 6 dependency source-stated | none |

## 3. Next actions

- A second reader for the L1 repair proof. It is short and self-contained.
- A proof of LC(u) ≤ 2^{d−1} − (d−2) for the shift-one generalized self-shrinking sequence. One option is a binomial-sum argument, following Blackburn's method, applied to the pair (s_t, s_{t+1}).
- The exact value of g*(d). The exhaustive values 7, 11, 16, 24, 36, 55 for d = 3…8 lie between L_d + 1 and F_{d+2} + d − 1. The upper bound is attained at d = 3 and 4.
