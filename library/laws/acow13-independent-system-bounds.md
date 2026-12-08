# Sizes of independent systems: D_t(n) lower bounds, superadditivity, and the depth-3 ceiling of symmetric selection

```toml
id = "law:acow13-independent-system-bounds"
kind = "law"
notation = "D_t(n) = sup of Card E over independent systems E in n unknowns having a solution of combinatorial rank ≥ n − t (acow p. 400); rank of X ⊆ A⁺ = least Card Z with X ⊆ Z⁺; g(m) = w_1^m w_2^m ⋯ w_L^m for words w_1, …, w_L; r primitive"
standing = "mixed: Thms 13.3.3 and 13.3.5 source-stated, with the n⁴ construction of 13.3.5(ii) made explicit and checked (construction record); superadditivity (Problem 13.3.2) independently proved here under an explicit alphabet hypothesis; L = 2 ceiling proved here; the depth-3 ceiling for symmetric families (H3) a conjecture with exhaustive computational evidence; no second reader"
statement = "(1) Free semigroups: D_1(n) = Ω(n²) (Card A = ∞), D_{n−2}(n) = Ω(n³) (Card A ≥ 2). Free monoids: D_1(n) = Ω(n³) (Card A = ∞), D_{n−2}(n) = Ω(n⁴) (Card A ≥ 2). (2) D_p(n) + D_q(m) ≤ D_{p+q}(n+m) over a common infinite alphabet. (3) Conjecture H3: if g(1), g(2), g(3) ∈ r* then every w_i ∈ r*; equivalently the symmetric selection mechanism behind Example 13.3.4 has depth at most 3 and cannot by itself give Ω(n⁴) for D_1 in free monoids."
hypotheses = "(1) as stated per line; (2) the alphabet is infinite (or at least large enough to hold disjoint generating sets of both solutions); over a binary alphabet rank ≤ 2, so D_t(n) for t < n − 2 is −∞/undefined there and the inequality has no content; (3) finite words over any alphabet"
sources = ["acow / acow-ms (sha256 24d07369…), manuscript p. 400, definition of D_t(n) and the chain D_1(n) ≤ D_t(n) ≤ D_{n−2}(n); printed page unknown", "acow / acow-ms, p. 401, Thm 13.3.3", "acow / acow-ms, p. 403, Thm 13.3.5", "acow / acow-ms, p. 413, Problem 13.3.2; p. 414, Problem 13.3.4 (open: improve the lower bounds)", "acow / acow-ms, p. 411, remark that arbitrarily large independent systems in n unknowns are not known for free semigroups"]
dependencies = ["construction:acow13-independent-system-constructions (library/constructions/acow13-independent-system-constructions.md)", "law:ehrenfeucht-compactness-matrix-embedding (library/laws/ehrenfeucht-compactness.md)"]
evidence = ["research/construction-discovery/acow13-large-independent-systems/check.out", "research/construction-discovery/acow13-large-independent-systems/search.out", "research/construction-discovery/acow13-large-independent-systems/search_sym.out", "research/construction-discovery/acow13-large-independent-systems/search_h3.out", "research/construction-discovery/acow13-large-independent-systems/findings.tsv"]
```

## (1) The four lower bounds and where each comes from

| semigroup | D_1(n) | D_{n−2}(n) | construction |
|---|---|---|---|
| A⁺, Card A = ∞ / ≥ 2 | Ω(n²) | Ω(n³) | Example 13.3.2; copies x_i, y_i (Thm 13.3.3) |
| A*, Card A = ∞ / ≥ 2 | Ω(n³) | Ω(n⁴) | Example 13.3.4; copies y_h (explicit here) |

Each D_1 bound uses an infinite alphabet because a rank-(n−1) solution needs n − 1 letters. The source remarks (p. 402) that with prefix rank instead of combinatorial rank a binary alphabet suffices, through a prefix-code embedding. The step from D_1 to D_{n−2} multiplies by n through n copies of the commuting unknown(s). Only one copy is "live" in each witness; the others are made equal (semigroup) or empty (monoid).

## (2) Superadditivity (Problem 13.3.2), proved here

