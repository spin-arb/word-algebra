+++
id = "law.sturmian-characterisations"
kind = "law"
notation = "A = {0,1}; h(w) = |w|_1 (height); pi(w) = h(w)/|w| (slope); delta(x,y) = |h(x) - h(y)| for |x| = |y|; F(x), F_n(x): factors (of length n); P(x,n) = Card F_n(x); s_{a,r}(n) = floor(a(n+1)+r) - floor(an+r), s'_{a,r}(n) = ceil(a(n+1)+r) - ceil(an+r) (lower/upper mechanical words, 0 <= a <= 1); c_a = s_{a,a} = s'_{a,a} (characteristic word, a irrational); R(z) = {z + a} (rotation); I_0 = [0, 1-a[, I_1 = [1-a, 1[; t_{p,q}, t'_{p,q}: lower/upper Christoffel words"
standing = "source-stated (acow ch. 2, sec. 2.1 and 2.2.3, pp. 41-56, 72-73; Problems 2.1.1-2.1.4, 2.2.12, 2.2.13, 2.2.17); computational-evidence (finite exact checks, research/word-structures/acow2-sturmian-words/runs/s1.txt, s2.txt, s3.txt); no second reader"
statement = "For an infinite binary word s the following are equivalent: P(s,n) = n+1 for all n (Sturmian); s balanced and aperiodic; s = s_{a,r} or s'_{a,r} with a irrational. A finite word is a factor of a Sturmian word iff it is balanced, and there are 1 + sum_{i=1}^{n} (n+1-i) phi(i) balanced words of length n. The factor set of a Sturmian word depends only on its slope, is closed under reversal, generates a minimal system, and its right special factors are the reversed prefixes of the characteristic word of that slope; for each n the length-n factors have at most three frequencies, one the sum of the others when three occur."
hypotheses = ["binary alphabet {0,1}", "infinite words are one-sided (two-sided versions need restrictions: Problem 2.1.1)", "Theorem 2.2.37 (frequencies) uses uniform distribution of {n a + r}, a irrational", "the computational checks cover the finite ranges stated in research/word-structures/acow2-sturmian-words/LOG.md only"]
sources = [
  "acow; acow-ms; manuscript p. 40; ch. 2, sec. 2.0; introduction: the three definitions, the plan of the chapter and its combinatorial style",
  "acow; acow-ms; manuscript pp. 41-43; ch. 2, sec. 2.1.1; definition by complexity n+1, right special factors, Example 2.1.1 (Fibonacci word Sturmian, relations (2.1.1)-(2.1.2)), balance, Propositions 2.1.2, 2.1.3",
  "acow; acow-ms; manuscript pp. 43-46; ch. 2, sec. 2.1.1; Theorem 2.1.5, Example 2.1.6, Proposition 2.1.7 ((2.1.3)), Corollary 2.1.8, Example 2.1.9, Propositions 2.1.10 ((2.1.4)-(2.1.6)), 2.1.11",
  "acow; acow-ms; manuscript pp. 47-53; ch. 2, sec. 2.1.2; mechanical words, characteristic word, Remark 2.1.12, cutting sequences ((2.1.7)-(2.1.9)), rotations ((2.1.10)-(2.1.11)), Theorem 2.1.13, Lemmas 2.1.14-2.1.15, Example 2.1.16, Christoffel words and (2.1.14), Proposition 2.1.17",
  "acow; acow-ms; manuscript pp. 53-56; ch. 2, sec. 2.1.3; Propositions 2.1.18-2.1.20, Lemma 2.1.21, Propositions 2.1.22, 2.1.23, Example 2.1.24, Proposition 2.1.25",
  "acow; acow-ms; manuscript pp. 70-73; ch. 2, sec. 2.2.2-2.2.3; Proposition 2.2.34, Lemma 2.2.35, Theorem 2.2.36; factor graphs (Fig. 2.6), Theorem 2.2.37, Lemma 2.2.38",
  "acow; acow-ms; manuscript pp. 89-90, 92-94; Problems 2.1.1-2.1.4, 2.2.12, 2.2.13, 2.2.17",
  "acow; acow-ms; manuscript pp. 95-96; Notes (Morse-Hedlund 1940, Coven-Hedlund 1973, Tijdeman 1996, Mignosi 1989, 1991, De Luca-Mignosi 1994, Berthe 1996)",
]
dependencies = ["library/constructions/standard-sturmian-words.md", "library/laws/sturmian-morphisms.md"]
evidence = ["research/word-structures/acow2-sturmian-words/LOG.md", "research/word-structures/acow2-sturmian-words/s1_finite.py", "research/word-structures/acow2-sturmian-words/s2_infinite.py", "research/word-structures/acow2-sturmian-words/s3_standard.py", "research/word-structures/acow2-sturmian-words/runs/s1.txt", "research/word-structures/acow2-sturmian-words/runs/s2.txt", "research/word-structures/acow2-sturmian-words/runs/s3.txt"]
+++

