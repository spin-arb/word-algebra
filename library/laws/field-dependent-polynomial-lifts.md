```toml
id = "field-dependent-polynomial-lifts"
kind = "law"
notation = "O_K(T, f) = span_K{U_T^t f : t >= 0}, r_K(T, f) = dim_K O_K(T, f), H_{p,e}(d)"
standing = "independently-proved"
statement = "For any finite bijection T on X and section indicator 1_B, the cyclic Koopman observation rank r_K(T, 1_B) bounds first-return times tau_B(x) <= r_K(T, 1_B) over every field K simultaneously, yet depends exponentially on the characteristic of K. For a linear hyperplane B in F_{p^e}^d under A in GL_d(F_{p^e}), the exact minimal GL_d(F_{p^e})-invariant lift is the Frobenius-twist tensor product H_{p,e}(d) of dimension 1 + C(d+p-2, p-1)^e, attained exactly by every primitive A; shifting B off the origin breaks F_q^x-invariance and changes the exact primitive rank to C(d+p-1, p-1)^e - 1; and in every mismatched characteristic char(K) != p, the exact rank jumps to (q^d - 1)/(q - 1) unconditionally."
hypotheses = ["X is a finite set and T: X -> X is a bijection", "K is an arbitrary field with {0, 1} embedded as 0_K, 1_K", "for linear lifts, X = F_q^d with q = p^e (p prime, e >= 1), d >= 2, and A in GL_d(F_q)"]
sources = [
  "lmmx/mibz2 docs/journal/2026-12-05-algebra-of-computational-structures/compatible-cuts-and-equivariant-clocks-synthesis-reviews.md (polynomial-lift proposal and Key's bound discussion; external reference)",
  "E. L. Key, 'An analysis of the structure and complexity of nonlinear binary sequence generators', IEEE Trans. Inform. Theory IT-22(6), 1976, pp. 732-736 (classical binary nonlinear-filter linear complexity bound; cited by standard bibliographical locator, not locally vendored)",
  "J. L. Massey and S. Serconek, 'Linear complexity of periodic sequences: a general theory', Advances in Cryptology — CRYPTO '96, LNCS 1109, 1996 (classical finite-field / generalized DFT linear complexity; exact page locator unknown locally)",
  "All theorems, proofs, Frobenius-twist tensor refinement, affine shift law, and cross-characteristic Singer separation below are independently proved here"
]
dependencies = []
evidence = [
  "research/algebra-and-congruences/guarded-return-observation-envelopes/verify_all.py",
  "research/algebra-and-congruences/guarded-return-observation-envelopes/results.txt",
  "research/algebra-and-congruences/guarded-return-observation-envelopes/log.md"
]
```

# Field-dependent Koopman observation spaces and Frobenius-twist polynomial lifts

Let $(X, T)$ be a finite invertible dynamical system ($T \in \operatorname{Sym}(X)$), $B \subseteq X$ a section with indicator $1_B : X \to \{0, 1\}$, and $\mathbb{K}$ any field. The **Koopman pullback operator** $U_T : \mathbb{K}^X \to \mathbb{K}^X$ acts by $(U_T g)(x) = g(Tx)$.

Define the **cyclic observation space** of $f : X \to \mathbb{K}$ under $T$ to be the Krylov subspace
$$
O_{\mathbb{K}}(T, f) := \operatorname{span}_{\mathbb{K}} \{ U_T^t f : t \ge 0 \} = \mathbb{K}[U_T]\cdot f \subseteq \mathbb{K}^X,
$$
and its **observation rank** to be $r_{\mathbb{K}}(T, f) := \dim_{\mathbb{K}} O_{\mathbb{K}}(T, f) = \deg m_{T, f}(z)$, where $m_{T, f} \in \mathbb{K}[z]$ is the monic minimal annihilating polynomial of $f$ under $U_T$.

## 1. Exact recurrence identity and universal return-time bound

