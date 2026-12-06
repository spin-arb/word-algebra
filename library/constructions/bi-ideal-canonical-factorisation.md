+++
id = "construction.bi-ideal-canonical-factorisation"
kind = "construction"
notation = "A: alphabet; (f_1, ..., f_n): bi-ideal sequence, f_{i+1} = f_i g_i f_i, f_1 nonempty, g_i in A* possibly empty; Z_n: Zimin word, Z_1 = x_1, Z_{i+1} = Z_i x_{i+1} Z_i; (w_1, ..., w_n): canonical factorisation; (w'_1, ..., w'_n): inverse canonical factorisation"
standing = "source-stated (definitions; the maps; the converse direction stated as 'one easily verifies'; Proposition 4.2.2; Examples 4.1.1, 4.2.1 and the abababababa example); independently-proved (the four-way bijection with explicit inverses, written out below); computational-evidence (exhaustive agreement on all binary words of length <= 14 and ternary words of length <= 9, every order)"
statement = "For a fixed word f and order n, four sets are in explicit bijection: bi-ideal sequences of order n ending in f; n-sequences (w_i in w_{i+1}...w_n A*) with product f; inverse n-sequences (w_{i+1} in A* w_1...w_i) with product f; and morphisms h with h(x_1) nonempty, h(x_j) possibly empty for j >= 2, and h(Z_n) = f. Forward maps: w_n = f_1, w_{n-i} = f_i g_i; w'_1 = f_1, w'_{i+1} = g_i f_i; h(x_1) = f_1, h(x_{i+1}) = g_i. Inverses: f_i = w_{n-i+1}...w_n = w'_1...w'_i = h(Z_i). Reciprocity (Proposition 4.2.2): w'_1...w'_{i+1} = f_{i+1} = w_{n-i}...w_n. The number of canonical factorisations of f of order n is the number of halving chains of length n in the border set of f."
hypotheses = ["n >= 1; f nonempty", "the h in the Zimin correspondence need be non-erasing on x_1 only; the source's forward direction takes a non-erasing morphism, while the morphism of its converse direction sends x_{i+1} to g_i, which may be empty"]
sources = [
  "acow; acow-ms; manuscript p. 120; ch. 4, sec. 4.1; bi-ideal sequences, the g_i, sesquipowers, degree; Example 4.1.1 (Fibonacci); Zimin words Z_n",
  "acow; acow-ms; manuscript p. 121; ch. 4, sec. 4.1-4.2; bi-ideal sequences as images of Zimin words; Theorem 4.1.2 (= Proposition 3.1.4); n-sequences, inverse n-sequences, canonical factorisation, Eqs (4.2.1)-(4.2.2)",
  "acow; acow-ms; manuscript p. 122; ch. 4, sec. 4.2; inverse canonical factorisation, Eqs (4.2.3)-(4.2.4); the converse construction; Example 4.2.1; the abababababa example; Proposition 4.2.2 (reciprocity law)",
]
dependencies = ["library/laws/sesquipower-degree.md", "library/laws/n-division-adjacent-criterion.md", "library/constructions/zimin-reduction.md"]
evidence = ["research/factorisation-and-periodicity/bi-ideal-sequences/LOG.md", "research/factorisation-and-periodicity/bi-ideal-sequences/bi_ideal.py", "research/factorisation-and-periodicity/bi-ideal-sequences/runs/main.txt"]
+++

# Four presentations of a sesquipower

Printed-edition locators are unknown. Manuscript pages are the manuscript's running-head numbers.

## The four objects (source-stated, manuscript pp. 120–122)

Fix f ∈ A⁺ and n ≥ 1.

1. A **bi-ideal sequence** (f_1, …, f_n = f): f_1 ≠ ε, f_{i+1} = f_i g_i f_i. The g_i are determined by the sequence.
2. An **n-sequence** (w_1, …, w_n) of nonempty words with w_1⋯w_n = f and w_i ∈ w_{i+1}⋯w_n A* (each block begins with everything after it).
3. An **inverse n-sequence** (w'_1, …, w'_n) with w'_1⋯w'_n = f and w'_{i+1} ∈ A* w'_1⋯w'_i (each block ends with everything before it).
4. A **Zimin presentation**: a morphism h on {x_1, …, x_n} with h(x_1) ≠ ε and h(Z_n) = f, where Z_1 = x_1 and Z_{i+1} = Z_i x_{i+1} Z_i.