# Sturmian words: complexity, balance, mechanical words

Manuscript pages of `acow-ms` (2001 pre-publication manuscript); printed-edition locators unknown. Statements are paraphrased; standing is given per block. "Checked" below means: agreed with an exact computation from definitions over the stated finite range (computational evidence, not proof, no second reader).

## Three definitions and their equivalence (source-stated, pp. 41-53)

- **Complexity.** s is *Sturmian* if P(s,n) = n+1 for every n ≥ 0. Equivalently s has exactly one right special factor (u with u0, u1 ∈ F(s)) of each length. Sturmian words are the aperiodic words of least complexity (via the ch. 1 bound P(x,n) ≤ n ⇒ eventually periodic).
- **Balance.** A set X is *balanced* if |h(x) − h(y)| ≤ 1 whenever x, y ∈ X, |x| = |y|; a word is balanced if F(w) is.
- **Mechanical.** s_{α,ρ}(n) = ⌊α(n+1)+ρ⌋ − ⌊αn+ρ⌋ and s′_{α,ρ}(n) = ⌈α(n+1)+ρ⌉ − ⌈αn+ρ⌉ for 0 ≤ α ≤ 1: the lower/upper digitisations of the line y = αx + ρ (Fig. 2.2).

**Theorem 2.1.13** (p. 51): s Sturmian ⇔ s balanced and aperiodic (Theorem 2.1.5, p. 43) ⇔ s irrational mechanical. The route:

1. **Prop 2.1.2** (p. 42): a balanced factorial set has at most n+1 words of each length n. The proof is a pigeonhole on extensions: n+2 words of length n force two distinct y, y′ of length n−1 with all of 0y, 1y, 0y′, 1y′ present, and the first difference of y, y′ yields 0x0 and 1x1.
2. **Prop 2.1.3** (p. 43): a factorial set is unbalanced iff it contains 0w0 and 1w1 for some *palindrome* w (minimal-length unbalanced pair argument). This is the workhorse: it turns "unbalanced" into a single local witness.
3. **Prop 2.1.7** (p. 44): X factorial is balanced iff |π(x) − π(y)| < 1/|x| + 1/|y| for all nonempty x, y ∈ X. Hence prefix slopes are Cauchy (Cor 2.1.8) and a balanced infinite word has a slope α, with |π(u) − α| ≤ 1/|u| for every factor u (Prop 2.1.10), the inequality one-sided uniformly in one of two ways ((2.1.5) or (2.1.6)); α is rational iff the word is eventually periodic (Prop 2.1.11).
4. **Lemma 2.1.14** (p. 51): a mechanical word of slope α is balanced of slope α; purely periodic of period q if α = p/q; aperiodic if α is irrational. **Lemma 2.1.15** (pp. 51-52, argument credited to Tijdeman 1996 in the Notes): a balanced aperiodic word is irrational mechanical; a balanced purely periodic word is rational mechanical. The intercept is recovered as ρ = inf{ρ′ : h_n ≤ ⌊αn+ρ′⌋ for all n}, and h_n ≤ αn + ρ ≤ h_n + 1 (2.1.13).
5. **Example 2.1.16** (p. 52): 01^ω is balanced, of slope 1, and not mechanical, so "balanced ⇒ mechanical" needs aperiodicity or pure periodicity.

Checked: Prop 2.1.3 and Problem 2.1.4 (w unbalanced ⇔ w = x a u a y b ũ b z, a ≠ b) on the factor sets of all 8 191 binary words of length ≤ 12, Prop 2.1.7 on all words of length ≤ 10 and Prop 2.1.2 on all 1 489 balanced words of length ≤ 14 (runs/s1.txt); Lemma 2.1.14 on 8 748 rational mechanical words (q ≤ 24, 3q intercepts each); Example 2.1.16 (runs/s2.txt). 0 failures.

