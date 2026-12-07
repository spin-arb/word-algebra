+++
id = "law.cycle-lemma"
kind = "law"
notation = "A alphabet with a weight morphism delta: A* -> (Z, +); w has the Lukasiewicz property when every strict prefix v of w has delta(v) > delta(w) (the empty prefix included, so delta(w) < 0); a cut of w at t (0 <= t < |w|) is the conjugate w[t+1..|w|] w[1..t]; S_j = delta(w[1..j]) is the prefix walk"
standing = "source-stated (Lemma 9.1.10, Corollaries 9.1.11 and 9.1.12, appcw-ms pp. 453-454); independently-proved (the k-fold form and its first-passage description, below; the necessity of delta >= -1 by counterexample); computational-evidence (exhaustive checks of all five statements up to the bounds in cyclelemma.out)"
statement = "Cycle lemma: if delta(w) = -1 then exactly one cut of w has the Lukasiewicz property, for any integer weights. k-fold form: if every letter has delta >= -1 and delta(w) = -k < 0, exactly k of the |w| cut positions do, namely the cuts just after the first passages of the prefix walk at its k lowest levels. Consequences: Lukasiewicz words with n_i letters a_i and total weight -1 number (1/n) times the multinomial (Cor 9.1.11); for a code C, Lukasiewicz words of C* of weight -1 have generating function [y^-1] log 1/(1 - C(t;y)) (Cor 9.1.12)."
hypotheses = ["Lemma 9.1.10 and Cor 9.1.11-9.1.12 need only delta(w) = -1 (weights arbitrary integers); a word of weight -1 is primitive, so its |w| cuts give |w| distinct conjugates", "the k-fold form needs delta(a) >= -1 for every letter; with a letter of weight -2 the count can be smaller (the one-letter word of weight -2 has one good cut, not two)", "the k-fold count is over cut positions; if w = u^m then m divides k and the good cuts give k/m distinct words", "Cor 9.1.12 needs C to be a code (unique factorisation over C) and counts factorisations, the 1/k weighting coming from the k cuts of a word with k factors that start at a factor boundary"]
sources = [
  "appcw; appcw-ms; manuscript p. 453; ch. 9, sec. 9.1.4; definition of the Lukasiewicz property; Lemma 9.1.10 (cycle lemma) with proof",
  "appcw; appcw-ms; manuscript pp. 453-454; ch. 9, sec. 9.1.4; Corollary 9.1.11 (multinomial count; recovers Proposition 9.1.3 for A = {u, d}) and Corollary 9.1.12 (logarithm formula for codes)",
  "appcw; appcw-ms; manuscript pp. 459, 469-470; ch. 9, secs. 9.2.2, 9.3.1, 9.3.2; uses of the lemma in Proposition 9.2.2 (Staircase), the optimal-coding remark for trees with fixed degree proportions, and the balanced blossoming trees before Lemma 9.3.4 and in its second proof",
  "appcw; appcw-ms; manuscript pp. 478-479; ch. 9, Notes; attribution to Dvoretzky and Motzkin 1947, its reading as a combinatorial Lagrange inversion after Raney 1960, and the pointer to Lothaire 1997 ch. 11 (Notes read; the works cited there were not consulted)",
]
dependencies = ["library/constructions/catalan-factorisation.md", "library/laws/lattice-walk-sector-counts.md", "library/constructions/conjugation-and-rejection-samplers.md", "library/constructions/blossoming-tree-closure.md"]
evidence = ["research/transformations-and-realisations/counting-coding-sampling/LOG.md", "research/transformations-and-realisations/counting-coding-sampling/cyclelemma.py", "research/transformations-and-realisations/counting-coding-sampling/cyclelemma.out", "research/transformations-and-realisations/counting-coding-sampling/maps.out"]
+++

# The cycle lemma and its k-fold form

Printed (2005) locators are unknown; pages are `appcw-ms` manuscript pages.

## Setting

Weight each letter by an integer and extend additively to words, so a word is a walk on Z. The Lukasiewicz property says the walk stays strictly above its final value until the last step. Over {u, d} with weights +1, -1 these are the words Dd, a Dyck word followed by one down step. Over {x_0, x_1, ...} with weight x_i -> i - 1 they are the prefix codes of plane trees (p. 468; library/constructions/blossoming-tree-closure.md).

## Source-stated (paraphrased)

