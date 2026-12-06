+++
id = "law.n-division-adjacent-criterion"
kind = "law"
notation = "A = {a_1 < ... < a_k}: finite totally ordered alphabet, < also the lexicographic order on A*; for a nonempty word w, r(w) = sum_{j>=1} d_j (k+1)^{-j}, the value in [0, 1] of the infinite word w^omega read as base-(k+1) digits d_j in {1..k}; (w_1, ..., w_n): a sequence of nonempty words; t_i = w_i w_{i+1} ... w_n"
standing = "source-stated (definitions of n-sequence, n-division; Propositions 4.2.4, 4.2.5, 4.2.6; Example 4.2.3); independently-proved (the omega-value lemma, the criterion for arbitrary sequences, nonempty increments, the minimal length 2^n - 1 when k >= n with its witnesses, and the binary upper bound); computational-evidence (exhaustive checks listed below; exact binary minima for n <= 5); conjecture (the binary minimum 3 * 2^(n-1) - n - 1 for n >= 6)"
statement = "(1) For nonempty words x, y: xy < yx iff r(x) < r(y), and xy = yx iff r(x) = r(y). (2) Any sequence (w_1, ..., w_n) of nonempty words, n-sequence or not, is an n-division iff r(w_1) > r(w_2) > ... > r(w_n), iff w_{i+1} w_i < w_i w_{i+1} for every i; the source states the adjacent criterion for n-sequences and inverse n-sequences (Propositions 4.2.5, 4.2.6). (3) If an n-sequence w_i = t_{i+1} x_i (x_n := w_n) is an n-division then every x_i is nonempty, so |t_1| >= 2^n - 1. Over k letters this length is attained iff k >= n, exactly by the C(k, n) words Z_n(c_n, c_{n-1}, ..., c_1) with c_n < ... < c_1 letters. (4) Over two letters the minimum is at most 3 * 2^(n-1) - n - 1, with equality for n <= 5 by exhaustive search."
hypotheses = ["n >= 2; the words are nonempty", "lexicographic order induced by a total order on a finite alphabet (comparisons in the criterion are between words of equal length)"]
sources = [
  "acow; acow-ms; manuscript p. 121; ch. 4, sec. 4.2; definitions of n-sequence and inverse n-sequence; canonical factorisation, Eqs (4.2.1)-(4.2.2)",
  "acow; acow-ms; manuscript p. 123; ch. 4, sec. 4.2; definition of n-division and n-divided word; Example 4.2.3 (ababbaba); Proposition 4.2.4; Proposition 4.2.5 with proof continuing on p. 124",
  "acow; acow-ms; manuscript p. 124; ch. 4, sec. 4.2; Proposition 4.2.6",
  "acow; acow-ms; manuscript pp. 127-131; ch. 4, sec. 4.4; Theorems 4.4.4 and 4.4.5 (context only: sesquipowers whose canonical factorisation is an n-division; not re-proved here)",
]
dependencies = ["library/constructions/bi-ideal-canonical-factorisation.md"]
evidence = ["research/factorisation-and-periodicity/bi-ideal-sequences/LOG.md", "research/factorisation-and-periodicity/bi-ideal-sequences/bi_ideal.py", "research/factorisation-and-periodicity/bi-ideal-sequences/min_division.py", "research/factorisation-and-periodicity/bi-ideal-sequences/runs/main.txt", "research/factorisation-and-periodicity/bi-ideal-sequences/runs/extended.txt", "research/factorisation-and-periodicity/bi-ideal-sequences/runs/min_division_table.txt"]
+++

# n-divisions are sorted by omega-value

Printed-edition locators are unknown. Manuscript pages are the manuscript's running-head numbers.

## Source statements (manuscript pp. 121–124)

A sequence (u_1, …, u_n) of nonempty words is an *n-division* if u_{σ(1)} ⋯ u_{σ(n)} < u_1 ⋯ u_n for every nontrivial permutation σ. It is an *inverse n-division* if every such product is >. An *n-sequence* satisfies w_i ∈ w_{i+1} ⋯ w_n A* for i < n. These are exactly the canonical factorisations of sesquipowers of order n (`library/constructions/bi-ideal-canonical-factorisation.md`). **Proposition 4.2.5** states that an n-sequence is an n-division (inverse n-division) iff w_{i+1}w_i < w_iw_{i+1} (>) for every i. **Proposition 4.2.6** states the same for inverse n-sequences. The source's proof uses the n-sequence structure. Example 4.2.3: ababbaba has the unique 3-division (ababb, ab, a) and no 4-division.

## The omega-value lemma (independently proved)

Let B = k + 1 and give letter a_j the digit j. For a word w let v(w) be its integer value in base B, so that r(w) = v(w)/(B^{|w|} − 1) is the value of 0.www…. Then v(xy) = v(x)B^{|y|} + v(y), and since xy and yx have equal length and nonzero digits, xy < yx ⟺ v(xy) < v(yx) ⟺ v(x)(B^{|y|} − 1) < v(y)(B^{|x|} − 1) ⟺ r(x) < r(y). The same computation with = gives xy = yx ⟺ r(x) = r(y). ∎

So "xy < yx" is the strict part of a total preorder on nonempty words. Its classes are the sets of powers of one primitive word, since xy = yx exactly when x and y are powers of a common word. The lemma also gives **convexity**: r(uv) = λ r(u) + (1 − λ) r(v) with λ = B^{|v|}(B^{|u|} − 1)/(B^{|uv|} − 1) ∈ (0, 1).

## The criterion without the n-sequence hypothesis (independently proved)

**Theorem.** For any sequence (w_1, …, w_n) of nonempty words, the following are equivalent: (a) it is an n-division; (b) w_{i+1}w_i < w_iw_{i+1} for 1 ≤ i < n; (c) r(w_1) > r(w_2) > ⋯ > r(w_n). The same holds for inverse n-divisions with every inequality reversed.

