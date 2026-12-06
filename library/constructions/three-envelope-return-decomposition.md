```toml
id = "three-envelope-return-decomposition"
kind = "construction"
notation = "(X, T, lambda, B) -> (E_time, E_dest, E_emit); Phi_B(x) = (1_B(T^0 x), ..., 1_B(T^{r-1} x))"
standing = "independently-proved"
statement = "First-return induction on a dynamical word system (X, T, lambda: X -> Sigma) with section B separates into three algebraically independent envelopes — timing O_K(T, 1_B), destination T_B, and return-word emission w_B — together with an exact Krylov companion return operator on Phi_B(x) in K^r. Explicit constructive families witness every major separation: (1) small timing rank and O(1) bit-parallel destination with exponential emission vocabulary |V_B| = (3^m - 1)/2 and exponential ambient RM(2, 2m) lift vs minimal r = m (block rotation on (F_2^2)^m), (2) small timing rank d+1 with maximal-degree nonlinear destination d-2 (primitive binary LFSR hyperplane), (3) constant timing rank h with arbitrary destination and emission (skew-product tower), and (4) minimal emission vocabulary |V_B| = 2 and 2-run derived BWT with full-length timing rank r_Q = F_n (cyclic Fibonacci words). Ambient lift dimension, minimal cyclic rank, and per-step computational cost are strictly separated."
hypotheses = ["(X, T) is a finite invertible dynamical system with emission map lambda: X -> Sigma and nonempty section B subseteq X", "K is a field for linear observation spaces"]
sources = [
  "lmmx/mibz2 docs/journal/2026-12-05-algebra-of-computational-structures/compatible-cuts-and-equivariant-clocks-synthesis-reviews.md (clock separation, Theorem 6 block rotation, mask kernel, derived-BWT / dendric return-word discussion; external reference)",
  "lmmx/mibz2 docs/journal/2026-12-05-algebra-of-computational-structures/compatible-cuts-and-equivariant-clocks-synthesis.md, section 6 (Theorem 6 affine lower bound ceil((3/2)^{m-1}) and zero-mask erosion formula; external reference)",
  "M. Lothaire, Algebraic Combinatorics on Words, Cambridge University Press, 2002 (Sturmian / Fibonacci words and return-word background; registry id acow, chapter 2; exact page locator for cyclic return words not locally checked)",
  "Exact Krylov return construction, block-rotation cyclic observation rank and emission vocabulary formulas, and four-way separation witnesses below are independently proved here"
]
dependencies = ["field-dependent-polynomial-lifts", "guarded-first-return-pullback"]
evidence = [
  "research/algebra-and-congruences/guarded-return-observation-envelopes/verify_all.py",
  "research/algebra-and-congruences/guarded-return-observation-envelopes/results.txt",
  "research/algebra-and-congruences/guarded-return-observation-envelopes/log.md"
]
```

# Three-envelope return decomposition, Krylov return operation, and dimension vs. cost

A finite **dynamical word system** $(X, T, \lambda, B)$ consists of a finite set $X$, a bijection $T \in \operatorname{Sym}(X)$, an emission map $\lambda : X \to \Sigma$ to a finite alphabet $\Sigma$, and a nonempty section $B \subseteq X$. First-return induction on $B$ produces three distinct maps:
1. **Timing**: $\tau_B : B \to \mathbb{Z}_{\ge 1}$, $\tau_B(x) = \min\{t \ge 1 : T^t x \in B\}$, controlled by the cyclic Koopman space $E_{\mathrm{time}} := O_{\mathbb{K}}(T, 1_B)$ of rank $r_{\mathrm{time}} := r_{\mathbb{K}}(T, 1_B)$.
2. **Destination**: $T_B : B \to B$, $T_B(x) = T^{\tau_B(x)}(x)$, governed by the guarded pullback $U_{T_B}$ (for linear systems on $\mathbb{F}_2^d$, measured by algebraic degree $\deg_B(T_B)$ or induced observation rank).
3. **Emission**: $w_B : B \to \Sigma^+$, $w_B(x) = \lambda(x)\lambda(Tx)\cdots \lambda(T^{\tau_B(x)-1}x)$, with return-word vocabulary $V_B := \{w_B(x) : x \in B\}$.

## 1. Exact Krylov companion return operator