**Lemma 9.1.10 (p. 453).** For a word of weight -1 there is exactly one factorisation w = w1 w2, w1 nonempty, with w2 w1 Lukasiewicz. The source's w1 is the shortest prefix reaching the minimum of the prefix walk. Uniqueness: a shorter w1' leaves a strict prefix of negative weight in w2' w1'; a longer one leaves a nonnegative-weight suffix after a strict prefix of weight at most -1.

**Corollary 9.1.11 (pp. 453-454).** If the letter counts n_1, ..., n_k satisfy sum n_i delta(a_i) = -1, then the Lukasiewicz words with these counts number (1/n) n!/(n_1! ... n_k!), with n = sum n_i. The argument is that the class of conjugates has n elements, of which exactly one qualifies. For A = {u, d} this is C_n = (1/(2n+1)) C(2n+1, n), Proposition 9.1.3.

**Corollary 9.1.12 (p. 454).** If C is a code with bivariate generating function C(t; y), with t marking length and y weight, then the Lukasiewicz words of C* of weight -1 have generating function [y^-1] log 1/(1 - C(t; y)). Words with k code factors contribute [y^-1] C^k, and a fraction 1/k of them qualify. The source uses this for walks on the slit plane (library/laws/lattice-walk-sector-counts.md).

## The k-fold form (independently proved here)

**Claim.** Suppose every letter has weight at least -1 and delta(w) = -k < 0. Exactly k of the n = |w| cut positions t give a Lukasiewicz conjugate. They are the positions t at which the prefix walk S first reaches the levels m, m+1, ..., m+k-1, where m = min S.

**Proof.** Extend the prefix walk periodically, S_{j+n} = S_j - k for all integers j. The conjugate cut at t has prefix weights S_{t+i} - S_t for 0 <= i < n. It is Lukasiewicz iff S_{t+i} > S_t - k = S_{t+n} for 0 <= i < n. So t + n must be a strict running minimum of the bi-infinite walk over the window of length n before it. By periodicity, being below the previous window already makes it below everything earlier: for i < t, S_i = S_{i+n} + k > S_{i+n}, and induction moves i into the window. The good cuts are therefore exactly the strict left-to-right record lows of the bi-infinite walk, read in one period. Down steps have size at most 1, so a record low is set exactly when the walk first reaches a new lower integer. Each period lowers the walk by k, so each period contains exactly k record lows, one per level. Within the period ending at n these are the first passages at m, ..., m+k-1 (the last one being the global minimum at its first occurrence). ∎

For k = 1 this is the source's proof: w1 is the shortest prefix reaching the minimum. The hypothesis on weights is needed only for k >= 2; for k = 1 a single record low per period exists whatever the step sizes.

**Necessity of delta >= -1.** For the one-letter word b with weight -2, k = 2, but there is only one cut position. `cyclelemma.py` lists 170 such failures up to length 6 for weights {+1, -2} and {+1, -3}.

**Distinct words.** If w = u^m, the cut positions come in m translates of the cuts of u. Then m divides k, and the good cuts give k/m distinct conjugates. For k = 1, w is primitive, which is why Corollary 9.1.11 can count words rather than positions.

**Where the k-fold form is used.** The blossoming trees of sec. 9.3.2 have border words in {b, l} with two more l than b, so k = 2. The source's remark that a blossoming tree has exactly two canonical leaves whose rerootings are balanced (p. 470), and the second proof of Lemma 9.3.4 (the number of balanced rerootings equals leaves minus buds), are the k-fold form with k = leaves − buds. `maps.out` checks this on all blossoming trees with at most 6 nodes (positions; see library/constructions/blossoming-tree-closure.md).

## Computational evidence

`cyclelemma.out` reports exhaustive checks. (A) Lemma 9.1.10: 9431 words of weight -1 over five weightings, including weights -2 and -3. (B) The k-fold count: 20441 words over three weightings with all weights >= -1. (C) A counterexample without the hypothesis. (D) Corollary 9.1.11 by letter counts, up to length 8. (E) The first-passage description. `walks.out` checks Corollary 9.1.12 as a series identity for the slit-plane code up to length 13 (library/laws/lattice-walk-sector-counts.md).

## Reach

The lemma turns uniform sampling and counting of Lukasiewicz-type objects into sampling and counting of all rearrangements: draw a uniform rearrangement, then rotate it to its unique good cut. Every class has the same size n, so uniformity is preserved. This is the sampler Staircase (Proposition 9.2.2) and the entropy-coding remark for trees (p. 469). The k-fold form gives the same transfer with each class contributing k objects.
