# Counting representations in the Fibonacci system: an ℕ-linear representation on normal forms

```toml
id = "law:fibonacci-representation-count-series"
kind = "law"
notation = "F Fibonacci system (u_0 = 1, u_1 = 2, u_{n+2} = u_{n+1} + u_n); ⟨N⟩ = ⟨N⟩_F normal representation, msd first, ⟨0⟩ = ε; r_c(N) = #{w ∈ {0..c}* : w empty or first digit ≠ 0, U(w) = N}; C(F,c) the carry automaton on the window S_c (construction:linear-numeration-zero-automaton)"
standing = "independently-proved (representation theorem, padding invariance); computational-evidence (brute-force agreement, minimal dimensions)"
statement = "r_c(N) = e_{(0,0)} · M_{g_1} ⋯ M_{g_k} · 1_{x=0} for g = ⟨N⟩, where for b ∈ {0,1} the |S_c| × |S_c| matrix M_b has entry M_b[s,t] = #{a ∈ {0..c} : s –(a−b)→ t in C(F,c)}. So r_c, as a function of the normal form, is an ℕ-rational series in the noncommuting variables 0, 1 of dimension |S_c| (5 for c = 1)."
hypotheses = "c ≥ 1; the formula is applied to normal representations, optionally left-padded with zeros"
sources = ["acow / acow-ms, manuscript pp. 219–221, ch. 7 §7.3.1–7.3.2: Lemma 7.3.3, Prop 7.3.4 (normal = radix-greatest representation), Example 7.3.2; §7.3.2 definition of ℕ-rational series (p. 221); printed pages unknown"]
dependencies = ["construction:linear-numeration-zero-automaton (Theorem 1: trim states S_c)", "acow Prop 7.3.4"]
evidence = ["research/transformations-and-realisations/numeration-zero-automata/zero_automata.py (count_matrices, eval_series, brute_rep_counts, reduce_representation)", "research/transformations-and-realisations/numeration-zero-automata/verify_all.py §4", "research/transformations-and-realisations/numeration-zero-automata/results.txt §4"]
```

## Statement and proof (independently-proved)

Let N ≥ 0, g = ⟨N⟩ and k = |g|.

**Length bound.** A representation w over nonnegative digits with first digit ≠ 0 and length j + 1
has N ≥ u_j. Since u_k > N (Lemma 7.3.3), we get j + 1 ≤ k. This is the argument of
Prop 7.3.4, which only uses nonnegative digits.

**Bijection.**
- w ↦ w' = 0^{k−|w|}w is a bijection from the representations of N onto
  {w' ∈ {0..c}^k : U(w') = N}. Its inverse strips leading zeros.
- For fixed g, w' ↦ w' − g (digitwise) is injective into {−1..c}^k ⊆ {−c..c}^k. Its image
  consists of the difference words of value 0, that is, the words of Z(F, c) read along paths
  of the carry automaton from (0, 0) to a state with x = 0.
- Every state on such a path is useful, so the trim automaton on S_c suffices.

Summing over the choices of a at each position gives the matrix product.

**Padding invariance.** Applying the formula to 0^p g counts words of length k + p with value N.
These are exactly 0^p w' by the length bound, so the value is unchanged. Taking N = 0 gives r_c(0) = 1 for the empty word.

## Explicit representation for c = 1 (computational-evidence that it matches; proof above)

Order the states (0,0), (−1,−2), (1,2), (−1,−1), (1,1). The initial vector and the final vector
are both e₁, the indicator of (0,0); (0,0) is the only final state of S_1.

```
M_0 = [[1,0,1,0,0],      M_1 = [[1,1,0,0,0],
       [0,0,0,1,0],             [0,0,0,0,0],
       [0,0,0,0,0],             [0,0,0,0,1],
       [1,1,0,0,0],             [0,1,0,0,0],
       [0,0,1,0,0]]             [1,0,1,0,0]]
```

r_1(0..39) = 1, 1, 1, 2, 1, 2, 2, 1, 3, 2, 2, 3, 1, 3, 3, 2, 4, 2, 3, 3, 1, 4, 3, 3, 5, 2, 4,
4, 2, 5, 3, 3, 4, 1, 4, 4, 3, 6, 3, 5. These are the numbers of ways to write N as a sum of
distinct terms of F. Brute force agrees for N ≤ 3000 (c = 1), N ≤ 400 (c = 2) and N ≤ 120 (c = 3).

## Dimensions (computational-evidence, exact rational arithmetic)

The minimal dimension of a linear representation of the series over all of {0, 1}* is
computed by Schützenberger reduction. Its value is the rank of the Hankel block between the
reachable row space and the observable column space.

| c | \|S_c\| | minimal dimension on {0,1}* | minimal dimension of r_c · 1_{no 11} |
|---|---|---|---|
| 1 | 5 | 5 | 4 |
| 2 | 29 | 16 | 19 |
| 3 | 65 | 29 | 41 |

The last column is for the series multiplied by the indicator of {0,1}-words without 11, a
Hadamard product with a 2-state automaton. It is the natural domain of normal forms with
leading zeros allowed.

For c ≥ 2 the carry representation is far from minimal. On a word g that is not a normal form,
the series counts the words over {0..c} of length |g| and value U(g). That count can differ from
r_c(U(g)). A smaller representation that agrees only on normal forms may
exist, and is **unknown** here. The literature on low-dimensional formulas for r_1 (block-wise
2 × 2 products) is not consulted in this record.

## Uses

- **Fibre sizes of normalisation.** r_c(N) is the size of the fibre over ⟨N⟩ of the
  normalisation ν_c : {0..c}* → L(F) of acow §7.3.3, restricted to words without leading zeros.
  The construction thus turns the fibres of the rational function ν_c into an ℕ-rational series,
  computed by multiplying matrices along the normal form.
- **Carry states as an index set.** The weighted automaton is indexed by the same algebraic
  integers z ∈ Z[β] as the zero automaton. The weight of a transition counts the input digits
  compatible with an output digit.
