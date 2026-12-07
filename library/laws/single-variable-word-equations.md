+++
id = "law.single-variable-word-equations"
kind = "law"
notation = "one variable x; L = R with L, R in (A ∪ {x})*; phi(x) the value of a solution; root(u) the primitive root of a nonempty word u; r < p: r a proper prefix of p (possibly empty)"
standing = "source-stated (the polynomial algorithm, the trichotomy via p-stable normal forms, the logarithmic complete list of Eyono Obono, Goralcik and Maksimenko, the O(n log n) bound, the three-prefix-squares fact); independently-proved (the shape lemma phi(x) = p^alpha r with p = root(u), from the conjugacy proposition, and the boundary cases); computational-evidence (shape lemma, the naive list's completeness and the trichotomy on bounded random and planted equations, 0 counterexamples; three-prefix-squares fact exhaustive on binary words of length <= 22 and ternary words of length <= 13)"
statement = "Let L = R be an equation in one variable x that occurs on both sides. After cancelling a common prefix and possibly swapping sides, L = u x ... and R = x v ... with u a nonempty constant word of maximal length. Every non-singular solution has phi(x) = p^alpha r with p = root(u), alpha >= 0 and r < p; so the |p| pairs (p, r) form a complete list. For each pair, alpha = 0 and alpha = 1 are tested directly, and the set of alpha >= 2 giving a solution is empty, a single value, or all alpha >= 2, decided by a linear Diophantine system read off p-stable normal forms. The source states the whole solution set is computable in polynomial time, solvability in time O(n log n) with n = |LR|, using a complete list of logarithmic length."
hypotheses = [
  "exactly one variable; the singular solution phi(x) = eps is checked separately",
  "x occurs on both sides after cancellation; if after cancelling a common prefix one side is a constant word, every solution has bounded length and the list is not needed; if both sides then start with distinct constants there is no solution",
  "the trichotomy concerns alpha >= 2 only (the p-stable normal form needs the factor p^2)",
  "three-prefix-squares fact: u, v, w primitive and u^2, v^2, w^2 prefixes of one word with |u| < |v| < |w|",
]
sources = [
  "acow; acow-ms; manuscript pp. 351-352; ch. 12, sec. 12.1.7; complete lists, the alpha = 0, 1 tests, the substitution x = p p^lambda p r with an integer variable, the linear Diophantine system and the three cases",
  "acow; acow-ms; manuscript p. 352; ch. 12, sec. 12.1.7; reduction to u x ... = x v ..., the naive list of |p| pairs; the three-prefix-squares fact with references to ch. 8 Lemma 8.1.14 and Crochemore and Rytter (1995b, Lemma 10)",
  "acow; acow-ms; manuscript pp. 352-353; ch. 12, sec. 12.1.7; the logarithmic list of Eyono Obono, Goralcik and Maksimenko (1994) and the O(|LR| log |LR|) decision bound credited to Crochemore (1981); linear time stated open",
  "acow; acow-ms; manuscript p. 348; ch. 12, sec. 12.1.5; p-stable normal form, Example 12.1.5, Proposition 12.1.6 (uniqueness)",
  "acow; acow-ms; manuscript p. 345; ch. 12, sec. 12.1.3; Proposition 12.1.2 (xy = zx with y, z nonempty iff x = (rs)^alpha r, y = sr, z = rs)",
]
dependencies = ["library/constructions/word-equation-boolean-encodings.md"]
evidence = ["research/equations-and-constraints/acow12-equation-encodings/LOG.md", "research/equations-and-constraints/acow12-equation-encodings/encodings.py", "research/equations-and-constraints/acow12-equation-encodings/runs/main.txt", "research/equations-and-constraints/acow12-equation-encodings/runs/planted.txt"]
+++

# Word equations in one variable

Printed-edition locators are unknown. Manuscript pages are running-head numbers of `acow` chapter 12.

A system in one variable is first folded into one equation by the two-separator construction (`library/constructions/word-equation-boolean-encodings.md`, section 2). The singular value x ↦ ε is tested on its own; what follows concerns non-singular solutions.

## Shape lemma (independently proved here; the source states it in one line)

