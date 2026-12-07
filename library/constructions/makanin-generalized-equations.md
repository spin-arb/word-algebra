+++
id = "construction.makanin-generalized-equations"
kind = "construction"
notation = "S finite semigroup, S^eps = S with unit eps; an S-sequence (s_1, ..., s_m) and its representations (I, <=, phi_I) (linear orders over S); a system of boundary equations B = ((Gamma, bar), (I, <=, phi_I), left, B): Gamma a set of 2n variables with fixed-point-free involution bar, left: Gamma -> I, B a set of bricks (x, i, xbar, j) with left(x) <= i, left(xbar) <= j; a solution is a word w with I read as positions of w, phi(w(p, q)) = phi_I(p, q), and w(left(x), i) = w(left(xbar), j) for every brick; right(x) = max{i : (x, i, xbar, j) in B}; F: final indices; a basis is a brick (x, i, xbar, j) with j in F"
standing = "source-stated (definitions of secs. 12.3.1-12.3.5, Lemmas 12.3.4, 12.3.6, 12.3.21-12.3.28, Proposition 12.3.29, Theorem 12.3.10, Lemma 12.4.1, Theorem 12.4.2); computational-evidence (an executable realisation built from the definitions; the reduction's properties, Rules 1-4 downward correctness, the convex chain lemmas, Lemmas 12.3.21, 12.3.22 and the Lemma 12.4.1 table on 69,208 solution-guided runs; Rule 4 upward correctness for every admissible Step 1 choice on 3,105 small systems; Examples 12.3.7, 12.3.9, 12.3.30; no second reader); printed defects located: Example 12.3.9 brick for x_6, Example 12.3.30 bound on |I*|, the |I_0| <= d - 1 of p. 384"
statement = "A word equation with rational constraints is solvable iff the boundary system obtained from it (one variable per edge of a spanning forest of the occurrence graph, plus x_0 and x0bar comparing the two sides inside w = vv) is solvable. Boundary systems are decided by a finite search: Rules 1-3 delete trivial variables and an unused leftmost position; Rule 4 transports everything left of the critical boundary c onto the copy of the leftmost longest variable x_o, introduces one fresh variable x_nu that remembers the copy, deletes x_o and cuts the positions left of c. Every rule is upward correct, and downward correct with a shorter suffix of the solution or fewer variables. Every rule keeps the convex chain condition with respect to a set of final indices with |Gamma| + |F| non-increasing, so the exponent-of-periodicity bound caps the number of bricks and the search graph is finite (Theorem 12.3.10), and Makanin's algorithm runs in DSPACE(2^{O(d^2 + d r log r)}) (Theorem 12.4.2)."
hypotheses = ["constants are encoded as variables with singleton constraints; solutions are non-singular", "the four standing assumptions of p. 368 hold (they are necessary for solvability and checkable)", "Rule 4 is applied only after Rules 1-3 are exhausted, so left(x) < right(x), left(x) != left(xbar) and min(I) is in left(Gamma)", "the nondeterminism is in the choice of S-values for a node, the choice of x_o among ties and the admissible extension in Step 1; decidability quantifies over all choices"]
sources = [
  "acow; acow-ms; manuscript pp. 359-362; ch. 12, sec. 12.3.1; S-sequences, representations, refinement, models, Lemma 12.3.4, Example 12.3.1, admissible extensions, Example 12.3.5, Lemma 12.3.6, Example 12.3.7",
  "acow; acow-ms; manuscript pp. 363-366; ch. 12, sec. 12.3.2; boundary systems, Remark 12.3.8, the reduction with its properties 1 and 2, Example 12.3.9",
  "acow; acow-ms; manuscript pp. 366-367; ch. 12, sec. 12.3.3; Theorem 12.3.10, Proposition 12.3.11, Lemma 12.3.12",
  "acow; acow-ms; manuscript pp. 367-369; ch. 12, sec. 12.3.4; bricks, standing assumptions, chains, convex and clean chains, Remark 12.3.13, bases, the convex chain condition",
  "acow; acow-ms; manuscript pp. 373-381; ch. 12, sec. 12.3.5; downward and upward correctness, Rules 1-4, Remarks 12.3.17-12.3.20, Lemmas 12.3.21-12.3.28, Proposition 12.3.29, Example 12.3.30",
  "acow; acow-ms; manuscript pp. 381-384; ch. 12, sec. 12.4; the search graph, Lemma 12.4.1, node encoding, Theorem 12.4.2, Remark 12.4.3",
  "acow; acow-ms; manuscript pp. 385-390; ch. 12, Problems 12.2.1-12.2.4, 12.3.1, 12.4.1-12.4.2 (statements only) and Notes (history and complexity: Markov's SL_2(N) embedding, Plandowski's NEXPTIME and PSPACE results, free groups, trace monoids)",
]
dependencies = ["law.makanin-exponent-of-periodicity", "construction.p-stable-normal-form"]
evidence = ["research/equations-and-constraints/acow12-makanin-algorithm/LOG.md", "research/equations-and-constraints/acow12-makanin-algorithm/makanin.py", "research/equations-and-constraints/acow12-makanin-algorithm/check.py", "research/equations-and-constraints/acow12-makanin-algorithm/mutants.py", "research/equations-and-constraints/acow12-makanin-algorithm/runs/h1-h6-h10.txt", "research/equations-and-constraints/acow12-makanin-algorithm/runs/h7.txt", "research/equations-and-constraints/acow12-makanin-algorithm/runs/h8-h9.txt", "research/equations-and-constraints/acow12-makanin-algorithm/runs/mutants.txt"]
+++

