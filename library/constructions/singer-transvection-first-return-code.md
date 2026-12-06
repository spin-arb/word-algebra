---
id: singer-transvection-first-return-code
kind: construction
notation: |
  - $d \ge 2$, $m = d - 1 \ge 1$, $M = 2^m - 1$.
  - $X = \mathbb{F}_2^d = \mathbb{F}_2 \times \mathbb{F}_2^m$ with coordinates $(x_0, y)$, $y = (y_1, \dots, y_m)$.
  - $S \in \mathrm{GL}_m(\mathbb{F}_2)$: companion matrix of a primitive polynomial $p(Z) = Z^m + \sum_{i=0}^{m-1} c_i Z^i \in \mathbb{F}_2[Z]$ (for $m = 1$, $S = [1]$).
  - $A_0(x_0, y) = (x_0, Sy)$, $A_1(x_0, y) = (x_0 + y_1, y) \in \mathrm{GL}_d(\mathbb{F}_2)$; right word action $x \cdot (wa) = A_a(x \cdot w)$.
  - $B = \{x_0 = 0\} \subset \mathbb{F}_2^d$, $x_{\mathrm{init}} = (0, e_1) \in B$ (where $e_1 = (1, 0, \dots, 0) \in \mathbb{F}_2^m$).
  - $L_B = \{w \in \{0, 1\}^* : x_{\mathrm{init}} \cdot w \in B\}$ (all-hits language); $R_B = L_B^+ \setminus L_B^+ \{0, 1\}^+$ (first-return prefix code).
standing: independently-proved (construction, exact rank proofs over $\mathbb{F}_2$ and every field $K$, explicit unit-triangular witness submatrix, and guarded machine exactness proved here; verified for $d = 2 \dots 7$ in V3; not independently second-read)
statement: |
  An explicit, parameterised 2-letter invertible linear dynamical word system $\mathcal{S}_d = (\mathbb{F}_2^d, \{A_0, A_1\}, B, x_{\mathrm{init}})$ ($d \ge 2$) together with:
  1. An explicit $d$-dimensional $\mathbb{F}_2$-weighted linear representation of the all-hits language $L_B$ (proving $\operatorname{rank}_{\mathbb{F}_2}(H(S_{L_B})) = d$).
  2. An explicit family of $2^{d-1} + 1$ witness prefixes and $2^{d-1} + 1$ witness suffixes $w(y^*)$ whose $(2^{d-1}+1) \times (2^{d-1}+1)$ submatrix in $H(S_{R_B})$ is upper unit-triangular over $\mathbb{Z}$ with determinant $1$ (proving $\operatorname{rank}_K(H(S_{R_B})) = 2^{d-1} + 1$ over every field $K$).
  3. An exact $(d + 1)$-bit (or $(d + 2)$-bit streaming) guarded linear realization deciding $w \in R_B$ and computing the return state $x_{\mathrm{init}} \cdot w$ in $O(|w|)$ bit-linear steps, exponentially separating Hankel/weighted-automaton dimension from actual computational cost.
hypotheses: |
  - $d \ge 2$ is arbitrary; $S \in \mathrm{GL}_{d-1}(\mathbb{F}_2)$ is any matrix whose characteristic polynomial is primitive over $\mathbb{F}_2$ (at least one exists for every $m = d - 1 \ge 1$).
  - For $m = 1$ ($d = 2$), $S = [1]$ has order $M = 1$ and acts transitively on $\mathbb{F}_2 \setminus \{0\} = \{1\}$.
sources: |
  - M. P. Schützenberger (1961), M. Fliess (1974), J. Berstel and C. Reutenauer (2011) (Hankel-rank characterization of minimal linear representations; verified bibliographic metadata).
  - Reference implementation and exact verification: `research/construction-discovery/schur-guarded-return-hankel/verify_envelopes.py` (`construct_singer_transvection`, `gf2_basis_for_target`, `verify_V3`) and `results.txt`.
dependencies:
  - library/operators/schur-guarded-first-return.md
  - library/laws/module-rigidity-and-hankel-return-blowup.md
  - research/construction-discovery/schur-guarded-return-hankel/log.md
---

# Construction: Singer+Transvection First-Return Prefix Code ($\mathcal{S}_d$)

## 1. Definition of the Word System $\mathcal{S}_d$

