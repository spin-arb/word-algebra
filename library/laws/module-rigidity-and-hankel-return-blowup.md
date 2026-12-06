---
id: module-rigidity-and-hankel-return-blowup
kind: law
notation: |
  - $(X, \{T_a\}_{a \in \Sigma})$: finite deterministic word-driven system (specialising to unary $(X, T)$ when $|\Sigma| = 1$); right action $x \cdot (wa) = T_a(x \cdot w)$.
  - $B \subseteq X$: section; $1_B \in \operatorname{Fun}(X, K)$; $P_B : f \mapsto 1_B f$; $U_a f = f \circ T_a$.
  - $x \sim_B y \iff \forall w \in \Sigma^*,\, 1_B(x \cdot w) = 1_B(y \cdot w)$; $Y = X / {\sim_B}$: $B$-itinerary quotient; $\mathcal{A}_K = K[U_w 1_B : w \in \Sigma^*]$.
  - $O_K(\{T_a\}, f) = \operatorname{span}_K\{U_w f : w \in \Sigma^*\}$: minimal linear observation space.
  - $\mathrm{RM}(k, d)$: Boolean polynomials of algebraic degree $\le k$ on $\mathbb{F}_2^d$, $\dim_{\mathbb{F}_2} \mathrm{RM}(k, d) = \sum_{i=0}^k \binom{d}{i}$.
  - $H(S)$: bi-infinite Fliess–Hankel matrix $H(S)_{u,v} = \langle S, uv \rangle$ of a formal power series $S \in K\langle\langle\Sigma\rangle\rangle$.
  - $L_B(x) = \{w \in \Sigma^* : x \cdot w \in B\}$ (all-hits language); $R_B(x) = L_B^+(x) \setminus L_B^+(x)\Sigma^+$ (first-return prefix code).
standing: independently-proved (L1–L6 proved in full below; finite witnesses and census verified computationally in V2–V6; not independently second-read)
statement: |
  Six interlocking structural laws resolving the guarded-selection obstruction for finite-rank observation spaces of dynamical word systems:
  - **L1 ($(U, P_B)$-Module Rigidity):** For finite bijective $\{T_a\}$ over any field $K$, a subspace $W \subseteq \operatorname{Fun}(X, K)$ is invariant under $\{U_a\}$ and $P_B$ iff $W$ is a $\{U_a\}$-invariant $\mathcal{A}_K$-submodule, decomposing over itinerary fibres $W = \bigoplus_{c \in Y} W_c$ with $\dim_K W = \sum_{\mathcal{O}} |\mathcal{O}| d_{\mathcal{O}}$. Bijectivity is necessary ($|X| = 4$ counterexample).
  - **L2 (Strict Separation of Induced-Only vs. Projection-Stable Envelopes):** $U_{T_B}$-invariance on $B$ does not require a small $(U, P_B)$-invariant ambient space (witnessed by the $d = 4$ primitive LFSR with $\dim O_{\mathbb{F}_2}(T_B, x_1|_B) = 3$ vs. $\ge 15$, and an explicit infinite Singer-tower family of dimension $d - 1$ vs. $\ge 2^{d-1}$ for all $d \ge 3$).
  - **L3 (Noncommutative Key Bound):** For any affine word action on $\mathbb{F}_2^d$ and codimension-$k$ affine section $B$, $\operatorname{rank}_{\mathbb{F}_2}(H(S_{L_B})) \le \dim_{\mathbb{F}_2} O_{\mathbb{F}_2}(\{A_a\}, 1_B) \le \sum_{i=0}^k \binom{d}{i}$.
  - **L4 (Exponential First-Return Prefix-Code Hankel Blowup):** For every $d \ge 2$, the Singer+transvection 2-letter linear system on $\mathbb{F}_2^d$ with hyperplane $B = \{x_0 = 0\}$ has exact $\operatorname{rank}_{\mathbb{F}_2}(H(S_{L_B})) = d$ yet exact $\operatorname{rank}_K(H(S_{R_B})) = 2^{d-1} + 1$ over every field $K$, while exact membership in $R_B$ costs only $d + 1$ state bits.
  - **L5 (Unary Max-Return Point-Indicator Obstruction & Parity Bound):** For every primitive LFSR of degree $d \ge 2$ on $\mathbb{F}_2^d$ with $B = \{x_0 = 0\}$, $\mathbf{1}_{B_{d+1}} = \delta_{(0, 1^{d-1})}$, forcing $\dim_K O_K(T_B, \mathbf{1}_{B_{d+1}}) = 2^{d-1} - 1$ over every field $K$, while for $d \ge 3$ the induced coordinate $x_1|_B$ has even weight $2^{d-2}$ so $\dim_{\mathbb{F}_2} O_{\mathbb{F}_2}(T_B, x_1|_B) \le 2^{d-1} - 2$ (saturated at $d = 6, 8$; collapsing to $3$ at $d = 4$).
  - **L6 (Linear-Space vs. Free-Monoid Category Separation & Orbit-Stratified Collapse):** Primitive cyclic Fibonacci words $w_n$ ($n \ge 3$, length $F_n$) force $\dim_K W = F_n$ for every nonzero $(U, P_B)$-invariant linear space over every field $K$, despite constant return-word vocabulary rank $2$; conversely, Theorem 6's block rotation has $|Y| = 2^m$ globally yet cyclic space $\dim O_{\mathbb{F}_2}(A, B) = m$ and every itinerary orbit $|\mathcal{O}| \mid m$.
