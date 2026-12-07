+++
id = "law.makanin-exponent-of-periodicity"
kind = "law"
notation = "A: constants; Omega: variables; an equation x_1...x_g = x_{g+1}...x_d of denotational length d (constants replaced by variables with singleton constraints); phi: A+ -> S a surjective morphism onto a finite semigroup recognising every constraint, S^eps = S with a unit; c(S) = least multiple of q(S) that is >= max{2, t(S)}, where s^{t+q} = s^t on S^eps; exp(w) = max{e : w = r p^e s, p nonempty}; a system of boundary equations B with |Gamma| = 2n variables, final indices F, |F| = f (construction.makanin-generalized-equations)"
standing = "source-stated (Theorem 12.2.1, Remark 12.2.2, Proposition 12.3.11, Lemma 12.3.12, Lemma 12.3.14, Proposition 12.3.15, Corollary 12.3.16); computational-evidence (Examples 12.2.3, 12.2.4, 12.2.5 as printed; Proposition 12.3.15 and the Lemma 12.3.14 bound on every system met in the solution-guided runs; no second reader); independently-proved (exp(vv) <= 2 exp(v) + 1, sharp, which repairs the justification of exp(B) <= 2 e(c(S), d) on p. 380)"
statement = "Every solvable word equation with rational constraints has a solution whose exponent of periodicity is at most a computable e(c(S), d) in c(S) 2^{O(d)} (Theorem 12.2.1), and this is essentially optimal (Example 12.2.3). For boundary systems, a clean convex chain in which some label occurs m times forces m <= 2n (exp(w) + 1) - 1 in every solution w (Proposition 12.3.15); with the convex chain condition this bounds the number of bricks by 2n f (4n (exp(B) + 1))^n (Corollary 12.3.16). For any nonempty word v, exp(vv) <= 2 exp(v) + 1, and the bound is attained (v = ababaabbabab: exp(v) = 2, exp(vv) = 5), so exp(vv) <= 2 exp(v) is false."
hypotheses = ["solutions are non-singular (no variable sent to the empty word); constants are variables with singleton constraints", "phi is surjective and recognises each constraint: L_x = phi^{-1} phi(L_x)", "the bound concerns some solution with the same phi-images, found from any given solution; it says nothing about the length of a minimal solution (Example 12.2.4)", "Proposition 12.3.15 needs the chain to be clean (pairwise distinct bricks); it is the only place cleanliness is used (p. 373)"]
sources = [
  "acow; acow-ms; manuscript p. 353; ch. 12, sec. 12.1.8; the semigroup S, t(S), q(S), c(S) and Remark 12.1.12 (|S| <= 2^{r^2}, c(S) <= r!, proof referred to Markowsky 1977; context only)",
  "acow; acow-ms; manuscript pp. 354-357; ch. 12, sec. 12.2; Theorem 12.2.1 with proof",
  "acow; acow-ms; manuscript p. 357; ch. 12, sec. 12.2; Remark 12.2.2 (Koscielski-Pacholski 1996: O(2^{1.07 d}))",
  "acow; acow-ms; manuscript pp. 357-359; ch. 12, sec. 12.2; Examples 12.2.3, 12.2.4, 12.2.5",
  "acow; acow-ms; manuscript pp. 366-367; ch. 12, sec. 12.3.3; Proposition 12.3.11, Lemma 12.3.12",
  "acow; acow-ms; manuscript pp. 369-373; ch. 12, sec. 12.3.4; w-lengths, Lemma 12.3.14 (after Gutierrez 1998a), Proposition 12.3.15, Corollary 12.3.16",
  "acow; acow-ms; manuscript p. 380; ch. 12, sec. 12.3.5; Example 12.3.30, the bound exp(B) <= 2 e(c(S), d)",
  "acow; acow-ms; manuscript pp. 385-386; ch. 12, Problems 12.2.3 (NP-hardness), 12.3.1 (a cruder e(d) in O(2^{cd}) by Hadamard and Cramer), 12.4.1, 12.4.2 (statements only)",
]
dependencies = ["construction.p-stable-normal-form", "construction.makanin-generalized-equations"]
evidence = ["research/equations-and-constraints/acow12-makanin-algorithm/LOG.md", "research/equations-and-constraints/acow12-makanin-algorithm/check.py", "research/equations-and-constraints/acow12-makanin-algorithm/runs/h1-h6-h10.txt", "research/equations-and-constraints/acow12-makanin-algorithm/runs/h8-h9.txt"]
+++

# The exponent of periodicity in Makanin's algorithm