Fix $d \ge 2$, set $m := d - 1 \ge 1$ and $M := 2^m - 1$, and choose any primitive polynomial $p(Z) = Z^m + \sum_{i=0}^{m-1} c_i Z^i \in \mathbb{F}_2[Z]$ (for $m = 1$, $p(Z) = Z + 1$). Let $S \in \mathrm{GL}_m(\mathbb{F}_2)$ be the companion shift on $y = (y_1, \dots, y_m) \in \mathbb{F}_2^m$:
$$S(y_1, \dots, y_m) = \Bigl(y_2, \dots, y_m,\, \sum_{i=0}^{m-1} c_i y_{i+1}\Bigr) \qquad (S(y_1) = y_1 \text{ when } m = 1).$$
Because $p$ is primitive of degree $m$:
- $S$ has multiplicative order $M = 2^m - 1$ and acts as a single cycle on $\mathbb{F}_2^m \setminus \{0\}$.
- Its dual $S^\top$ on $(\mathbb{F}_2^m)^*$ also has order $M$ and acts as a single cycle on $(\mathbb{F}_2^m)^* \setminus \{0\}$.

On $X = \mathbb{F}_2^d = \mathbb{F}_2 \times \mathbb{F}_2^m$ with coordinates $(x_0, y)$, define two invertible linear maps $A_0, A_1 \in \mathrm{GL}_d(\mathbb{F}_2)$:
$$A_0(x_0, y) := (x_0,\, S y), \qquad A_1(x_0, y) := (x_0 + y_1,\, y).$$
Notice that $A_1^2 = I_d$ is an involutive transvection, and on the complement hyperplane $\bar{B} = \{x_0 = 1\}$:
- $A_0$ preserves $\bar{B}$ and rotates $y$ around the Singer cycle;
- $A_1(1, y) = (0, y) \in B$ if $y_1 = 1$, while $A_1(1, y) = (1, y) \in \bar{B}$ (**the identity on state!**) if $y_1 = 0$.

Set the section $B := \{x_0 = 0\}$ (codimension $k = 1$) and initial state $x_{\mathrm{init}} := (0, e_1) \in B$ where $e_1 = (1, 0, \dots, 0) \in \mathbb{F}_2^m$. Define:
- **All-hits language:** $L_B := \{w \in \{0, 1\}^* : x_{\mathrm{init}} \cdot w \in B\}$.
- **First-return prefix code:** $R_B := \{w \in \{0, 1\}^+ : x_{\mathrm{init}} \cdot w \in B \text{ and } x_{\mathrm{init}} \cdot u \notin B \text{ for all } 0 < |u| < |w|\}$.

## 2. Exact $d$-Dimensional $\mathbb{F}_2$-Linear Representation of $L_B$

**Proposition C1 (`independently-proved`, verified in `V3` for $d = 2 \dots 7$).**
Let $O := \operatorname{span}_{\mathbb{F}_2}\{1 + x_0, y_1, \dots, y_m\} \subset \mathrm{RM}(1, d)$ ($\dim_{\mathbb{F}_2} O = d$). In the ordered basis $(b_0, b_1, \dots, b_m) = (1 + x_0, y_1, \dots, y_m)$:
- The initial evaluation vector at $x_{\mathrm{init}} = (0, e_1)$ is $\lambda = (1, 1, 0, \dots, 0) \in \mathbb{F}_2^d$.
- The terminal indicator $1_B = 1 + x_0$ has coordinate column $\gamma = (1, 0, \dots, 0)^\top \in \mathbb{F}_2^d$.
- The pullback action of $A_0, A_1$ on $O$ has exact $d \times d$ matrices:
  $$\mu(0) = \begin{pmatrix} 1 & 0 \\ 0 & S^\top \end{pmatrix}, \qquad \mu(1) = \begin{pmatrix} 1 & 0 \\ e_1 & I_m \end{pmatrix},$$
  so $\lambda \mu(w) \gamma = \mathbf{1}_{w \in L_B}$ for all $w \in \{0, 1\}^*$.
- This representation is **minimal**: $\operatorname{rank}_{\mathbb{F}_2}(H(S_{L_B})) = d$.

