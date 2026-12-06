```toml
id = "shape-determinant-equidistribution"
kind = "law"
notation = "words over N_k = {0..k} or N; shape of a word = lengths of its maximal nonincreasing factors; shape of a permutation = lengths of its maximal increasing runs, with sigma(n+1) = 0; W(a, N) = words of shape a whose i-th factor lies over N_{b_i}; S_m(X_b) = complete symmetric function; (q)_n = (1-q)...(1-q^n); [n,k]_q = Gaussian binomial; BS = backsteps = DES of the inverse; imaj = sum of BS; inv; maj; Lehmer code l"
standing = "source-stated (acow) + independently-re-derived (L5) + computational-evidence; L7 and L9 found here"
statement = "The generating series of words of shape a is the Hessenberg determinant det(S_{a_i+...+a_j}(X_{b_i})) (Prop 11.2.2). Standard normalisation and Lehmer encoding turn this into two determinants for permutations of shape a, one counting imaj and one counting inv. Both equal (q)_n det(1/(q)_{a_i+...+a_j}), so inv and imaj are equidistributed on every shape class (Foata-Schutzenberger, Theorem 11.4.4). On cycle types, maj and imaj stay equidistributed (Cor 11.6.4) but inv does not."
hypotheses = ["a a composition of n", "b_1 <= ... <= b_k", "permutation statistics as defined in acow p. 325"]
sources = ["acow / acow-ms (sha256 24d07369...abd8e), manuscript pp. 323-331: Propositions 11.1.1, 11.1.2, Example 11.2.1, Proposition 11.2.2, Example 11.3.1, Theorem 11.3.2, Example 11.3.3, Corollaries 11.3.4, 11.3.5, Example 11.3.6, Proposition 11.3.7, Example 11.4.1, Propositions 11.4.2, 11.4.3, Theorem 11.4.4; Problems 11.2.1, 11.3.1, 11.3.2, 11.3.3, 11.4.1, 11.6.2, 11.6.4 on pp. 337-341; closing remark on p. 336; printed 2002 locators unknown"]
dependencies = ["library/constructions/gessel-normalisation.md", "library/laws/maj-den-equidistribution.md"]
evidence = ["research/transformations-and-realisations/acow11-shape-type-statistics/log.md", "research/transformations-and-realisations/acow11-shape-type-statistics/stats.py", "research/transformations-and-realisations/acow11-shape-type-statistics/check.py", "research/transformations-and-realisations/acow11-shape-type-statistics/check_problems.py", "research/transformations-and-realisations/acow11-shape-type-statistics/results.txt", "research/transformations-and-realisations/acow11-shape-type-statistics/results_problems.txt"]
```

# Shape determinants and the inv/imaj equidistribution

## Objects

- **Shape of a word** (acow p. 325). Factor w = u_1 ⋯ u_k into maximal nonincreasing words. The shape is the composition (|u_1|, …, |u_k|). Example 11.2.1: 1 0 2 2 0 4 7 5 1 has shape (2,3,1,3).
- **Shape of a permutation** (acow pp. 326-327). Take the lengths of the maximal *increasing* runs, with the convention σ(n+1) = 0. Example 11.3.1: 6 8 4 5 9 3 1 2 7 has shape (2,3,1,3).
- **W(a, N).** For b_1 ≤ ⋯ ≤ b_k, the words of shape a whose i-th factor uses only letters in N_{b_i}. Its commutative image is S(a, X).
- **Standard normalisation φ** (acow p. 327). Rank the positions with i before j iff w_i > w_j, or w_i = w_j and i < j. Then φ(w) = (σ, s), where σ is this rank map and s the nonincreasing rearrangement of w.
- **Lehmer code** (acow p. 329). ℓ_i = #{j < i : σ(j) > σ(i)}.

## Statements

