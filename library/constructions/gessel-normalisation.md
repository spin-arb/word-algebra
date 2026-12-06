```toml
id = "gessel-normalisation"
kind = "construction"
notation = "w = w_1...w_n over N = {0,1,2,...}; w = u_1 u_2 ... u_k its Lyndon factorisation (u_1 >= u_2 >= ...); succ(a) = cyclic successor of position a inside its Lyndon factor; p(a) = the omega-power of the conjugate of its factor that starts at a; pi = rank permutation of the order (11.5.1); sigma = Gessel normalisation; s = nonincreasing rearrangement of w; type = partition of factor lengths, or of cycle lengths; DES, maj"
standing = "source-stated (acow) + independently-proved (FL-map identification) + computational-evidence"
statement = "The Gessel normalisation sigma of a word w is a permutation of the same type as w (acow Prop 11.5.5). The map w -> (sigma, s) is a bijection from the words of type lambda onto the pairs (sigma of cycle type lambda, s nonincreasing with s_i > s_{i+1} at every descent i of sigma) (acow Theorem 11.6.1). Moreover sigma . pi = pi . succ, so sigma is the FL-map (standard permutation) of the extended BWT of the multiset of Lyndon factors of w, for the reversed letter order. In this form Theorem 11.6.1 is the Gessel-Reutenauer bijection."
hypotheses = ["letters are nonnegative integers with their natural order; the permutation side uses the reversed order (acow p. 332)", "Lyndon factorisation is the unique nonincreasing factorisation into Lyndon words (acow Theorem 11.5.1)"]
sources = ["acow / acow-ms (sha256 24d07369...abd8e), manuscript pp. 331-336: section 11.5 (Theorem 11.5.1, Examples 11.5.2, 11.5.3, definition (11.5.1), Lemma 11.5.4, Proposition 11.5.5, Example 11.5.6) and section 11.6 (Theorem 11.6.1, Example 11.6.2, Corollaries 11.6.3, 11.6.4); Problems 11.5.1, 11.6.1, 11.6.2 on pp. 339-340; printed 2002 locators unknown", "I. M. Gessel and C. Reutenauer, Counting permutations with given cycle structure and descent set, J. Combin. Theory Ser. A 64 (1993) 189-215, cited by acow p. 340 (bibliographic only, not read)"]
dependencies = ["library/laws/ebwt-multi-necklace-first-return.md", "library/laws/shape-determinant-equidistribution.md"]
evidence = ["research/transformations-and-realisations/acow11-shape-type-statistics/log.md", "research/transformations-and-realisations/acow11-shape-type-statistics/stats.py", "research/transformations-and-realisations/acow11-shape-type-statistics/check.py", "research/transformations-and-realisations/acow11-shape-type-statistics/check_problems.py", "research/transformations-and-realisations/acow11-shape-type-statistics/results.txt", "research/transformations-and-realisations/acow11-shape-type-statistics/results_problems.txt"]
```

# Gessel normalisation: words of a given type and the eBWT FL-map

## Construction (acow pp. 332-333)

Input: a word w = w_1 ⋯ w_n over N.

1. **Lyndon factorisation.** Write w = u_1 u_2 ⋯ u_k with every u_r a Lyndon word and u_1 ≥ u_2 ≥ ⋯ ≥ u_k (acow Theorem 11.5.1). The *type* of w is the partition formed by the lengths |u_r|.
2. **Infinite keys.** Suppose position a lies in the factor u_r = w_{r_1} ⋯ w_{r_s}. Set p(a) = w_a w_{a+1} ⋯ w_{r_s} u_r^ω. Equivalently, p(a) is the ω-power of the conjugate of u_r that starts at a. Write succ(a) for the next position cyclically inside u_r (from r_s back to r_1).
3. **Order (11.5.1).** Put a before b when p(a) > p(b), or when p(a) = p(b) and a < b. Let π(a) be the rank of a in this order, so π is a permutation of [n], read as the word π(1) ⋯ π(n).
4. **Cycles.** Lyndon-factorise the word π for the *reversed* order of [n]. Read each factor as the value sequence of a cycle. The product of these cycles is the **Gessel normalisation** σ.
5. **Output.** Φ(w) = (σ, s), where s is the nonincreasing rearrangement of w.

Steps 3 and 4 make π the inverse image of σ under Foata's first fundamental transformation. That transformation writes each cycle with its greatest value first and concatenates the cycles by increasing first value (acow p. 332).

**Inverse.** Start from (σ, s) with s_i > s_{i+1} at every descent i of σ. Let π be the first fundamental transformation of σ and set w_a = s_{π(a)} (acow p. 335).

## Statements