# Boundary equations and Makanin's transport rules

Printed-edition locators are unknown. Manuscript pages are `acow-ms` running-head numbers. The chapter calls these objects *systems of boundary equations*. In the wider literature (Schulz 1992a, which the chapter follows) they are Makanin's *generalized equations*, and the file name records that term. Everything is paraphrased. The executable realisation is `research/equations-and-constraints/acow12-makanin-algorithm/makanin.py`, built from the definitions only.

## 1. Linear orders over a finite semigroup (sec. 12.3.1, pp. 359-362)

Rational constraints are absorbed into a surjective phi: A+ -> S onto a finite semigroup (law.makanin-exponent-of-periodicity, "The setting"). An *S-sequence* (s_1, …, s_m) abstracts the phi-images of the pieces of a word cut at m + 1 positions. A *representation* is a totally ordered set I of m + 1 points with phi_I(i, j) = s_{i+1}…s_j, equal to eps exactly when i = j and multiplicative along the order. The *standard* representation is I = {0, …, m}. A word w is a *model* if its own sequence of letter images refines the S-sequence. In other words, I embeds order-preservingly into the positions of w with phi(w(i, j)) = phi_I(i, j). Every S-sequence has a model because phi is surjective (Lemma 12.3.4).

**Admissible extension** (p. 361). Given a representation (I, phi_I), a nonempty T ⊆ I and positions l* < r* in I, an admissible extension refines I by inserting new points so that T maps order-preservingly and injectively into the enlarged interval [l*, r*], with min T -> l* and max T -> r*. The values phi on T's intervals are preserved. Every new point is the image of a point of T. Images may coincide with old points. There are finitely many extensions and they are computable (Lemma 12.3.6).

*Check, Example 12.3.7* (p. 362). The example counts extensions of a 6-sequence by {0, 3, 4, 5} at [4, 6] as e_1 + e_2 + e_3, split by the position of the old point 5 relative to 3* and 4*. An enumerator written from the definition alone agrees with the printed formula on all 4,224 sequences over three small semigroups: the 4-element S of Example 12.2.5, Z/2Z, and the two-element left-zero semigroup. It also confirms that s_1…s_5 ≠ s_5 s_6 leaves no extension.

## 2. The objects: boundary systems, bricks and chains (secs. 12.3.2 and 12.3.4)