**Proposition 1 (Recurrence LCM and field-independent return bound).**
Let $T \in \operatorname{Sym}(X)$ on finite $X$, $B \subseteq X$, and $\mathbb{K}$ any field. For each $x \in X$, let $s_x(t) := 1_B(T^t x)$ and let $m_{s_x}(z) \in \mathbb{K}[z]$ be its minimal linear recurrence polynomial over $\mathbb{K}$. Then:
1. $m_{T, 1_B}(z) = \operatorname{lcm}_{x \in X} m_{s_x}(z)$, with constant term $c_0 := m_{T, 1_B}(0) \neq 0$.
2. For every $x \in B$, the first-return time $\tau_B(x) := \min\{t \ge 1 : T^t x \in B\}$ satisfies
   $$
   \tau_B(x) \le \operatorname{LC}_{\mathbb{K}}(s_x) \le r_{\mathbb{K}}(T, 1_B) \le \dim_{\mathbb{K}} V
   $$
   for every $U_T$-invariant subspace $V \subseteq \mathbb{K}^X$ containing $1_B$. Moreover, if $\tau_B(x) = r_{\mathbb{K}}(T, 1_B)$ occurs for some $x \in B$, then necessarily $c_0 = -1$ in $\mathbb{K}$.
3. For every $x \in X$ whose $T$-orbit meets $B$, the first-hitting time $h_B^0(x) := \min\{t \ge 0 : T^t x \in B\}$ satisfies $h_B^0(x) \le r_{\mathbb{K}}(T, 1_B) - 1$.
4. Consequently, $\max_{x \in B} \tau_B(x) \le \inf_{\mathbb{K}} r_{\mathbb{K}}(T, 1_B)$ across all fields $\mathbb{K}$ simultaneously, and $r_{\mathbb{K}}(T, 1_B)$ is invariant under any field extension $\mathbb{K} \hookrightarrow \mathbb{L}$.

*Proof.*
For any polynomial $p \in \mathbb{K}[z]$, $p(U_T) 1_B = 0 \iff \forall x \in X,\ (p(U_T) 1_B)(x) = 0 \iff \forall x \in X,\ m_{s_x} \mid p$, giving $m_{T, 1_B} = \operatorname{lcm}_{x \in X} m_{s_x}$. Because $T$ is bijective on finite $X$, $U_T$ is invertible on $\mathbb{K}^X$, so $U_T|_{O_{\mathbb{K}}(T, 1_B)}$ is invertible and $c_0 = m_{T, 1_B}(0) \neq 0$.

Write $m_{T, 1_B}(z) = z^r + \sum_{j=0}^{r-1} c_j z^j$ with $r = r_{\mathbb{K}}(T, 1_B)$. If $x \in B$ had $\tau_B(x) > r$, then $s_x(0) = 1$ and $s_x(1) = \dots = s_x(r) = 0$, whence $0 = s_x(r) + \sum_{j=0}^{r-1} c_j s_x(j) = c_0 \neq 0$, a contradiction. If $\tau_B(x) = r$, the same relation reads $1 + c_0 = 0$, forcing $c_0 = -1$. Applying the identical argument to $m_{s_x}$ gives $\tau_B(x) \le \operatorname{LC}_{\mathbb{K}}(s_x)$. For $h_B^0(x)$, if $s_x(0) = \dots = s_x(r-1) = 0$, the recurrence forces $s_x(t) = 0$ for all $t \ge 0$, so $x$'s orbit never meets $B$. Finally, the matrix of $\{U_T^t 1_B\}$ has entries in $\{0, 1\}$, so its rank depends only on $\operatorname{char}(\mathbb{K})$ and is invariant under field extensions $\mathbb{K} \hookrightarrow \mathbb{L}$. $\square$

**Boundary cases.** When $B = \emptyset$, $O_{\mathbb{K}}(T, 0) = \{0\}$ has rank $0$. When $B = X$, $O_{\mathbb{K}}(T, 1_X) = \mathbb{K}\cdot 1_X$ has rank $1$ and $\tau_B \equiv 1$. If $T$ has finite order $m$ ($T^m = \mathrm{id}_X$), then $z^m - 1$ annihilates every $f \in \mathbb{K}^X$, so $r_{\mathbb{K}}(T, 1_B) \le m$ in every characteristic regardless of the degree of $1_B$.

