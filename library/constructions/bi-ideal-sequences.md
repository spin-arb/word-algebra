+++
id = "construction.bi-ideal-sequences"
kind = "construction"
notation = "A: alphabet, totally ordered where orders are used; < on A*: lexicographic order, a proper prefix is smaller; (f_1..f_n): bi-ideal sequence, f_{i+1} = f_i g_i f_i; (w_1..w_n): canonical factorisation; (w'_1..w'_n): inverse canonical factorisation; Z_n: Zimin word over x_1, x_2, ...; u^w: the infinite power uuu..."
standing = "source-stated (definitions, Eqs 4.2.1-4.2.4, Proposition 4.2.2, 4.2.5, 4.2.6; Problems 4.1.1-4.1.3, 4.2.1, 4.4.1 as exercise statements); independently-proved (the generalised n-division criterion for arbitrary sequences, the decrease lemma for n-sequences, the border-chain solution of Problem 4.1.3, the strict/non-erasing refinement of the Zimin correspondence); computational-evidence (exhaustive checks on all words over {a,b} up to length 14 and {a,b,c} up to length 9; generalised criterion on 1 279 291 sequences)"
statement = "Bi-ideal sequences of order n ending at a word f, canonical factorisations of f that are n-sequences, inverse canonical factorisations that are inverse n-sequences, and morphisms phi of the Zimin word Z_n with phi(x_1) nonempty and phi(Z_n) = f are four descriptions of the same object, with explicit mutually inverse translations. Under these translations the strict sequences (all g_i nonempty) are exactly the images of Z_n under non-erasing morphisms. For any sequence (u_1..u_n) of nonempty words, being an n-division (every nontrivial rearrangement of the blocks is lexicographically smaller) is equivalent to u_{i+1}u_i < u_i u_{i+1} for every i, and to u_1^w > u_2^w > ... > u_n^w; the source proves this only for n-sequences and inverse n-sequences."
hypotheses = ["words are finite; f_1 nonempty; g_i may be empty unless 'strict' is stated", "the lexicographic order of A* is the one induced by a total order of A, a proper prefix being smaller"]
sources = [
  "acow; acow-ms; manuscript p. 120; ch. 4, sec. 4.1; bi-ideal sequence, sesquipower of order n, degree, the two maximal sequences ending at abababababa, Example 4.1.1 (Fibonacci words of even and of odd index)",
  "acow; acow-ms; manuscript pp. 120-121; ch. 4, sec. 4.1; Zimin words Z_n and the correspondence with bi-ideal sequences; Theorem 4.1.2",
  "acow; acow-ms; manuscript p. 121; ch. 4, sec. 4.2; n-sequence, inverse n-sequence, canonical factorisation, Eqs (4.2.1), (4.2.2)",
  "acow; acow-ms; manuscript p. 122; ch. 4, sec. 4.2; inverse canonical factorisation, Eqs (4.2.3), (4.2.4), Example 4.2.1, the two canonical factorisations of abababababa, Proposition 4.2.2 (reciprocity law)",
  "acow; acow-ms; manuscript pp. 123-124; ch. 4, sec. 4.2; n-division and inverse n-division, Example 4.2.3, Proposition 4.2.4 (from Lothaire 1983), Proposition 4.2.5 with proof, Proposition 4.2.6",
  "acow; acow-ms; manuscript pp. 139-141; ch. 4, Problems 4.1.1, 4.1.2, 4.1.3, 4.2.1, 4.2.2, 4.4.1",
]
dependencies = ["library/constructions/zimin-reduction.md", "library/laws/sesquipower-unavoidability.md", "library/constructions/lyndon-descent-derivation.md"]
evidence = ["research/factorisation-and-periodicity/bi-ideal-sesquipowers/LOG.md", "research/factorisation-and-periodicity/bi-ideal-sesquipowers/sesq.py", "research/factorisation-and-periodicity/bi-ideal-sesquipowers/check_a.py", "research/factorisation-and-periodicity/bi-ideal-sesquipowers/check_a.out", "research/factorisation-and-periodicity/bi-ideal-sesquipowers/check_general_division.py", "research/factorisation-and-periodicity/bi-ideal-sesquipowers/check_general_division.out"]
+++

# Bi-ideal sequences, canonical factorisations and n-divisions

Printed-edition locators are unknown. Manuscript pages are the running-head numbers of `acow-ms`. Statements of the source are paraphrased, not transcribed.

## Objects (source-stated, manuscript pp. 120-123)

A **bi-ideal sequence** is a finite or infinite sequence of words f_1, f_2, … with f_1 nonempty and f_{i+1} ∈ f_i A* f_i for every i. Equivalently f_i is both a prefix and a suffix of f_{i+1} and 2|f_i| ≤ |f_{i+1}|. The middle word g_i in f_{i+1} = f_i g_i f_i is unique and may be empty. A finite sequence of length n has **order n**; its last term is a **sesquipower of order n**. The **degree** of a nonempty word is the largest order of a bi-ideal sequence ending at it. Several maximal sequences can end at the same word: abababababa has degree 3 and ends both (a, aba, abababababa) and (a, ababa, abababababa) (p. 120).