hypotheses: |
  - L1 requires $X$ finite and each $T_a : X \to X$ bijective; $K$ is arbitrary.
  - L3 holds for arbitrary affine maps $A_a x + b_a$ on $\mathbb{F}_2^d$ (not necessarily invertible) and any $0 \le k \le d$.
  - L4 holds for every $d \ge 2$ and every field $K$.
  - L5 holds for every primitive polynomial of degree $d \ge 2$ over $\mathbb{F}_2$ (parity bound for $d \ge 3$).
  - L6 holds for every primitive cyclic word of length $N$ (in particular Fibonacci words $w_n$, $n \ge 3$) and every $m \ge 2$ for block rotation.
sources: |
  - E. L. Key, "An Analysis of the Structure and Complexity of Nonlinear Binary Sequence Generators", IEEE Trans. Inform. Theory IT-22 (1976), 732–736 (unary $\mathbb{F}_2$ polynomial-degree bound; verified bibliographic metadata).
  - M. P. Schützenberger, "On the definition of a family of automata", Information and Control 4 (1961), 245–270; M. Fliess, "Matrices de Hankel", J. Math. Pures Appl. (9) 53 (1974), 197–224; J. Berstel and C. Reutenauer, "Noncommutative Rational Series with Applications", Cambridge University Press, 2011 (Hankel rank = minimal linear representation dimension; verified bibliographic metadata).
  - W. Meier and O. Staffelbach, "The Self-Shrinking Generator", EUROCRYPT '94, LNCS 950 (1995), 205–214 (classical precedent for irregularly decimated LFSR sequences; verified bibliographic metadata).
  - Motivating synthesis & reviews: `lmmx/mibz2`, `compatible-cuts-and-equivariant-clocks-synthesis.md` (`8ada2f4dc89223be98aacb0b05ab420f84d4d685`, Theorem 6) and `compatible-cuts-and-equivariant-clocks-synthesis-reviews.md` (`e200bdcdd89e8db1b36cd63b4fc9e057143acb9b`).
  - Verification receipt: `research/construction-discovery/schur-guarded-return-hankel/verify_envelopes.py` (`V2`–`V6`) and `results.txt`.
dependencies:
  - library/operators/schur-guarded-first-return.md
  - library/constructions/singer-transvection-first-return-code.md
  - research/construction-discovery/schur-guarded-return-hankel/log.md
---

# Laws: $(U, P_B)$-Module Rigidity, Noncommutative Hankel Blowup, and Envelope Separations

## Summary of Laws and Standing

| Law | Core Statement | Standing | Verification |
|---|---|---|---|
| **L1** | $(\{U_a\}, P_B)$-invariant subspace $\iff$ $\{U_a\}$-invariant $\mathcal{A}_K$-submodule; $\dim_K W = \sum_{\mathcal{O}} |\mathcal{O}| d_{\mathcal{O}}$; bijectivity necessary ($|X| = 4$ counterexample) | `independently-proved` | `V2` (50 random bijective systems over $\mathbb{F}_2, \mathbb{F}_5$ + 4-point counterexample) |
| **L2** | $U_{T_B}$-invariance strictly weaker than $(U, P_B)$-invariance ($d = 4$ LFSR: $3$ vs. $\ge 15$; Singer tower: $d - 1$ vs. $\ge 2^{d-1}$ for all $d \ge 3$) | `independently-proved` | `V2` ($d = 3 \dots 8$), `V5` ($d = 4$) |
| **L3** | Noncommutative Key bound: $\operatorname{rank}_{\mathbb{F}_2}(H(S_{L_B})) \le \dim O_{\mathbb{F}_2}(\{A_a\}, 1_B) \le \sum_{i=0}^k \binom{d}{i}$ | `independently-proved` | `V3` ($d = 5, k = 1, 2, 3$ random 2-letter systems + Singer+transvection) |
| **L4** | Singer+transvection family ($d \ge 2$): $\operatorname{rank}_{\mathbb{F}_2}(H(S_{L_B})) = d$, $\operatorname{rank}_K(H(S_{R_B})) = 2^{d-1} + 1$ over every field $K$; guarded machine uses $d + 1$ bits | `independently-proved` | `V3` ($d = 2 \dots 7$, explicit $(2^{d-1}+1)\times(2^{d-1}+1)$ $\mathbb{Z}$-submatrix) |
| **L5** | Primitive LFSR ($d \ge 2$, $B = \{x_0 = 0\}$): $\mathbf{1}_{B_{d+1}} = \delta_{(0, 1^{d-1})}$ has $\dim_K O_K(T_B, \mathbf{1}_{B_{d+1}}) = 2^{d-1} - 1$; $\dim_{\mathbb{F}_2} O_{\mathbb{F}_2}(T_B, x_1|_B) \le 2^{d-1} - 2$ ($d \ge 3$) | `independently-proved` | `V5` (all $98$ primitive polynomials of degrees $d = 3 \dots 9$) |
| **L6** | Cyclic Fibonacci $w_n$ ($n \ge 3$): min nonzero $(U, P_B)$-dim $= F_n$ vs. return-word rank $2$; Theorem 6 block rotation: $\mathrm{RM}(2, 2m) = 2m^2 + m + 1$, $\dim O_{\mathbb{F}_2} = m$, $|Y| = 2^m$, max orbit $= m$ | `independently-proved` | `V4` ($m = 2 \dots 8$), `V6` ($n = 3 \dots 11$) |