---

## 2. Ambient polynomial lifts over $\mathbb{F}_q^d$: Key's bound and the Frobenius-twist tensor lift

Let $X = \mathbb{F}_q^d$ with $q = p^e$ ($p$ prime, $e \ge 1$), $d \ge 2$, and $A \in \operatorname{GL}_d(\mathbb{F}_q)$. Every function $X \to \mathbb{F}_q$ has a unique representation in the reduced polynomial algebra
$$
\mathcal{P}_q(d) := \mathbb{F}_q[x_1, \dots, x_d] / (x_1^q - x_1, \dots, x_d^q - x_d).
$$
For a codimension-$k$ linear subspace $B = \{x \in \mathbb{F}_q^d : \ell_1(x) = \dots = \ell_k(x) = 0\}$, its indicator in $\mathcal{P}_q(d)$ is
$$
1_B(x) = \prod_{i=1}^k \bigl(1 - \ell_i(x)^{q-1}\bigr).
$$

### 2.1 Binary exterior-power structure ($q = 2$) and Key's bound
When $q = 2$, $1_B = \prod_{i=1}^k (1 + \ell_i)$ lies in the Reed–Muller space $\operatorname{RM}(k, d) = \{f \in \mathcal{P}_2(d) : \deg(f) \le k\}$, which is $\operatorname{GL}_d(\mathbb{F}_2)$-invariant of dimension
$$
D_2(d, k) = \sum_{j=0}^k \binom{d}{j}.
$$
Since $\ell^2 = \ell$ in $\mathcal{P}_2(d)$, the product of $j$ linear forms is alternating modulo $\operatorname{RM}(j-1, d)$, yielding canonical $\operatorname{GL}_d(\mathbb{F}_2)$-module isomorphisms $\operatorname{RM}(j, d)/\operatorname{RM}(j-1, d) \cong \Lambda^j(V^*)$. When $A$ has odd order (e.g., primitive of order $2^d - 1$), Maschke's theorem splits the filtration as $\operatorname{RM}(k, d) \cong_{\langle A \rangle} \bigoplus_{j=0}^k \Lambda^j(V^*)$, recovering Key's bound $r_{\mathbb{F}_2}(A, 1_B) \le D_2(d, k)$.

### 2.2 Projective $\mathbb{F}_q^\times$-invariant and Frobenius-twist lifts for arbitrary $q = p^e$

Naive degree counting places $1_B$ in the Generalized Reed–Muller space $\operatorname{GRM}_q(k(q-1), d)$ of dimension $\sum_{m=0}^{k(q-1)} N_q(d, m)$, where $N_q(d, m) = [t^m]\bigl((1 - t^q)/(1 - t)\bigr)^d$. Two exact structural refinements shrink this ambient space sharply:

1. **Projective $\mathbb{F}_q^\times$-invariance (all $k \ge 1$).** Because $B$ is a linear subspace ($cB = B$ for $c \in \mathbb{F}_q^\times$) and $A$ is $\mathbb{F}_q$-linear, $U_A^t 1_B$ is $\mathbb{F}_q^\times$-invariant for every $t$, so every monomial $\prod_{i=1}^d x_i^{a_i}$ appearing in $O_{\mathbb{F}_q}(A, 1_B)$ satisfies $\sum_{i=1}^d a_i \equiv 0 \pmod{q - 1}$. Moreover, writing $w_p(a)$ for the base-$p$ digit sum of $a \in \{0, \dots, q-1\}$, expanding $\ell_i^{q-1} = \prod_{s=0}^{e-1} (\ell_i^{p^s})^{p-1}$ and reducing any carries $x_j^p \mapsto x_j^p$ (which strictly decrease $w_p$ by $p - 1$ while preserving $\sum a_i \bmod (q - 1)$) shows that $O_{\mathbb{F}_q}(A, 1_B)$ lies in the $\operatorname{GL}_d(\mathbb{F}_q)$-invariant subspace
   $$
   \mathcal{W}_{p,e}(k, d) := \operatorname{span}_{\mathbb{F}_q}\!\left\{ \prod_{i=1}^d x_i^{a_i} \in \mathcal{P}_q(d) : \sum_{i=1}^d w_p(a_i) \le k e (p - 1),\ \sum_{i=1}^d a_i \equiv 0 \pmod{q - 1} \right\}.
   $$
   For prime $q = p$ ($e = 1$), $w_p(a_i) = a_i$, so $\mathcal{W}_{p,1}(k, d) = \operatorname{GRM}_p^{\mathrm{proj}}(k, d) = \bigoplus_{j=0}^k \mathcal{P}_p(d)_{j(p-1)}$ has dimension $D_p^{\mathrm{proj}}(d, k) = \sum_{j=0}^k N_p(d, j(p-1))$.