## Finite factors and their count (source-stated, pp. 53, 70-72; checked)

- **Prop 2.1.17** (p. 53): a finite word is a factor of some Sturmian word iff it is balanced. The proof picks an irrational α in the open interval (max(π(u) − 1/|u|), min(π(u) + 1/|u|)) over factors u and reads w as a prefix of s_{α,ρ}.
- **Prop 2.2.34** (p. 70): w is *central* ⇔ 0w0, 0w1, 1w0, 1w1 are all balanced ("strictly bispecial") ⇔ 0w1 and 1w0 are balanced.
- **Lemma 2.2.35** (p. 71): if w0 and w1 are balanced, some letter a makes aw0 and aw1 balanced. (Problem 2.2.7: such w is right special in a single Sturmian word.)
- **Theorem 2.2.36** (p. 71): the number of balanced words of length n is 1 + Σ_{i=1}^{n} (n+1−i) φ(i). Proof by two first-difference recurrences: r(n+1) = r(n) + φ(n+2) for the left-extendable words R(n) = {w : 0w, 1w balanced} (the increment is the number of central words of length n, Cor 2.2.16), and g(n+1) = g(n) + r(n).

Checked: the count for every n ≤ 16 against brute force (n = 0, …, 16: 1, 2, 4, 8, 14, 24, 36, 54, 76, 104, 136, 178, 224, 282, 346, 418, 498; runs/s1.txt), r(n) = Σ_{i=1}^{n+1} φ(i), and Prop 2.1.17 as an equality of sets: the balanced words of length n ≤ 12 are exactly the length-n factors of rational mechanical words with denominator ≤ 2n+2 (runs/s1.txt). Props 2.2.34 (i)⇔(ii)⇔(iii) on all 131 070 words of length ≤ 16 and Lemma 2.2.35 on all qualifying words of length ≤ 15 (runs/s3.txt). Problem 2.2.7(3) (w0, w1 balanced ⇒ w is a suffix of a central word) for |w| ≤ 8.

## Alternative descriptions of mechanical words (source-stated, pp. 47-50; checked)