| statement | standing | argument / evidence |
|---|---|---|
| G1. w and σ have the same type (acow Prop 11.5.5) | source-proved; computational-evidence | Two facts give it. The first letter of each Lyndon factor gets the largest π-rank in its factor, by the Lyndon property. The first letters of successive factors get increasing ranks, by Lemma 11.5.4: if u is Lyndon and u > v then u^ω > v^ω. So the reversed-order Lyndon factors of π are exactly the images of the factors of w. Checked exhaustively on all words of length ≤ 6 over {0,1} and {0,1,2} (`results.txt`, H7). |
| G2. Φ is a bijection from words of type λ onto the pairs (σ of cycle type λ, s nonincreasing and compatible with DES σ) (acow Theorem 11.6.1) | source-proved; computational-evidence | The proof is on pp. 334-336. Checked: Φ is injective, every image pair satisfies both conditions, and the number of images equals the number of admissible pairs. Range: all words of length ≤ 6 over N_1 and N_2 (H7). |
| G3. **Successor identity** σ(π(a)) = π(succ(a)) for every position a | independently-proved; computational-evidence | By G1 the cycles of σ are the factors π(r_1) π(r_1+1) ⋯ π(r_s) of the word π. Read as a cycle, each factor sends π(r_j) to π(r_{j+1}), and π(r_s) back to π(r_1). This is σ ∘ π = π ∘ succ. The source uses the same identity inside its proof of Theorem 11.6.1 (p. 335: "π(a′) = σ(i)"). Exhaustive on 3,533 words: all words of length ≤ 7 over N_1 and N_2 (`results_problems.txt`, H11). |
| G4. **FL-map identification.** σ is the FL-map of the extended BWT of the multiset {u_1, …, u_k}, computed for the reversed letter order | independently-proved; computational-evidence | For the eBWT of a multiset of primitive necklaces, list every conjugate of every necklace. Sort the conjugates by their ω-powers; the FL-map sends the row of a conjugate to the row of its one-step rotation (record `library/laws/ebwt-multi-necklace-first-return.md`). The conjugates of the factor u_r are indexed by the positions a of u_r, and their ω-powers are exactly the keys p(a). Sorting by decreasing p(a) is sorting by the ω-order for the reversed alphabet. One-step rotation is succ. So by G3, σ = π ∘ succ ∘ π⁻¹ is the FL-map. Ties p(a) = p(b) occur only between equal factors at equal offsets, since Lyndon words are primitive and two different Lyndon words have different ω-powers. The tie-break by position is the same for a, b and their successors, so the map is well defined. Cross-checked against the existing implementation `ebwt_from_necklaces` and `lf_and_fl_from_bwt` (applied to the complemented factors k − x, unchanged) on the same 3,533 words, with 0 differences (H11). |
| G5. **Gessel–Reutenauer reading of Theorem 11.6.1** | independently-proved (from G2, G4) | A word of type λ is the same thing as a multiset of primitive necklaces with lengths λ: its Lyndon factors, listed in nonincreasing order. Under G4, the pair (σ, s) is (FL-map, first column) of the eBWT with the order reversed. The compatibility of s with DES σ says that σ increases inside each block of equal first letters: these are the *block-increasing* permutations G(n) of the eBWT record. So Theorem 11.6.1 is the Gessel–Reutenauer / eBWT bijection between multisets of primitive necklaces and block-increasing permutations, refined by cycle type. |
| G6. Σ_{type λ} q^{maj σ} = Σ_{type λ} q^{imaj σ} = (q)_n L(λ; 1, q, q², …) (acow Cor 11.6.4) | source-stated; computational-evidence | The two sums agree because σ and σ⁻¹ have the same type and DES σ⁻¹ = BS σ. The series identity is Theorem 11.6.1 with x_i ↦ q^i, as in the shape case. Checked for every partition of n ≤ 6, as polynomial identities up to degree n(n−1)/2 + n (H8). |

## Boundaries

- The empty word gives the empty permutation. A constant word iⁿ has type 1ⁿ, σ = id and s = iⁿ.
- A word over one letter has every factor equal, so all keys tie and the position tie-break alone fixes π = id.
- G4 needs the *reversed* letter order. Under the natural order, the eBWT FL-map is the Gessel normalisation of the complemented word.

## Worked example (acow Examples 11.5.2, 11.5.6, 11.6.2; reproduced)

Take w = 2 1 0 1 2 0 1 0 1. Its Lyndon factorisation is 2 | 1 | 012 | 01 | 01, of type 32211.

- The order is 1 ≺ 5 ≺ 4 ≺ 2 ≺ 7 ≺ 9 ≺ 3 ≺ 6 ≺ 8, so π = 1 4 7 3 2 8 5 9 6.
- Splitting π gives the cycles (1)(4)(7 3 2)(8 5)(9 6), so σ = 1 7 2 4 8 9 3 5 6.
- s = 2 2 1 1 1 1 0 0 0 and DES σ = {2, 6}. Both are places where s drops.

As a check on G3: position 3 (the letter 0 of the factor 012) has succ(3) = 4, and σ(π(3)) = σ(7) = 3 = π(4).

## Consequences recorded elsewhere

- Inversions do **not** transport along types. For n ≤ 7, inv and maj are equidistributed on a cycle type only for (1ⁿ), (2) and (2,2) (`library/laws/shape-determinant-equidistribution.md`, L7). The shape case is different: there the two statistics agree on every class.
- Problem 11.6.2 (derangements and desarrangements) holds when the first ascent is taken with σ(n+1) = +∞. The text's gloss through shapes misclassifies the decreasing permutation (see the law record, L9).