2. **Frobenius-twist tensor product (exact minimal lift for hyperplanes, $k = 1$).**

**Theorem 2 (Exact Frobenius-twist lift for linear and affine hyperplanes over $\mathbb{F}_{p^e}^d$).**
Let $q = p^e$ ($p$ prime, $e \ge 1$), $d \ge 2$, and $V = \mathbb{F}_q^d$.
1. *(Linear hyperplane)* For any linear hyperplane $B = \{\ell = 0\} \subset V$, $1_B = 1 - \ell^{q-1}$ lies in the $\operatorname{GL}_d(\mathbb{F}_q)$-invariant Frobenius-twist tensor space
   $$
   \mathcal{H}_{p,e}(d) := \mathbb{F}_q \cdot 1 \;\oplus\; \bigotimes_{s=0}^{e-1} \operatorname{Sym}^{p-1}\!\bigl((V^*)^{[s]}\bigr) \subseteq \mathcal{P}_q(d),
   $$
   consisting of $1$ together with all monomials $\prod_{i=1}^d x_i^{\sum_{s=0}^{e-1} b_{i,s} p^s}$ satisfying $0 \le b_{i,s} \le p-1$ and $\sum_{i=1}^d b_{i,s} = p-1$ for every digit slice $s \in \{0, \dots, e-1\}$. Its exact dimension is
   $$
   \dim_{\mathbb{F}_q} \mathcal{H}_{p,e}(d) = 1 + \binom{d + p - 2}{p - 1}^e.
   $$
   For every $A \in \operatorname{GL}_d(\mathbb{F}_q)$, $r_{\mathbb{F}_p}(A, 1_B) = r_{\mathbb{F}_q}(A, 1_B) \le 1 + \binom{d+p-2}{p-1}^e$, with **exact equality** whenever $A$ is primitive (order $q^d - 1$). In particular, $\mathcal{H}_{p,e}(d)$ is the minimal $\operatorname{GL}_d(\mathbb{F}_q)$-invariant subspace containing hyperplane indicators.
2. *(Shifted affine hyperplane)* For any non-origin affine hyperplane $B + c = \{\ell = \gamma\}$ ($\gamma \in \mathbb{F}_q^\times$), the indicator $1_{B+c} = 1 - (\gamma^{-1}\ell - 1)^{q-1}$ has zero constant term and lies in the $\operatorname{GL}_d(\mathbb{F}_q)$-invariant space
   $$
   \mathcal{H}_{p,e}^{\mathrm{aff}}(d) := \left(\bigotimes_{s=0}^{e-1} \bigoplus_{m=0}^{p-1} \operatorname{Sym}^m\!\bigl((V^*)^{[s]}\bigr)\right) \Big/ \mathbb{F}_q \cdot 1 \quad \text{(zero constant term)},
   $$
   of dimension $\binom{d + p - 1}{p - 1}^e - 1$. For every primitive $A \in \operatorname{GL}_d(\mathbb{F}_q)$,
   $$
   r_{\mathbb{F}_p}(A, 1_{B+c}) = \binom{d + p - 1}{p - 1}^e - 1 \qquad (\text{exact equality}).
   $$