Cancel the longest common prefix of L and R. If both remainders start with constants, these differ and there is no solution. If one remainder is empty or constant-only, the other side's image has bounded length, so solutions are finitely many and found by direct search. Otherwise, swapping sides if needed, L = u x S and R = x T with u ∈ A⁺ of maximal length.

**Lemma.** Every non-singular solution has φ(x) = p^α r with p = root(u), α ≥ 0 and r a proper prefix of p.

*Proof.* φ(x) is a prefix of φ(R) = φ(L) = u φ(x) φ(S) and shorter than u φ(x), so u φ(x) = φ(x) w for some w with |w| = |u|. By the conjugacy proposition (12.1.2) with y = w, z = u nonempty, φ(x) = (rs)^β r with u = rs. Hence φ(x) is a prefix of u^ω = p^ω, which is the claim. ∎

So the |p| pairs (p, r), r < p, form a complete list.

## Solving along one pair (source-stated)

For a pair (p, r), test α = 0 and α = 1 directly. For α ≥ 2 substitute x = p p^λ p r with an integer unknown λ = α − 2 ≥ 0, and compute the p-stable normal forms of both sides as symbolic words u_0 p^{m_1λ + n_1} u_1 ⋯ (manuscript p. 351). By uniqueness of p-stable normal forms (Proposition 12.1.6) the sides agree iff the numbers of blocks and the words u_i agree and (m_i − m'_i) λ = n'_i − n_i for every block. A system of such one-unknown linear equations has no solution, exactly one, or every λ: the **trichotomy**. The source states each pair costs polynomial time, in fact linear time by pattern matching.

**Executable evidence (rule R6).** The record's statement was tested without implementing normal forms: for each pair, α ranged over 2..12 and the set of solving α was classified. On 400 random equations over {a, b} (81 solutions with |φ(x)| ≤ 14) and, added after the frozen run, about 280 equations with a planted solution (1263 solutions with |φ(x)| ≤ 14; 24 pairs with a single α ≥ 2 and 87 pairs with all α ≥ 2), every brute-force solution had the predicted shape and every pair fell into one of the three classes (runs/main.txt, runs/planted.txt). These are finite checks of the statement, not of the source's normal-form computation.

## A short complete list (source-stated, not checked here)

The naive list has |p| ≤ |u| entries. Following Eyono Obono, Goralčík and Maksimenko (1994), the source splits solutions at |φ(x)| = |u| − |v| (v the constant word after x on the right side): the long solutions are covered by at most one pair, found by comparing the primitive roots of u and the length-|u| prefix of vu, which must be conjugate; the short ones force R = x v x ⋯ and correspond to primitive q with qq a prefix of vuu, each giving one pair. Since a word of length n has O(log n) prefixes that are squares of primitive words, the list has logarithmic length, and the source concludes, crediting Crochemore (1981) for computing the list, that one-variable solvability is decidable in time O(n log n), n = |LR|. Whether linear time is possible is stated open (manuscript p. 353).

**Three-prefix-squares fact (source-stated with references; computational evidence here).** If u, v, w are primitive and u², v², w² are prefixes of one word with |u| < |v| < |w|, then |u| + |v| ≤ |w|. Exhaustive check: no violation among all 4194304 binary words of length 22 and 1594323 ternary words of length 13 (rule R7; prefixes of shorter words are covered as prefixes of these). Iterating the fact gives Fibonacci growth of the square lengths, hence the O(log n) count.

## Worked examples (source-stated; checked)

Example 12.1.1 (manuscript p. 344): the stated assignment x ↦ abb, y ↦ ab, z ↦ ba, u ↦ bab solves xauzau = yzbxaaby, both sides giving abbababbaabab. For Figure 12.1 (manuscript pp. 345-346; the letter c is lost in the text extraction and restored from the figure) the equation abxcy = ycxba has x ↦ a, y ↦ aba as stated, and an exhaustive search over images of length ≤ 5 finds it to be the unique solution of least total length (rule R8). These are two-variable equations and only illustrate the chapter's notation.

## Not established here

The p-stable normal form computation, its uniqueness proof (Proposition 12.1.6) and the logarithmic list are source-stated and not re-derived or implemented; the O(n log n) bound is not measured.