Printed-edition locators are unknown. Manuscript pages are the `acow-ms` running-head numbers (chapter 12 begins on manuscript p. 342, PostScript page 352). Everything is paraphrased.

## Why a bound on exp is the key

Makanin's algorithm (construction.makanin-generalized-equations) explores rewritings of a system of boundary equations. Termination needs an a priori bound on how many bricks a useful system can contain, and that bound comes from the exponent of periodicity: many bricks force long convex chains, long convex chains force tall domino towers, and tall towers force high powers p^e in every solution (Proposition 12.3.15). A solution of small exponent therefore keeps the search finite. The exponent alone does not bound solution length. Example 12.2.4, the Thue-Morse system x_i = x_{i-1} y_{i-1}, y_i = y_{i-1} x_{i-1}, has a unique solution of length 2^n with exponent 2 (checked for n <= 12; the exponent is 1 for n = 0, 1).

## The setting (p. 353)

Constraints are absorbed into one finite semigroup S. Pick t(S) >= 0 and q(S) > 0 with s^{t+q} = s^t for all s in S^eps, and let c(S) be the least multiple of q(S) with c(S) >= max{2, t(S)}. Then s^{r+c(S)} = s^{r+alpha c(S)} for all r >= 0 and alpha >= 1. Exponents of a primitive p can therefore be changed by multiples of c(S) above a threshold without changing any phi-image. This is the only property of S the bound uses.

## Theorem 12.2.1 (pp. 354-357, source-stated)

For an equation of denotational length d with a solution sigma', one can effectively find a solution sigma with phi sigma = phi sigma' and w = sigma(x_1...x_g) such that exp(w) <= e(c(S), d), where e(c(S), d) is computable and lies in c(S) 2^{O(d)}.

The proof's architecture:

1. Take w of minimal length among solutions with the same phi-images. Split the equation into d - 2 equations of the form xy = z through prefix variables y_k.
2. Fix a primitive p with p^{exp(w)} a factor of w. Write each of sigma(x), sigma(y), sigma(z) in p-stable normal form (construction.p-stable-normal-form), with every exponent written r + alpha c(S), 0 <= r < c(S).
3. The p-stable normal form of the junction u_k v_0 takes one of nine shapes (p. 355; the shape (p, 0, w', 0, p) needs a self-overlapping p such as ababa). In every shape, after renaming and substitution, each xy = z contributes at most one nontrivial equation c_1 gamma - c_2 alpha - c_3 beta = c' with c_i in {0, 1} and |c'| <= 2d - 2. The coefficient -2 appears when alpha = beta.
4. Nonzero unknowns are shifted, delta = 1 + Z_delta. The result is a linear Diophantine system with at most d - 2 equations, at most 3(d - 2) unknowns, coefficients of absolute value <= 2, row square sums <= 5, and constants of absolute value <= 2d - 1.
5. Every nonnegative solution of that system yields a solution of the word equation with the same phi-images. Minimality of w therefore makes its integer vector minimal in the product order on N^n. By Dickson's lemma each such system has finitely many minimal solutions, all computable. So e(d), the largest max-norm of a minimal solution over all such systems, is computable. Then exp(w) <= 2 + (c(S) - 1) + (e(d) + d - 1) c(S).

The arithmetic of steps 3-4 was re-derived here. The bounds |c'| <= 2d - 2, |c' + 1| <= 2d - 1 and the row square sum 5 (from coefficients -2 and 1) are consistent with the printed values. e(d) itself was not computed.

Remark 12.2.2 (p. 357) records the sharper e(d) in O(2^{1.07 d}) (Koscielski and Pacholski 1996, via von zur Gathen and Sieveking 1978), giving e(c(S), d) in c(S) O(2^{1.07 d}). Problem 12.3.1 (p. 385) sketches the cruder O(2^{cd}) from Hadamard's inequality and Cramer's rule.

## Optimality and worked examples (pp. 357-359)

- **Example 12.2.3.** S = Z/cZ, with constraint |x_1| divisible by c, x_1 = a^c and x_i = x_{i-1}^2. The unique solution is a^{c 2^{i-1}}, so the exponent is c 2^{n-1} while d grows linearly in n. Hence e(c(S), d) is in c(S) 2^{Omega(d)}. The values were checked for 2 <= c <= 5 and n <= 6.
- **Example 12.2.5.** The equation is axyz = zxay with L_x = a^2 a*, L_y = words containing both letters, and L_z = {a, b}+. The semigroup is presented by a^2 = a^3, b = b^2, ab = ba = aab. All printed details were checked: the four elements a, a^2, b, 0 = ab, with 0 a zero (a concrete model whose relations hold and are preserved); t(S) = 2, q(S) = 1 and c(S) = 2; the constraints being unions of classes (words up to length 10); the sample solution x = a^2, y = ba^2, z = a^3 b a^2; the parametric a-stable normal forms of u, v, w, auvw and wuav; and the equivalence of the printed linear system with auvw = wuav for all parameters <= 5. The family x = a^{2+2 alpha}, y = b a^{2+2 beta}, z = a^{3+2 alpha} b a^{2+2 beta} solves the equation for alpha, beta <= 8.

## From word equations to boundary systems: exp(vv) (independently proved)

The reduction of sec. 12.3.2 turns a solution v of a word equation into the solution w = vv of a boundary system. Example 12.3.30 (p. 380) asserts exp(B) <= 2 e(c(S), d) for the reduced system, which would follow from exp(vv) <= 2 exp(v). **That inequality is false.** For v = ababaabbabab, exp(v) = 2, while vv contains (ba)^5 across the midpoint, so exp(vv) = 5. This is the first counterexample in length-lexicographic order. The search covered every word over {a, b} of length 1-16 and over {a, b, c} of length 1-10.

**Law.** For every nonempty word v, exp(vv) <= 2 exp(v) + 1, with equality possible.

*Proof.* Let p^e be a factor of vv with p nonempty. If the occurrence lies inside one copy of v, then e <= exp(v). Otherwise it crosses the midpoint, so p^e = st with s a nonempty suffix of v and t a nonempty prefix of v. One of them, say s, has |s| >= e|p|/2. As a factor of p^e it has period |p|. Any factor of length k|p| of a word with period |p| is q^k for a conjugate q of p. Taking k = floor(|s|/|p|) >= floor(e/2) gives exp(v) >= floor(e/2) >= (e - 1)/2. The case of a long t is symmetric. Equality is the example above. ∎

So the reduction gives exp(B) <= 2 e(c(S), d) + 1. Whether the printed 2 e(c(S), d) still holds by another route is `unknown`. The constant is immaterial for the complexity bound. The same Example then passes to the system B'' (after one Rule 4 step and one Rule 1 step), of which v itself is a solution. There e(B'') = e(c(S), d) needs no doubling, and sec. 12.4.2 relies on that route.

## Bounds on boundary systems (pp. 366-373, source-stated; finite evidence)

- **Proposition 12.3.11 and Lemma 12.3.12.** A boundary system reduces to one word equation with constraints by introducing one variable y_p per elementary interval with psi(y_p) = s_p, one equation per brick, the merging of Proposition 12.1.8, and the padding L y_1...y_m = R y_1...y_m. Every solution of that equation has a suffix solving B, so exp(B) <= e(c(S), d') with d' the new denotational length. Problem 12.4.1 asks for better reductions.
- **Lemma 12.3.14** (after Gutierrez 1998a). Suppose every brick is linked to a basis by a convex chain in which each label occurs at most m times. Then |B| <= 2n f (2m + 1)^n. A brick is determined by its label and w-length, and the w-length of the first brick of such a chain is i_{k+1} - left(x_1) + sum over x of m_x (left(x) - left(xbar)) with |m_x| <= m. (The text layer of the manuscript drops the minus sign of -m <= m_x <= m.)
- **Proposition 12.3.15.** If some label occurs m times in a clean convex chain, then m <= 2n (exp(w) + 1) - 1 for every solution w. The proof proceeds in five steps: take the half of the chain where the label occurs at least ceil((m+1)/2) times; cut it into at most n blocks, each ending at a label of minimal w-length; apply the pigeonhole principle; truncate all words to that minimal length; then cleanliness turns the h = ceil((m+1)/2n) occurrences of one label into a domino tower of height h, and Lemma 12.1.4 gives h - 1 <= exp(w).
- **Corollary 12.3.16.** Under the convex chain condition with respect to F, |B| <= 2n f (4n (exp(B) + 1))^n. If |Gamma| and |F| are O(d) and exp(B) is 2^{O(d + log c(S))}, then |B| is 2^{O(d^2 + d log c(S))}.

The solution-guided runs met many systems; they cover all equations over {x, y, z, a, b} of denotational length <= 7 (runs/h8-h9.txt). In 312,407 of those systems, the largest x-length m of a clean convex chain satisfied Proposition 12.3.15 with the current solution, and |B| satisfied the Lemma 12.3.14 bound with that m. In 653 further systems the clean-chain search exceeded its step budget, so for them the check is `unknown`. The largest clean x-length met was 3, so the bounds are far from tight on these inputs.