*Proof.*
Write $q - 1 = (p - 1)\sum_{s=0}^{e-1} p^s$. For any linear functional $\ell(x) = \sum_{i=1}^d u_i x_i$, the Frobenius endomorphism gives
$$
\ell(x)^{q-1} = \prod_{s=0}^{e-1} \left(\sum_{i=1}^d u_i^{p^s} x_i^{p^s}\right)^{p-1}.
$$
In each factor $s$, expanding the $(p-1)$-th power yields monomials $\prod_{i=1}^d (x_i^{p^s})^{b_{i,s}}$ with $0 \le b_{i,s} \le p - 1$ and $\sum_{i=1}^d b_{i,s} = p - 1$. Multiplying across distinct $s \in \{0, \dots, e-1\}$ assigns $x_i$ the exponent $a_i = \sum_{s=0}^{e-1} b_{i,s} p^s \in \{0, \dots, q-1\}$ with **no base-$p$ carries**. Since $\operatorname{GL}_d(\mathbb{F}_q)$ acts on each Frobenius-twisted slice $(V^*)^{[s]}$ by $A^{[s]}$ without mixing slices, $\mathcal{H}_{p,e}(d)$ is $\operatorname{GL}_d(\mathbb{F}_q)$-invariant and has dimension $1 + \binom{d+p-2}{p-1}^e$.

To prove exactness for primitive $A$, identify $V \cong \mathbb{F}_{q^d}$ with $A(x) = \alpha x$ ($\alpha \in \mathbb{F}_{q^d}^\times$ primitive of order $q^d - 1$) and $B = \ker(\operatorname{Tr}_{\mathbb{F}_{q^d}/\mathbb{F}_q})$. Then $\operatorname{Tr}(\alpha^t x) = \sum_{i=0}^{d-1} (\alpha^t x)^{q^i}$, so
$$
1_B(\alpha^t x) = 1 - \prod_{s=0}^{e-1} \left(\sum_{i=0}^{d-1} (\alpha^t x)^{p^{ie+s}}\right)^{p-1} = 1 - \sum_{\mathbf{c}} \left(\prod_{s=0}^{e-1} \frac{(p-1)!}{c_{0,s}!\cdots c_{d-1,s}!}\right) (\alpha^t x)^{E(\mathbf{c})},
$$
where $\mathbf{c}$ ranges over all $e$-tuples of compositions $(c_{0,s}, \dots, c_{d-1,s})$ of $p - 1$ into $d$ nonnegative parts, and $E(\mathbf{c}) = \sum_{i=0}^{d-1}\sum_{s=0}^{e-1} c_{i,s} p^{ie+s}$. Every multinomial coefficient is nonzero modulo $p$ because $0 \le c_{i,s} \le p - 1 < p$. Because $0 \le c_{i,s} \le p - 1$, $E(\mathbf{c})$ is the unique base-$p$ expansion of an integer in $\{1, \dots, p^{ed} - 2\}$ (never $0$, as $\sum c_{i,s} = e(p-1) > 0$; never $p^{ed}-1$ for $d \ge 2$, since $\sum_i c_{i,s} = p-1 < d(p-1)$). Thus all $\binom{d+p-2}{p-1}^e$ eigenvalues $\alpha^{E(\mathbf{c})}$ are pairwise distinct and distinct from $1 = \alpha^0$, all appearing with nonzero coefficients on every nonzero $x \in \mathbb{F}_{q^d}^\times$. By linear independence of distinct characters $t \mapsto \lambda^t$, $m_{A, 1_B}(z) = (z - 1)\prod_{\mathbf{c}} (z - \alpha^{E(\mathbf{c})})$ has exact degree $1 + \binom{d+p-2}{p-1}^e$.

