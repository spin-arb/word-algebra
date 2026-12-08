+++
id = "law.acow3-avoidability-index-bounds"
kind = "law"
notation = "p a pattern, n = |alph(p)|; Z_m the Zimin word on m variables (Z_0 = eps, Z_{m+1} = Z_m x_m Z_m); q | p: f(q) is a factor of p for a non-erasing morphism f between pattern alphabets; mu(p) the avoidability index; l_{nk} the least l such that every n-variable pattern of length >= l is k-avoidable (k = infinity: avoidable); N_n = 4 ceil((n+1)/2); T_n = (N_n - 1)(n+1)(n+2)/2 + n^2 + 2n + 4; S_1 = 3, S_n = T_n + 2 S_{n-1} + sum_{i=2..n} i S_{n+1-i}; rho = (1 - 2^(-1/3))^(-1) = 4.84732..."
standing = "source-stated (Problem 3.2.1 statement; Theorems 3.3.4-3.3.5 as recorded in law.avoidability-index-bounds); independently-proved (divisibility step law and the sharpened Problem 3.2.1; l_{n2} < 3 * 5^n by the printed argument; repair of the index slip in the proof of Lemma 3.3.6); computational-evidence (exhaustive checks listed under Evidence, including a second independent check of the constants of Theorems 3.3.4-3.3.5)"
statement = "Complements law.avoidability-index-bounds (library/laws/avoidability-index-bounds.md). (1) A pattern with n variables is unavoidable iff it divides Z_n (sharpening Problem 3.2.1, which asks for some Z_m); the step behind it: if p reduces to q by deleting a free set and q | Z_m then p | Z_{m+1}. (2) An independent second check of Theorems 3.3.4-3.3.5 agrees with the companion record, adds the marker uniqueness of Lemma 3.3.6 and M >= 4 B_{n-1}, and the printed argument with C = 3 gives l_{n2} <= S_n < 3 * 5^n. (3) In the proof of Lemma 3.3.6 (case 1 <= r <= n - 1, p. 113) the bound B_{n-r-1} must read B_{n-r}; with it the argument closes."
hypotheses = ["patterns over a countable variable set; morphisms non-erasing; reduction as in library/constructions/zimin-reduction.md", "for (2) and (3): the recoding g of p. 112 with B_1, ..., B_{n-1} >= 2 and n >= 2"]
sources = [
  "acow; acow-ms; manuscript p. 108; ch. 3, sec. 3.2.3 and 3.3.1; Corollaries 3.2.9-3.2.11, definition of the avoidability index",
  "acow; acow-ms; manuscript p. 111; ch. 3, sec. 3.3.3-3.3.4; Theorem 3.3.4, definition of l_{nk} and its known values",
  "acow; acow-ms; manuscript pp. 112-115; ch. 3, sec. 3.3.4; Theorem 3.3.5, the recoding g, Lemmas 3.3.6-3.3.7, the constants lambda, K, C",
  "acow; acow-ms; manuscript p. 116; ch. 3, Problems 3.2.1 (unavoidable iff divides some Zimin word, with hint), 3.3.1-3.3.2 (l_{n2} = 3 * 2^(n-1) asked), 3.3.5 (index at most 4?, open)",
]
dependencies = ["library/laws/avoidability-index-bounds.md", "library/constructions/universal-pattern-avoider.md", "library/constructions/zimin-reduction.md", "library/laws/reducible-pattern-length-bound.md", "library/constructions/acow3-universal-pattern-avoider.md"]
evidence = ["research/construction-discovery/acow3-universal-avoider-morphisms/LOG.md", "research/construction-discovery/acow3-universal-avoider-morphisms/constants.py", "research/construction-discovery/acow3-universal-avoider-morphisms/runs/constants.txt"]
+++

# Zimin divisibility, a second check of the index bounds, and a proof slip (acow ch. 3, pp. 108-116)