A system B = ((Gamma, bar), (I, phi_I), left, B) has variables in dual pairs x, xbar. Each variable has a left end left(x) ∈ I, and the bricks (x, i, xbar, j) say "the factor from left(x) to i equals the factor from left(xbar) to j". B is closed under duals, with (xbar, j, x, i) the dual. right(x) is the largest i among x's bricks. A system with no variables is solved by any model (Remark 12.3.8).

Four necessary conditions are assumed throughout (p. 368):

- left(x) ≤ left(xbar) iff i ≤ j;
- phi_I(left(x), i) = phi_I(left(xbar), j);
- two bricks sharing (i, j) order their left ends the same way;
- one label's bricks are ordered the same way on both sides.

A *chain* stacks bricks b_p = (x_p, i_p, xbar_p, i_{p+1}). Brick b_{p+1} sits on b_p because it starts at the index where b_p ends. The chain is *convex* when, for some turning index q, left(xbar_p) ≥ left(x_{p+1}) before q and ≤ after q. In the pictures, the lower row of each brick against the upper row of the next first moves left and then right.

**Reading caution (independently verified).** The manuscript's text layer drops the overbar, which turns this into a comparison of left(x_p) with left(x_{p+1}). That reading is wrong. The page image shows left(xbar_p), and with the misreading Lemma 12.3.25 fails at xxx = yyxy, v = a^9 (runs/mutants.txt).

A chain is *clean* if its bricks are pairwise distinct; a shortest linking chain is always clean (Remark 12.3.13). A *basis* with respect to final indices F is a brick whose j lies in F. The *convex chain condition* says that every brick is linked by a convex chain to a basis. It holds trivially for F = I.

## 3. From a word equation to a boundary system (sec. 12.3.2, pp. 363-366)

Take x_1…x_g = x_{g+1}…x_d with psi: Omega -> S. Lay the S-sequence (psi(x_1), …, psi(x_d)) on positions i_0 < … < i_d. Join occurrences p, q with x_p = x_q, choose a spanning forest of this occurrence graph, and turn each forest edge (p, q) into a pair: variable (p, q) spans [i_{p-1}, i_p] and its dual (q, p) spans [i_{q-1}, i_q]. Add x_0 on [i_0, i_g] and x0bar on [i_g, i_d]. Each variable gets the single brick (x, right(x), xbar, right(xbar)). Then:

1. if sigma solves the equation with v = sigma(lhs), the word w = vv solves B;
2. every solution of B contains some vv with v the value of a solution (read sigma(x_p) = w(i_{p-1}, i_p)).

|Gamma| = |B| = 2(d − κ) + 2, with κ the number of distinct variables. The text's "at most d boundary equations" (p. 380) counts dual pairs.

*Checks.*

- Properties 1 and 2 hold for every equation over {x, y, z, a, b} of denotational length ≤ 6. Constants are encoded as constrained variables over the null semigroup on {a, b}, in which every product is 0. Property 1 was checked on 44,422 (equation, solution) pairs. Property 2 was checked on all 1,270 models of length ≤ 9 of the systems with d ≤ 4. Property 2 for 5 ≤ d ≤ 6 is `unknown`, because enumerating models is outside the budget.
- *Example 12.3.9* (xyxyz = zyxyx, v = abababa, pp. 365-366). The forest of consecutive occurrences reproduces all 16 printed left values exactly. The printed brick list has one **defect**: (x_6, 11, xbar_6, 12) should be (x_6, 11, xbar_6, 13). With left(xbar_6) = 12 the printed brick demands w(10, 11) = b equal to the empty word w(12, 12). The corrected list is solved by w = vv.

## 4. The rules (sec. 12.3.5, pp. 373-376)

A rule is *downward correct* if every solution w has, for some choice, a suffix w' solving the result, with fewer variables or |w'| < |w|. It is *upward correct* if every solution of any result yields a solution of the original.