*Proof.* (a) ⇒ (b): apply (a) to the transposition of i and i + 1 and cancel the common prefix w_1⋯w_{i−1}; the remaining words have the same suffix, and the two middle blocks have equal length, so w_{i+1}w_i < w_iw_{i+1}. (b) ⇔ (c) is the lemma applied to adjacent pairs. (c) ⇒ (a): the values are pairwise distinct. Starting from any nontrivial arrangement, bubble sort into decreasing r-order. Each step exchanges an adjacent pair x y with r(x) < r(y), turning P·xy·Q into P·yx·Q, which is strictly larger by the lemma because |xy| = |yx|. At least one step is needed, so the arrangement's product is strictly less than w_1⋯w_n. ∎

Consequences. A finite set of nonempty words can be ordered into an n-division iff no two of them commute, and then in exactly one way: by decreasing r. A word u is n-divided iff it has a factorisation into n nonempty blocks with strictly decreasing r. Whether the general form appears elsewhere in the literature is unknown here. The source states it only for n-sequences.

## How short can an n-divided canonical factorisation be? (independently proved, except where marked)

Let (w_1, …, w_n) be an n-sequence, w_i = t_{i+1}x_i for i < n, with x_n := w_n.

**Nonempty increments.** If it is an n-division, every x_i is nonempty. *Proof.* If x_{n−1} is empty then w_{n−1} = w_n and the two commute. If i < n − 1 and x_i is empty, then w_i = t_{i+1} = w_{i+1}⋯w_n, and by convexity r(w_i) is a positive-weight average of r(w_{i+1}), …, r(w_n). These are all at most r(w_{i+1}) and r(w_n) is strictly smaller, so r(w_i) < r(w_{i+1}), contradicting (c). ∎ Since |w_i| ≥ |t_{i+1}| + 1, the product has length |t_1| ≥ 2^n − 1.

**Equality needs n letters.** |t_1| = 2^n − 1 forces |w_n| = 1 and every |x_i| = 1. Then t_1 = Z_n(c_n, c_{n−1}, …, c_1) is a Zimin word image on single letters, w_n = c_n and w_i = t_{i+1}c_i. Compare w_iw_{i+1} = t_{i+1}c_iw_{i+1} with w_{i+1}w_i = w_{i+1}t_{i+1}c_i. They agree on the first |t_{i+1}| letters, because w_{i+1}t_{i+2} = t_{i+1} and t_{i+1} begins with t_{i+2}. At the next position they carry c_i and c_{i+1} respectively. So (b) needs c_{i+1} ≤ c_i. Equality is excluded, because c_{i+1} = c_i gives w_i = w_{i+1}², which commutes with w_{i+1}. Conversely, c_n < ⋯ < c_1 makes every comparison strict at that position. Hence **over k letters the minimum is 2^n − 1 iff k ≥ n, attained exactly by the C(k, n) Zimin images with strictly decreasing letters** (for example (abac, ab, a) over {a, b, c}). ∎

**Binary upper bound.** With w_n = a and w_i = t_{i+1}b^{n−i}, the sequence is an n-division for every n ≥ 2. *Proof.* For i < n − 1, w_iw_{i+1} and w_{i+1}w_i agree on their first |t_{i+1}| + n − i − 1 letters. The next letter is b in w_iw_{i+1} and the first letter a of t_{i+2} in w_{i+1}w_i. For i = n − 1 the words are aba and aab. ∎ Its product length is 3·2^{n−1} − n − 1: the lengths satisfy |w_i| = |t_{i+1}| + n − i, so |t_i| = 2|t_{i+1}| + n − i, and |t_n| = 1.

**Exact minima (computational evidence, exhaustive).** The minimum m(k, n), found by iterative deepening with exact search:

| n | k = 2 | 3 | 4 | 5 | 6 | 2^n − 1 |
|---|---|---|---|---|---|---|
| 2 | 3 | 3 | 3 | 3 | 3 | 3 |
| 3 | 8 | 7 | 7 | 7 | 7 | 7 |
| 4 | 19 | 16 | 15 | 15 | 15 | 15 |
| 5 | 42 | 34 | 32 | 31 | 31 | 31 |

For k = 2 the minimiser is unique for n ≤ 5 and is the family above. The n = 3 minimiser is the source's Example 4.2.3, ababbaba. **Conjecture:** m(2, n) = 3·2^{n−1} − n − 1 for all n. Two natural local lemmas that would give it are false. |x_i| ≥ |x_{i+1}| + 1 fails at (aabab, aab, a), and |x_i| ≥ n − i fails at the same sequence. A proof must therefore be global. No values for n ≥ 6 or for k = 3 beyond the table are claimed.

## Evidence (computational)

In `runs/main.txt` and `runs/extended.txt`, the brute-force permutation test and the adjacent criterion agree on every n-sequence and inverse n-sequence with n = 2, 3, 4. The families are binary products of length ≤ 12 (and ≤ 18 for n = 4) and ternary products of length ≤ 8 (≤ 12 for n = 4), with 0 mismatches. Over these families n = 4 has no division at all, so the minima above are what make the n = 4 case non-vacuous. Arbitrary tuples agree with criterion (c): n = 3, 4 binary with product length ≤ 11 (20 650 and 6 515 divisions), and n = 4 ternary with product length ≤ 7 (861 divisions), 0 mismatches. The lemma xy < yx ⟺ r(x) < r(y) holds on all 1 044 484 ordered pairs of binary words of length ≤ 9 and all 1 192 464 pairs of ternary words of length ≤ 6. In `runs/min_division_table.txt`, the pruned search reproduces the brute-force counts in four families before producing the table.