For the shifted hyperplane $\{\ell = \gamma\}$, expand $1 - (\gamma^{-1}\ell - 1)^{q-1} = 1 - \prod_{s=0}^{e-1} ((\gamma^{-1}\ell)^{p^s} - 1)^{p-1}$. In each slice $s$, $(y_0 + \dots + y_{d-1} - 1)^{p-1}$ expands over all tuples $(c_{0,s}, \dots, c_{d-1,s}, c_{d,s})$ summing to $p - 1$ (where $c_{d,s}$ is the power of $-1$), again with all multinomial coefficients nonzero mod $p$. The unique all-zero tuple ($c_{i,s} = 0$ for all $i < d$, $c_{d,s} = p - 1$) contributes $(-1)^{e(p-1)} = 1$, which cancels the leading $1$. The remaining $\binom{d+p-1}{p-1}^e - 1$ nonzero exponents $E(\mathbf{c})$ are again unique base-$p$ integers in $\{1, \dots, p^{ed}-2\}$ (never $p^{ed}-1$ since $\sum_{i=0}^{d-1} c_{i,s} \le p - 1 < d(p-1)$ for $d \ge 2$). Hence $r_{\mathbb{F}_p}(A, 1_{B+c}) = \binom{d+p-1}{p-1}^e - 1$ identically. $\square$

**Consequences of Theorem 2:**
- *Binary anomaly under affine shift.* At $q = 2$, shifting a hyperplane off the origin *decreases* the observation rank by $1$ ($d + 1 \to d$), because $1_{\{\ell=1\}} = \ell$ drops the constant term without adding new degrees. For every $q \ge 3$, shifting off the origin *strictly increases* the rank by breaking $\mathbb{F}_q^\times$-invariance (e.g., on $\mathbb{F}_4^3$: $10 \to 15$; on $\mathbb{F}_5^2$: $6 \to 14$).
- *Beating both naive $\mathrm{GRM}_q$ and base-field $\mathrm{RM}_p$.* For a hyperplane in $\mathbb{F}_8^d$ ($p = 2, e = 3$), naive $\mathrm{GRM}_8(7, d)$ has dimension $\binom{d+7}{7} \sim d^7/5040$, base-field $\mathrm{RM}_2(3, 3d)$ has dimension $\sim \frac{9}{2} d^3$, while $\mathcal{H}_{2,3}(d)$ has exact dimension $1 + d^3$.
- *Intermediate-field collapse at $k \ge 2$.* A codimension-$k$ subspace of $\mathbb{F}_p^d$ that happens to be a hyperplane over an intermediate field $\mathbb{F}_{p^e}$ ($e \mid d$, $k = e$) collapses from $\mathcal{W}_{p,1}(e, d)$ down to $\mathcal{H}_{p,e}(d/e)$. Verified in `verify_all.py` [1C] for codimension-2 subspaces in $\mathbb{F}_3^4$: 24 of 39 shifts achieve the full projective bound $D_3^{\mathrm{proj}}(4, 2) = 30$, 12 drop to $27$ by modular cancellation, and the 3 $\mathbb{F}_9$-hyperplane shifts ($j \in \{10, 20, 30\}$) collapse to $1 + \binom{2+3-2}{2}^2 = 10$.

---

## 3. Unconditional cross-characteristic exponential separation

**Theorem 3 (Singer Cross-Characteristic Separation).**
Let $q = p^e$ ($p$ prime, $e \ge 1$), $d \ge 2$, $A \in \operatorname{GL}_d(\mathbb{F}_q)$ be primitive of order $q^d - 1$, and $B \subset \mathbb{F}_q^d$ be any linear hyperplane. Set $N := \frac{q^d - 1}{q - 1}$. Then:
1. If $\operatorname{char}(\mathbb{K}) = p$: $r_{\mathbb{K}}(A, 1_B) = 1 + \binom{d + p - 2}{p - 1}^e$ (polynomial in $d$ for fixed $q$).
2. If $\operatorname{char}(\mathbb{K}) \neq p$ (including $\mathbb{Q}$, $\mathbb{C}$, and **every** finite field $\mathbb{F}_\ell$ with prime $\ell \neq p$, without any divisibility condition on $\ell$):
   $$
   r_{\mathbb{K}}(A, 1_B) = N = \frac{q^d - 1}{q - 1} \qquad (\text{exact equality; exponential in } d).
   $$

