# Investigation Log: Schur-Complement Guarded Return, $(U, P_B)$-Module Rigidity, and Noncommutative Hankel Envelopes

- **Investigation ID:** `construction-discovery--schur-guarded-return-hankel`
- **Programme:** `construction-discovery`
- **Mechanism:** `dynamics:schur-complement-module-rigidity-and-hankel-prefix-blowup`
- **Owned library paths:**
  - `library/operators/schur-guarded-first-return.md`
  - `library/laws/module-rigidity-and-hankel-return-blowup.md`
  - `library/constructions/singer-transvection-first-return-code.md`
- **Started:** 2026-12-06

## 1. Bounded Question

For unary and multi-letter dynamical word systems $(X, \{T_a\}_{a \in \Sigma})$ (and word-emitting systems $(X, T, \varepsilon : X \to \Sigma)$) with a section $B \subseteq X$:

1. What exact operator-algebraic identity governs guarded first-return pullback $\mathcal{U}_B$ (including emitted return words and nested sections $B' \subseteq B \subseteq X$), and what exact algebraic condition on a finite-dimensional observation subspace $W \subseteq \operatorname{Fun}(X, K)$ guarantees transfer of $\mathcal{U}_B$?
2. For finite bijective systems over an arbitrary field $K$, what is the complete structural classification of subspaces invariant under both Koopman pullbacks $\{U_a\}$ and the section projection $P_B : f \mapsto 1_B \cdot f$, and is bijectivity necessary?
3. When we lift codimension-$k$ affine sections of multi-letter linear word systems $(\mathbb{F}_2^d, \{A_a\}_{a \in \Sigma}, B)$ into Reed–Muller polynomial spaces $\mathrm{RM}(k, d)$, does the finite $\mathbb{F}_2$-Hankel rank of the all-hits language $L_B$ transfer to the first-return prefix code $R_B = L_B^+ \setminus L_B^+ \Sigma^+$, or can guarded prefix-free restriction cause an exponential Hankel-rank separation across every field $K$?
4. How do linear function-space envelopes ($O_K$, $(U, P_B)$-submodules, $U_{T_B}$-invariant subspaces, Hankel weighted automata) separate from (a) free-monoid return-word morphisms (as in Sturmian/Fibonacci cyclic words) and (b) actual computational realization cost (state bits and operations)?

## 2. Frozen Hypotheses & Proof Obligations

Before executing the verification suite, we freeze the following mathematical obligations and decision rules:

- **H1 (Schur-complement / Kleene-star transfer & Crabtree–Haynsworth associativity):** Prove algebraically in $\operatorname{End}_K(\operatorname{Fun}(X, K))\langle\langle \Sigma \rangle\rangle$ that $\mathcal{U}_B = P_B \mathcal{U}(I - P_{\bar{B}}\mathcal{U})^{-1} P_B = \mathcal{U}_{BB} + \mathcal{U}_{B\bar{B}}(I - \mathcal{U}_{\bar{B}\bar{B}})^{-1}\mathcal{U}_{\bar{B}B}$, and that nested induction $(\mathcal{U}_B)_{B'} = \mathcal{U}_{B'}$ for $B' \subseteq B \subseteq X$ is the Crabtree–Haynsworth Schur-complement quotient identity. Check boundary cases ($B' = \emptyset$, $B' = B$, $B = X$, non-recurrent orbits).
- **H2 ($(U, P_B)$-Module Rigidity & Bijectivity Boundary):** Prove for any finite bijective system $(X, \{T_a\}_{a \in \Sigma})$ and any field $K$ that $W \subseteq \operatorname{Fun}(X, K)$ is $(\{U_a\}, P_B)$-invariant iff $W$ is a $\{U_a\}$-invariant $\mathcal{A}_K$-submodule, where $\mathcal{A}_K = K[U_w 1_B : w \in \Sigma^*] = \operatorname{Fun}(X/{\sim_B}, K)$, yielding $\dim_K W = \sum_{\mathcal{O}} |\mathcal{O}| \cdot d_{\mathcal{O}}$. Exhibit an explicit minimal counterexample ($|X| = 4$) proving bijectivity cannot be dropped. Prove strict separation from $U_{T_B}$-only invariance via both a natural linear witness ($d = 4$ primitive LFSR) and an infinite tower family ($d \ge 3$).
- **H3 (Noncommutative Key Bound vs. Exponential First-Return Prefix-Code Hankel Blowup):** Prove the noncommutative Key bound $\operatorname{rank}_{\mathbb{F}_2}(H(S_{L_B})) \le \sum_{i=0}^k \binom{d}{i}$ for affine actions on $\mathbb{F}_2^d$. Construct an explicit 2-letter invertible linear family $(\mathbb{F}_2^d, \{A_0, A_1\}, B = \{x_0 = 0\})$ (Singer cycle + involutive transvection) for every $d \ge 2$ with exact $\operatorname{rank}_{\mathbb{F}_2}(H(S_{L_B})) = d$ and exact $\operatorname{rank}_K(H(S_{R_B})) = 2^{d-1} + 1$ over every field $K$, proved by exhibiting an explicit $(2^{d-1}+1) \times (2^{d-1}+1)$ upper unit-triangular submatrix over $\mathbb{Z}$ with determinant $1$.
- **H4 (Unary Max-Return Point-Indicator Obstruction & Category Separation):** Prove for every primitive LFSR of degree $d \ge 2$ on $\mathbb{F}_2^d$ with $B = \{x_0 = 0\}$ that $x^* = (0, 1, \dots, 1)$ is the unique point with $\tau_B(x^*) = d + 1$, forcing $\dim_K O_K(T_B, \mathbf{1}_{B_{d+1}}) = 2^{d-1} - 1$ over every field $K$. Prove for primitive cyclic Fibonacci words $w_n$ ($n \ge 3$, length $F_n$) with $B = \{i : w_i = a\}$ that every nonzero $(U, P_B)$-invariant linear subspace has dimension $F_n$ over every field $K$, separating linear function-space envelopes from free-monoid return-word morphisms (rank $2$).
- **H5 (Dimension vs. Computational Cost Separation):** Establish explicit two-way separations: (i) Key ambient lift dimension $\mathrm{RM}(2, 2m) = 2m^2 + m + 1$ vs. minimal cyclic observation space $O_{\mathbb{F}_2}(A, B)$ of dimension $m$ and orbit-local $(U, P_B)$-envelope $\le m$ on Theorem 6's block rotation; (ii) minimal Hankel weighted-automaton dimension $2^{d-1} + 1$ vs. $(d + 1)$-bit exact guarded linear machine on the Singer+transvection family.

## 3. Source Pins

- **Motivating problem & prior synthesis/reviews (external pinned commits, read-only):**
  - `lmmx/mibz2`: `docs/journal/2026-12-05-algebra-of-computational-structures/compatible-cuts-and-equivariant-clocks-synthesis.md` at commit `8ada2f4dc89223be98aacb0b05ab420f84d4d685` (Theorem 6, §5–6).
  - `lmmx/mibz2`: `docs/journal/2026-12-05-algebra-of-computational-structures/compatible-cuts-and-equivariant-clocks-synthesis-reviews.md` at commit `e200bdcdd89e8db1b36cd63b4fc9e057143acb9b` (polynomial-lift proposal, Key's bound, stable-envelope conjecture, guarded-selection obstruction).
- **Repository founding references:**
  - `docs/REMIT.md`, `library/README.md`, `sources/registry.tsv`, `frontier/CAPABILITIES.md`.
- **Classical precedents (cited from verified bibliographic metadata; all proofs in this investigation are independently derived and self-contained):**
  - E. L. Key, *An Analysis of the Structure and Complexity of Nonlinear Binary Sequence Generators*, IEEE Trans. Inform. Theory, vol. IT-22, pp. 732–736, Nov. 1976.
  - M. P. Schützenberger, *On the definition of a family of automata*, Information and Control, vol. 4 (2–3), pp. 245–270, 1961.
  - M. Fliess, *Matrices de Hankel*, J. Math. Pures Appl. (9), vol. 53, pp. 197–224, 1974.
  - J. Berstel and C. Reutenauer, *Noncommutative Rational Series with Applications*, Encyclopedia of Mathematics and its Applications 137, Cambridge University Press, 2011 (earlier edition: *Rational Series and Their Languages*, Springer, 1988).
  - D. E. Crabtree and E. V. Haynsworth, *An identity for the Schur complement of a matrix*, Proc. Amer. Math. Soc., vol. 22 (2), pp. 364–366, 1969.
  - W. Meier and O. Staffelbach, *The Self-Shrinking Generator*, in *Advances in Cryptology — EUROCRYPT '94*, LNCS 950, Springer, pp. 205–214, 1995.

## 4. Finite Effort Budget & Verification Rules

- **Budget:** Single bounded session; all computational checks in pure Python 3 (zero external package dependencies) completing in under 30 seconds total.
- **Verification suite (`verify_envelopes.py`) targets:**
  - `V1`: Exact matrix/series verification of the Schur-complement transfer formula $\mathcal{U}_B$ and nested-return identity $(\mathcal{U}_B)_{B'} = \mathcal{U}_{B'}$ across random unary & multi-letter systems, word-emitting systems, non-recurrent orbits, and boundary sections ($B' = \emptyset, B' = B, B = X$).
  - `V2`: Exact verification of $(U, P_B)$-Module Rigidity (exhaustive check of submodule equivalence and fibre-dimension formula on random bijective systems over $\mathbb{F}_2$ and $\mathbb{F}_5$), verification of the 4-point non-bijective counterexample, and verification of the Singer-tower separation for $d = 3 \dots 8$.
  - `V3`: Explicit construction of the Singer+transvection family for $d = 2 \dots 7$, verifying: (a) exact $\mathbb{F}_2$-Hankel rank $d$ of $L_B$; (b) exact $\mathbb{F}_2$- and $\mathbb{F}_p$-Hankel rank $2^{d-1} + 1$ of $R_B$; (c) explicit construction of the $2^{d-1} + 1$ witness prefixes and witness suffixes $w(y^*)$ and exact verification that the resulting $(2^{d-1}+1) \times (2^{d-1}+1)$ Hankel submatrix is upper unit-triangular with diagonal all $1$s; (d) exact agreement of the $(d+1)$-bit guarded linear machine with the minimal DFA on all words of length $\le 10$ (for $d = 2..5$) and sampled words of length $\le 60$ (for $d = 6, 7$).
  - `V4`: Exact verification of Theorem 6's block rotation for $m = 2 \dots 8$: $\dim_{\mathbb{F}_2} \mathrm{RM}(2, 2m) = 2m^2 + m + 1$, $\dim_{\mathbb{F}_2} O_{\mathbb{F}_2}(A, B) = m$, $|Y| = 2^m$, max itinerary orbit size $m$, and exact agreement between cyclic-mask return and direct return on all states (for $m \le 6$) and sampled states ($m = 7, 8$).
  - `V5`: Exact verification of the Unary Max-Return Point-Indicator Theorem ($\tau_B(x^*) = d + 1$ unique, $\dim O_K(T_B, \mathbf{1}_{B_{d+1}}) = 2^{d-1} - 1$) and exact minimal-polynomial degree census of $x_1|_B$ over $\mathbb{F}_2$ for ALL primitive polynomials of degrees $d = 3 \dots 9$ (using exact polynomial GCD $(Z^M - 1)/\gcd(Z^M - 1, U(Z))$ over $\mathbb{F}_2$).
  - `V6`: Exact verification of the cyclic Fibonacci word $w_n$ ($n = 3 \dots 11$, lengths $F_n \in \{2, 3, 5, 8, 13, 21, 34, 55, 89\}$): $|X/{\sim_B}| = F_n$ (single itinerary orbit, forcing $\dim_K W = F_n$ for every nonzero $(U, P_B)$-invariant subspace) vs. return-word vocabulary size $|\mathcal{R}_a| = 2$ and derived word isomorphic to $w_{n-1}$.
- **Failure rule:** Any single failed assertion halts integration and requires mathematical repair or honest obstruction logging before any claim is recorded as proved.

## 5. Execution & Verification Log (2026-12-06)

- **Run 1 (`verify_envelopes.py`):** `V1`–`V5` passed completely on first run; `V6` raised `AssertionError` because the test script initialised `fib = {2: "b", 3: "ab"}` (giving `w_4 = "abb"`, frequent letter `b`) instead of standard Fibonacci words `w_1 = "b", w_2 = "a"` (`w_3 = "ab", w_4 = "aba", w_5 = "abaab"`). Fixed base cases in `verify_V6`.
- **Run 2 (`verify_envelopes.py` -> `results.txt`, exit 0):** All 6 verification modules (`V1`–`V6`) passed with zero assertion failures:
  - `V1`: 40 unary bijective systems (incl. boundary $B' = B$, $B = X$), 15 random 2-letter non-bijective systems (incl. $B = \emptyset$ and wandering orbits), and a non-recurrent word-emitting system all matched direct first-return transfer and Crabtree–Haynsworth nested associativity.
  - `V2`: 50 random bijective 1- and 2-letter systems over $\mathbb{F}_2$ and $\mathbb{F}_5$ matched the $\mathcal{A}_K$-submodule equivalence and $\dim_K W = \sum_{\mathcal{O}} |\mathcal{O}| d_{\mathcal{O}}$; 4-point non-bijective counterexample $T = [0, 0, 0, 1]$, $B = \{0\}$, $W = \operatorname{span}\{\delta_2 + \delta_3\}$ verified; Singer-tower separation verified for $d = 3 \dots 8$.
  - `V3`: Singer+transvection family verified for $d = 2 \dots 7$ ($\operatorname{rank}_{\mathbb{F}_2}(H(S_{L_B})) = d$, $\operatorname{rank}_{\mathbb{F}_2}(H(S_{R_B})) = \operatorname{rank}_{\mathbb{F}_{1000003}}(H(S_{R_B})) = 2^{d-1} + 1$, explicit $(2^{d-1}+1) \times (2^{d-1}+1)$ upper unit-triangular $\mathbb{Z}$-submatrix verified entry-by-entry up to $65 \times 65$, $(d+1)$-bit guarded machine matched minimal DFA on all $2{,}047$ words of length $\le 10$ for $d = 2 \dots 5$ and $2{,}000$ random words of length $\le 60$ for $d = 6, 7$). Noncommutative Key bound verified on random 2-letter systems ($d = 5, k = 1, 2, 3$).
  - `V4`: Theorem 6 block rotation verified for $m = 2 \dots 8$: $\dim \mathrm{RM}(2, 2m) = 2m^2 + m + 1$, $\dim O_{\mathbb{F}_2}(A, B) = m$, $|Y| = 2^m$, max orbit size $= m$, exact cyclic-mask return verified.
  - `V5`: All $98$ primitive polynomials of degrees $d = 3 \dots 9$ verified for unique $\tau_B = d + 1$ at $(0, 1^{d-1})$ and exact $\dim_{\mathbb{F}_2} O_{\mathbb{F}_2}(T_B, x_1|_B)$ (cross-checked against full circulant rank for $d \le 7$). Surfaced and proved the even-weight parity upper bound $L_{\mathbb{F}_2}(x_1|_B) \le 2^{d-1} - 2$ ($d \ge 3$), saturated for all $6/6$ ($d = 6$) and $16/16$ ($d = 8$) primitive polynomials, and explained the $d = 4$ collapse to $L = 3$.
  - `V6`: Primitive cyclic Fibonacci words $w_n$ ($n = 3 \dots 11$, lengths $F_n = 2 \dots 89$) verified to have $|X/{\sim_B}| = F_n$ (forcing $\dim_K W = F_n$ for every nonzero $(U, P_B)$-invariant subspace) while return-word vocabulary has constant rank $2$ ($\{a, ab\}$) and derived word is conjugate to $w_{n-1}$.
- **Delivered records:**
  - `library/operators/schur-guarded-first-return.md`
  - `library/laws/module-rigidity-and-hankel-return-blowup.md`
  - `library/constructions/singer-transvection-first-return-code.md`
  - `research/construction-discovery/schur-guarded-return-hankel/findings.tsv`
  - `research/construction-discovery/schur-guarded-return-hankel/verify_envelopes.py`
  - `research/construction-discovery/schur-guarded-return-hankel/results.txt`