- **Characteristic word.** For irrational α, s_{α,0} = 0c_α and s′_{α,0} = 1c_α, with c_α = s_{α,α} = s′_{α,α} (p. 48). s_{α,ρ} and s′_{α,ρ} differ in at most one factor of length 2, and only when αn + ρ ∈ ℤ for some n.
- **Cutting sequences** (pp. 48-50): label the successive crossings of y = βx + ρ with the vertical (0) and horizontal (1) grid lines; the resulting word is s_{β/(1+β), ρ/(1+β)} ((2.1.9)), via the shear (x, y) ↦ (x+y, x).
- **Rotations** (p. 50): s_{α,ρ}(n) = 1 iff R^n(ρ) ∈ I_1 = [1−α, 1[ ((2.1.10)). A word w = b_0⋯b_{m−1} occurs at n iff R^n(ρ) ∈ I_w = I_{b_0} ∩ R^{−1}(I_{b_1}) ∩ ⋯ ∩ R^{−m+1}(I_{b_{m−1}}) ((2.1.11)), an interval of the circle independent of ρ. This is the frequency mechanism below.
- **Christoffel words** (p. 52): for coprime p < q, t_{p,q} = 0 z_{p,q} 1 and t′_{p,q} = 1 z_{p,q} 0 are the periods of s_{p/q,0} and s′_{p/q,0}; z_{p,q} is a palindrome (the central word; see the standard-words record).

Checked (exact Q(√D) arithmetic, runs/s2.txt): c_α = s′_{α,α} and s_{α,0} = 0c_α, s′_{α,0} = 1c_α for seven quadratic slopes; the cutting-sequence identity (2.1.9) on 2 500-letter prefixes for the same slopes and ρ ∈ {1/3, 1/2}; (2.1.14) and primitivity for all 473 Christoffel pairs with q < 40.

## The factors of one Sturmian word (source-stated, pp. 53-56; checked on prefixes)

- **Prop 2.1.18**: same slope ⇒ same factor set (the union is balanced and factorial, so Prop 2.1.2 caps it at n+1); distinct slopes ⇒ finitely many common factors.
- **Prop 2.1.19**: F(s) is closed under reversal (same counting argument).
- **Prop 2.1.20**: for irrational α and 0 ≤ ρ, ρ′ < 1, s_{α,ρ} < s_{α,ρ′} lexicographically iff ρ < ρ′ (fails for rational α: s_{0,ρ} = 0^ω).
- **Lemma 2.1.21**: equal mechanical words of irrational slope have equal slopes and intercepts mod 1.
- **Prop 2.1.22**: for each Sturmian s, 0s or 1s is Sturmian; s is characteristic (s = c_α) iff both are.
- **Prop 2.1.23**: the right special factors of a Sturmian word of slope α are exactly the reversals of the prefixes of c_α; equivalently the left special factors are the prefixes of c_α. Example 2.1.24: the Fibonacci word f is characteristic of slope 1/τ² = (3−√5)/2.
- **Prop 2.1.25**: the subshift generated by a Sturmian word is minimal (and Prop 2.1.18(2) follows).
- **Problem 2.2.17** (Droubay–Pirillo 1999): a Sturmian factor set has exactly one palindrome of each even length and two of each odd length, and conversely.
- **Problem 2.2.13**: 0c_α is lexicographically smaller, and 1c_α larger, than all their proper suffixes.
- **Problem 2.2.12** (Beatty): with α = 1/r, the positions k ≥ 1 with c_α[k] = 1 are exactly {⌊rn⌋ : n ≥ 1}.

Checked on exact 20 000-letter prefixes of s_{α,ρ}, s′_{α,ρ} for seven quadratic slopes and five intercepts, factor lengths n ≤ 40 (runs/s2.txt): complexity n+1 (2 800 cases), equal factor sets across intercepts, closure under reversal, right special = reversed prefix of c_α (2 730), lexicographic order = intercept order (28), 0c_α and 1c_α balanced; Problem 2.2.17(1) for n < 30 and Problem 2.2.12(1) (runs/s3.txt); Problem 2.2.13 for the first 2 999 proper suffixes of 0c_α and 1c_α, compared to their first difference inside 40 000-letter prefixes (41 986 cases, none undecided; runs/s3c.txt). Example 2.1.1's identity f_{n+2} = g_n f̃_n f̃_n t_n ((2.1.1); g_n = f_{n−3}⋯f_1f_0, t_n = 01 or 10 by parity) for 2 ≤ n < 20 and (2.1.2) φ(ũ)0 = 0·(φ(u))~ for all |u| ≤ 12. 0 failures.

## Frequencies: the three-distance theorem (source-stated, pp. 72-73; checked)

The factor graph G_n(s) of a Sturmian word (vertices F_n(s); Fig. 2.6) is three paths: one from the left special factor g_n to the right special factor d_n, and two from d_n back to g_n (through d_{n−1}0 and d_{n−1}1), possibly empty. Frequencies are constant along a path (Lemma 2.2.38: an edge (p, a, q) with p not right special and q not left special has μ(p) = μ(q)), giving **Theorem 2.2.37**: the length-n factors take at most three frequencies, and when three occur one is the sum of the other two. The frequency μ(w) is the length of I_w.

Checked independently through the rotation (runs/s3.txt): for seven quadratic slopes and n ≤ 24, the n+1 arcs cut on the circle by 0 and {−jα}, 1 ≤ j ≤ n, have at most three lengths, the largest the sum of the other two when three occur (exact in Q(√D)), and reading s_{α,ρ} from a rational ρ inside each arc gives a bijection between arcs and the n+1 factors of c_α (168 cases each). This is the classical three-gap statement read through (2.1.11).

## Boundary and transport notes

- Two-sided words of complexity n+1 include non-Sturmian ones (Problem 2.1.1: …000111…, and ỹ z x built from a central word z); the equivalence theorem is for one-sided words.
- The Fibonacci word's slope is (3−√5)/2 = 1/τ² (Example 2.1.9), not 1/τ; c_{1/τ} is its image under E (Example 2.2.26).
- Transport along Sturmian morphisms (how slope and intercept change) is in [library/laws/sturmian-morphisms.md](sturmian-morphisms.md) and Lemmas 2.2.17-2.2.18 in [library/constructions/standard-sturmian-words.md](../constructions/standard-sturmian-words.md).