Given any field $\mathbb{K}$ and minimal annihilating polynomial $m_{T, 1_B}(z) = z^r + \sum_{j=0}^{r-1} c_j z^j \in \mathbb{K}[z]$ ($r = r_{\mathbb{K}}(T, 1_B)$, $c_0 \neq 0$), define the **Krylov observation map**
$$
\Phi_B : X \longrightarrow \mathbb{K}^r, \qquad \Phi_B(x) := \bigl(1_B(x),\ 1_B(Tx),\ \dots,\ 1_B(T^{r-1}x)\bigr),
$$
and let $C_m \in \operatorname{GL}_r(\mathbb{K})$ be the shift companion matrix of $m_{T, 1_B}$:
$$
C_m(u_0, u_1, \dots, u_{r-1}) = \left(u_1, \dots, u_{r-1},\ -\sum_{j=0}^{r-1} c_j u_j\right).
$$

**Proposition 1 (Exact Krylov timing and guarded companion update).**
1. $\Phi_B$ is an equivariant factor map $(X, T) \to (\mathbb{K}^r, C_m)$: $\Phi_B(Tx) = C_m \Phi_B(x)$ for all $x \in X$.
2. For every $x \in B$ (so $\Phi_B(x)_0 = 1$), the exact first-return time is read directly from $\Phi_B(x)$ with no matrix steps:
   $$
   \tau_B(x) = \begin{cases}
   \min\{1 \le t \le r - 1 : \Phi_B(x)_t = 1\} & \text{if some } \Phi_B(x)_t = 1\ (1 \le t \le r - 1), \\
   r & \text{if } \Phi_B(x)_1 = \dots = \Phi_B(x)_{r-1} = 0.
   \end{cases}
   $$
3. The Krylov state at the return point is $\Phi_B(T_B x) = C_m^{\tau_B(x)} \Phi_B(x)$.
4. **Reconstruction boundary:** $\Phi_B(x)$ determines the entire future sequence of return times $(\tau_B(T_B^n x))_{n \ge 0}$, but determines the destination $T_B(x)$ or emitted word $w_B(x)$ **only** on the itinerary quotient $B / {\sim_B}$; any fibre of $\Phi_B|_B$ of size $> 1$ is forgotten.

*Proof.*
(1) holds because $(1_B(T^{t+r} x)) + \sum_{j=0}^{r-1} c_j 1_B(T^{t+j} x) = 0$. (2) follows immediately from `field-dependent-polynomial-lifts` Proposition 1: if $\Phi_B(x)_1 = \dots = \Phi_B(x)_{r-1} = 0$ while $\Phi_B(x)_0 = 1$, then $1_B(T^r x) = -c_0 \neq 0$, hence $1_B(T^r x) = 1$ and $\tau_B(x) = r$. (3) follows by iterating (1) $\tau_B(x)$ times. For (4), $\Phi_B(x) = \Phi_B(y)$ iff $1_B(T^t x) = 1_B(T^t y)$ for all $t \ge 0$, i.e. $x \sim_B y$. $\square$

*Operational reading.* Advancing $\Phi_B(x) \mapsto C_m^{\tau_B(x)} \Phi_B(x)$ requires $\tau_B(x)$ companion shifts, each costing $O(\operatorname{wt}(m_{T, 1_B}))$ field operations (where $\operatorname{wt}(m)$ is the number of nonzero coefficients of $m_{T, 1_B}$), NOT $O(D^2)$ operations in an ambient lift of dimension $D \gg r$. Yet the update map $\Phi_B(x) \mapsto C_m^{\tau_B(x)} \Phi_B(x)$ is still **nonlinear** on $\mathbb{K}^r$ whenever $\tau_B$ is non-constant, because it selects different powers of $C_m$ via the guard $\tau_B(x)$.

---

## 2. Exact separation of the three envelopes

**Theorem 2 (Four-way separation of timing, destination, emission, and ambient lift).**
The three envelopes $(E_{\mathrm{time}}, E_{\mathrm{dest}}, E_{\mathrm{emit}})$ and ambient polynomial lift dimensions are mutually independent in the following constructive senses:

| Witness family | Timing rank $r_{\mathbb{K}}$ | Destination $T_B$ | Emission vocabulary $|V_B|$ | What it separates |
|---|---|---|---|---|
| **Block rotation** on $(\mathbb{F}_2^2)^m$, $B=\{v_0=0\}$, $\lambda(v)=v_0$ | $r_{\mathbb{F}_2} = r_{\mathbb{Q}} = m$ (vs. $\mathrm{RM}(2,2m) = 2m^2+m+1$, affine $\ge \lceil(3/2)^{m-1}\rceil$) | Bit-parallel rotation by $\tau_B(v)$ ($O(1)$ word ops) | $(3^m - 1)/2$ (**exponential**) | Tiny timing + $O(1)$ destination vs. exponential emission, exponential algebra envelope ($2^m$), and quadratic/exponential ambient representations |
| **Primitive binary LFSR hyperplane** in $\mathbb{F}_2^d$ ($d \ge 4$) | $r_{\mathbb{F}_2} = d + 1$ (linear), $r_{\mathbb{Q}} = 2^d - 1$ (exponential) | **Maximal nonlinear degree** $\deg_B(A_B) = d - 2$ | $\le 2^{d-1}$ | Small timing ($d+1$) vs. maximally nonlinear induced map ($d-2$) and characteristic-0 blowup ($2^d-1$) |
| **Skew-product tower** $\mathbb{Z}/h \times S$, $(j,s)\mapsto (j+1, g^{\delta_{j,h-1}}(s))$, $B=\{0\}\times S$ | $r_{\mathbb{F}_2} = r_{\mathbb{Q}} = \dim\mathcal{A} = h$ | Arbitrary $g \in \operatorname{Sym}(S)$ | Up to $|S|$ arbitrary words | Constant-clock timing ($h$) vs. arbitrary destination and arbitrary emission |
| **Cyclic Fibonacci word** of length $F_n$, $T(i)=i+1$, $B=\{w[i]=\mathtt{a}\}$ | $r_{\mathbb{Q}} = F_n$, $r_{\mathbb{F}_2} \in \{F_n - 1, F_n\}$ (**full state space**) | Derived BWT has 2 runs (Sturmian) | **$2$** ($\{\mathtt{a}, \mathtt{ab}\}$), $\tau_B \in \{1, 2\}$ | **Converse separation:** minimal emission ($2$) and bounded return times vs. maximal linear Koopman timing rank |

### Proof of the block-rotation invariants (identifying the mask kernel as $O(A, 1_B)$)

Let $X = (\mathbb{F}_2^2)^m$ ($d = 2m$ bits), $A(v_0, \dots, v_{m-1}) = (v_1, \dots, v_{m-1}, v_0)$, $B = \{v_0 = 0\}$, and $\lambda(v) = v_0 \in \mathbb{F}_2^2$. Let $z_j(v) := [v_j = 0] \in \{0, 1\}$.
1. **Cyclic observation space equals the mask kernel:** $(U_A^t 1_B)(v) = z_{t \bmod m}(v)$. Because the $m$ coordinates $v_0, \dots, v_{m-1}$ vary independently, the functions $z_0, \dots, z_{m-1}$ are linearly independent over **every** field $\mathbb{K}$ (evaluating on $v$ with $v_j = 0$ and $v_i \neq 0$ for $i \neq j$ yields the standard basis vector $e_j$). Thus
   $$
   O_{\mathbb{K}}(A, 1_B) = \operatorname{span}_{\mathbb{K}}\{z_0, \dots, z_{m-1}\}, \qquad r_{\mathbb{K}}(A, 1_B) = m, \qquad m_{A, 1_B}(z) = z^m - 1.
   $$
   In particular, the Krylov vector $\Phi_B(v) = (z_0(v), \dots, z_{m-1}(v)) \in \{0, 1\}^m$ **is literally the zero-mask** of the mask kernel in `mibz2`, and Proposition 1(2) specializes to $\tau_B(v) = \operatorname{ctz}(\Phi_B(v) \gg 1) + 1$ (with $\tau_B(v) = m$ if no bit in $1, \dots, m-1$ is set). At $m = 32$ ($d = 64$), this replaces $\ge 287{,}627$ disjoint affine pieces and $D_2(64, 2) = 2{,}081$ Reed–Muller coordinates with $r = \mathbf{32}$ mask bits!
2. **Nested sections $B_S = \{v : v_j = 0\ \forall j \in S\}$ ($\emptyset \neq S \subseteq \mathbb{Z}/m\mathbb{Z}$):** $1_{B_S} = \prod_{j \in S} z_j$, and $(U_A^t 1_{B_S})(v) = \prod_{j \in S} z_{(j+t)\bmod m}(v)$. Let $q_S := \min\{t \ge 1 : S + t \equiv S \pmod m\} \mid m$ be the cyclic period of $S$. For each $0 \le t < q_S$, the indicator $\prod_{j \in S} z_{j+t}$ equals $1$ and all other shifts vanish on the vector with $v_i = 0 \iff i \in S + t$ (since the sets $S + t$ are distinct and of equal cardinality $|S|$, none contains another). Hence $r_{\mathbb{K}}(A, 1_{B_S}) = q_S \le m$ over every field $\mathbb{K}$, even though $1_{B_S}$ has Boolean degree $2|S|$ and ambient $\operatorname{RM}(2|S|, 2m)$ has dimension $\sum_{i \le 2|S|} \binom{2m}{i}$ (exponential in $|S|$).
3. **Exponential return-word vocabulary:** A state $v = (0, v_1, \dots, v_{m-1}) \in B$ has return time $t \in \{1, \dots, m\}$ iff $v_1, \dots, v_{t-1} \in \mathbb{F}_2^2 \setminus \{0\}$ and (if $t < m$) $v_t = 0$. Its emitted return word is $w_B(v) = (0, v_1, \dots, v_{t-1})$. Every tuple in $\{0\} \times (\mathbb{F}_2^2 \setminus \{0\})^{t-1}$ is realised (by setting $v_t = 0$ when $t < m$), so
   $$
   |V_B| = \sum_{t=1}^m 3^{t-1} = \frac{3^m - 1}{2},
   $$
   even though $r_{\mathrm{time}} = m$ and $T_B$ is an $O(1)$ bit-parallel block rotation. Note also that $\Phi_B|_B$ forgets all $3^{m-1}$ nonzero block values on $R_m = \{0\} \times (\mathbb{F}_2^2 \setminus \{0\})^{m-1}$, illustrating Proposition 1(4). $\square$