Printed-edition locators are unknown; manuscript pages are the manuscript's running heads. Free sets, reduction and the adjacency graph AG(p), with vertices x^L and x^R, are defined in `library/constructions/zimin-reduction.md`. The statements and constructions of Theorems 3.3.4-3.3.5 are in `library/laws/avoidability-index-bounds.md`; this record adds to it and does not repeat it.

## 1. Unavoidable patterns are exactly the divisors of Z_n

Problem 3.2.1 (p. 116, source-stated) asks to show that a pattern is unavoidable iff it divides some Z_m, with the hint that one reduction step costs one level of Z. Here the hint is proved, and it gives the sharper level m = n.

**Step law (independently proved).** Let F be free for p, q = delta_F(p), and f(q) a factor of Z_m for a non-erasing f. Then p | Z_{m+1}.

*Proof.* Write Z_m over x_1, ..., x_m, so that Z_{m+1} is Z_m with a fresh x_0 put before, between and after all its letters. For a word u = u_1 ... u_t put iota(u) = u_1 x_0 u_2 x_0 ... x_0 u_t. Let C_L be the set of components of AG(p) containing some x^L with x in F, and C_R likewise with x^R; freeness says C_L and C_R share no component. Define f'(x) = x_0 for x in F, and for y not in F

  f'(y) = [x_0 if y^R lies in C_R] iota(f(y)) [x_0 if y^L does not lie in C_R].

For each factor st of p there is an edge s^L – t^R, so s^L and t^R lie in one component, and exactly one x_0 sits between the images: if both are outside F, the component is in C_L (suffix of s only), in C_R (prefix of t only) or in neither (suffix of s only); if s is in F, then t^R is in C_L, so t carries no prefix, and if t is in F, s^L is in C_R, so s carries no suffix; two letters of F are never adjacent (isolation lemma of the reduction record). Hence f'(p) is iota(f(q)) with x_0 between every two letters, possibly with one more x_0 at either end, and that is a factor of Z_{m+1}. ∎

**Consequence (independently proved, given Theorem 3.2.1 and Proposition 3.1.4).** A pattern p with n variables is unavoidable iff p | Z_n. If p is reducible, induct on the reduction: p → q deletes |F| >= 1 variables, q | Z_{n-|F|}, which divides Z_{n-1}, so p | Z_n. Conversely a divisor of the unavoidable Z_n is unavoidable. The length bound |p| <= 2^n - 1 of `library/laws/reducible-pattern-length-bound.md` follows again, since f is non-erasing.

**Checks (computational evidence).** For every reducible pattern with at most 4 variables (the complete sets of sizes 1, 1, 2, 14, 438), the least m with p | Z_m was computed: it never exceeds n (n = 3: one pattern at m = 2, thirteen at 3; n = 4: 29 at m = 3, 409 at 4). The step law held on all 1421 instances (p, F, m) with m <= 4. As a control, none of the 533 irreducible patterns with at most 3 variables and length at most 7 divides Z_m for m <= 5.

## 2. Theorems 3.3.4 and 3.3.5: second, independent check

`library/laws/avoidability-index-bounds.md` records Theorems 3.3.4-3.3.5, the equality cases of Theorem 3.3.4, the identity M = max |g(a_i)| + B_{n-1} + 1 (with a proof), the exact growth rate of S_n and C = 85.33. This investigation was made concurrently, without sight of it, and agrees on every point it shares: 4 ceil((n+1)/2) is 2n + 4 for even n and 2n + 2 for odd n (n <= 200); the threshold (1 - 2^{-1/3})^{-1} = 4.847322; K(5) = 77/80; C = 256/3, attained through max T_n / 5^n = 16/5 at n = 1; S_1..S_8 = 3, 66, 362, 1851, 9039, 43977, 213263, 1033991; S_n / S_{n-1} tends to the threshold (S_n / rho^n = 3.392484 at n = 20, 40, 80), because the characteristic equation of the recurrence is exactly K(rho) = 1.

What this check adds (computational evidence, exact arithmetic, 160 parameter cases: n = 2..6 with B_i = S_i, and every B in {2..6}^{n-1} for n <= 4):