| statement | standing | argument / evidence |
|---|---|---|
| L1. S(a, X) = det M, with M_ij = S_{a_i+⋯+a_j}(X_{b_i}) for i ≤ j, M_{j+1,j} = 1, and 0 below that (acow Prop 11.2.2) | source-proved; computational-evidence | Expand along the last row. Gluing a nonincreasing last block either keeps the shape or merges the block into the previous one, which gives S(a,X) = S_{a_k} det M₁ − det M₂. Exact polynomial equality on 271 cases: compositions of n ≤ 5 and nondecreasing b with b_k ≤ 2 (H2). Problem 11.2.1 (k = 2: S_k S_{n−k} − S_n) checked for n ≤ 6. |
| L2. φ is a bijection from words of shape a onto pairs (σ of shape a, s nonincreasing with s_i > s_{i+1} at every backstep i of σ) (acow Theorem 11.3.2) | source-proved; computational-evidence | Words of length ≤ 6 over N_1 and N_2: φ is injective, the conditions hold, and the image equals the admissible pairs (H3). |
| L3. Σ_{shape a} q^{imaj σ} = (q)_n S(a; 1, q, q², …) = (q)_n det(1/(q)_{a_i+⋯+a_j}) (acow Cor 11.3.5, Prop 11.3.7) | source-proved; computational-evidence | The map d_k = s_k − s_{k+1} − [k ∈ BS] linearises compatibility (Example 11.3.6 reproduced: d = 2 0 1 0 ⋯ 0). Exact for all 127 compositions of n ≤ 7. Each determinant term (q)_n/Π(q)_{m_j} has Σm_j = n, so it is a q-multinomial and the comparison is between polynomials (H4). |
| L4. The Lehmer code is a bijection onto {0 ≤ ℓ_i ≤ i−1}. It preserves shape, Σℓ = inv, and on shape a it is a bijection onto W(a, N) with alphabets N_0, N_{a_1}, N_{a_1+a_2}, … (acow Props 11.4.2, 11.4.3) | source-proved; computational-evidence | A descent of σ is a strict ascent of ℓ (proof on p. 330). All permutations n ≤ 7 (H5). |
| L5. **Foata–Schützenberger** (acow Theorem 11.4.4). On each shape class, inv and imaj are equidistributed | source-proved; independently re-derived; computational-evidence | By L4 and Prop 11.1.1, Σ q^{inv} = det of entries (q)_{a_1+⋯+a_j} / ((q)_{a_1+⋯+a_{i−1}} (q)_{a_i+⋯+a_j}). Take (q)_{a_1+⋯+a_j} out of column j and 1/(q)_{a_1+⋯+a_{i−1}} out of row i. The entry (j+1, j) = 1 stays 1, because the factors taken out of row j+1 and column j are reciprocal. The factors taken out multiply to Π_j (q)_{A_j} / Π_i (q)_{A_{i−1}} = (q)_{A_k}/(q)_{A_0} = (q)_n, where A_j = a_1+⋯+a_j. What remains is (q)_n det(1/(q)_{a_i+⋯+a_j}), which is L3. Exhaustive: all 255 shape classes with n ≤ 8, 0 failures (H6). |
| L6. **Series corollaries** (Problems 11.3.1, 11.3.2, 11.3.3, 11.4.1) | source-stated; computational-evidence | One descent at k gives Σ q^{imaj} = [n,k]_q − 1 (n ≤ 8). The u^k coefficient of the q-Eulerian A_n(u,q) counts permutations with k−1 descents by imaj (n ≤ 8). EUL_n(q), the coefficient in tan(t;q) + sec(t;q), counts alternating permutations both by imaj and by inv for n ≤ 9 (1, 1, 1, 2, 5, 16, 61, 272, 1385, 7936 at q = 1). The q-differential equation D_q(tan + sec) = 1 + tan(t)(tan(tq) + sec(tq)) holds to t-degree 8. So does the recurrence EUL_{n+1} = Σ_j [n, 2j+1]_q q^{n−2j−1} EUL_{2j+1} EUL_{n−2j−1}, to n+1 = 9; it was read from a render of p. 339, since the extracted text is garbled. |
| L7. **No type analogue for inv** (acow p. 336: "the distribution of inversions is in general different from that of descents") | computational-evidence (new detail) | The claim is confirmed. The smallest counterexample is n = 3 with type (3): the 3-cycles 231 and 312 have inv {2, 2} and maj {2, 1}. For every n ≤ 7, inv and maj are equidistributed on a type exactly for (1ⁿ), (2) and (2,2). The (2,2) case is a coincidence of three permutations, 2143, 3412 and 4321, with inv {2,4,6} and maj {4,2,6}. Every other type differs, including (2,2,2) at n = 6 (H9). Whether any type other than these three equidistributes for n ≥ 8 is **unknown**. |
| L8. **Symmetry** (Problem 11.6.4). For a shape class or type class, the number of permutations with BS ⊆ A(c) does not depend on the order of the parts of the composition c | source-stated; computational-evidence | Checked on all shape and type classes for n ≤ 6. The problem's example reproduces: the five permutations of shape (2,2) are 1324, 1423, 2314, 2413 and 3412, and 3 of them have BS inside each of {2,3}, {1,3} and {1,2}. |
| L9. **Derangements and desarrangements** (Problem 11.6.2). For each A ⊆ [n−1], derangements and desarrangements with backstep set A are equal in number, and the common imaj series is d_n(q) = [n]_q! Σ_k (−1)^k q^{k(k−1)/2}/[k]_q! | source-stated; computational-evidence; **boundary discrepancy** | This holds for n ≤ 7 when a desarrangement is a permutation whose first ascent is at an even place, with σ(n+1) = +∞. The text glosses this as "its shape starts with an odd number of 1's". Under the chapter's own shape convention σ(n+1) = 0 (p. 327), that gloss disagrees with the definition on exactly one permutation, the decreasing one n ⋯ 1. Its shape is 1ⁿ, so the gloss counts it as a desarrangement iff n is odd, while it is one iff n is even. With the gloss, the counts for n = 1..7 are 1, 0, 3, 8, 45, 264, 1855 against 0, 1, 2, 9, 44, 265, 1854 derangements, so the stated equality fails for every n. With the verbal definition it holds. |

## Locator discrepancies (labels only)

- Problem 11.2.1 calls Proposition 11.2.2 "Theorem 11.2.2".
- The proof of Corollary 11.3.4 calls Theorem 11.3.2 "Proposition 11.3.2".
- Problem 11.4.1 attributes the inv side of the q-Euler numbers to "Theorem 11.4.3"; the Foata–Schützenberger statement is Theorem 11.4.4.
- The proof of Proposition 11.4.2 writes ℓ_i ≤ i, where the statement has ℓ_i ≤ i − 1.

Whether the printed edition repeats these slips is **unknown**.

## Relations

- The shape side (standard normalisation, increasing runs, BS) and the type side (Gessel normalisation, Lyndon factors, DES) run in parallel: L2 ↔ G2 and L3 ↔ G6 in `library/constructions/gessel-normalisation.md`.
- The equidistribution transfers to inv only on the shape side (L5 against L7).
- `library/laws/maj-den-equidistribution.md` (acow ch. 10) gives a different refinement on rearrangement classes: (exc, den) ~ (des, maj). The present record refines by shape and by type instead.