---

## L1. $(U, P_B)$-Module Rigidity Theorem

**Theorem L1 (`independently-proved`).**
Let $X$ be a finite set, $\{T_a\}_{a \in \Sigma}$ a finite family of **bijections** $X \to X$, $B \subseteq X$, and $K$ any field. Let $Y := X / {\sim_B}$ be the itinerary quotient ($x \sim_B y \iff \forall w \in \Sigma^*,\, 1_B(x \cdot w) = 1_B(y \cdot w)$) with induced bijective actions $\bar{T}_a : Y \to Y$, and let $\mathcal{A}_K := K[U_w 1_B : w \in \Sigma^*] \subseteq \operatorname{Fun}(X, K)$. Then:

1. **Itinerary algebra:** $\mathcal{A}_K = \operatorname{Fun}(Y, K) = \bigoplus_{c \in Y} K \cdot e_c$, where $e_c = \mathbf{1}_c$ are the orthogonal primitive idempotents of the $\sim_B$-classes.
2. **Module rigidity:** A $K$-subspace $W \subseteq \operatorname{Fun}(X, K)$ is invariant under $\{U_a\}_{a \in \Sigma}$ and $P_B$ **if and only if** $W$ is a $\{U_a\}$-invariant $\mathcal{A}_K$-submodule of $\operatorname{Fun}(X, K)$.
3. **Canonical fibre decomposition & exact dimension formula:** Every $(\{U_a\}, P_B)$-invariant subspace decomposes uniquely as
   $$W = \bigoplus_{c \in Y} W_c, \qquad W_c := e_c \cdot W \subseteq \operatorname{Fun}(c, K),$$
   with $U_a(W_{\bar{T}_a(c)}) = W_c$ for all $c \in Y$ and $a \in \Sigma$. Consequently, $d_{\mathcal{O}} := \dim_K W_c$ is constant along every orbit $\mathcal{O} \in Y / \langle \bar{T}_a \rangle$, and
   $$\dim_K W = \sum_{\mathcal{O} \in Y / \langle \bar{T}_a \rangle} |\mathcal{O}| \cdot d_{\mathcal{O}}, \qquad 0 \le d_{\mathcal{O}} \le |c| \ (c \in \mathcal{O}).$$
   In particular, any $(\{U_a\}, P_B)$-invariant subspace containing a function nonzero on an itinerary orbit $\mathcal{O}$ has $\dim_K W \ge |\mathcal{O}|$ over every field $K$.