The source defines the maps (1) → (2), (1) → (3) and (1) → (4) and states their converses. These are the canonical factorisation w_n = f_1, w_{n−i} = f_ig_i; the inverse canonical factorisation w'_1 = f_1, w'_{i+1} = g_if_i; and h(x_1) = f_1, h(x_{i+1}) = g_i. The converses are f_i = w_{n−i+1}⋯w_n, f_i = w'_1⋯w'_i and f_i = h(Z_i).

**Reciprocity law (Proposition 4.2.2, manuscript p. 122).** For 0 ≤ i ≤ n − 1, w'_1⋯w'_{i+1} = f_{i+1} = w_{n−i}⋯w_n. The prefix products of the inverse factorisation and the suffix products of the canonical one are the same words: the terms of the sequence.

## The bijection, with proofs (independently proved)

Write t_i = w_i⋯w_n.

*(1) → (2) lands in n-sequences, and the maps are mutually inverse.* From f_{i+1} = f_ig_if_i = w_{n−i}f_i, induction gives f_{i+1} = w_{n−i}⋯w_n (Eq. 4.2.1), so t_{n−i} = f_{i+1} and w_1⋯w_n = f_n = f. Then w_{n−i} = f_ig_i begins with f_i = t_{n−i+1}, which is the n-sequence condition. Conversely, given an n-sequence, set f_i = t_{n−i+1}. Then f_{i+1} = w_{n−i}f_i, and w_{n−i} = f_i y for some y because w_{n−i} begins with t_{n−i+1}. So f_{i+1} = f_i y f_i, a bi-ideal step with g_i = y. The composites are identities because both maps read off the same suffix products t_i.

*(1) → (3)* is the mirror image: f_{i+1} = f_i·g_if_i = f_iw'_{i+1}, so f_i = w'_1⋯w'_i (Eq. 4.2.3) and w'_{i+1} = g_if_i ends with f_i. Conversely, given an inverse n-sequence, f_i = w'_1⋯w'_i and w'_{i+1} = y f_i gives f_{i+1} = f_i y f_i.

*(1) → (4):* h(Z_{i+1}) = h(Z_i)g_ih(Z_i) = f_ig_if_i by induction. Conversely, the h(Z_i) form a bi-ideal sequence, since h(x_1) ≠ ε. Reciprocity is Eqs 4.2.1 and 4.2.3 read together. ∎

The Zimin condition needs h(x_1) ≠ ε only. The g_i, and so h(x_j) for j ≥ 2, may be empty. This matters for counting: for example (a, aa) is a bi-ideal sequence with g_1 = ε, and (a, a) is its canonical factorisation.

## Counting and degree

By the bijection and the border description of bi-ideal sequences (`library/laws/sesquipower-degree.md`), the canonical factorisations of f of order n correspond to chains |f| = b_1 > ⋯ > b_n ≥ 1 of border lengths of f with 2b_{i+1} ≤ b_i. The largest such n is the degree. The source's example (manuscript p. 122): abababababa has border lengths 9, 7, 5, 3, 1. Its chains of length 3 are 11 > 5 > 1 and 11 > 3 > 1, giving the canonical factorisations (ababab, abab, a) and (abababab, ab, a), as the source states. No chain of length 4 exists, so the degree is 3.

## Source examples reproduced (computational)

- Example 4.1.1: the even- and odd-indexed Fibonacci prefixes satisfy the stated recurrences and are bi-ideal sequences (checked for f_2, …, f_14 and f_1, …, f_13).
- Example 4.2.1: (a, aba, ababaaba) has canonical factorisation (ababa, ab, a) and inverse canonical factorisation (a, ba, baaba).

## Evidence (computational)

`bi_ideal.py` (section `corr`) enumerates the four sets independently for every word and every n up to one beyond the degree. Bi-ideal sequences come from the border recursion, n-sequences and inverse n-sequences from all compositions of f, and Zimin presentations from a length-equation search. It checks that the forward maps carry the first set onto each of the others, that the inverse maps recover the sequence, and that reciprocity holds term by term. There are 0 mismatches over 96 608 (word, n) pairs for binary words of length ≤ 14 and 73 446 pairs for ternary words of length ≤ 9 (`runs/main.txt`).

## Not established here

Section 4.3 (sesquipowers and recurrence; Proposition 4.3.3's bound D(n)), Section 4.4 (the Lyndon-word coding δ and Theorems 4.4.4 and 4.4.5 extending Shirshov's theorem) and Section 4.5 (finiteness conditions for semigroups) are not recorded here.