*Proof.* Direct check gives $U_0(1 + x_0) = 1 + x_0$, $U_0(y_j) = (S^\top y_j)$, $U_1(1 + x_0) = 1 + x_0 + y_1$, and $U_1(y_j) = y_j$, matching $\mu(0)$ and $\mu(1)$ (acting on column coordinates of functions in $O$ on the right of $\lambda$). Thus $\operatorname{rank}_{\mathbb{F}_2}(H(S_{L_B})) \le d$.

For minimality, observe that the forward-reachable set from $x_{\mathrm{init}} = (0, e_1)$ is all of $\mathcal{R} = \mathbb{F}_2 \times (\mathbb{F}_2^m \setminus \{0\})$ ($2M$ states): words $0^t$ reach $(0, S^t e_1)$ for all $y \neq 0$, letter $1$ maps $(0, e_1) \mapsto (1, e_1)$, and $1\,0^t$ reaches $(1, S^t e_1)$ for all $y \neq 0$. Moreover, $O = O_{\mathbb{F}_2}(\{A_0, A_1\}, 1_B)$ since $1_B = 1 + x_0$, $U_1 1_B + 1_B = y_1$, and $U_0^t y_1$ spans $(\mathbb{F}_2^m)^*$. If $f(x_0, y) = c(1 + x_0) + \ell(y) \in O$ vanishes on all of $\mathcal{R}$, comparing $f(0, y) = 0$ and $f(1, y) = 0$ for any $y \neq 0$ forces $c = 0$, and then $\ell(y) = 0$ for all $y \neq 0$ forces $\ell = 0$. Hence evaluation on $\mathcal{R}$ is injective on $O$, so $\operatorname{rank}_{\mathbb{F}_2}(H(S_{L_B})) = \dim_{\mathbb{F}_2} O = d$. $\square$

## 3. Explicit Witness Words $w(y^*)$ and Unit-Triangular Hankel Submatrix for $R_B$

**Construction C2 (Target-isolating first-return suffix $w(y^*)$).**
Given any nonzero target $y^* \in \mathbb{F}_2^m \setminus \{0\}$:
1. Pick any index $p \in \{1, \dots, m\}$ with $y^*_p = 1$ (e.g. the lowest set bit).
2. Define $m$ linear functionals $\varphi_1, \dots, \varphi_m \in (\mathbb{F}_2^m)^*$:
   - For each $i \in \{1, \dots, m\} \setminus \{p\}$, set $\varphi^{(i)}(y) := y_i + y^*_i y_p$ (so $\varphi^{(i)}(y^*) = y^*_i + y^*_i \cdot 1 = 0$). Order these $m - 1$ functionals as $\varphi_1, \dots, \varphi_{m-1}$.
   - Set $\varphi_m(y) := y_p$ (so $\varphi_m(y^*) = 1$).
   Then $\{\varphi_1, \dots, \varphi_m\}$ is a basis of $(\mathbb{F}_2^m)^*$ (its coordinate matrix has determinant $1$ in $\mathbb{F}_2$) satisfying $\varphi_1(y^*) = \dots = \varphi_{m-1}(y^*) = 0$ and $\varphi_m(y^*) = 1$.
3. Because $S^\top$ acts transitively on $(\mathbb{F}_2^m)^* \setminus \{0\}$ with period $M$, each $\varphi_j$ equals $(S^\top)^{e_j}(y_1)$ for a unique exponent $e_j \in \{0, \dots, M - 1\}$. Choose strictly increasing integers $0 \le r_1 < r_2 < \dots < r_m$ with $r_j \equiv e_j \pmod M$ (greedily: $r_1 = e_1$, and $r_j$ is the smallest integer $> r_{j-1}$ congruent to $e_j \pmod M$).
4. Output the word:
   $$w(y^*) := 0^{r_1} 1 \, 0^{r_2 - r_1} 1 \cdots 0^{r_m - r_{m-1}} 1 \in \{0, 1\}^+.$$