- **Marker uniqueness.** The first paragraph of the proof of Lemma 3.3.6 holds: the marker a b^{n+rN_n+i} a occurs exactly once in g(a_i) and in no other g(a_j), for every r in 0..n.
- **Two inequalities.** M >= 4 B_{n-1} holds (it is used on p. 114), and every maximal run of b lies in 0..n + (n+1)N_n - 1, the range of h.
- **The M identity** holds in every case, which agrees with the companion proof.

**A sharper constant from the same argument (independently proved).** S_n < 3 * 5^n for all n >= 1. Base: S_n / 5^n = 3/5, 66/25, 362/125, 1851/625 for n = 1..4, all below 3. Step for n >= 5, by the source's own inequality with C = 3: S_n <= 3 * 5^n (T_n / (3 * 5^n) + 2/5 + sum_{i=2..n} i 5^{1-i}), and 2/5 + sum < K(5) = 77/80, so it suffices that T_n / 5^n <= 9/80. This holds at n = 5 (T_5 = 270, and 270/3125 = 54/625 < 9/80), and T_n / 5^n decreases from there, since T_{n+1} <= 2 T_n for n >= 5 (exact to n = 80; beyond, from N_{n+1} <= N_n + 4 and N_n >= 12 the ratio is at most (15/11)(8/6) plus lower-order terms). Hence l_{n2} <= S_n < 3 * 5^n. This only tightens the constant of the printed method. The companion record points to a later, unread result (Ochem and Pinlou 2014) that would give l_{n2} = 3 * 2^{n-1} (Problem 3.3.2), which would supersede the base 5 altogether.

## 3. An index slip in the proof of Lemma 3.3.6 (p. 113)

In the case 1 <= r <= n - 1 the proof lets F be the variables whose h-value is empty or ends in a value >= n, notes |F| <= n - r, and concludes that p has no more than B_{n-r-1} - 1 consecutive variables in F, then splits into m < B_{n-r-1} - 1 and m = B_{n-r-1} - 1.

The conclusion does not follow as printed: the defining property of P only says that factors of length B_i carry at least i + 1 variables, so a run of F-variables of length B_{n-r-1} may still use all n - r of them; and for r = n - 1 the index n - r - 1 = 0 names no B at all (B_1..B_{n-1} are the parameters). |F| <= n - r is also sharp in general: the values 0..r-1 each end some h(xi) (minimality of r), which only forces r variables outside F.

The companion investigation (`research/equations-and-constraints/acow3-universal-avoider/`) recorded "no printed defect found" for this chapter. Its frozen verdict stands as recorded. This reading differs on this one point, for the reasons above.

**Repair (independently proved).** Read B_{n-r} in all four places. Factors of length B_{n-r} carry at least n - r + 1 > |F| variables, so runs in F are shorter than B_{n-r}. The tail of t_1 phi(p_1) is ... a b^{n+(r-1)N_n+i} (a b^r)^{B_{n-r}-1} a b^j (the printed tail omits the + i of the separator, a harmless slip), with B_{n-r} letters a after the long run; the variables xi_1..xi_m have empty h, so their images take at most m of those a's. If m <= B_{n-r} - 2, phi(xi_0) ends in a b^r a b^{j'} and h(xi_0) ends in r; if m = B_{n-r} - 1, either the same holds or phi(xi_0) ends in a b^{n+(r-1)N_n+i} a b^{j'}, putting xi_0 in F and giving B_{n-r} consecutive F-variables. Both contradict. This matches the exponent B_{n-r} - 1 that the definition of z_r already uses on p. 112. The case r = 0 legitimately uses B_{n-1}: there the set of variables with empty h misses the nonempty E', so it has at most n - 1 elements.

## Evidence

`research/construction-discovery/acow3-universal-avoider-morphisms/constants.py` (c3, c5, c6), output in `runs/constants.txt`; frozen rules and verdicts in that investigation's LOG.md. The proofs above have no second reader.