*Proof.*
Statement (1) is Theorem 2(1). For (2), every nonzero $x \in \mathbb{F}_q^d \setminus \{0\}$ lies in one $A$-orbit, and because $B$ is a linear subspace and $\alpha^N \in \mathbb{F}_q^\times$, $s_x(t) = 1_B(\alpha^t x)$ has period dividing $N$. Its indicator on $\mathbb{P}^{d-1}(\mathbb{F}_q)$ is a **Singer difference set** with parameters
$$
(v, \kappa, \lambda) = \left(\frac{q^d - 1}{q - 1},\ \frac{q^{d-1} - 1}{q - 1},\ \frac{q^{d-2} - 1}{q - 1}\right), \qquad \kappa - \lambda = q^{d-2} = p^{e(d-2)}.
$$
Let $C$ be the $N \times N$ circulant matrix whose rows are the cyclic shifts of $(s_x(0), \dots, s_x(N-1))$. Then
$$
C^T C = (\kappa - \lambda) I_N + \lambda J_N = q^{d-2} I_N + \lambda J_N,
$$
where $J_N$ is the all-ones matrix. Since $C \mathbf{1} = \kappa \mathbf{1}$, we have $\det(C^T C) = (\kappa - \lambda)^{N-1}(\kappa + (N-1)\lambda) = q^{(d-2)(N-1)} \kappa^2$.

Now let $\mathbb{K}$ be any field with $\operatorname{char}(\mathbb{K}) \neq p$, so $q = p^e \neq 0$ in $\mathbb{K}$:
- *Case A: $\kappa \neq 0$ in $\mathbb{K}$.* Then $\det(C^T C) = q^{(d-2)(N-1)} \kappa^2 \neq 0$ in $\mathbb{K}$, so $\operatorname{rank}_{\mathbb{K}}(C) = N$. Since $\operatorname{rank}_{\mathbb{K}}(C) = \deg m_{s_x} \le N$, we get $m_{s_x}(z) = z^N - 1$, and because $s_0(t) \equiv 1$ has $m_{s_0}(z) = z - 1 \mid z^N - 1$, $m_{A, 1_B}(z) = z^N - 1$, giving $r_{\mathbb{K}}(A, 1_B) = N$.
- *Case B: $\kappa = 0$ in $\mathbb{K}$ (i.e., $\operatorname{char}(\mathbb{K}) = \ell \mid \kappa$, $\ell \neq p$).* Because $q^{d-2} I_N$ has full rank $N$ in $\mathbb{K}$ and $\lambda J_N$ has rank at most $1$, $\operatorname{rank}_{\mathbb{K}}(C) \ge \operatorname{rank}_{\mathbb{K}}(C^T C) \ge N - 1$. Meanwhile $C \mathbf{1} = \kappa \mathbf{1} = 0$, so $\operatorname{rank}_{\mathbb{K}}(C) = N - 1$ and $m_{s_x}(z) = 1 + z + \dots + z^{N-1}$. Now observe the exact Bézout identity
  $$
  N - q \kappa = \frac{q^d - 1}{q - 1} - q \frac{q^{d-1} - 1}{q - 1} = 1,
  $$
  which implies $\gcd(N, \kappa) = 1$. Therefore $\ell \mid \kappa \implies \ell \nmid N$, so $(1 + z + \dots + z^{N-1})\big|_{z=1} = N \neq 0$ in $\mathbb{K}$, meaning $\gcd(z - 1, m_{s_x}(z)) = 1$. Combining with the origin $x = 0$ (whose sequence $s_0(t) \equiv 1$ has $m_{s_0}(z) = z - 1$), Proposition 1(1) gives
  $$
  m_{A, 1_B}(z) = \operatorname{lcm}(1 + z + \dots + z^{N-1},\ z - 1) = z^N - 1,
  $$
  so $r_{\mathbb{K}}(A, 1_B) = N$ in Case B as well. $\square$

*Computational confirmation.* `verify_all.py` [1A–1C] confirms Theorems 2 and 3 across 13 prime-power families $\mathbb{F}_{p^e}^d$ ($p \in \{2, 3, 5\}$, $e \in \{1, 2, 3\}$, $d \in \{2, 3, 4, 5\}$), 8 shifted affine families, all 39 codimension-2 shifts in $\mathbb{F}_3^4$, and mismatched primes including divisors of $N$ and $\kappa$ as well as exact $\mathbb{Q}$-rank checks, with zero discrepancies.
