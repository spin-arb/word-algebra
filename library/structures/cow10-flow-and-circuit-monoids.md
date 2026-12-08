```toml
id = "cow10-flow-and-circuit-monoids"
kind = "structure"
notation = "A totally ordered alphabet; M(A) = (A x A)* two-row matrices [w' over w] (top w', bottom w); F(A) flow monoid; C(A) circuit monoid; W^a bottom subword under top a; Gamma(v) = [vbar over v], vbar the nondecreasing rearrangement; Pi(c) bottom row of the normal form; gamma(w) = [delta w over w] for w dominated, delta the left rotation; mu, beta"
standing = "source-stated (cow) + independently-proved (normal form, cancellation, uniqueness of the last dominated factor; written here, no second reader) + computational-evidence"
statement = "Two-row matrices modulo commuting adjacent columns with distinct top letters form the flow monoid F(A). A flow is determined by its top multiset and the bottom subwords W^a, its normal form is the stable sort by top letter, and F(A) is cancellative (cow Lemma 10.3.1, Theorem 10.3.2, Corollary 10.3.3). Flows whose bottom is a rearrangement of the top form the circuit monoid C(A). Gamma and Pi are mutually inverse bijections A* <-> C(A) (10.4.4), and every nonempty circuit has exactly one factorisation into dominated circuits gamma(x) with weakly increasing first letters (cow Theorem 10.4.1). C(A) is the trace monoid on cycles with disjoint cycles commuting (Problem 10.4.2), and its Moebius series is sum over products of disjoint cycles of (-1)^{#cycles} c (Problem 10.4.3). Under the commutative image it gives det(I - B) and, with weights b(i,j) X_j, the MacMahon Master Theorem (Problems 10.4.4-10.4.5)."
hypotheses = ["A totally ordered (finite for Problems 10.4.3-10.4.5)", "the adjacency rule of (10.3.1)-(10.3.2) refers only to top letters", "dominated = first letter strictly greater than every other letter"]
sources = ["cow / cow-ch10-scan (sha256 e1bf2171...28b04, 1983 printing; relation to the 1997 printing unknown), printed pp. 189-197: section 10.3 ((10.3.1)-(10.3.5), Lemma 10.3.1, Theorem 10.3.2, Corollary 10.3.3) and section 10.4 ((10.4.1)-(10.4.9), Theorem 10.4.1, Lemma 10.4.2); Problems 10.4.1-10.4.5, pp. 210-211", "P. Cartier and D. Foata, Problemes combinatoires de commutation et rearrangements, LNM 85 (1969), cited by cow pp. 207, 210-211 (bibliographic only, not read)"]
dependencies = ["library/constructions/cow10-fundamental-transformations.md", "library/constructions/biword-commutation-algorithm.md"]
evidence = ["research/transformations-and-realisations/cow10-rearrangements/LOG.md", "research/transformations-and-realisations/cow10-rearrangements/rearr.py", "research/transformations-and-realisations/cow10-rearrangements/check.py", "research/transformations-and-realisations/cow10-rearrangements/check.out"]
```

# Flow and circuit monoids (cow ch. 10, sections 10.3-10.4)

## Formation