*Proof.*
(1) Every $U_w 1_B$ is constant on each $\sim_B$-class, so $\mathcal{A}_K \subseteq \operatorname{Fun}(Y, K)$. Conversely, for any $c \in Y$ and every $c' \in Y \setminus \{c\}$, there exists $w_{c,c'} \in \Sigma^*$ such that $(U_{w_{c,c'}} 1_B)|_c \neq (U_{w_{c,c'}} 1_B)|_{c'}$; define $g_{c,c'} := U_{w_{c,c'}} 1_B$ if $(U_{w_{c,c'}} 1_B)|_c = 1$, and $g_{c,c'} := 1 - U_{w_{c,c'}} 1_B$ otherwise. Then $g_{c,c'} \in \mathcal{A}_K$ takes value $1$ on $c$ and $0$ on $c'$, so $\prod_{c' \neq c} g_{c,c'} = e_c \in \mathcal{A}_K$. Thus $\mathcal{A}_K = \operatorname{span}_K\{e_c : c \in Y\} = \operatorname{Fun}(Y, K)$.

(2) ($\Leftarrow$) Immediate since $1_B \in \mathcal{A}_K$. ($\Rightarrow$) Because $X$ is finite and each $T_a$ is a bijection, each $U_a$ has finite order $N_a \ge 1$ in $\mathrm{GL}(\operatorname{Fun}(X, K))$, so $U_a^{-1} = U_a^{N_a - 1}$ preserves $W$. Hence for every word $w = a_1 \cdots a_r \in \Sigma^*$, $U_w^{-1} = U_{a_r}^{-1} \cdots U_{a_1}^{-1}$ preserves $W$. Since each $U_a$ is a $K$-algebra automorphism of $\operatorname{Fun}(X, K)$, so is $U_w$, and therefore for every $f \in W$:
$$(U_w 1_B) \cdot f = (U_w 1_B) \cdot (U_w U_w^{-1} f) = U_w \bigl(1_B \cdot (U_w^{-1} f)\bigr) = (U_w P_B U_w^{-1})(f) \in W.$$
Because $\{U_w 1_B : w \in \Sigma^*\}$ generates $\mathcal{A}_K$ as a unital $K$-algebra, $W$ is an $\mathcal{A}_K$-submodule.

(3) Since $1 = \sum_{c \in Y} e_c$ is a complete system of orthogonal idempotents in $\mathcal{A}_K$, any $\mathcal{A}_K$-submodule splits as $W = \bigoplus_{c \in Y} e_c W$. For any $x \in X$, $(U_a e_{\bar{T}_a(c)})(x) = e_{\bar{T}_a(c)}(T_a(x)) = \mathbf{1}_{x \in c} = e_c(x)$, so $U_a(e_{\bar{T}_a(c)} f) = e_c (U_a f)$. As $U_a$ is bijective on $W$, $U_a(W_{\bar{T}_a(c)}) = W_c$, making $\dim_K W_c$ invariant along every $\langle \bar{T}_a \rangle$-orbit $\mathcal{O} \subseteq Y$. Summing $\dim_K W_c$ over $c \in Y$ yields $\dim_K W = \sum_{\mathcal{O}} |\mathcal{O}| d_{\mathcal{O}}$. $\square$

**Sharpness of bijectivity (4-point counterexample; `independently-proved`, verified in `V2`):**
Take $X = \{0, 1, 2, 3\}$, non-bijective $T : (0, 1, 2, 3) \mapsto (0, 0, 0, 1)$, $B = \{0\}$, and $W = \operatorname{span}_K\{\delta_2 + \delta_3\}$ ($\dim_K W = 1$).
- Because $2, 3 \notin B$ and $2, 3 \notin \operatorname{im}(T) = \{0, 1\}$, we have $P_B(\delta_2 + \delta_3) = 0 \in W$ and $U(\delta_2 + \delta_3) = 0 \in W$, so $W$ is $(U, P_B)$-invariant.
- Yet $U 1_B = \delta_0 + \delta_1 + \delta_2$, so $(U 1_B) \cdot (\delta_2 + \delta_3) = \delta_2 \notin W$.
Thus $W$ is **not** an $\mathcal{A}_K$-submodule, proving bijectivity cannot be omitted from Theorem L1.

---

## L2. Strict Separation Between $U_{T_B}$-Invariance and $(U, P_B)$-Invariance

By Corollary O3 of [`schur-guarded-first-return.md`](../operators/schur-guarded-first-return.md), $(\{U_a\}, P_B)$-invariance is **sufficient** for $W_B = P_B W$ to be $U_{T_B}$-invariant. It is **not necessary**, and the dimension gap can be exponential:

**Theorem L2 (Singer-tower separation; `independently-proved`, verified in `V2` for $d = 3 \dots 8$).**
For every $d \ge 3$, let $B = \mathbb{F}_2^{d-1}$, let $S \in \mathrm{GL}_{d-1}(\mathbb{F}_2)$ be a primitive Singer cycle of period $2^{d-1} - 1$ on $B \setminus \{0\}$, pick any $y_0 \in B \setminus \{0\}$, and form the labelled tower $(X, T)$ over $(B, S)$ with roof $\tau(y_0) = 2$ and $\tau(y) = 1$ for $y \neq y_0$ (so $|X| = 2^{d-1} + 1$, adding one state $y_0' \notin B$ with $T(y_0) = y_0'$ and $T(y_0') = S(y_0)$). Then:
1. $T_B = S$ is linear on $B$, so $V := (\mathbb{F}_2^{d-1})^* \subset \operatorname{Fun}(B, \mathbb{F}_2)$ is a **$U_{T_B}$-invariant subspace of dimension $d - 1$**.
2. On $X$, the orbit of $B \setminus \{0\}$ is a single cycle of length $2^{d-1}$ whose $B$-itinerary has a unique $0$ (at $y_0'$) and $2^{d-1} - 1$ ones. All $2^{d-1}$ states on this cycle therefore lie in distinct $\sim_B$-classes, forming a single itinerary orbit $\mathcal{O}$ of size $2^{d-1}$.
3. By Theorem L1, **every** $(U, P_B)$-invariant subspace $W \subseteq \operatorname{Fun}(X, K)$ meeting $B \setminus \{0\}$ satisfies $\dim_K W \ge 2^{d-1}$ over every field $K$.

*Additional natural linear witness ($d = 4$, verified in `V5`):* For the primitive LFSR $Z^4 + Z + 1$ on $\mathbb{F}_2^4$ with $B = \{x_0 = 0\}$, the itinerary orbit of $\mathbb{F}_2^4 \setminus \{0\}$ has size $15$ (so any nonzero $(U, P_B)$-invariant subspace on $\mathbb{F}_2^4 \setminus \{0\}$ has $\dim_K W \ge 15$, restricting to $\dim \ge 7$ on $B \setminus \{0\}$), yet the single linear functional $x_1|_B$ generates a **$3$-dimensional** $U_{T_B}$-invariant subspace on $B \setminus \{0\}$ (explained structurally in L5 below).

---

## L3. Noncommutative Polynomial Lifting (Noncommutative Key Bound)

**Theorem L3 (`independently-proved`, verified in `V3`).**
Let $\Sigma$ be a finite alphabet, $\{A_a x + b_a\}_{a \in \Sigma}$ any family of affine maps on $\mathbb{F}_2^d$, $B = \{\ell_1(x) = \dots = \ell_k(x) = 0\} \subseteq \mathbb{F}_2^d$ a codimension-$k$ affine section ($0 \le k \le d$), and $x_{\mathrm{init}} \in \mathbb{F}_2^d$. Let $S_{L_B} = \sum_{w \in L_B(x_{\mathrm{init}})} w \in \mathbb{F}_2\langle\langle \Sigma \rangle\rangle$ be the characteristic series of the all-hits language $L_B(x_{\mathrm{init}}) = \{w \in \Sigma^* : x_{\mathrm{init}} \cdot w \in B\}$. Then:
$$\operatorname{rank}_{\mathbb{F}_2}\bigl(H(S_{L_B})\bigr) \le \dim_{\mathbb{F}_2} O_{\mathbb{F}_2}(\{A_a, b_a\}, 1_B) \le \dim_{\mathbb{F}_2} \mathrm{RM}(k, d) = \sum_{i=0}^{k} \binom{d}{i}.$$

*Proof.* Over $\mathbb{F}_2$, $1_B(x) = \prod_{j=1}^k (1 + \ell_j(x))$ is a Boolean polynomial of degree at most $k$, hence lies in $\mathrm{RM}(k, d)$. Substituting an affine transformation $x \mapsto A_a x + b_a$ into any monomial of degree $\le k$ produces a polynomial of degree $\le k$ (modulo $x_i^2 - x_i$, which only reduces degree), so every $U_a$ preserves $\mathrm{RM}(k, d)$. Hence $O_{\mathbb{F}_2}(\{A_a, b_a\}, 1_B) = \operatorname{span}_{\mathbb{F}_2}\{U_w 1_B : w \in \Sigma^*\} \subseteq \mathrm{RM}(k, d)$. Define the $\mathbb{F}_2$-linear map $\Psi : O_{\mathbb{F}_2} \to \mathbb{F}_2\langle\langle \Sigma \rangle\rangle$ by $\Psi(f) := \sum_{u \in \Sigma^*} f(x_{\mathrm{init}} \cdot u)\, u$. For every $v \in \Sigma^*$, the $v$-th column of the Hankel matrix $H(S_{L_B})$ is the series $u \mapsto \mathbf{1}_{x_{\mathrm{init}} \cdot uv \in B} = (U_v 1_B)(x_{\mathrm{init}} \cdot u)$, which is $\Psi(U_v 1_B)$. Therefore the column space of $H(S_{L_B})$ is contained in $\Psi(O_{\mathbb{F}_2})$, giving $\operatorname{rank}_{\mathbb{F}_2}(H(S_{L_B})) \le \dim_{\mathbb{F}_2} O_{\mathbb{F}_2} \le \dim_{\mathbb{F}_2} \mathrm{RM}(k, d) = \sum_{i=0}^k \binom{d}{i}$. $\square$

*Boundary cases:* $k = 0$ ($B = \mathbb{F}_2^d$) gives rank $1 = \binom{d}{0}$; $B = \emptyset$ gives rank $0$; $k = d$ with $B = \{0\}$ and linear $A_a \in \mathrm{GL}_d(\mathbb{F}_2)$ gives $U_a 1_{\{0\}} = 1_{\{0\}}$, rank $1 \ll 2^d$. In the unary case ($|\Sigma| = 1$), Theorem L3 recovers Key's bound (1976) for linear complexity of degree-$k$ filtered LFSRs.

---

## L4. Exponential First-Return Prefix-Code Hankel Blowup

While all-hits languages $L_B$ of linear systems stay within polynomial $\mathbb{F}_2$-Hankel rank by Theorem L3, passing to the **first-return prefix code** $R_B = L_B^+ \setminus L_B^+ \Sigma^+$ (the noncommutative counterpart of guarded first-return selection) causes an **exponential blowup in Hankel rank over every field $K$**, even for a single hyperplane ($k = 1$):

**Theorem L4 (`independently-proved`, verified in `V3` for $d = 2 \dots 7$; full construction in [`singer-transvection-first-return-code.md`](../constructions/singer-transvection-first-return-code.md)).**
For every $d \ge 2$, the 2-letter invertible linear word system on $X = \mathbb{F}_2^d = \mathbb{F}_2 \times \mathbb{F}_2^{d-1}$ given by
$$A_0(x_0, y) = (x_0,\, S y), \qquad A_1(x_0, y) = (x_0 + y_1,\, y)$$
(with $S \in \mathrm{GL}_{d-1}(\mathbb{F}_2)$ a primitive Singer cycle of period $M = 2^{d-1} - 1$), hyperplane section $B = \{x_0 = 0\}$, and initial state $x_{\mathrm{init}} = (0, e_1) \in B$, satisfies:
1. **Linear all-hits $\mathbb{F}_2$-Hankel rank:** $\operatorname{rank}_{\mathbb{F}_2}\bigl(H(S_{L_B})\bigr) = d$.
2. **Exponential first-return $K$-Hankel rank over every field $K$:**
   $$\operatorname{rank}_K\bigl(H(S_{R_B})\bigr) = 2^{d-1} + 1 \qquad \text{for EVERY field } K.$$
3. **Exponential dimension-vs-cost separation:** Exact membership testing $w \in R_B$ (and computing the return state $x_{\mathrm{init}} \cdot w$) requires only **$d + 1$ bits of state** ($d$ linear state bits plus a 1-bit premature-hit trap flag, or $2$ status bits for streaming accept/dead), whereas any $K$-weighted finite automaton recognising $S_{R_B}$ requires at least $2^{d-1} + 1$ dimensions.

*Proof sketch (full constructive proof with explicit witness words $w(y^*)$ in [`singer-transvection-first-return-code.md`](../constructions/singer-transvection-first-return-code.md)):*
1. $O_{\mathbb{F}_2}(\{A_0, A_1\}, 1_B) = \operatorname{span}_{\mathbb{F}_2}\{1 + x_0\} \oplus (\mathbb{F}_2^{d-1})^*$ has dimension $d$, and evaluation on the reachable set $\mathbb{F}_2 \times (\mathbb{F}_2^{d-1} \setminus \{0\})$ is injective on this space, giving exact $\mathbb{F}_2$-Hankel rank $d$.
2. The minimal DFA for $R_B$ has $M + 3$ reachable states (`START`, `ACCEPT`, `DEAD`, and $(1, y)$ for $y \in \mathbb{F}_2^{d-1} \setminus \{0\}$), of which `DEAD` has zero residual series, giving $\operatorname{rank}_K(H(S_{R_B})) \le M + 2 = 2^{d-1} + 1$. For the matching lower bound, take the $M + 2$ prefixes $\{0, \varepsilon\} \cup \{1\,0^t : 0 \le t < M\}$ and the $M + 2$ suffixes $\{\varepsilon, 0\} \cup \{w(y^{(s)}) : 0 \le s < M\}$, where $y^{(s)} = S^s e_1$ and $w(y^*)$ selects a basis $(\varphi_1, \dots, \varphi_{d-1})$ of $(\mathbb{F}_2^{d-1})^*$ vanishing on $y^*$ except at $\varphi_{d-1}(y^*) = 1$ via strictly increasing powers of $S^\top$. Because $A_1(1, y') = (1, y')$ whenever $y'_1 = 0$, the suffix $w(y^*)$ stays in $\bar{B}$ and hits $B$ on its final `1` from $(1, y)$ if and only if $y = y^*$. The resulting $(M + 2) \times (M + 2)$ Hankel submatrix is
   $$H_{M+2} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & \mathbf{r}^\top \\ 0 & 0 & I_M \end{pmatrix}, \qquad \det(H_{M+2}) = 1 \in \mathbb{Z},$$
   hence nonsingular over every field $K$. $\square$

*Contrast with unary ($|\Sigma| = 1$):* For a single map $T$, $R_B(x)$ is a singleton $\{a^{\tau_B(x)}\}$ of Hankel rank $\tau_B(x) + 1 \le \dim O_K(T, B) + 1$ (polynomial). Guarded-selection blowup in unary systems appears instead when **iterating** $T_B$ (Theorem L5 below) or asking for a $(U, P_B)$-invariant subspace (Theorem L1).

---

## L5. Unary Max-Return Point-Indicator Obstruction and Parity Bound for Primitive LFSRs

**Theorem L5 (`independently-proved`, exhaustively verified in `V5` across all $98$ primitive polynomials of degrees $d = 3 \dots 9$).**
Let $A \in \mathrm{GL}_d(\mathbb{F}_2)$ ($d \ge 2$) be the companion matrix of a primitive polynomial $p(Z) = Z^d + \sum_{i=0}^{d-1} c_i Z^i \in \mathbb{F}_2[Z]$, with hyperplane section $B = \{x_0 = 0\} \cong \mathbb{F}_2^{d-1}$ and first-return map $T_B : B \to B$. Set $M := 2^{d-1} - 1$. Then:

1. **Unique maximum-return point:** $T_B$ fixes $0$ and acts as a single cycle of length $M$ on $B \setminus \{0\}$. The maximum return time is $\tau_B = d + 1$, attained at the **unique** point $x^* = (0, 1, 1, \dots, 1) \in B \setminus \{0\}$.
2. **Exact exponential induced rank of the max-return guard:** On $B \setminus \{0\}$, $\mathbf{1}_{B_{d+1}} = \delta_{x^*}$, and therefore for **every field $K$**,
   $$\dim_K O_K(T_B, \mathbf{1}_{B_{d+1}}) = 2^{d-1} - 1,$$
   whereas the ambient observation space $O_{\mathbb{F}_2}(A, B) = \operatorname{span}\{1, x_0, \dots, x_{d-1}\}$ has dimension $d + 1$.
3. **Even-weight parity upper bound for induced linear coordinates ($d \ge 3$):** For $d \ge 3$, the induced coordinate sequence $u_m := x_1(T_B^m x)$ ($x \in B \setminus \{0\}$) has period dividing $M$ and exact Hamming weight $2^{d-2} \equiv 0 \pmod 2$ per length-$M$ cycle, hence $(Z - 1) \mid \gcd(Z^M - 1, \sum_{k=0}^{M-1} u_k Z^k)$ over $\mathbb{F}_2$, forcing
   $$\dim_{\mathbb{F}_2} O_{\mathbb{F}_2}(T_B, x_1|_B) \le 2^{d-1} - 2.$$

*Proof.*
(1) Since $p$ is irreducible of degree $d \ge 2$ over $\mathbb{F}_2$, $p(0) = c_0 = 1$ and $p(1) = 1 + \sum_{i=0}^{d-1} c_i = 1$, hence $\sum_{i=1}^{d-1} c_i = 1 \in \mathbb{F}_2$. On the single nonzero cycle of length $2^d - 1$, every nonzero $d$-tuple occurs once; in particular $B \setminus \{0\}$ has size $M = 2^{d-1} - 1$ and $T_B$ is a single $M$-cycle on it. Starting at $x^* = (0, 1, \dots, 1)$ gives $s_0 = 0$, $s_1 = \dots = s_{d-1} = 1$, then $s_d = c_0 \cdot 0 + \sum_{i=1}^{d-1} c_i \cdot 1 = 1$, and then $s_{d+1} = c_0 \cdot 1 + \sum_{i=1}^{d-1} c_i \cdot 1 = 1 + 1 = 0$, so $\tau_B(x^*) = d + 1$. Conversely, any $x \in B$ with $\tau_B(x) \ge d + 1$ satisfies $s_1 = \dots = s_d = 1$ (uniquely occurring once in the $m$-sequence); since $s_d = c_0 s_0 + \sum_{i=1}^{d-1} c_i \cdot 1 = s_0 + 1 = 1$, this forces $s_0 = 0$ and $x = x^*$.

(2) Since $T_B$ is a single $M$-cycle on $B \setminus \{0\}$ and $\mathbf{1}_{B_{d+1}}(0) = 0$, the $M$ translates $(U_{T_B})^k \delta_{x^*} = \delta_{T_B^{-k} x^*}$ ($0 \le k < M$) are the $M$ distinct point indicators on $B \setminus \{0\}$, which are linearly independent over every field $K$.

(3) On $B \setminus \{0\} = \{0\} \times (\mathbb{F}_2^{d-1} \setminus \{0\})$, exactly $2^{d-2}$ states have $x_1 = 1$. For $d \ge 3$, $2^{d-2}$ is even, so $U(1) = \sum_{k=0}^{M-1} u_k = 0 \in \mathbb{F}_2$. Thus $(Z - 1) \mid U(Z)$ and $(Z - 1) \mid (Z^M - 1)$, so the minimal annihilating polynomial $(Z^M - 1) / \gcd(Z^M - 1, U(Z))$ has degree at most $M - 1 = 2^{d-1} - 2$. $\square$

*Exhaustive census (`V5`, all $98$ primitive polynomials of degrees $d = 3 \dots 9$, `computational-evidence`):*
- $d = 3$ ($M = 3$, 2 polys): $L_{\mathbb{F}_2}(x_1|_B) = 2 = M - 1$.
- $d = 4$ ($M = 7$, 2 polys): $L_{\mathbb{F}_2}(x_1|_B) = 3$ (accidental low-degree collapse: the two degree-4 $m$-sequences yield `0010111` and its reversal `0011101`, which are themselves degree-3 $m$-sequences).
- $d = 5$ ($M = 15$, 6 polys): $L_{\mathbb{F}_2}(x_1|_B) \in \{12, 14\}$.
- $d = 6$ ($M = 31$, 6 polys): $L_{\mathbb{F}_2}(x_1|_B) = 30 = M - 1$ for all $6/6$ polynomials.
- $d = 7$ ($M = 63$, 18 polys): $L_{\mathbb{F}_2}(x_1|_B) \in \{56, 57, 59, 60, 62\}$.
- $d = 8$ ($M = 127$, 16 polys): $L_{\mathbb{F}_2}(x_1|_B) = 126 = M - 1$ for all $16/16$ polynomials.
- $d = 9$ ($M = 255$, 48 polys): $L_{\mathbb{F}_2}(x_1|_B) \in \{246, 250, 252, 254\}$.

---

## L6. Category Separation (Linear Spaces vs. Return Morphisms) and Orbit-Stratified Collapse

**Theorem L6a (Linear $(U, P_B)$-rigidity on primitive cyclic words; `independently-proved`, verified in `V6` for Fibonacci $n = 3 \dots 11$).**
Let $w \in \Sigma^N$ be any primitive cyclic word of length $N$, with shift $T(i) = i + 1 \bmod N$ on $X = \mathbb{Z}/N\mathbb{Z}$ and section $B = \{i : w_i = a\}$ for a letter $a$ whose indicator $1_B$ is primitive of period $N$ (in particular, every binary primitive word, including all standard Fibonacci words $w_n$ of length $F_n$, $n \ge 3$). Then all $N$ states of $X$ have distinct $B$-itineraries, so by Theorem L1:
$$\dim_K W = N \qquad \text{for EVERY nonzero } (U, P_B)\text{-invariant subspace } W \subseteq \operatorname{Fun}(X, K) \text{ over EVERY field } K.$$

*Structural consequence for the "stable envelope" proposal:* For Fibonacci words $w_n$ ($n \ge 4$, length $F_n$), return-word induction to $B = \{i : w_i = a\}$ has return-word vocabulary $\mathcal{R}_a = \{a, ab\}$ of constant rank $2$ and derived word conjugate to $w_{n-1}$, yet its linear $(U, P_B)$-envelope has maximal dimension $F_n$ over every field $K$. Thus linear function-space envelopes ($\mathrm{RM}(k, d)$, $O_K$, $(U, P_B)$-submodules) and free-monoid return-word morphisms ($\mathcal{R}_w^* \to \Sigma^*$) are genuinely distinct algebraic mechanisms that cannot be unified inside a single $(U, P_B)$-invariant linear-space definition.

**Theorem L6b (Orbit-stratified collapse on Theorem 6's block rotation; `independently-proved`, verified in `V4` for $m = 2 \dots 8$).**
For $X = (\mathbb{F}_2^2)^m$ ($d = 2m$, $m \ge 2$), block rotation $A(v_0, \dots, v_{m-1}) = (v_1, \dots, v_{m-1}, v_0)$, and codimension-$2$ section $B = \{v_0 = 0\}$:
1. Minimal affine-partition lower bound (source-stated, mibz2 Theorem 6): $\ge \lceil (3/2)^{m-1} \rceil$.
2. Ambient Reed–Muller lift $\mathrm{RM}(2, 2m)$: $\dim_{\mathbb{F}_2} \mathrm{RM}(2, 2m) = 2m^2 + m + 1$.
3. Minimal linear observation space $O_{\mathbb{F}_2}(A, B) = \operatorname{span}_{\mathbb{F}_2}\{1_{v_j = 0} : 0 \le j < m\}$: exact dimension **$m$** (proved by evaluating on the $m$ states having $v_j = 0$ and $v_i = 1$ for $i \neq j$, yielding $I_m$). Its cyclic evaluation map $\Phi(v) = (1_{v_0=0}, \dots, 1_{v_{m-1}=0})$ is literally the $m$-bit zero-mask of mibz2 §6, and $A^*$ acts as the cyclic shift $C(Z^m - 1)$.
4. Itinerary quotient $Y = X / {\sim_B} \cong \{0, 1\}^m$ has global size $|Y| = 2^m$ (exponential), **yet every $\bar{A}$-orbit $\mathcal{O} \subseteq Y$ has size $|\mathcal{O}| \mid m$ ($\le m$)**. Thus Theorem L1 permits an exact **orbit-local $(U, P_B)$-envelope of dimension $|\mathcal{O}| \le m$** on each cyclic mask class, explaining why exact return timing and destination cost $O(m)$ bits (or $O(1)$ word-parallel bit operations) despite both the exponential affine-piece bound and the quadratic $\mathrm{RM}(2, 2m)$ dimension.

---

## Comparative Dimension vs. Cost Table

| System | Ambient State | Key Lift $\mathrm{RM}(k, d)$ | Min Linear Obs. $O_{\mathbb{F}_2}$ | Global $(U, P_B)$-Env. | Induced / First-Return Linear Rank | Actual Exact Return Cost |
|---|---:|---:|---:|---:|---:|---|
| Block rotation $(\mathbb{F}_2^2)^m$, $B=\{v_0=0\}$ | $2m$ bits | $2m^2+m+1$ | $m$ | $2^m$ (orbit-local $\le m$) | orbit-local $\le m$ | $O(m)$ bit ops / $O(1)$ word-parallel |
| Singer+transvection $(\mathbb{F}_2^d, \{A_0, A_1\})$, $B=\{x_0=0\}$ | $d$ bits | $d + 1$ | $d$ ($L_B$) | $2^d - 2$ (on reach) | $2^{d-1} + 1$ ($R_B$, every $K$) | $d + 1$ state bits, $O(|w|)$ linear steps |
| Primitive LFSR $\mathbb{F}_2^d$, $B=\{x_0=0\}$ | $d$ bits | $d + 1$ | $d + 1$ | $2^d - 1$ (on $X\setminus\{0\}$) | $2^{d-1} - 1$ ($\mathbf{1}_{B_{d+1}}$, every $K$) | $d$ bits, $\le d + 1$ linear steps |
| Singer tower over $\mathbb{F}_2^{d-1}$ ($\tau \in \{1, 2\}$) | $d$ bits | n/a | $2^{d-1}$ | $2^{d-1}$ (on orbit) | $d - 1$ ($U_{T_B}$ on $(\mathbb{F}_2^{d-1})^*$) | $d - 1$ bits, 1 linear step ($T_B = S$) |
| Cyclic Fibonacci word $w_n$, $B = \{w_i = a\}$ | $\lceil \log_2 F_n \rceil$ bits | n/a | $F_n$ | $F_n$ (every $K$) | Return-word vocab rank $2$ (free monoid) | $O(1)$ return-word coding ($a, ab$) |

## Open Questions

1. **Exact characterization of $L_{\mathbb{F}_2}(x_1|_B)$ for composite $M = 2^{d-1} - 1$:** For Mersenne-prime $M$ ($d = 6, 8$), all primitive polynomials saturate $L_{\mathbb{F}_2}(x_1|_B) = M - 1$; whether this holds for all Mersenne-prime $M = 2^{d-1} - 1$ ($d \ge 6$) is open.
2. **Minimum alphabet / matrix rank for first-return prefix-code blowup over general fields $K$:** Theorem L4 uses $2$ invertible matrices in $\mathrm{GL}_d(\mathbb{F}_2)$ and achieves $d \to 2^{d-1} + 1$ over every $K$; determining the maximum possible ratio $\operatorname{rank}_K(H(S_{R_B})) / \operatorname{rank}_K(H(S_{L_B}))$ over $\mathbb{F}_q$ or $\mathbb{Q}$ (where $S_{L_B}$ itself has linear rank $r$) remains open.