- **Rule 1.** If left(x) = right(x), delete x, xbar and their bricks. Add left(x) and left(xbar) to F, which keeps chains that passed through the deleted brick ending at a basis.
- **Rule 2.** If left(x) = left(xbar), delete x and xbar. All their bricks have the form (x, j, xbar, j).
- **Rule 3.** If min I is not a left end, delete it. Lifting a solution prepends a word u with phi(u) = s_1, and one can take |u| ≤ |S|.
- **Rule 4 (transport)**, applied only when Rules 1-3 are exhausted.
  - *Setup.* Let l = min I, let r be the largest right end among variables starting at l, and let x_o be such a variable with right(x_o) = r; a choice among ties is nondeterministic. Put l* = left(xbar_o) and r* = right(xbar_o). The **critical boundary** is c = min(r, min{left(x) : right(x) > r}). The **transport positions** are T = {i ≤ c} ∪ {i : some brick (x, i, xbar, j) has left(x) < c}. Then min T = l and max T = r.
  - *Step 1.* Choose an admissible extension by T at [l*, r*] with i < i* throughout. For every brick with left(x) < c, require left(x)* = left(xbar) ⇔ i* = j and left(x)* < left(xbar) ⇔ i* < j. In particular x_o's bricks become trivial.
  - *Step 2.* Add a fresh pair x_nu, xbar_nu with left ends c and c*. For each i ∈ T carrying a brick with left(x) < c ≤ i, add the bricks (x_nu, i, xbar_nu, i*) and their duals. They remember that the segment from c onward equals its copy.
  - *Step 3.* Every variable with left(x) < c moves to left(x)*. In each brick, an index is replaced by its star exactly when the corresponding side's variable moved (the four cases of Remark 12.3.20).
  - *Step 4.* F' = {i* : i ∈ F, i < c} ∪ {i ∈ F : i ≥ c}.
  - *Step 5.* Delete x_o and xbar_o; after Step 3 their bricks are trivial.
  - *Step 6.* Keep only the positions ≥ c.

Guided by a solution w, the downward choice in Step 1 is i* = i + (l* − l), and the new solution is the suffix w(c, ·) (Lemma 12.3.23). Upward, a solution w' of the result lifts to w'(l*, c*) w' (Lemma 12.3.24). The six steps keep |Gamma| (Lemma 12.3.21: x_nu replaces x_o) and do not enlarge F. Lemma 12.3.22 gives 2|I'| − β' ≤ 2|I| − β, with β counting the bricks whose index lies strictly right of their label's left end. Lemmas 12.3.25-12.3.28 show the convex chain condition survives each step; the repair in Lemma 12.3.26 inserts the Step 2 bricks where a chain would break at the boundary c.

*Checks.*