- **Two-row matrices.** M(A) is the free monoid on A x A. Write an element as [w' over w]: a top word w' over a bottom word w of the same length. The product is juxtaposition.
- **Adjacency (10.3.1)-(10.3.2), p. 189.** Two neighbouring columns (a' over a)(b' over b) may be exchanged when a' ≠ b'. Only the top letters decide. Columns with equal tops never pass each other.
- **Flow monoid F(A).** The quotient of M(A) by the equivalence that adjacency generates. The equivalence is compatible with the product (p. 189).
- **Circuit monoid C(A), p. 193.** The flows whose bottom word is a rearrangement of the top word. They form a submonoid.

## Invariants and normal form

- **Invariants (Lemma 10.3.1, p. 190).** For each letter a, let W^a be the subword of the bottom row lying under the columns with top a, in order. Equivalent matrices have the same W^a for every a, and their top words are rearrangements of each other, as are their bottom words.
- **Normal form (Theorem 10.3.2, pp. 190-192).** Each nonempty flow factors uniquely as [a_1^{m_1} over v_1][a_2^{m_2} over v_2] ⋯ with a_1 < a_2 < ⋯. Here v_i = W^{a_i}. Equivalently, the normal form is the **stable sort of the columns by top letter**.
- **Independent argument (written here).** Adjacency never reorders equal tops, so the family (W^a) is invariant. Bubble-sorting by top letter swaps only neighbours with distinct tops. So a matrix is equivalent to its stable sort, and two matrices are equivalent exactly when their stable sorts coincide.
- **Check.** Over a 3-letter alphabet and every length ≤ 5, the classes of the adjacency closure (union-find) equal the stable-sort classes. At length 5 there are 5,103 flows.
- **Product.** On normal forms, f · g is computed letter by letter: W^a(fg) = W^a(f) W^a(g). Cost O(|f| + |g| + |A|), by inspection; not measured.
- **Cancellation (Corollary 10.3.3).** If f f'' = f' f'' then f = f', and symmetrically on the left. Once the product formula above holds, this is immediate, since each W^a cancels in A*. Checked for all flows of length ≤ 3 over 3 letters (334 flows, both sides).

## Circuits as words, and the dominated circuit factorisation

- **Gamma and Pi.** Gamma(v) = [vbar over v] (10.4.3). Pi(c) = W^{a_1} W^{a_2} ⋯ W^{a_n}, the bottom row of the normal form (10.4.2), (10.4.6). They are mutually inverse bijections A* ↔ C(A), and Pi(c) is a rearrangement of the top of c (10.4.5). So every word *is* a circuit, read in normal form.
- **Dominated circuits.** gamma(w) = [delta w over w], with w dominated and delta w = a_2 ⋯ a_m a_1 (10.4.7)-(10.4.8). gamma is a bijection from dominated words onto dominated circuits. Fc denotes the first letter of w.
- **Theorem 10.4.1 (p. 194).** Every nonempty circuit c is c = d_1 ⋯ d_r for exactly one sequence of dominated circuits with Fd_1 ≤ ⋯ ≤ Fd_r.
- **Construction: the peeling walk.** This is the proof's Lemma 10.4.2 in executable form.
  1. Let M be the largest letter of the circuit.
  2. Take the rightmost unused column with top M and record its bottom x.
  3. Then take the rightmost unused column with top x, and continue until the bottom M appears.
  4. The recorded bottoms, reversed, form the dominated word of the last factor d_r. Remove those columns and repeat.
  
  The cost is O(m + |A|), by inspection; not measured.
- **Uniqueness argument (written here).** The last factor's first letter must be M. Its columns are the last under each top letter. Within gamma(x_1 ⋯ x_k), the column (x_j over x_{j-1}) is the last one with top x_j, for j ≥ 2. So the walk is forced. Right cancellation then finishes the induction.
- **Checks.** First, Delta is a bijection from each rearrangement class onto the circuits of that content (4 letters, length ≤ 7; 3 letters, length ≤ 8). Here Delta is the product of gamma over the increasing factorisation (see the [construction record](../constructions/cow10-fundamental-transformations.md)). Second, a brute force tries every dominated last factor and finds exactly one factorisation for each of 5,460 circuits (4 letters, length ≤ 6).

## Alternative descriptions

- **Intercalation monoid (Problem 10.4.1, p. 210).** Transport the product of C(A) to A* through Pi and Gamma: w τ w' = Pi(Gamma(w) Gamma(w')). Cut w into blocks w_1, …, w_n of lengths |w|_{a_1}, …, |w|_{a_n}, and w' likewise. Then w τ w' = w_1 w'_1 w_2 w'_2 ⋯ w_n w'_n. The printed example 311454 τ 52243 = 31521245443 reproduces, and the formula holds for all pairs of length ≤ 4 over 3 letters.
- **Trace monoid on cycles (Problem 10.4.2).** A cycle is gamma(w) with w a word of distinct letters. Its columns have distinct tops, so it depends only on the cyclic permutation. Cycles generate C(A), and disjoint cycles commute. Check over 3 letters, length ≤ 5 (8 cycles, 364 circuits): every circuit is a product of cycles. Two cycle sequences give the same circuit exactly when they are equal as traces. Trace equality was tested by projection onto every dependent pair.
- **Moebius inversion (Problem 10.4.3).** Let mu(c) = (-1)^{p(c)} when c is a product of p(c) disjoint cycles (equivalently, c has distinct letters), and mu(c) = 0 otherwise. Then (sum mu(c) c)(sum c) = 1 = (sum c)(sum mu(c) c). Checked in the algebra of C({1,2,3}) truncated at length 6, using normal-form products; 16 circuits have mu ≠ 0.
- **Determinant and MacMahon (Problems 10.4.4-10.4.5).** Put beta(c) = ∏ b(top_i, bottom_i). Then det(I - B) = sum mu(c) beta(c), and det(I - B)^{-1} = sum beta(c). These were checked only in commuting variables: n = 2, 3, with the inverse through degree 4. Substituting b(i,j) = b'_{ij} X_j gives 1/det(I - B'X) = sum_m a(m) X^m, where a(m) is the coefficient of X^m in ∏_i (sum_j b'_{ij} X_j)^{m_i}. Checked for 3 random integer matrices for each of n = 2 (through degree 6) and n = 3 (through degree 5). The chapter states the partially commutative version in Z[[B]], where b(i,j) and b(i',j') commute when i ≠ i'. That is exactly the flow adjacency, with the top as row index. The noncommutative det(I - B) used there is not defined in the chapter: **unknown** here.

## Boundary and empty cases

- The empty matrix is the identity flow and the empty circuit. Gamma(ε) = ε, and mu(ε) = beta(ε) = 1.
- A flow [a^m over v] has a single representative (p. 189).
- Over a one-letter alphabet, F(A) = M(A) is free of rank 1, and C(A) ≅ N. Every circuit a^m factors as (gamma(a))^m.

## Transport

- A strictly increasing relabelling of A induces isomorphisms of F(A) and C(A), and these commute with Gamma, Pi and the dominated factorisation.
- An order-reversing relabelling preserves F(A) and C(A) as monoids. It does not preserve the dominated factorisation, because "dominated" uses the order.
- Pi forgets nothing on C(A), and Gamma is its inverse. The product transported to words is the intercalation product, not concatenation.