**Proposition C3 (Exact isolation property & determinant-$1$ Hankel submatrix; `independently-proved`, verified in `V3` for $d = 2 \dots 7$).**
1. Starting from any state $(1, y) \in \bar{B}$ ($y \in \mathbb{F}_2^m \setminus \{0\}$), reading $w(y^*)$ stays strictly in $\bar{B}$ on all proper prefixes and enters $B$ on the final letter `1` **if and only if** $y = y^*$.
2. Order the $M$ nonzero vectors of $\mathbb{F}_2^m \setminus \{0\}$ as $y^{(t)} := S^t e_1$ ($0 \le t < M$). Define $M + 2 = 2^{d-1} + 1$ prefixes and suffixes:
   $$\text{Prefixes: } u_{-2} = 0,\; u_{-1} = \varepsilon,\; u_t = 1\,0^t \ (0 \le t < M),$$
   $$\text{Suffixes: } v_{-2} = \varepsilon,\; v_{-1} = 0,\; v_s = w(y^{(s)}) \ (0 \le s < M).$$
   Then the $(M + 2) \times (M + 2)$ Hankel submatrix $H_{M+2}$ with entries $\mathbf{1}_{u_i v_j \in R_B}$ equals
   $$H_{M+2} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & \mathbf{r}^\top \\ 0 & 0 & I_M \end{pmatrix}$$
   (where $r_s = \mathbf{1}_{w(y^{(s)}) \in R_B} \in \{0, 1\}$), which is upper unit-triangular over $\mathbb{Z}$ with $\det(H_{M+2}) = 1$.
3. Consequently, $\operatorname{rank}_K\bigl(H(S_{R_B})\bigr) = 2^{d-1} + 1$ over **every** field $K$.

*Proof.*
(1) From $(1, y) \in \bar{B}$, applying $0^{r_1}$ keeps $x_0 = 1$ and moves to $(1, S^{r_1} y)$. At the first `1`, $(A_1(1, S^{r_1} y))_0 = 1 + (S^{r_1} y)_1 = 1 + \varphi_1(y)$. Thus it stays in $\bar{B}$ iff $\varphi_1(y) = 0$, in which case $A_1(1, S^{r_1} y) = (1, S^{r_1} y)$ leaves $y$ completely unmodified! Inductively, for $j = 1, \dots, m - 1$, it stays in $\bar{B}$ through the $j$-th `1` iff $\varphi_1(y) = \dots = \varphi_j(y) = 0$, reaching $(1, S^{r_j} y)$. After $0^{r_m - r_{m-1}}$, the state is $(1, S^{r_m} y) \in \bar{B}$, and the final `1` enters $B$ iff $\varphi_m(y) = 1$. Because $\{\varphi_1, \dots, \varphi_m\}$ is a basis of $(\mathbb{F}_2^m)^*$, the linear system $\varphi_1(y) = \dots = \varphi_{m-1}(y) = 0$, $\varphi_m(y) = 1$ has the unique solution $y = y^*$.

(2) Check each row block:
- Row $u_{-2} = 0$: $x_{\mathrm{init}} \cdot 0 = (0, S e_1) \in B$, so $0 \in R_B$ (entry $1$ at $v_{-2} = \varepsilon$) and every proper extension $0v$ ($v \neq \varepsilon$) has the proper prefix $0 \in B$, hence $0v \notin R_B$ (all other entries $0$).
- Row $u_{-1} = \varepsilon$: $\varepsilon \notin R_B$ (entry $0$ at $v_{-2} = \varepsilon$), $0 \in R_B$ (entry $1$ at $v_{-1} = 0$).
- Row $u_t = 1\,0^t$: since $(x_{\mathrm{init}} \cdot 1)_0 = 0 + 1 = 1$, $u_t$ stays in $\bar{B}$ and lands at $(1, S^t e_1) = (1, y^{(t)}) \in \bar{B}$. Thus $u_t \varepsilon \notin R_B$ (entry $0$), $u_t 0$ lands at $(1, S^{t+1} e_1) \in \bar{B}$ (entry $0$), and by (1), $u_t w(y^{(s)}) \in R_B \iff y^{(t)} = y^{(s)} \iff t = s$.

(3) The minimal DFA for $R_B$ reaches exactly $M + 3$ states: `START`, `ACCEPT`, `DEAD`, and $(1, y)$ ($y \in \mathbb{F}_2^m \setminus \{0\}$). Since `DEAD` has identically zero residual series, $\operatorname{rank}_K(H(S_{R_B})) \le M + 2$. By (2), $\det(H_{M+2}) = 1$ in $\mathbb{Z}$ (hence nonzero in every field $K$), giving $\operatorname{rank}_K(H(S_{R_B})) \ge M + 2 = 2^{d-1} + 1$. $\square$

## 4. Worked Concrete Witness ($d = 3$, $m = 2$, $M = 3$)

