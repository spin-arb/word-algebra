+++
id = "law.avoidability-index-bounds"
kind = "law"
notation = "mu(p): avoidability index (least k with p k-avoidable); l_{nk}: least l such that every pattern of length l with n variables is k-avoidable (k = infinity: avoidable); N_n = 4 ceil((n+1)/2); T_n = (N_n - 1)(n+1)(n+2)/2 + n^2 + 2n + 4; S_1 = 3, S_n = T_n + 2 S_{n-1} + sum_{i=2}^n i S_{n+1-i}"
standing = "source-stated (Propositions 3.1.1-3.1.3, Theorems 3.3.4-3.3.5, Lemmas 3.3.6-3.3.7, Problems 3.3.1-3.3.5); independently-proved (the identity for M, the exact growth rate of S_n, equality cases of Theorem 3.3.4); computational-evidence (thresholds, overlap- and square-freeness on prefixes, S_n to n = 200)"
statement = "Every avoidable pattern on n variables has mu(p) <= 4 ceil((n+1)/2) <= 2n+4 (Theorem 3.3.4, from the universal avoider), and every pattern with n variables and length at least S_n is 2-avoidable, S_n < 200 * 5^n (Theorem 3.3.5). The recurrence S_n grows exactly like (1/(1-2^(-1/3)))^n = 4.8473...^n. Small cases: the Thue-Morse word avoids aaa and ababa, the ternary fixed point of a -> abc, b -> ac, c -> b is square-free, and over k letters the pattern aba has threshold exactly 2k+1."
hypotheses = ["n >= 1 variables; non-erasing morphisms; avoidable as in construction.zimin-reduction", "Theorem 3.3.5's construction needs n >= 2 (M refers to B_{n-1}); n = 1 is the base S_1 = 3 from Proposition 3.1.1"]
sources = [
  "acow; acow-ms; manuscript pp. 100-101; ch. 3, sec. 3.1.2; Proposition 3.1.1 (Thue-Morse and the ternary word u, via sigma(u) = t)",
  "acow; acow-ms; manuscript p. 101; ch. 3, sec. 3.1.3; Propositions 3.1.2 (threshold 2k+1 for aba, tight) and 3.1.3 (p alpha p unavoidable, length k^l (l+1) + l)",
  "acow; acow-ms; manuscript p. 111; ch. 3, sec. 3.3.3; Theorem 3.3.4; sec. 3.3.4 opening: l_{n,infinity} = 2^n, l_{22} = 6, l_{2k} = 4 (k >= 3), l_{12} = 3, l_{1k} = 2 (k >= 3)",
  "acow; acow-ms; manuscript pp. 112-115; ch. 3, sec. 3.3.4; Theorem 3.3.5, M, T_n, the set P, morphism g, Lemmas 3.3.6-3.3.7, the recurrence S_n and the constant C",
  "acow; acow-ms; manuscript pp. 115-117; ch. 3, Problems 3.1.1-3.3.5 (statements only; pointed at, not solved here)",
]
dependencies = ["library/constructions/universal-pattern-avoider.md", "library/constructions/zimin-reduction.md", "library/laws/reducible-pattern-length-bound.md"]
evidence = ["research/equations-and-constraints/acow3-universal-avoider/LOG.md", "research/equations-and-constraints/acow3-universal-avoider/avoider.py", "research/equations-and-constraints/acow3-universal-avoider/results.txt"]
+++

# Bounds on avoidability indices and on 2-avoidable lengths

Printed-edition locators are unknown; manuscript pages only.

## Small cases (Propositions 3.1.1-3.1.3)

**Proposition 3.1.1 (source-stated, pp. 100-101).** The Thue-Morse word t (fixed point of a -> ab, b -> ba) avoids aaa and the overlap pattern ababa; the fixed point u of a -> abc, b -> ac, c -> b avoids squares. The proof of the second part maps u by sigma: a -> abb, b -> ab, c -> a, shows sigma(u) = t, and turns a square in u into an overlap in t. The overlap proof takes a shortest occurrence uvuvu, uses the synchronising factors aa and bb to force |uv| even, and halves it.

Checked: t prefix 8,192 has no aaa and no factor of length 2p+1 with period p (equivalent to encountering ababa); u prefix 4,096 is square-free; sigma(u) agrees with t on 8,193 letters.

**Proposition 3.1.2 (source-stated, p. 101).** Over k letters, every word of length 2k+1 encounters aba (some letter occurs three times), and a_1 a_1 a_2 a_2 ... a_k a_k avoids it. Checked exhaustively for k = 1..4: the longest avoider has length exactly 2k.

**Proposition 3.1.3 (source-stated, p. 101).** If p is unavoidable on A (threshold l) and alpha is a new variable, p alpha p is unavoidable on A, every word of length k^l (l+1) + l encountering it (pigeonhole on k^l + 1 blocks of length l). Iterating from the empty pattern gives the Zimin words Z_n. The bound is crude: for Z_3 = abacaba over 2 letters it gives 197, against the exact threshold 29 (exhaustive search; the 3-letter threshold was not reached within budget, `unknown`).

## The avoidability index (Theorem 3.3.4)