### Proof of the remaining three rows
- **Primitive binary LFSR hyperplane:** $r_{\mathbb{F}_2} = d + 1$ and $r_{\mathbb{Q}} = 2^d - 1$ follow from `field-dependent-polynomial-lifts` Theorems 2–3; $\deg_B(A_B) = d - 2$ is `guarded-first-return-pullback` Theorem 4.
- **Skew-product tower:** $(U_T^t 1_B)(j, s) = \delta_{j + t \equiv 0 \pmod h}$ is independent of $s$ and $g$, so $O_{\mathbb{K}}(T, 1_B) = \mathcal{A}_{\mathbb{K}}(T, 1_B)$ has dimension $h$ over every field $\mathbb{K}$, while $T_B(0, s) = (0, g(s))$ and $w_B(0, s)$ depend freely on $g$ and $\lambda$.
- **Cyclic Fibonacci words (`verify_all.py` [3C]):** Verified computationally for lengths $F_n \in \{3, 5, 8, 13, 21, 34\}$: $|V_B| = 2$ ($\{\mathtt{a}, \mathtt{ab}\}$), $\operatorname{Im}(\tau_B) = \{1, 2\}$, yet $r_{\mathbb{Q}}(T, 1_B) = F_n$ in all six cases and $r_{\mathbb{F}_2}(T, 1_B) = F_n$ for $F_n \in \{5, 8, 21, 34\}$ ($F_n - 1$ for $F_n \in \{3, 13\}$ where the number of $\mathtt{a}$'s is even).

---

## 3. Dimension bounds vs. actual computational cost

An ambient lift dimension $D$ is **neither** an upper bound on minimal observation rank $r$ **nor** a bill for exact-return computational cost. Four distinct cost tiers separate sharply on the same codimension-$k$ linear system:

| Representation / mechanism | Dimension / size | Exact timing + step cost | Example: block rotation $m=32$ ($d=64, k=2$) |
|---|---|---|---|
| Disjoint affine branches in $X$ | $\ge \lceil(3/2)^{m-1}\rceil$ | Branch dispatch over exponential table | $\ge 287{,}627$ pieces |
| Ambient polynomial lift $\operatorname{RM}(k, d)$ or $\mathcal{H}_{p,e}(d)$ | $D = \sum_{j \le k} \binom{d}{j}$ or $1 + \binom{d+p-2}{p-1}^e$ | Dense linear update $O(D^2)$ if materialised naively | $D = 2{,}081$ coordinates |
| Minimal cyclic Krylov space $O_{\mathbb{K}}(T, 1_B)$ | $r = \deg m_{T, 1_B} \le \min(D, \operatorname{ord}(A))$ | Reading $\tau_B$: first nonzero in $\Phi_B$; update: $\tau_B \cdot O(\operatorname{wt}(m))$ | $r = 32$ bits, $\operatorname{wt}(z^{32}-1) = 2$ |
| Coordinate-monomial / mask kernel | $m$ mask bits (in $O_{\mathbb{K}}$) + $2m$-bit packed state | $O(1)$ word-parallel mask extraction, `ctz`, and bit rotation | $32$-bit mask + $64$-bit state, $O(1)$ ops |

The mask kernel does not merely shrink dimension from $2{,}081$ to $32$; it exploits **two** extra structural properties not shared by general $r$-dimensional Krylov spaces: (i) the coordinate map $\Phi_B : X \to \mathbb{F}_2^r$ evaluates in $O(1)$ bit-parallel operations rather than $O(r)$ inner products, and (ii) $C_m$ is a monomial cyclic shift ($m(z) = z^m - 1$), so applying $C_m^{\tau_B(x)}$ AND updating the $2m$-bit state $A^{\tau_B(x)} x$ both reduce to a single word rotation instead of $\tau_B(x)$ sequential companion steps.
