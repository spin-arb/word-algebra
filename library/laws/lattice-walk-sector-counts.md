+++
id = "law.lattice-walk-sector-counts"
kind = "law"
notation = "walks on Z^2 with steps u, d, l, r as words over S = {u, d, l, r}, started at the origin unless stated; loop = walk returning to its start; M(k) the k-coloured Motzkin language over {u, d, x_1, ..., x_k} (delta(u) = 1, delta(d) = -1, delta(x_i) = 0, delta = 0 overall, prefixes >= 0); slit plane = Z^2 minus the half axis {x = 0, y <= 0}; C_n Catalan"
standing = "source-stated (equations (9.1.1)-(9.1.3), Propositions 9.1.5, 9.1.7-9.1.9, 9.1.13, Corollary 9.1.6, the half-plane loop sum, and the non-algebraicity remark; appcw-ms pp. 445-456); computational-evidence (every count below by dynamic programming over lattice positions, the Prop 9.1.5 equation coefficientwise, both proofs of Prop 9.1.13 including the bijection forward and inverse); a located erratum: the closed form printed in Prop 9.1.9 is false, the sum it equals is correct, and the corrected closed form is independently-proved"
statement = "Counts of walks constrained to sectors, each obtained by coding walks as words: unconstrained walks are rational; walks in the half plane y >= 0 ending on the axis are bicoloured Motzkin words, with M = 1 + t(x + 1/x) M + t^2 z^2 M^2 (Prop 9.1.5), and there are C_{n+1} of length n (Cor 9.1.6); diagonal-quadrant loops number C_n^2 and diagonal-quadrant walks of length n number C(n, floor(n/2))^2 (Props 9.1.7-9.1.8); first-quadrant loops of length 2n number sum_k C(2n, 2k) C_k C_{n-k} = C_n C_{n+1} = C(2n+2, n+1)^2/((2n+1)(2n+4)) (Prop 9.1.9, corrected); slit-plane walks from (0,0) to (0,1) of length 2n+1 number C_{2n+1} (Prop 9.1.13)."
hypotheses = ["nearest-neighbour steps on the square lattice", "walks are counted up to translation (start at the origin); 'stay in' a region means every vertex of the walk lies in it; for the slit plane only the start and the end may touch the half axis", "Prop 9.1.8's closed form is for endpoints (i, j) with j >= |i| (inside the diagonal quadrant)", "the non-algebraicity of quadrant walk languages rests on the classification of coefficient asymptotics of algebraic series (Flajolet 1987), cited by the source and not checked here"]
sources = [
  "appcw; appcw-ms; manuscript pp. 445-447; ch. 9, sec. 9.1.1; walks as words, equation (9.1.1) and the rational series V(t; y), W(t; x, y); non-backtracking walks rational",
  "appcw; appcw-ms; manuscript pp. 449-451; ch. 9, sec. 9.1.3; half-plane loops as shuffles (unnumbered sum, p. 449); k-coloured Motzkin words, equations (9.1.2)-(9.1.3), Proposition 9.1.5 with proof; Corollary 9.1.6",
  "appcw; appcw-ms; manuscript pp. 451-452; ch. 9, sec. 9.1.3; diagonal projections u -> (a,a), d -> (b,b), l -> (b,a), r -> (a,b); Propositions 9.1.7, 9.1.8, 9.1.9; the non-algebraicity remark (walks in the diagonal quadrant grow like 4^n/n)",
  "appcw; appcw-ms; manuscript pp. 453-456; ch. 9, sec. 9.1.4; the code {u, d} ∪ l M(l) r ∪ r M(r) l for walks ending on the vertical axis; Proposition 9.1.13 with two proofs (by Corollary 9.1.12, and by the bijection phi/psi with bicoloured Motzkin words); Figures 9.6, 9.7",
  "appcw; appcw-ms; manuscript p. 477; ch. 9, Problems 9.1.1, 9.1.2, 9.1.4, 9.1.5, 9.1.6 (exercise statements only; not attempted)",
  "appcw; appcw-ms; manuscript p. 479; ch. 9, Notes; slit-plane generating function algebraic (Bousquet-Mélou and Schaeffer 2002), the two proofs of Proposition 9.1.13 after Bousquet-Mélou 2001 and Barcucci et al. 2001 (Notes read; the works cited there were not consulted)",
]
dependencies = ["library/laws/cycle-lemma.md", "library/constructions/catalan-factorisation.md"]
evidence = ["research/transformations-and-realisations/counting-coding-sampling/walks.py", "research/transformations-and-realisations/counting-coding-sampling/walks.out", "research/transformations-and-realisations/counting-coding-sampling/walks.run1.out", "research/transformations-and-realisations/counting-coding-sampling/findings.tsv"]
+++

# Walks in sectors of the plane, coded as words

Printed (2005) locators are unknown; pages are `appcw-ms` manuscript pages.

## The method (sec. 9.1)

Read a walk as a word over its steps. Additive parameters, such as length and endpoint coordinates, are monoid morphisms to (Z, +). Taking the commutative image of a non-ambiguous language equation therefore gives an equation for the multivariate generating function. A rational language gives a rational series. A non-ambiguous algebraic description gives an algebraic series (p. 451). Problems 9.1.1 and 9.1.4 ask for the general statements; they are not attempted here. The converse direction is the chapter's heuristic. When a count has a nice series, look for a word coding by a rational or algebraic language, or for a cycle-lemma or factorisation argument.