An **n-sequence** is (w_1, …, w_n) of nonempty words with w_i ∈ w_{i+1} ⋯ w_n A* for i < n. An **inverse n-sequence** has w_{i+1} ∈ A* w_1 ⋯ w_i (p. 121).

For a bi-ideal sequence (f_1..f_n) with middles g_i (p. 121-122):

| object | forward construction | inverse construction |
|---|---|---|
| canonical factorisation (w_1..w_n), an n-sequence | w_n = f_1, w_{n−i} = f_i g_i | f_i = w_{n−i+1} ⋯ w_n |
| inverse canonical factorisation (w'_1..w'_n), an inverse n-sequence | w'_1 = f_1, w'_{i+1} = g_i f_i | f_i = w'_1 ⋯ w'_i |
| Zimin morphism φ, with Z_1 = x_1, Z_{i+1} = Z_i x_{i+1} Z_i | φ(x_1) = f_1, φ(x_{i+1}) = g_i | f_i = φ(Z_i) |

In every row the last term is f_n = w_1 ⋯ w_n = w'_1 ⋯ w'_n = φ(Z_n). The **reciprocity law** (Proposition 4.2.2, p. 122) is the coincidence of the two inverse constructions: for each i, w'_1 ⋯ w'_{i+1} = f_{i+1} = w_{n−i} ⋯ w_n.

Worked values agreeing with the source (`check_a.out`): (a, aba, ababaaba) has g = (b, ba), canonical factorisation (ababa, ab, a), inverse (a, ba, baaba) (Example 4.2.1); abababababa has canonical factorisations (ababab, abab, a) and (abababab, ab, a) (p. 122); the Fibonacci words of even index and of odd index each form a bi-ideal sequence (Example 4.1.1).

## The correspondence is a bijection, and where it is not non-erasing

*Inverse verification (independently proved).* Each forward map followed by its inverse is the identity on bi-ideal sequences: for the canonical row, w_{n−i+1} ⋯ w_n = f_{i−1} g_{i−1} f_{i−1} = f_i by induction (Eq. 4.2.1); the inverse row is the mirror; φ(Z_{i+1}) = φ(Z_i) g_i φ(Z_i) = f_{i+1}. In the other direction an n-sequence gives the bi-ideal sequence f_i = w_{n−i+1} ⋯ w_n (f_{i+1} = w_{n−i} f_i and w_{n−i} begins with f_i, so f_{i+1} ∈ f_i A* f_i), and its canonical factorisation returns (w_i). A morphism φ with φ(x_1) ≠ ε gives (φ(Z_i))_i, whose middles are φ(x_{i+1}).

**The Zimin morphism can erase.** The source calls φ non-erasing in one direction and builds the converse φ with φ(x_{i+1}) = g_i, which is empty whenever f_{i+1} = f_i f_i. The exact statement (independently proved, immediate from the table) is:

- bi-ideal sequences of order n ↔ morphisms with φ(x_1) ≠ ε;
- *strict* bi-ideal sequences (2|f_i| < |f_{i+1}| for all i) ↔ non-erasing morphisms.

So "f contains a sesquipower of order n" is weaker than "f encounters Z_n" in the sense of acow ch. 3 (non-erasing morphisms, library/constructions/zimin-reduction.md). The thresholds differ: over two letters a sesquipower of order 3 is forced at length 13 but a non-erasing image of Z_3 only at length 29 (library/laws/sesquipower-unavoidability.md). The source's derivation of Theorem 4.1.2 from Proposition 3.1.4 uses only the valid direction (non-erasing images are sesquipowers).

Exhaustive check (HA1, `check_a.py`): every bi-ideal sequence ending at every word over {a,b} of length ≤ 14 and over {a,b,c} of length ≤ 9 (62 289 words, 120 071 sequences) round-trips through all three rows, and reciprocity holds. No failure.

## A decrease lemma for n-sequences (independently proved)

In an n-sequence, w_{i+1} is a proper prefix of w_i for every i ≤ n − 2, because w_i begins with w_{i+1} w_{i+2} ⋯ w_n, which is longer than w_{i+1}. Hence w_1 > w_2 > ⋯ > w_{n−1} ≥ w_n automatically, and **the sequence is strictly decreasing iff w_{n−1} ≠ w_n, i.e. iff g_1 ≠ ε**. (Checked on every sequence of the HA1 range, no violation.) The source uses the same prefix argument for the specific sequence in its proof of Theorem 4.4.4 (p. 130).

## n-divisions: the general criterion

A sequence (u_1..u_n) of nonempty words is an **n-division** when every nontrivial permutation σ gives u_{σ(1)} ⋯ u_{σ(n)} < u_1 ⋯ u_n; an **inverse n-division** has > instead (p. 123). The source proves (Proposition 4.2.5, p. 123-124) that an n-sequence is an n-division iff u_{i+1}u_i < u_i u_{i+1} for every i, states the same for inverse n-sequences (Proposition 4.2.6, p. 124), and gives (Example 4.2.3) ababbaba with the unique 3-division (ababb, ab, a) and no 4-division. The hypothesis that the sequence be an n-sequence is unnecessary.