With $p(Z) = Z^2 + Z + 1$, $S(y_1, y_2) = (y_2, y_1 + y_2)$, $x_{\mathrm{init}} = (0, 1, 0)$:
- Reachable set of $L_B$: $2 \cdot 3 = 6$ states; $\operatorname{rank}_{\mathbb{F}_2}(H(S_{L_B})) = 3$.
- Orbit $y^{(t)} = S^t(1, 0)$: $y^{(0)} = (1, 0)$, $y^{(1)} = (0, 1)$, $y^{(2)} = (1, 1)$.
- Dual orbit $(S^\top)^r(y_1)$: $r = 0 \mapsto y_1$, $r = 1 \mapsto y_2$, $r = 2 \mapsto y_1 + y_2$.
- Explicit witness words from Construction C2:
  - $y^{(0)} = (1, 0)$: $\varphi_1 = y_2$ ($e_1 = 1$), $\varphi_2 = y_1$ ($e_2 = 0 \to r_2 = 3$) $\implies w(y^{(0)}) = 01001$.
  - $y^{(1)} = (0, 1)$: $\varphi_1 = y_1$ ($e_1 = 0$), $\varphi_2 = y_2$ ($e_2 = 1$) $\implies w(y^{(1)}) = 101$.
  - $y^{(2)} = (1, 1)$: $\varphi_1 = y_1 + y_2$ ($e_1 = 2$), $\varphi_2 = y_1$ ($e_2 = 0 \to r_2 = 3$) $\implies w(y^{(2)}) = 00101$.
- The $5 \times 5$ submatrix on prefixes `(0, ε, 1, 10, 100)` and suffixes `(ε, 0, 01001, 101, 00101)` is upper unit-triangular with lower-right block $I_3$, proving $\operatorname{rank}_K(H(S_{R_B})) = 5 = 2^{3-1} + 1$ over every field $K$.

## 5. Exact Guarded Realization vs. Weighted-Automaton Realization (Cost Separation)

| Realization of $R_B$ | Build / Description Cost | State Storage | Per-Symbol Update Cost | Computes Return State $x_{\mathrm{init}} \cdot w$? |
|---|---|---|---|---|
| **Guarded linear machine** (`eval_R_guarded`) | $O(d)$ bits (taps of $p(Z)$) | $d + 1$ bits (batch: $d$-bit state + 1-bit premature-hit flag; streaming: $d + 2$ bits) | $O(1)$ word-level XOR/shift (or $O(d)$ bit ops) | **Yes** (exact $d$-bit return state) |
| **Minimal $K$-weighted automaton** (Hankel realization) | $\Omega(2^{d-1})$ transition entries | $\ge 2^{d-1} + 1$ field elements in $K$ | $O(2^{d-1})$ to $O(4^{d-1})$ field ops | No (membership indicator only) |
| **Minimal DFA** | $2^{d-1} + 2$ states ($2^d + 4$ transitions) | $\lceil \log_2(2^{d-1} + 2) \rceil = d$ bits (indexed table) | $O(1)$ table lookup (requires exponential table) | Only if state labels stored |

*Takeaway:* Guarded selection (`if in_B before end: trap`) costs **1 bit** of nonlinear control flow in a concrete machine, yet removing that 1-bit branch to linearize the language into a $K$-weighted automaton (Hankel space) costs an **exponential** factor ($d \to 2^{d-1} + 1$) over every field $K$.

## 6. Reproducible Verification

Verified in `research/construction-discovery/schur-guarded-return-hankel/verify_envelopes.py` (`V3`):
- Exact $\operatorname{rank}_{\mathbb{F}_2}(H(S_{L_B})) = d$ and $\operatorname{rank}_K(H(S_{R_B})) = 2^{d-1} + 1$ over both $\mathbb{F}_2$ and $\mathbb{F}_{1000003}$ for all $d \in \{2, 3, 4, 5, 6, 7\}$.
- Explicit $(2^{d-1} + 1) \times (2^{d-1} + 1)$ upper unit-triangular Hankel submatrix verified entry-by-entry for $d = 2 \dots 7$ (sizes $3 \times 3$ through $65 \times 65$).
- Exact agreement between the $(d + 1)$-bit guarded machine and the minimal DFA verified exhaustively on all $2{,}047$ words of length $\le 10$ for $d = 2 \dots 5$, and on $2{,}000$ random words of length $\le 60$ each for $d = 6, 7$.