Let E over Ξ (Card n) be independent with a solution α of rank ≥ n − p, and F over a disjoint Θ (Card m) independent with a solution β of rank ≥ m − q. Choose α into letters B, β into letters C, with B ∩ C = ∅ (rename letters; the alphabet is infinite).
- *Independence of E ∪ F.* For e ∈ E take a separating witness γ for E∖{e} and combine it with β on Θ. The result solves (E∖{e}) ∪ F but not e, and symmetrically for f ∈ F. In free semigroups both solutions exist (α, β); in free monoids the same holds.
- *Rank.* Let Z be such that α(Ξ) ∪ β(Θ) ⊆ Z⁺, with Card Z minimal. Every z occurring in a factorisation of a word over B is over B, and likewise for C. So the two sets Z_B, Z_C of occurring elements are disjoint, with α(Ξ) ⊆ Z_B⁺ and β(Θ) ⊆ Z_C⁺. Hence rank ≥ (n − p) + (m − q). ∎

*Consequence* (the source's suggested use, written out). For 0 < α < 1 and N unknowns, put n' = ⌊αN⌋ + 2 ≤ N. Add N − n' unknowns with the empty system (rank N − n' over fresh letters, D_0 ≥ 0) to a D_{n'−2}(n') system. This gives D_{n'−2}(N) ≥ D_{n'−2}(n') = Ω(N⁴) in free monoids and Ω(N³) in free semigroups. Since n' − 2 ≤ ⌈αN⌉ and D_t is monotone in t, D_{⌈αN⌉}(N) = Ω(N⁴), respectively Ω(N³). The alphabet must be infinite (or have at least N letters); this hypothesis is implicit in the problem.

## (3) Why the selection mechanism stops at n³ for D_1 (conjecture H3, with a proved case)

A D_1 bound of order n^d in free monoids would follow from the selection lemma (construction record) applied to a family of depth d. For a symmetric family (w[l][i] = w_l), f(M) depends only on m = Card M: f(M) = g(m). Depth d then means g(1), …, g(d−1) ∈ r* and g(d) ∉ r*.

- **L = 2 (proved here).** Suppose g(1) = w_1w_2 ∈ r* and g(2) = w_1²w_2² ∈ r*. Since |g(2)| = 2|g(1)|, g(2) = g(1)² = w_1w_2w_1w_2. Cancelling w_1 on the left and w_2 on the right gives w_1w_2 = w_2w_1. So both are powers of one primitive t, and t = r because w_1w_2 ∈ r*. Then g(m) ∈ r* for all m, and no depth ≥ 3 family exists.
- **Example 13.3.4 is depth 3.** (ab, a, ba): g(1) = ababa, g(2) = (ababa)², g(3) ∉ (ababa)*.
- **H3 (conjecture).** If g(1), g(2), g(3) ∈ r* then all w_i ∈ r*. Equivalently (since |g(m)| = m|g(1)|, g(m) ∈ r* means g(m) = g(1)^m), x_1^k⋯x_L^k = (x_1⋯x_L)^k for k = 2, 3 forces the x_i to commute. Evidence: exhaustive over binary families with L = 2 and |w| ≤ 8, L = 3 and |w| ≤ 6, L = 4 and |w| ≤ 4, L = 5 and |w| ≤ 3, L = 6 and |w| ≤ 2, and ternary families with L = 3 and |w| ≤ 3, L = 5 and |w| ≤ 2. That is 4.0 million families; 2,881 satisfy the hypothesis and every one consists of powers of r (search_h3.out). No family of depth 4 or more appears; depth 3 occurs in between about 0.002% and 0.1% of the families of each range (search_sym.out). Whether H3 is a published theorem is **unknown here**. Equations of the form x_1^k⋯x_n^k = y^k are studied in the literature (Appel-Djorup; Holub, "Local and global cyclicity in free semigroups", TCS 262 (2001) 25-36), but no statement there was read for this record.
- **Non-symmetric families** escape H3. Exhaustive search found no depth-4 family with L = 2, d = 4 and binary words of length ≤ 2, nor with L = 3 and letters only, and no depth-3 family in the same small ranges (search.out). This is a negative finite range, not an obstruction.

**Consequence.** If H3 holds, improving Thm 13.3.5(i) to Ω(n⁴) (Problem 13.3.4, open as of the source) needs a non-symmetric family or a mechanism other than commutation with a single y. The free-monoid Ω(n⁴) bound for D_{n−2} (equivalently, for systems with no rank requirement beyond 2) comes from copying y, not from deeper selection.