## Results (paraphrased, with checks)

| item (page) | statement | check in `walks.out` |
|---|---|---|
| p. 449 (unnumbered) | half-plane loops of length 2n: sum_k C(2n, 2k) C(2k, k) C_{n-k} (shuffle of a vertical Dyck word with a horizontal loop) | DP, n <= 10 |
| (9.1.2)-(9.1.3), p. 450 | M(k) = ε + (x_1 + ... + x_k) M(k) + u M(k) d M(k), from the decomposition at the first return to the axis; M^(k)(t) = 1 + k t M + t^2 M^2 determines M uniquely as a power series | — |
| Prop 9.1.5, p. 450 | for half-plane walks ending on the axis, counted by length t, endpoint abscissa x and vertical steps z: M = 1 + t(x + 1/x) M + t^2 z^2 M^2, solved by the root that is a power series | equation vs DP coefficients by (length, abscissa, vertical steps), length <= 12 |
| Cor 9.1.6, p. 451 | bicoloured Motzkin words of length n: C_{n+1} | DP, n <= 14 |
| Prop 9.1.7, p. 451 | loops in the diagonal quadrant x + y >= 0, y >= x: C_n^2; the two diagonal projections are independent Dyck words | DP, n <= 10 |
| Prop 9.1.8, p. 452 | walks of length 2n + abs(i) + j ending at (i, j) in that quadrant: (j+i+1)(j−i+1)/((n+j+abs(i)+1)(n+j+1)) C(2n+abs(i)+j, n+abs(i)) C(2n+abs(i)+j, n); all walks of length n: C(n, floor(n/2))^2 | closed form for n, abs(i), j <= 5; total for n <= 16 |
| Prop 9.1.9, p. 452 | loops in the first quadrant: the shuffle of a {u, d} Dyck word with an {l, r} Dyck word, hence sum_k C(2n, 2k) C_k C_{n-k} | DP, n <= 10 |
| p. 452 (unnumbered) | quadrant walk languages are not algebraic: their counts grow like 4^n/n, a rate the classification of algebraic coefficient asymptotics excludes | not checked (rests on Flajolet 1987) |
| Prop 9.1.13, p. 455 | slit-plane walks from (0, 0) to (0, 1) of length 2n+1: C_{2n+1} = (1/(2n+2)) C(4n+2, 2n+1) | DP, n <= 8 |

## Erratum: the closed form in Proposition 9.1.9

The manuscript (p. 452, confirmed on the rendered page) equates the sum with C(2n+2, n+1)^2 / ((2n+1)(2n+2)). That value is 3 for n = 1, while there are 2 loops (ud and rl), and it is 40/3 for n = 2. The sum itself is right. It equals C_n C_{n+1}, which is 1, 2, 10, 70, 588, ...

*Proof of the corrected form.* C(2n, n) = C(2n+2, n+1) (n+1) / (2(2n+1)). Hence C_n C_{n+1} = [C(2n, n)/(n+1)] [C(2n+2, n+1)/(n+2)] = C(2n+2, n+1)^2 / (2(2n+1)(n+2)) = C(2n+2, n+1)^2 / ((2n+1)(2n+4)). That the sum equals C_n C_{n+1} is checked for n <= 10 and not proved here. Whether the 2005 printing carries the same denominator is unknown. Run 1 (`walks.run1.out`) recorded the failure; the rerun (`walks.out`) reports it as a counterexample and checks the corrected form.

## Proposition 9.1.13: two proofs, both executed

*First proof (by Corollary 9.1.12).* A walk ending on the vertical axis factors uniquely into vertical steps and excursions into the left or right half plane. Hence C = {u, d} ∪ l M(l) r ∪ r M(r) l is a code. The slit-plane walks from (0, 1) to (0, 0) are exactly the Lukasiewicz words of C* of weight -1 for δ = |.|_u − |.|_d. A rotation by ±π/2 maps the excursions to bicoloured Motzkin words, so log 1/(1 − C) is explicit, and the y^-1 coefficient gives the count. Checked: [y^-1] log 1/(1 − C(t; y)), computed as exact series, equals the DP count of slit-plane walks for every length <= 13.

*Second proof (bijection).* Let w be a slit-plane walk from (0, 1) to (0, 0). It has one more d than u. By the cycle lemma, w = w1 d w2 with w2 w1 d having nonnegative vertical prefixes; the cut is the first arrival at the lowest level. Then phi(w) = mirror(w2) w1 is an excursion of length 2n in the half plane, where mirror swaps l and r. The inverse cuts the excursion at its first passage through the lowest point on the vertical line halfway between its endpoints. Checked: phi lands in bicoloured Motzkin words, psi ∘ phi = id and phi ∘ psi = id, and both sides have size C_{2n+1}, for n <= 5. The source notes that the algebraic decomposition of Motzkin words does not transport well through this bijection.

## Reach

Diagonal projection decouples a two-dimensional constraint into two one-dimensional Dyck constraints. A shuffle of independent Dyck words handles the standard quadrant. The code-plus-cycle-lemma route handles a constraint (avoid a half-line) that is not a product of one-dimensional ones. It yields an algebraic series even though the quadrant languages are not algebraic.
