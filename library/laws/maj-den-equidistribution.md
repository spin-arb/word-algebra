```toml
id = "maj-den-equidistribution"
kind = "law"
notation = "des, maj, exc, den, inv, imv on words over X = {1..r}; Gamma (standard circuit); Delta (well-factorised circuit); phi, Psi"
standing = "independently-proved"   # transport via invariance; the closed form of den (Thm 10.11.2) is only source-stated + computational-evidence
statement = "On every rearrangement class, exc w = des phi(w) and (exc, den) w = (des, maj) Psi(w); hence (exc, den) and (des, maj) are equidistributed on each class, and so are exc and des."
hypotheses = ["X = {1..r} totally ordered", "phi = T(-, Com_CF), Psi = T(-, Com_H) as in library/constructions/biword-commutation-algorithm.md"]
sources = ["acow / acow-ms, manuscript pp. 291-292 (10.0, (10.0.1)-(10.0.3)), pp. 309-313 (10.10-10.11: (10.10.1), (10.10.4), Theorems 10.10.1, 10.10.3, 10.11.1, 10.11.2, 10.11.3, Examples 10.10.2, 10.11.4); notes pp. 320-321; printed 2002 locators unknown"]
dependencies = ["library/constructions/biword-commutation-algorithm.md"]
evidence = ["research/transformations-and-realisations/biword-commutation-algorithm/README.md", "research/transformations-and-realisations/biword-commutation-algorithm/results.txt", "research/transformations-and-realisations/biword-commutation-algorithm/results_family.txt"]
```

# (exc, den) → (des, maj) on rearrangement classes

## Statistics

For a word w = x₁⋯x_m over X with sorted rearrangement y₁⋯y_m:

- **Basic statistics.** des w = #{i : x_i > x_{i+1}}. maj w is the sum of the descent places i. exc w = #{i : x_i > y_i}. inv w = #{i < j : x_i > x_j}. imv w = #{i < j : x_i ≥ x_j}, the weak inversions.
- **Cyclic intervals.** ]u, v] on 1..r is (u, v] if u < v, {a > u} ∪ {a ≤ v} if u > v, and ∅ if u = v. Also ]u, ∞] = {a > u}.
- **On a circuit α with bottom x and top y:**
  - exc α = #{i : x_i > y_i};
  - den α = Σ_i p_i, where p_i = #{j < i : x_j ∈ ]x_i, y_i]};
  - maj α = Σ_i q_i, where q_i = #{j < i : x_j ∈ ]x_i, x_{i+1}]} and x_{m+1} = ∞;
  - des α = des x.
- **On a word.** The statistics of w are those of its standard circuit Γ(w).

The main tool is the **indicator identity** [a ∈ ]u, v]] = [a ≤ v] − [a ≤ u] + [u > v].

## Statements and standing

| statement | standing | argument / evidence |
|---|---|---|
| L1. The maj of the circuit equals the classical maj (Thm 10.11.1) | independently-proved | P8: by the identity, Σ q_i telescopes to Σ_{descents}(i−1) + des = maj. Exhaustive on R1 (51,737 words). |
| L2. Under Com_H, exc and den are invariant on **every** biword, not only on circuits (Thm 10.10.3, invariance half; proof omitted in the source) | independently-proved | P6: one commutation changes exc by Δ and den by (\|prefix\|+1)·Δ when bottoms stay. Here Δ = [z>y] + [t>x] − [z>x] − [t>y], and Q_H makes Δ = 0. When biletters swap, the change in den is 1 − 2[z≤t] + c − a, which vanishes by a parity argument. Exhaustive: local check for r ≤ 7, and all circuits of length ≤ 6 (r ≤ 3) or ≤ 5 (r = 4). |
| L3. Under Com_CF, exc is invariant | independently-proved (immediate) | Swapping whole biletters preserves exc, and so does swapping equal tops. |
| L4. (exc, den) = (des, maj) on well-factorised circuits Δ(w) (Thm 10.10.3, second half) | independently-proved, following the source's route | H6 in the log. Inside a dominated cycle, excedances are descents and the intervals coincide. At a cycle end there is neither, and every earlier letter is at most the cycle's first letter. Exhaustive on R1. |
| L5. **Transport** (Thm 10.11.3): exc w = des φ(w) and (exc, den) w = (des, maj) Ψ(w) | independently-proved | T(w) ends at Δ(T(w)) after commutations only (construction record). By L2–L4, (exc, den) Γ(w) = (exc, den) Δ(Ψ(w)) = (des, maj) Ψ(w). Exhaustive on R1 and on all permutations of length ≤ 7. |
| L6. **Closed form of den** (Thm 10.11.2): den w = (sum of excedance places) + imv(Ex w) + inv(Nex w) | source-stated + computational-evidence | No proof in the source, which says it is "not easy". Ex w and Nex w are the subwords at excedance and non-excedance places. The notes attribute it to Foata–Zeilberger 1990 (permutations) and Han 1994 (words). Exhaustive agreement on R1 and on permutations of length ≤ 7. A partial reduction via the identity is recorded in the log; it is unfinished. |
| L7. **Uniqueness of the contextual rule.** For x ≠ y and z ≠ t, exc is invariant under Com_Q iff Q ⇒ Q_H. den is invariant (even with an empty prefix) iff Q = Q_H | independently-proved | P7, which is new here. Checked for r ≤ 5 (F3, F4). |
| L8. Flipping any one bi-symmetric orbit with x ≠ y in Q_H breaks the transport (exc, den) → (des, maj) for T(·, Q) on some word of length ≤ 6 over 3 letters | computational-evidence | F5: all 12 orbits. Whether every rule other than Q_H fails the transport is **unknown**. |

**Consequences.**
- (exc, den) and (des, maj) are equidistributed on every class R(c), as are exc and des (MacMahon). The bijections φ and Ψ are explicit witnesses.
- By L7 and the construction's family corollary, *every* rule Q with Q ⇒ Q_H on x ≠ y, z ≠ t gives an exc → des bijection T(·, Q). Ψ is the extreme one that also carries den.

## Example (reproduced)

Take b = 2 1 2 3 3 5 4 5 1 (Examples 10.8.1 and 10.11.4).
- φ(b) = 2 3 4 5 5 3 2 1 1 and Ψ(b) = 2 2 1 3 5 3 4 5 1.
- exc b = 3 and den b = (1+4+6) + 0 + 4 = 15.
- des Ψ(b) = 3 and maj Ψ(b) = 2 + 5 + 8 = 15.

## Source discrepancy

Example 10.10.2 (manuscript pp. 310–311) lists the excedances of its circuit as places 2, 5, 8 but states exc α = 4. The count is 3. That circuit is Δ(Ψ(b)) for the b above, and 3 is the value the chapter's own Example 10.11.4 implies. The stated den α = 15 is correct. The author's errata have no chapter 10 entry. Whether the printed text has the same slip is **unknown**.