**Theorem 3.3.4 (source-stated, p. 111).** If p is avoidable on n variables then mu(p) <= 4 ceil((n+1)/2) <= 2n+4. Proof: with k = ceil((n+1)/2), 2k > n, so the 4k-letter word w(k) avoids p (`construction.universal-pattern-avoider`, Corollary 3.2.9).

*Equality case (proved here).* 4 ceil((n+1)/2) = 2n+4 for even n and 2n+2 for odd n.

The section also records l_{n,infinity} = 2^n (Corollary 3.2.11 and `law.reducible-pattern-length-bound`), l_{12} = 3, l_{1k} = 2 and l_{22} = 6, l_{2k} = 4 for k >= 3 (from Theorem 3.3.3 and Proposition 3.1.1), and that l_{nk} = 2^n once k >= N_n.

## Finite 2-avoidable lengths (Theorem 3.3.5)

**Theorem 3.3.5 (source-stated, pp. 112-115).** For all n >= 1, l_{n2} < 200 * 5^n.

*Construction.* Take w_n on N_n letters avoiding all avoidable patterns on n variables (w(k) with k = N_n/4) and recode by g: a_i -> a^{B_{n-1}+1} b^{n+i} z_1 b^i z_2 b^i ... z_{n-1} b^i a b^{n+nN_n+i} a with z_j = (a b^j)^{B_{n-j}-1} a b^{n+jN_n}. The blocks a b^{n+rN_n+i} a are markers for a_i; Lemma 3.3.6 picks an r so that no marker of that row is cut by an occurrence, and Lemma 3.3.7 shows g(w_n) avoids every pattern of length at least M = T_n + 2B_{n-1} + sum_{i=2}^n i B_{n+1-i} in which every factor of length B_i has at least i+1 variables: such an occurrence decodes through the markers to an occurrence in w_n of a pattern whose variables all occur at least four times, avoidable by Corollary 3.2.10. Induction with B_i = S_i gives every pattern of length S_n with n variables 2-avoidable.

*The identity M = max_i |g(a_i)| + B_{n-1} + 1 (independently proved; the source states it).* |z_j| = (j+1)(B_{n-j} - 1) + 1 + n + jN_n. Summing, |g(a_i)| = B_{n-1} + 1 + (n+i) + sum_{i'=2}^n i' B_{n+1-i'} - (n-1)(n+2)/2 + (n-1)(n+1) + N_n n(n-1)/2 + (n-1) i + 2 + n + nN_n + i, which increases in i. At i = N_n - 1 the constant terms total (n^2+n+6)/2 + N_n (n+1)(n+2)/2, and T_n = (N_n - 1)(n+1)(n+2)/2 + n^2 + 2n + 4 equals the same quantity. Hence max |g(a_i)| + B_{n-1} + 1 = M for every n >= 2 and all B. Checked numerically for n = 2..12 with B_j = S_j.

*Exact growth of S_n (independently proved).* With S(x) = sum S_n x^n and T(x) = sum_{n>=2} T_n x^n, the recurrence gives S(x) (2 - 2x - (1-x)^{-2}) = 3x + T(x), since sum_{n>=2} sum_{i=2}^n i S_{n+1-i} x^n = S(x)((1-x)^{-2} - 1). D(x) = 2 - 2x - (1-x)^{-2} has D(0) = 1, D' < 0 on [0, 1), and a single simple zero at x_0 = 1 - 2^{-1/3}, where 3x_0 + T(x_0) > 0 and T has radius of convergence 1 > x_0. So S_n ~ c x_0^{-n} with c > 0 and S_{n+1}/S_n -> 1/(1 - 2^{-1/3}) = 4.8473... This is precisely the threshold the source requires of theta (p. 115), so the source's method cannot do better than base 4.8473, and theta = 5 is the first integer above it. With theta = 5, K = 2/5 + sum_{i>=2} i 5^{1-i} = 0.9625 and C = max(3/theta, max_n T_n / ((1-K) theta^n)) = 85.33 < 200, as printed.

Computed exactly (computational evidence): S_1..S_8 = 3, 66, 362, 1851, 9039, 43977, 213263, 1033991; S_n / 5^n is at most 2.9616 (n = 4) for n <= 200 and decreasing beyond n = 4 in that range. The printed bound holds with a wide margin.

## Later literature (pointer, unread here)

Problems 3.3.1-3.3.2 (p. 117) ask for 2-unavoidable patterns R_n of length 3 * 2^{n-1} - 1 and for l_{n2} = 3 * 2^{n-1}, l_{nk} = 2^n for k >= 3. Ochem and Pinlou, *Application of entropy compression in pattern avoidance*, Electron. J. Combin. 21(2) (2014) P2.7 (arXiv:1301.1873, freely available), state a positive answer to Problem 3.3.2 (a conjecture of Cassaigne, 1994). Standing here: external source-stated, not read or checked by this investigation. If it holds, Theorem 3.3.5's exponential base 5 (method limit 4.8473) is superseded by base 2.

## Open here

Exact avoidability indices of the five patterns aabac, aabaca, aabca, ababcb, abbcb (now known avoidable, index at most 8); the 3-letter threshold of abacaba; Problems 3.1.1-3.1.5, 3.2.1, 3.2.3, 3.3.3-3.3.5 (statements located, not worked). No second reader of the proofs above.