- **Solution-guided runs.** For every equation over {x, y, z, a, b} of denotational length ≤ 7 with a solution sigma, |sigma(x)| ≤ 3 and |v| ≤ 10, up to 6 solutions each, the run started from the reduced system and w = vv. It applied Rules 1-3 exhaustively and Rule 4 with the induced Step 1 until no variables remained: 17,640 equations and 69,208 runs, every run reaching a terminal node in at most 13 steps. After every step the run checked well-formedness, the standing assumptions, the solution of the new system by the suffix, strict decrease, the Step 1 restrictions for the induced extension, the convex chain condition (after Step 2 with F, after Step 3 with F', and after each rule), |Gamma| + |F| non-increasing, Lemmas 12.3.21 and 12.3.22, and the per-rule table in the proof of Lemma 12.4.1. All passed (runs/h8-h9.txt). The runs met x_o ties 22,340 times; the first candidate was always taken.
- **Upward correctness for arbitrary Step 1 choices** (Lemma 12.3.24). This covers 3,105 systems reached from the 820 constant-free equations of length ≤ 6 over the trivial semigroup, at depth ≤ 2, with |I| ≤ 9. Each of 4,434 admissible Step 1 choices was enumerated from the definition. For each, all 8,572 most general solutions of the result of length ≤ 8 lifted to solutions of the original.
- **Non-vacuity** (runs/mutants.txt). The checks catch four deliberately broken variants: Step 4 without the transported final indices (Lemma 12.3.27 fails), Step 3 moving only first indices, Rule 4 without x_nu, and the convexity misreading.

## 5. The first transport step on a reduced equation (Example 12.3.30, pp. 380-381)

Rules 1-3 never apply to a freshly reduced system. Rule 4 then has x_o = x_0, l = 0, c = r = l* = i_g, c* = r* = i_d and T = {i_0, …, i_g}. It transports the left side onto the right copy of v. Rule 1 then deletes x_nu, leaving a system B'' that v itself solves, with |Gamma''| = |B''| ≤ 2(d − 1).

All of this held in every guided run. Two printed bounds are off by one:

- **|I*| ≤ d + g − 1 is false.** The correct bound is d + g, attained already by x = y with v = a (|I*| = 3, d = 2, g = 1). It failed in 5,384 of the 69,208 runs, and d + g was never exceeded. I* adds at most g − 1 new points to the d + 1 points of I.
- **|I'| ≤ d is right and attained** in the same 5,384 runs. Sec. 12.4.2 (p. 384) then cites this Example for |I_0| ≤ d − 1, which fails in exactly those runs. The correct statement is |I_0| ≤ d. Neither slip affects the asymptotic bounds.

## 6. Decidability and space (sec. 12.4, pp. 381-384, source-stated)

Let 2n_0 = |Gamma_0|, f_0 = |I_0| and e(B_0) be the exponent bound. Put beta_max = 2n_0 (2n_0 + f_0)(4n_0 (e(B_0) + 1))^{n_0}, which is Corollary 12.3.16 with |F| ≤ 2n_0 + f_0. The search graph G has as nodes the systems with |Gamma| ≤ 2n_0, |I| ≤ (n_0 + 2)/2 · beta_max and |B| ≤ beta_max, and as arcs the rule applications. G is finite.

- *If direction.* A path to a variable-free node proves solvability, by upward correctness and Lemma 12.3.4.
- *Only-if direction.* Following a solution w_0 with exp(w_0) = exp(B_0) by downward-correct choices gives at most n_0 + |w_0| steps. Each system on the way keeps exp ≤ e(B_0), so it satisfies the brick bound.
- *Bound on |I|.* The potential 2|I_k| − β_k + (|Gamma_k|/2) beta_max never increases (Lemma 12.4.1). The per-rule facts behind it held in every guided run: Rules 1 and 2 keep |I|; Rule 3 removes one point and keeps β; Rule 4 satisfies Lemma 12.3.22.
- *Space.* Encoding a node takes O(log|S| · beta_max · log beta_max) bits. With |S| ≤ 2^{r^2} and c(S) ≤ r! (Remark 12.1.12, r the total number of automaton states), Savitch's theorem gives Theorem 12.4.2: DSPACE(2^{O(d^2 + d r log r)}).

The full nondeterministic search was not run, because beta_max is astronomically large even for d = 4. Remark 12.4.3 and the Notes stress that this bound concerns Makanin's algorithm, not the problem. Plandowski (1999b) puts satisfiability in PSPACE by compression, and the Notes conjecture NP-completeness, after Plandowski and Rytter 1998.

## Problems and Notes (pp. 385-390, statements only)

Problems 12.2.1-12.2.4, 12.3.1 and 12.4.1-12.4.2 are recorded in the investigation LOG as source statements; none is solved here. Problem 12.2.1, a linear-time p-stable normal form, is answered by the maximal-run construction of construction.p-stable-normal-form. The Notes record:

- Markov's reduction of word equations to Diophantine equations through the free monoid generated by the matrices [[1,1],[0,1]] and [[1,0],[1,1]] in SL_2(N);
- the history of special cases (Hmelevskii, Plotkin, Lentin, Charatonik-Pacholski, Ilie-Plandowski, Robson-Diekert, Matiyasevich);
- the complexity descent from 4-NEXPTIME to EXPSPACE, via Gutierrez's Lemma 12.3.14;
- the free-group results (Makanin, Razborov, Gutierrez, Diekert-Gutierrez-Hagenah), the plain-group and hyperbolic-group results, the undecidability for free inverse semigroups, and the decidability for trace monoids (Matiyasevich; Diekert-Muscholl).