**Lemma (classical; independently proved here).** For nonempty u, v: uv < vu iff u^ω < v^ω, and uv = vu iff u^ω = v^ω.

*Proof.* If uv = vu then u and v are powers of one word, so u^ω = v^ω. Suppose uv < vu. Since |uv| = |vu|, Proposition 4.2.4 (p. 123: prefixing preserves <, and two words of equal length that differ keep their order under any suffixes) gives, by prefixing u^{k−j−1} and suffixing u^j, the chain u^k v < u^{k−1} v u < ⋯ < v u^k, and in the same way, with v in place of u, u^k v^j < v^j u^k for all k, j ≥ 1. Take k = |v| and j = |u|, so u^k and v^j have the same length L. Then the two sides have equal length 2L, so their first L letters decide: u^k < v^j, or u^k = v^j. The latter forces u and v to commute, contradicting uv ≠ vu. So the first L letters of u^ω are smaller than those of v^ω. The case uv > vu is symmetric, and the three cases on each side are exhaustive. ∎

Hence the relation u ≺ v :⇔ uv < vu is a strict weak order (transitive, since < on infinite words is).

**Theorem (generalised Propositions 4.2.5 and 4.2.6; independently proved).** For every sequence (u_1..u_n) of nonempty words the following are equivalent: (i) it is an n-division; (ii) u_{i+1} u_i < u_i u_{i+1} for 1 ≤ i < n; (iii) u_1^ω > u_2^ω > ⋯ > u_n^ω. Dually for inverse n-divisions with all inequalities reversed.

*Proof.* (i)⇒(ii) is the source's argument, which never uses the n-sequence property: swapping one adjacent pair gives a word equal to or larger than u_1 ⋯ u_n unless u_{i+1}u_i < u_i u_{i+1} (Proposition 4.2.4). (ii)⇔(iii) is the lemma. (iii)⇒(i): by transitivity u_j u_i < u_i u_j for all i < j. Let σ ≠ id. The word u_{σ(1)} ⋯ u_{σ(n)} has an adjacent position t with σ(t) > σ(t+1). Exchanging those two blocks replaces u_{σ(t)} u_{σ(t+1)} by the larger u_{σ(t+1)} u_{σ(t)} of the same length inside a fixed context, so it strictly increases the word (Proposition 4.2.4) and reduces the number of inversions by one. Repeating reaches the identity, so the original word was strictly smaller than u_1 ⋯ u_n. ∎

Consequences:
- **Problem 4.4.1** (p. 141, exercise) follows at once: for Lyndon words l_1 > ⋯ > l_n and exponents k_i ≥ 1, (l_i^{k_i})^ω = l_i^ω, and for Lyndon words l > l' one has l' l < l l' (l'l is Lyndon and l'l < l ≤ l l'), so (l_1^{k_1}, …, l_n^{k_n}) is an n-division.
- Whether a word is n-divided is decided by a dynamic programme over cut positions that only compares adjacent blocks (`n_divided` in `thresholds.py`), not by n! permutations.
- Problem 4.2.1 (p. 140; canonical vs inverse canonical, and n-division of one iff inverse n-division of the other) holds on every case of the HA1 range.

Evidence: brute force over all permutations against criterion (ii) on all factorisations into 2 to 5 blocks of all binary words of length ≤ 11, and into 2 to 4 blocks of all ternary words of length ≤ 7 (1 279 291 sequences, 61 395 n-divisions, 0 disagreements); the lemma on all 64 516 pairs of binary words of length ≤ 7 (`check_general_division.out`). The frozen hypothesis HA3 (that a counterexample among arbitrary 3-block sequences exists) is refuted by the theorem, not merely unsupported.

## Quasi-powers and borders (Problems 4.1.1-4.1.3)

Problem 4.1.2 defines a quasi-power of order n + 1 as a word in uA⁺ ∩ A⁺u for a quasi-power u of order n; Problem 4.1.1 writes the analogous quasi-ideal condition with A*, which would allow f_{i+1} = f_i and make the degree unbounded, so the A⁺ reading is used here. Then (independently proved) the quasi-ideal sequences ending at w are the chains of proper borders of w, because a border of a border is a border and the proper borders of w are totally ordered by length, each a border of every longer one. A maximal chain cannot skip a border b (if |f_i| < |b| < |f_{i+1}|, then f_i is a border of b and b of f_{i+1}, so b can be inserted). So the maximal chain is unique and lists all borders, and the quasi-power degree of w is 1 + (number of proper periods of w), as Problem 4.1.3 asserts. Checked on the HA1 range, no failure.

## Boundaries

- Order 1: every nonempty word, with canonical factorisation (f). The empty word has no bi-ideal sequence.
- g_i = ε gives f_{i+1} = f_i², a square; strict sequences exclude this.
- Infinite bi-ideal sequences converge to x = f_1 (g_1 f_1)(g_2 f_2) ⋯, whose blocks are the inverse canonical factors (p. 124); see library/laws/sesquipower-unavoidability.md for the recurrence characterisation.
- The lexicographic order is not the radix order; all comparisons of rearrangements are between words of equal length, where the two agree.
