# Polynomial lifting, finite-rank observation spaces, and stable envelopes of dynamical word systems

- **Claim / investigation ID:** `transformations-and-realisations--polynomial-lifts-and-stable-envelopes`
- **Mechanism:** `induction:polynomial-lift-observation-envelopes`
- **Owned paths:**
  - `research/transformations-and-realisations/polynomial-lifts-and-stable-envelopes/`
  - `library/laws/polynomial-lifts-and-stable-envelopes.md`
  - `library/constructions/cyclic-observation-return.md`
- **Standing:** All proofs (P1–P8) and executable checks (V1–V10) are independently proved / verified here and have not yet been re-read by a second reader. Classical results (Key 1976, Zierler–Mills 1973, Rueppel 1986, Coppersmith–Krawczyk–Mansour 1994, Meier–Staffelbach 1994, Blackburn 1999) are cited bibliographically; their original full papers were not locally vendored.

## 1. Bounded question, source pins, and frozen rules

### Question
For finite invertible dynamical word systems $(X, T, \lambda: X \to \Sigma)$ with a section $B \subseteq X$ — starting with linear/affine maps $T(x) = Ax + c$ ($A \in \mathrm{GL}_d(\mathbb{F}_2)$) and codimension-$k$ affine sections $B = \{\ell_1 = \dots = \ell_k = 0\}$:
1. How does lifting to Boolean polynomials $\mathrm{RM}(k, d)$ turn nonlinear codimension-$k$ section tests into linear observations, what is the **exact** minimal $T^*$-invariant observation space $\mathcal{O}_{\mathrm{lin}}(T, B)$ inside $\mathrm{RM}(k, d)$, and when does its dimension collapse strictly below Key's bound $D_{\mathrm{RM}}(d, k) = \sum_{i=0}^k \binom{d}{i}$?
2. Why, and by how much, does guarded first-return selection $T_B^* f = \sum_t g_t \cdot (T^*)^t f$ break fixed-power closure? What is the exact dichotomy between linear observation spaces $\mathcal{O}_{\mathrm{lin}}$ and guarded-stable observation algebras $\mathcal{O}_{\mathrm{alg}}$?
3. When does $T_B$ preserve low-degree / affine / finite-rank structure (exact necessary and sufficient criteria), and can that be decided in polynomial time in $d$?
4. How do ambient lift dimensions ($D_{\mathrm{RM}}$), cyclic observation ranks ($L$), affine-branch lower bounds, and guarded-algebra ranks separate from **actual computational costs** (state bits, steps, table size, word-emission cost) of exact return operations?

### Source pins
- `lmmx/mibz2@e200bdcdd89e8db1b36cd63b4fc9e057143acb9b`: `docs/journal/2026-12-05-algebra-of-computational-structures/compatible-cuts-and-equivariant-clocks-synthesis-reviews.md` (polynomial-lift proposal, Key's bound note, stable-envelope conjecture, and the fixed-power vs guarded-selection obstruction).
- `lmmx/mibz2@8ada2f4dc89223be98aacb0b05ab420f84d4d685`: `docs/journal/2026-12-05-algebra-of-computational-structures/compatible-cuts-and-equivariant-clocks-synthesis.md` (Theorem 6 codimension-2 affine-branch lower bound $\lceil (3/2)^{m-1} \rceil$, block-rotation example on $(\mathbb{F}_2^2)^m$, erosion mask kernel, and clock-tower / output separation).
- Classical bibliographic precedents (cited, not vendored):
  - E. L. Key (1976), "An Analysis of the Structure and Complexity of Nonlinear Binary Sequence Generators", *IEEE Trans. Inform. Theory* 22(6):732–736.
  - N. Zierler & W. H. Mills (1973), "Products of Linear Recurring Sequences", *J. Algebra* 27:147–157.
  - R. A. Rueppel (1986), *Analysis and Design of Stream Ciphers*, Springer-Verlag.
  - D. Coppersmith, H. Krawczyk & Y. Mansour (1994, CRYPTO '93), "The Shrinking Generator", *LNCS* 773:22–39.
  - W. Meier & O. Staffelbach (1994, EUROCRYPT '94), "The Self-Shrinking Generator", *LNCS* 950:205–214.
  - S. R. Blackburn (1999), "The Linear Complexity of the Self-Shrinking Generator", *IEEE Trans. Inform. Theory* 45(6):2073–2077.
  - B. O. Koopman (1931), *Proc. Natl. Acad. Sci.* 17(5):315–318; T. Carleman (1932), *Acta Math.* 59:63–87.

### Frozen accuracy, proof, and effort rules (`stop_test`)
- Every general law must carry a complete mathematical proof (P1–P8), explicit hypotheses, and boundary/empty cases; finite computations test and witness laws but never substitute for proof.
- No decoder benchmark and no forced universal synthesis: let the algebraic structure dictate the exact invariants and boundaries.
- Reproducible verification budget: pure Python standard-library suite `verify_all.py` running in $< 30\text{ s}$ with hard assertions on ten frozen checks **V1–V10**, deterministic RNG seeds, and exact output captured in `results.txt`.

---

## 2. Notation and objects

- $(X, T)$: finite set $X$ with bijection $T : X \to X$; optional word emission $\lambda : X \to \Sigma$.
- $B \subseteq X$: nonempty section. First-return time $\tau_B(x) = \min\{t \ge 1 : T^t(x) \in B\}$ ($x \in B$), induced map $T_B(x) = T^{\tau_B(x)}(x)$, emitted word $w_B(x) = \lambda(x)\lambda(Tx)\cdots \lambda(T^{\tau_B(x)-1}x) \in \Sigma^+$, maximum return time $R = \max_{x \in B} \tau_B(x)$.
- Pullback (Koopman) operator on $\mathbb{F}^X$: $(T^* f)(x) = f(Tx)$; induced pullback on $\mathbb{F}^B$: $(T_B^* f)(x) = f(T_B(x))$.
- Minimal $T^*$-invariant **linear observation space** of $f \in \mathbb{F}^X$:
  $$\mathcal{O}_{\mathrm{lin}}(T, f) = \mathrm{span}_{\mathbb{F}}\{(T^*)^t f : t \ge 0\}, \qquad L = \dim_{\mathbb{F}} \mathcal{O}_{\mathrm{lin}}(T, f) = \deg \mu_{T^*, f},$$
  where $\mu_{T^*, f} \in \mathbb{F}[X]$ is the monic minimal annihilating polynomial of $f$ under $T^*$. Write $\mathcal{O}_{\mathrm{lin}}(T, B) = \mathcal{O}_{\mathrm{lin}}(T, 1_B)$.
- Minimal $T^*$-invariant **observation algebra** of $B$:
  $$\mathcal{O}_{\mathrm{alg}}(T, B) = \mathbb{F}\big[(T^*)^t 1_B : t \ge 0\big] \subseteq \mathbb{F}^X.$$
- $B$-itinerary map $\iota_B : X \to \{0, 1\}^{\mathbb{Z}}$, $\iota_B(x)_t = 1_B(T^t x)$.
- Boolean polynomial ring $\mathcal{P}(\mathbb{F}_2^d) = \mathbb{F}_2[x_1, \dots, x_d]/(x_i^2 - x_i)$, filtered by algebraic degree $\mathcal{F}_0 \subset \mathcal{F}_1 \subset \dots \subset \mathcal{F}_d$, with $\mathrm{RM}(k, d) = \mathcal{F}_k$ of dimension $D_{\mathrm{RM}}(d, k) = \sum_{i=0}^k \binom{d}{i}$, and maximal ideal at zero $\mathfrak{m}_0 = \{f \in \mathcal{P}(\mathbb{F}_2^d) : f(0) = 0\}$.
- For a single linear functional $\ell \in V^* \setminus \{0\}$ ($V = \mathbb{F}_2^d$) and $A \in \mathrm{GL}_d(\mathbb{F}_2)$: linear cyclic covector space $W = \mathrm{span}_{\mathbb{F}_2}\{(A^*)^t \ell : t \ge 0\} \le V^*$, dimension $m = d_{\mathrm{obs}}(A, \ell) = \deg \mu_{A^*, \ell}$, and unobservable kernel $K = W^\perp = \bigcap_{t \ge 0} \ker((A^*)^t \ell) \le V$ ($\dim K = d - m$).

---

## 3. Proofs (P1–P8)

### P1 — Graded exterior structure of Boolean pullback and sharp recurrence return/hitting bounds (Law L1)

**Part (a): Sharp recurrence return-time and hitting-time bounds (general field $\mathbb{F}$).**
Let $(X, T)$ be a finite invertible dynamical system, $\mathbb{F}$ any field, $f \in \mathbb{F}^X$ nonzero, and $B = \{x \in X : f(x) \neq 0\}$. For any $x \in X$, the sequence $s_x(t) = f(T^t x)$ ($t \ge 0$) is purely periodic (since $T$ is a bijection on finite $X$). Its minimal recurrence polynomial $\mu_x(X) = X^{m_x} + c_{m_x-1} X^{m_x-1} + \dots + c_0$ divides $\mu_{T^*, f}(X)$ (hence $m_x \le L = \dim \mathcal{O}_{\mathrm{lin}}(T, f)$), and pure periodicity forces $c_0 \neq 0$ (indeed $\mu_x(X) \mid X^{\mathrm{ord}(T)} - 1$, whose constant term is $-1 \neq 0$).
1. *Return time ($x \in B$):* We have $s_x(0) = f(x) \neq 0$. If $\tau_B(x) > m_x$, then $s_x(1) = \dots = s_x(m_x) = 0$, so evaluating the recurrence at $t = 0$ gives $0 = s_x(m_x) + \sum_{j=1}^{m_x-1} c_j s_x(j) + c_0 s_x(0) = c_0 f(x) \neq 0$, a contradiction. Thus $\tau_B(x) \le m_x \le L$.
2. *Hitting time ($x \in X$):* Let $\Phi_L(x) = (f(x), f(Tx), \dots, f(T^{L-1}x)) \in \mathbb{F}^L$. Since $s_x$ satisfies the order-$L$ recurrence $\mu_{T^*, f}$, the $L$ initial entries $\Phi_L(x)$ uniquely determine $s_x(t)$ for all $t \ge 0$. Hence $\Phi_L(x) = 0 \iff s_x(t) = 0\ \forall t \ge 0 \iff \mathrm{orb}_T(x) \cap B = \emptyset$. When $\mathrm{orb}_T(x) \cap B \neq \emptyset$, the first nonzero coordinate of $\Phi_L(x)$ lies in $\{0, \dots, L-1\}$, so the first hitting time is $\le L - 1$.

*Boundary case:* If $B = \emptyset$, $f = 0$, $L = 0$, and $\Phi_0 = ()$ vacuously records no hits. If $B = X$ ($f = 1$), $\mu = X - 1$, $L = 1$, and $\tau_B \equiv 1$.

**Part (b): Graded exterior structure on $\mathcal{P}(\mathbb{F}_2^d)$ and affine-shift drop.**
Let $T(x) = Ax + c$ ($A \in \mathrm{GL}_d(\mathbb{F}_2)$, $c \in \mathbb{F}_2^d$). Each coordinate pulls back to an affine linear form $(T^* x_i)(x) = \sum_j a_{ij} x_j + c_i \in \mathcal{F}_1$. Because $T^*$ is a ring homomorphism of $\mathcal{P}(\mathbb{F}_2^d) = \mathbb{F}_2[x_1,\dots,x_d]/(x_i^2 - x_i)$, it preserves algebraic degree: $T^*(\mathcal{F}_j) = \mathcal{F}_j$ for every $0 \le j \le d$.
Consider the associated graded algebra $\operatorname{gr} \mathcal{P}(\mathbb{F}_2^d) = \bigoplus_{j=0}^d \mathcal{F}_j / \mathcal{F}_{j-1}$. For any linear form $\ell \in V^*$, $\ell^2 = \ell \in \mathcal{F}_1$, so in degree 2, $\ell^2 \equiv 0 \pmod{\mathcal{F}_1}$; furthermore, constant shifts $c_i \in \mathcal{F}_0$ vanish modulo $\mathcal{F}_0$. Therefore $\mathcal{F}_j / \mathcal{F}_{j-1} \cong \bigwedge^j V^*$ as a graded $\mathbb{F}_2$-algebra, and the induced action of $T^*$ on $\mathcal{F}_j / \mathcal{F}_{j-1}$ is precisely the exterior power $\bigwedge^j (A^*)$ (independent of $c$).
Consequently, if $\lambda_1, \dots, \lambda_d \in \overline{\mathbb{F}}_2^\times$ are the eigenvalues of $A$ (counted with algebraic multiplicity), then the eigenvalues of $T^*$ on $\mathrm{RM}(k, d) = \mathcal{F}_k$ are the products $\prod_{r \in S} \lambda_r$ over subsets $S \subseteq \{1, \dots, d\}$ with $|S| \le k$ (matching Key 1976 / Zierler–Mills 1973).
For any codimension-$k$ affine section $B = \{\ell_1 = \dots = \ell_k = 0\}$, $1_B = \prod_{i=1}^k (1 + \ell_i) \in \mathrm{RM}(k, d)$, giving $\mathcal{O}_{\mathrm{lin}}(T, B) \subseteq \mathrm{RM}(k, d)$ and hence $L \le D_{\mathrm{RM}}(d, k) = \sum_{i=0}^k \binom{d}{i}$.
When $T = A$ is linear ($c = 0$), $A(0) = 0$, so the maximal ideal $\mathfrak{m}_0 = \{f : f(0) = 0\}$ is $A^*$-invariant. If $0 \notin B$, then $1_B \in \mathfrak{m}_0 \cap \mathrm{RM}(k, d)$, which has codimension $1$ in $\mathrm{RM}(k, d)$, yielding the strict drop $L \le \sum_{i=1}^k \binom{d}{i} = D_{\mathrm{RM}}(d, k) - 1$.

*Remark over $\mathbb{F}_q$ ($q > 2$):* In $\mathcal{P}(\mathbb{F}_q^d) = \mathbb{F}_q[x_1, \dots, x_d]/(x_i^q - x_i)$, the relation $x_i^q = x_i$ reduces to $v^q \equiv 0$ in the associated graded algebra, giving $\operatorname{gr} \mathcal{P}(\mathbb{F}_q^d) \cong \mathrm{Sym}^\bullet(V^*)/(v^q)$. The indicator of a codimension-$k$ affine subspace is $1_B(x) = \prod_{i=1}^k (1 - \ell_i(x)^{q-1})$, which has degree $(q-1)k$; $q = 2$ is the unique prime power where $q - 1 = 1$ and the graded algebra is exterior.

*Polynomial gap-avoidance contrast:* A nonlinear feedback shift register (NFSR) of span $d$ can traverse a closed cycle avoiding $B = \{x_0 = x_1 = 0\}$ for $\Omega(\varphi^d)$ steps ($\varphi = (1+\sqrt{5})/2$), because the subgraph $G_d$ of $d$-bit strings without `00` in the de Bruijn graph $B(2, d)$ has $F_{d+2}$ vertices and supports long simple cycles closed via a single `00` bridge (verified explicitly in V10 for $d = 7, 8, 9, 10$, giving return gaps $36 > 29$, $55 > 37$, $83 > 46$, $126 > 56$). By contrast, Part (a)–(b) forces every linear system $A \in \mathrm{GL}_d(\mathbb{F}_2)$ to return to any codimension-$k$ section $B$ in at most $D_{\mathrm{RM}}(d, k) = O(d^k)$ steps. $\square$

---

### P2 — Five-level observation hierarchy and infinite strict separation family (Law L2)

For any $A \in \mathrm{GL}_d(\mathbb{F}_2)$ and codimension-$k$ affine section $B$:
1. $p(A^*) 1_B = 0 \iff p(\text{shift}) s_x = 0\ \forall x \in \mathbb{F}_2^d \iff \operatorname{lcm}_{x} \mu_x \mid p$. Thus $\mu_{A^*, 1_B} = \operatorname{lcm}_{x \in \mathbb{F}_2^d} \mu_x$, so $\max_x \mathrm{LC}(s_x) = \max_x \deg \mu_x \le \deg \mu_{A^*, 1_B} = \dim \mathcal{O}_{\mathrm{lin}}(A, B)$.
2. Since $1_B \in \mathrm{RM}(k, d)$ and $\mathrm{RM}(k, d)$ is $A^*$-invariant, $\mu_{A^*, 1_B} \mid \mu_{A^*|_{\mathrm{RM}(k, d)}}$, giving $\dim \mathcal{O}_{\mathrm{lin}}(A, B) \le \deg \mu_{A^*|_{\mathrm{RM}(k, d)}} \le D_{\mathrm{RM}}(d, k)$. Also $(A^*)^{\mathrm{ord}(A)} = I$ on $\mathbb{F}_2^{\mathbb{F}_2^d}$, so $\dim \mathcal{O}_{\mathrm{lin}}(A, B) \le \mathrm{ord}(A)$.
3. Since $\mathcal{O}_{\mathrm{lin}}(A, B) \subseteq \mathcal{O}_{\mathrm{alg}}(A, B)$, $\dim \mathcal{O}_{\mathrm{lin}}(A, B) \le \dim \mathcal{O}_{\mathrm{alg}}(A, B) = |\iota_B(\mathbb{F}_2^d)|$ (by P4 below).

**Infinite strict separation family ($d \ge 3$).** Let $P_d \in \mathrm{GL}_d(\mathbb{F}_2)$ be the companion matrix of a primitive polynomial $f_d(X)$ of degree $d \ge 3$ (period $2^d - 1$, eigenvalues $\alpha^{2^i}$ for $0 \le i < d$), and let $J_2(1)$ act on $(y_0, y_1)$ by $(y_0 + y_1, y_1)$. Set $A_d = P_d \oplus J_2(1)$ on $\mathbb{F}_2^{d+2}$ and take the codimension-2 linear section $B = \{y_0 = 0,\ x_0 + y_1 = 0\}$.
- *Orbits with $y_1 = 0$:* If $y_0 = 1$, $1_B \equiv 0$ ($\mu = 1$). If $y_0 = 0$, $1_B(A_d^t(x, 0, 0)) = 1 + x_0(P_d^t x)$. For $x = 0$, $\mu = X + 1$; for $x \neq 0$, the period is $2^d - 1$ with Hamming weight $2^{d-1} - 1$ (odd), so $\mu = (X + 1) f_d(X)$ of degree $d + 1$.
- *Orbits with $y_1 = 1$:* Here $y_0$ alternates $0 \leftrightarrow 1$ with period 2. For $x = 0$, $x_0 + y_1 = 1 \neq 0$, so $1_B \equiv 0$. For $x \neq 0$, $1_B(A_d^t(x, y_0, 1))$ equals $x_0(P_d^t x)$ at the parity where $y_0 = 0$, and $0$ at the opposite parity. Since $\sum_{m \ge 0} s_{2m} X^{2m} = (\sum_{m \ge 0} s_m X^m)^2$ over $\mathbb{F}_2$ (and $s_{2m}$ is a nonzero shift of the same $m$-sequence $s_m$ with minimal polynomial $f_d(X)$), the interleaved sequence $(s_0, 0, s_2, 0, \dots)$ has minimal polynomial $f_d(X^2) = f_d(X)^2$ of degree $2d$ (which is NOT divisible by $X + 1$, since $f_d(1) = 1$).
- Therefore:
  1. $\max_x \mathrm{LC}(1_B(A_d^t x)) = \max(1, d+1, 2d) = 2d$;
  2. $\mu_{A_d^*, 1_B} = \operatorname{lcm}((X+1)f_d(X),\ f_d(X)^2) = (X+1)f_d(X)^2$, so $\dim \mathcal{O}_{\mathrm{lin}}(A_d, B) = 2d + 1$;
  3. On $\mathrm{RM}(2, d+2)$, the graded pieces $\mathbb{F}_2 \oplus V^* \oplus \bigwedge^2 V^*$ split into three coprime primary components:
     - eigenvalue $1$ (from $1, y_0, y_1, y_0 y_1$): minimal polynomial $(X+1)^2$ (degree $2$, since $J_2(1)^2 = I$);
     - eigenvalues $\alpha^{2^i}$ (from $x_i$ and $x_i y_j$): minimal polynomial $f_d(X)^2$ (degree $2d$, since $P_d \otimes J_2(1)$ has Jordan blocks of size 2);
     - eigenvalues $\alpha^{2^i + 2^j}$ ($0 \le i < j < d$, from $\bigwedge^2 P_d$): for every $d \ge 3$, all $\binom{d}{2}$ exponents $2^i + 2^j$ are distinct integers in $\{3, \dots, 2^d - 2\}$ of Hamming weight 2, hence distinct from each other, from $0$, and from $2^r$, and $P_d$ is diagonalizable on $\bigwedge^2 (\mathbb{F}_2^d)^*$, contributing degree $\binom{d}{2}$.
     Hence $\deg \mu_{A_d^*|_{\mathrm{RM}(2, d+2)}} = 2 + 2d + \binom{d}{2}$;
  4. $D_{\mathrm{RM}}(d+2, 2) = 1 + (d+2) + \binom{d+2}{2} = \big(2 + 2d + \binom{d}{2}\big) + (d + 2)$;
  5. Distinct $B$-itineraries: $1$ all-zero itinerary (covering $\{y_1=0, y_0=1\}$ and $\{(0, 0, 1), (0, 1, 1)\}$), $2^d$ distinct itineraries on $\{y_1=0, y_0=0\}$ ($1$ all-ones plus $2^d - 1$ shifts of the $m$-sequence), and $2(2^d - 1)$ distinct itineraries on $\{y_1=1, x \neq 0\}$ (even vs odd nonzero parity distinguishes the two phases of $y_0$, and the nonzero entries recover the $m$-sequence phase). Total: $\dim \mathcal{O}_{\mathrm{alg}}(A_d, B) = 1 + 2^d + 2(2^d - 1) = 3 \cdot 2^d - 1$.

For every $d \ge 3$, $2d < 2d + 1 < 2 + 2d + \binom{d}{2} < 4 + 3d + \binom{d}{2} < 3 \cdot 2^d - 1$ (at $d = 3$: $6 < 7 < 11 < 16 < 23$). $\square$

---

### P3 — Three exact collapses strictly inside Key's bound (Law L3)

**1. Block-rotation / coordinate-permutation collapse (Theorem 6 family).**
Let $V = (\mathbb{F}_2^b)^m$ ($b \ge 1, m \ge 2$), $A(v_0, \dots, v_{m-1}) = (v_1, \dots, v_{m-1}, v_0)$, and $B_S = \{v \in V : v_j = 0\ \forall j \in S\}$ for any nonempty $S \subseteq \mathbb{Z}/m$. Let $p(S) = \min\{r \ge 1 : S + r = S \pmod m\} \mid m$ be the minimal cyclic period of $S$.
Then $(A^*)^t 1_{B_S} = 1_{B_{S + t}}$ (where $S + t$ is taken mod $m$), so $(A^*)^{p(S)} 1_{B_S} = 1_{B_S}$, giving $\dim \mathcal{O}_{\mathrm{lin}}(A, B_S) \le p(S)$. Conversely, the $p(S)$ subsets $S, S+1, \dots, S+p(S)-1$ are pairwise distinct of the same cardinality $|S|$; for each $0 \le t < p(S)$, pick $v^{(t)} \in V$ with $v^{(t)}_j = 0 \iff j \in S + t$. Then $1_{B_{S+r}}(v^{(t)}) = \delta_{r, t}$ (because $S+r \subseteq S+t \implies S+r = S+t \implies r = t$), so the $p(S)$ functions $\{1_{B_{S+t}}\}_{t=0}^{p(S)-1}$ are linearly independent over $\mathbb{F}_2$. Hence $\dim \mathcal{O}_{\mathrm{lin}}(A, B_S) = p(S) \le m$ (exact equality), independent of $b$ and $|S|$, whereas $D_{\mathrm{RM}}(bm, b|S|) = \sum_{i \le b|S|} \binom{bm}{i}$.

**2. Unipotent Jordan-block collapse (Lucas's theorem).**
Let $A = J_d(1) \in \mathrm{GL}_d(\mathbb{F}_2)$ ($d \ge 2$) act by $x_i \mapsto x_i + x_{i+1}$ ($0 \le i \le d-2$), $x_{d-1} \mapsto x_{d-1}$, and let $r = \lceil \log_2 d \rceil$ so $2^{r-1} < d \le 2^r$.
- Since $(A - I)^d = 0$, $(A - I)^{2^r} = 0$, hence $A^{2^r} = I$ in characteristic 2, so $(A^*)^{2^r} = I$ and $(A^* - I)^{2^r} = 0$ on all of $\mathbb{F}_2^{\mathbb{F}_2^d}$. Thus $\mu_{A^*|_{\mathrm{RM}(k, d)}} \mid (X + 1)^{2^r}$ for every $k$.
- For $k = 1$: $\mathrm{RM}(1, d) = \mathbb{F}_2 \oplus V^*$, on which $(A^* - I)$ kills $\mathbb{F}_2$ and has a single $d \times d$ Jordan block on $V^*$, so $\mu_{A^*|_{\mathrm{RM}(1, d)}} = (X + 1)^d$.
- For $2 \le k \le d$: consider the orbit of $e_{d-1} = (0, \dots, 0, 1)$ under $A$. By induction, $x_i(A^t e_{d-1}) = \binom{t}{d - 1 - i} \bmod 2$ for all $t \ge 0$. Set $a = d - 1 - 2^{r-1} \ge 0$ and $b = d - 2^{r-1} = a + 1 \le d - 1$. By Lucas's theorem, for $0 \le t < 2^r$ with binary expansion $t = \sum_{j=0}^{r-1} t_j 2^j$:
  $$x_a(A^t e_{d-1}) = \binom{t}{2^{r-1}} \equiv t_{r-1}, \qquad x_b(A^t e_{d-1}) = \binom{t}{2^{r-1} - 1} \equiv t_0 t_1 \cdots t_{r-2} \pmod 2.$$
  Hence the **degree-2** polynomial $f = x_a x_b \in \mathrm{RM}(2, d) \subseteq \mathrm{RM}(k, d)$ evaluates on the $2^r$-orbit of $e_{d-1}$ to $f(A^t e_{d-1}) = t_0 t_1 \cdots t_{r-1} = [t = 2^r - 1]$. Its sum over the orbit is $1 \pmod 2$, which equals $\big((A^* - I)^{2^r - 1} f\big)(e_{d-1}) = \sum_{t=0}^{2^r-1} \binom{2^r-1}{t} f(A^t e_{d-1}) = 1 \neq 0$ (since every $\binom{2^r - 1}{t}$ is odd). Therefore $\mu_{A^*|_{\mathrm{RM}(k, d)}} = (X + 1)^{2^r}$ for all $2 \le k \le d$.

**3. Subfield collapse for primitive linear maps (Moore-determinant / Singer mechanism).**
Identify $(\mathbb{F}_2^d, A)$ with $(\mathbb{F}_{2^d}, x \mapsto \alpha x)$ for a primitive element $\alpha \in \mathbb{F}_{2^d}^\times$. Because $A$ has odd order $2^d - 1$, $A^*$ is diagonalizable over $\mathbb{F}_{2^d}$ on $\mathcal{P}(\mathbb{F}_2^d)$, with eigenbasis $\{1\} \cup \{x^n : 1 \le n \le 2^d - 1\}$ (where $x^{2^d-1}$ and $1$ share eigenvalue $1$, and the $2^d - 2$ monomials $x^n$ with $1 \le n \le 2^d - 2$ have pairwise distinct eigenvalues $\alpha^n \neq 1$). The degree of $x^n$ as a Boolean polynomial is the binary Hamming weight $w_2(n)$. For any $f \in \mathcal{P}(\mathbb{F}_2^d)$ with $f(0) = c_0$ and trace/polynomial expansion $f(x) = c_0 + \sum_{n=1}^{2^d - 2} c_n x^n + c_{2^d-1} x^{2^d-1}$:
$$\dim \mathcal{O}_{\mathrm{lin}}(A, f) = \#\{1 \le n \le 2^d - 2 : c_n \neq 0\} + [c_0 \neq 0 \text{ or } c_{2^d-1} \neq 0].$$
(Wait: note that on $x \in \mathbb{F}_{2^d}$, $1 + x^{2^d-1} = 1_{\{0\}}$, which is $A^*$-invariant with eigenvalue $1$, while $1$ is also $A^*$-invariant with eigenvalue $1$; since $c_0 \cdot 1 + c_{2^d-1} x^{2^d-1}$ is a single vector in the $1$-eigenspace of $A^*$ on $\mathbb{F}_2^{\mathbb{F}_{2^d}}$, it contributes $1$ to $\dim \mathcal{O}_{\mathrm{lin}}(A, f)$ iff $c_0 \neq 0$ or $c_{2^d-1} \neq 0$! And for $k < d$, every term in $1_B$ has degree $\le k < d$, so $c_{2^d-1} = 0$, and the $1$-eigenspace contributes $1$ iff $c_0 = 1_B(0) = 1$, i.e. $0 \in B$!)

- *Codimension-2 exact law:* Let $B_{ab} = \{\mathrm{Tr}(\gamma_1 x) = a,\ \mathrm{Tr}(\gamma_2 x) = b\}$ with $\gamma_1, \gamma_2 \in \mathbb{F}_{2^d}^\times$ $\mathbb{F}_2$-independent, and let $e = [\mathbb{F}_2(\gamma_2/\gamma_1) : \mathbb{F}_2] \ge 2$ ($e \mid d$). Using $\mathrm{Tr}(\gamma x) = \sum_{r=0}^{d-1} \gamma^{2^r} x^{2^r}$ and $(x^{2^r})^2 = x^{2^{r+1 \bmod d}}$:
  $$\mathrm{Tr}(\gamma_1 x)\mathrm{Tr}(\gamma_2 x) = \mathrm{Tr}\big(\sqrt{\gamma_1\gamma_2}\, x\big) + \sum_{0 \le r_1 < r_2 < d} \big(\gamma_1^{2^{r_1}}\gamma_2^{2^{r_2}} + \gamma_1^{2^{r_2}}\gamma_2^{2^{r_1}}\big)\, x^{2^{r_1} + 2^{r_2}}.$$
  The coefficient of $x^{2^{r_1}+2^{r_2}}$ is $\gamma_1^{2^{r_1}}\gamma_2^{2^{r_1}}(u^{2^{r_2}-2^{r_1}} + 1)$ where $u = \gamma_2/\gamma_1$. This vanishes iff $u^{2^{r_2-r_1} - 1} = 1 \iff u \in \mathbb{F}_{2^{r_2-r_1}} \iff e \mid (r_2 - r_1)$. Among the $e$ residue classes mod $e$ in $\{0, \dots, d-1\}$ (each of size $d/e$), exactly $e \binom{d/e}{2} = \frac{d(d-e)}{2e}$ pairs vanish, leaving $\binom{d}{2} - \frac{d(d-e)}{2e} = \frac{d^2(e-1)}{2e}$ nonzero weight-2 terms (identical for all four cosets $B_{ab}$).
  For the weight-1 (linear) term in $1_{B_{ab}} = (1 + a + \mathrm{Tr}(\gamma_1 x))(1 + b + \mathrm{Tr}(\gamma_2 x))$:
  - $B_{00}$: coefficient is $\gamma_1 + \gamma_2 + \sqrt{\gamma_1\gamma_2} = \gamma_1(1 + u + \sqrt{u})$. Since $(1 + u + \sqrt{u})^2 = 1 + u^2 + u$, this vanishes iff $u^2 + u + 1 = 0 \iff e = 2$! Thus for $e = 2$, all $d$ weight-1 terms vanish and $\dim \mathcal{O}_{\mathrm{lin}}(A, B_{00}) = 1 + \frac{d^2}{4}$; for $e \ge 3$, all $d$ weight-1 terms survive and $\dim \mathcal{O}_{\mathrm{lin}}(A, B_{00}) = 1 + d + \frac{d^2(e-1)}{2e}$.
  - $B_{11}$: linear coefficient is $\sqrt{\gamma_1\gamma_2} \neq 0$; $B_{10}$: $\gamma_1 + \sqrt{\gamma_1\gamma_2} = \gamma_1(1 + \sqrt{u}) \neq 0$ (since $u \neq 1$); $B_{01}$: $\gamma_2 + \sqrt{\gamma_1\gamma_2} \neq 0$. Moreover $0 \notin B_{ab}$ so $c_0 = 0$. Hence all three affine cosets have exact dimension $d + \frac{d^2(e-1)}{2e}$ (which at $e = 2$ is $d + \frac{d^2}{4}$, strictly larger than $B_{00}$ by $d - 1$).

- *$\mathbb{F}_{2^k}$-hyperplane exact law ($k \mid d$, $1 \le k < d$):* Set $m = d/k \ge 2$ and $B = \{x \in \mathbb{F}_{2^d} : \mathrm{Tr}_{\mathbb{F}_{2^d}/\mathbb{F}_{2^k}}(\gamma x) = 0\}$ ($\gamma \neq 0$). Since $y \in \mathbb{F}_{2^k}$ satisfies $y^{2^k - 1} = [y \neq 0]$,
  $$1_B(x) = 1 + \left(\sum_{r=0}^{m-1} (\gamma x)^{2^{kr}}\right)^{2^k - 1} = 1 + \prod_{a=0}^{k-1} \left(\sum_{r_a=0}^{m-1} (\gamma x)^{2^{kr_a + a}}\right) = 1 + \sum_{(r_0, \dots, r_{k-1}) \in \{0,\dots,m-1\}^k} (\gamma x)^{\sum_{a=0}^{k-1} 2^{kr_a + a}}.$$
  Because the $k$ residue classes $kr_a + a \bmod k$ are pairwise distinct, every $k$-tuple $(r_0, \dots, r_{k-1}) \in \{0, \dots, m-1\}^k$ produces a **distinct** exponent $n = \sum_{a=0}^{k-1} 2^{kr_a + a}$ of Hamming weight $k$ with $1 \le n \le 2^d - 2$ (as $k < d$), and every coefficient $\gamma^n$ is nonzero. Together with the constant term $1$, $\dim \mathcal{O}_{\mathrm{lin}}(A, B) = 1 + m^k = 1 + (d/k)^k$. Since $B$ is $\mathbb{F}_{2^k}^\times$-invariant, $B \setminus \{0\}$ descends to a Singer hyperplane $\mathbb{P}^{m-2}(\mathbb{F}_{2^k}) \subset \mathbb{P}^{m-1}(\mathbb{F}_{2^k})$ of cyclic period $N = (2^d-1)/(2^k-1)$, and P1 bounds every Singer gap by $\le 1 + m^k$ (attained with equality at $m = 2$, where $N = 2^k + 1 = 1 + 2^k$ is a constant clock, and at $(m, k) = (3, 2)$, where the $(21, 5, 1)$ Singer difference set has max gap $10 = 1 + 3^2$). $\square$

---

### P4 — Algebraic duality of guarded selection (Law L4)

For any finite invertible $(X, T)$, field $\mathbb{F}$, and section $B \subseteq X$:
1. On $B$, $(T_B^* f)(x) = f(T^{\tau_B(x)} x) = \sum_{t=1}^R g_t(x) ((T^*)^t f)(x)$, where the $t$-th return-time guard is
   $$g_t = (T^*)^t 1_B \cdot \prod_{j=1}^{t-1} \big(1 - (T^*)^j 1_B\big) \quad (\text{restricted to } B).$$
2. Let $\mathcal{A} \subseteq \mathbb{F}^X$ be a finite-dimensional unital subalgebra (closed under $+, \cdot, 1$). Since $X$ is finite, $\mathcal{A}$ is a finite-dimensional reduced commutative $\mathbb{F}$-algebra generated by idempotents; by finite Stone duality, its minimal nonzero idempotents are the indicator functions $\{1_{P} : P \in \Pi\}$ of a unique partition $\Pi$ of $X$, and $\dim_{\mathbb{F}} \mathcal{A} = |\Pi|$.
3. $\mathcal{A}$ is $T^*$-invariant iff $T^{-1}(P)$ is a union of blocks of $\Pi$ for every $P \in \Pi$; since $T$ is a bijection on finite $X$, this holds iff $T$ permutes the blocks of $\Pi$, i.e. $\pi : (X, T) \twoheadrightarrow (\Pi, \overline{T})$ is a finite dynamical factor. Moreover, $1_B \in \mathcal{A}$ iff $B$ is a union of blocks of $\Pi$, i.e. $B = \pi^{-1}(\overline{B})$ (section-reflecting factor).
4. Whenever $\mathcal{A}$ is a $T^*$-invariant unital subalgebra containing $1_B$, every $(T^*)^j 1_B \in \mathcal{A}$, hence every guard $g_t \in \mathcal{A}|_B$, and for every $f \in \mathcal{A}$, $T_B^*(f|_B) = \sum_{t=1}^R g_t \cdot ((T^*)^t f)|_B \in \mathcal{A}|_B$. Since $T_B$ is a bijection on $B$, $T_B^*$ acts as an algebra automorphism of $\mathcal{A}|_B$.
5. Two points $x, y \in X$ lie in the same atom of the minimal $T^*$-invariant subalgebra $\mathcal{O}_{\mathrm{alg}}(T, B) = \mathbb{F}[(T^*)^t 1_B : t \ge 0]$ iff every generator $(T^*)^t 1_B$ takes the same value on $x$ and $y$, i.e. iff $\iota_B(x) = \iota_B(y)$. Thus $\dim_{\mathbb{F}} \mathcal{O}_{\mathrm{alg}}(T, B) = |\iota_B(X)|$ and $\dim_{\mathbb{F}} \mathcal{O}_{\mathrm{alg}}(T, B)|_B = |\iota_B(B)|$.
6. For any primitive $A \in \mathrm{GL}_d(\mathbb{F}_2)$ and hyperplane $B_c = \{\ell(x) = c\}$, every nonzero state has a distinct shift of the $m$-sequence $\ell(A^t x)$ (and $0$ has constant itinerary $c^\infty$ distinct from every nonzero $m$-sequence shift), so $\iota_{B_c}$ is injective on $\mathbb{F}_2^d$. Hence $\dim \mathcal{O}_{\mathrm{alg}}(A, B_c) = 2^d$ and $\dim \mathcal{O}_{\mathrm{alg}}(A, B_c)|_{B_c} = 2^{d-1}$ (exponential in $d$, while $\dim \mathcal{O}_{\mathrm{lin}}(A, B_c) \in \{d, d+1\}$). $\square$

---

### P5 — Universal maximal algebraic-degree blowup of hyperplane induction (Law L5)

Let $d \ge 3$ and let $A = C_f \in \mathrm{GL}_d(\mathbb{F}_2)$ be the companion matrix of any monic degree-$d$ polynomial $f(X) = X^d + \sum_{i=0}^{d-1} c_i X^i$ with $c_0 = f(0) = 1$, acting by $(x_0, \dots, x_{d-1}) \mapsto (x_1, \dots, x_{d-1}, \sum_{i=0}^{d-1} c_i x_i)$.
First, recall that for any $m \ge 2$, every bijection $F : \mathbb{F}_2^m \to \mathbb{F}_2^m$ has balanced coordinate functions (Hamming weight $2^{m-1}$, even), so the top monomial $x_1 \cdots x_m$ has ANF coefficient $\sum_{x \in \mathbb{F}_2^m} F_j(x) = 0 \pmod 2$; hence $\deg(F) \le m - 1$. For $m = d - 1 \ge 2$, $\deg(T_{B_c}) \le d - 2$.

Now consider $B_0 = \{x_0 = 0\} \cong \mathbb{F}_2^{d-1}$ with coordinates $(x_1, \dots, x_{d-1})$. For $x = (0, x_1, \dots, x_{d-1}) \in B_0$:
- If $x_1 = \dots = x_{t-1} = 1$ and $x_t = 0$ ($1 \le t \le d - 1$), then the first return to $x_0 = 0$ occurs at $\tau_{B_0}(x) = t$, with guard $g_t(x) = x_1 \cdots x_{t-1}(1 + x_t)$.
  - For $1 \le t \le d - 2$, the first output coordinate $y_1(x) = (T_{B_0}(x))_1 = s_{t+1}$ equals $x_{t+1}$, contributing $x_1 \cdots x_{t-1}(1 + x_t) x_{t+1}$.
  - For $t = d - 1$, $x = (0, 1, \dots, 1, 0)$ is a singleton, so $y_1(x)$ is a constant $a \in \mathbb{F}_2$, contributing $a \cdot x_1 \cdots x_{d-2}(1 + x_{d-1})$.
- On the remaining singleton $p = (0, 1, \dots, 1)$ (guard $g_*(x) = x_1 \cdots x_{d-1}$), $y_1(p) = b \in \mathbb{F}_2$ is a constant (whether $\tau(p) = d$ when $f(1) = 0$ or $\tau(p) = d+1$ when $f(1) = 1$), contributing $b \cdot x_1 \cdots x_{d-1}$.

Examine the coefficient of the degree-$(d-2)$ monomial $M = x_1 x_2 \cdots x_{d-3} x_{d-1}$ (for $d = 3$, $M = x_2$) in the ANF of $y_1$:
- Every term from $1 \le t \le d - 3$ uses only variables in $\{x_1, \dots, x_{t+1}\} \subseteq \{x_1, \dots, x_{d-2}\}$, never $x_{d-1}$, so contributes $0$ to $M$.
- Every term from $t = d - 1$ and from $p$ contains the factor $x_{d-2}$, which is absent from $M$, so contributes $0$ to $M$.
- The term $t = d - 2$ is $x_1 \cdots x_{d-3}(1 + x_{d-2}) x_{d-1} = M + x_1 \cdots x_{d-1}$, contributing **exactly $1$** to $M$.
Hence $[M] y_1 = 1$, proving $\deg(T_{B_0}) = d - 2$.

For $B_1 = \{x_0 = 1\}$, change variables $\tilde{x}_i = 1 + x_i$ ($1 \le i \le d-1$); the guards become $\tilde{x}_1 \cdots \tilde{x}_{t-1}(1 + \tilde{x}_t)$ and on $1 \le t \le d-2$, $y_1 = 1 + \tilde{x}_{t+1}$, so in $\tilde{x}$-coordinates the coefficient of $\tilde{x}_1 \cdots \tilde{x}_{d-3} \tilde{x}_{d-1}$ is again $1$; since an invertible affine change of variables preserves algebraic degree (and in fact preserves the top degree-$(d-2)$ monomial coefficient here), $\deg(T_{B_1}) = d - 2$.

**General-$A$ degree lower bound.** For any $A \in \mathrm{GL}_d(\mathbb{F}_2)$ and hyperplane $B_c = \{\ell(x) = c\}$, let $W = \mathrm{span}\{(A^*)^t \ell : t \ge 0\}$ have dimension $m = d_{\mathrm{obs}}(A, \ell)$ and let $K = W^\perp$. The quotient map $\pi : V \twoheadrightarrow V/K \cong \mathbb{F}_2^m$ is linear and section-reflecting ($B_c = \pi^{-1}(B_c/K)$), intertwining $A$ with the companion matrix $C_{\mu_{A^*, \ell}}$ and $T_{B_c}$ with $\overline{T}_{B_c}$ on $B_c/K$. Since $\pi|_{B_c} : B_c \to B_c/K$ is a surjective affine linear map, $\deg(T_{B_c}) \ge \deg(\overline{T}_{B_c}) = \max(1, m - 2)$.

*Degree vs. orbit-period separation:* For the pure cyclic shift $f(X) = X^d + 1$ ($d \ge 4$), $\deg(T_{B_0}) = d - 2$ (maximal!), yet $A^d = I$ implies every $A$-orbit has length dividing $d$, so every $T_{B_0}$-orbit on $B_0$ has length $\le d - 1$ (attained on $(0, 1, \dots, 1)$? No, on any weight-1 vector $(0, \dots, 0, 1)$, which visits $B_0$ exactly $d - 1$ times per $d$-cycle!). $\square$

---

### P6 — Exponential linear-complexity blowup under single hyperplane induction (Law L6)

Let $d \ge 3$ and let $A = C_f \in \mathrm{GL}_d(\mathbb{F}_2)$ be the companion matrix of any primitive polynomial $f$ of degree $d$. Let $B_1 = \{x_0 = 1\}$ (codimension $1$) and $B' = \{x_0 = 1, x_1 = 1\} \subset B_1$ (codimension $2$, indicator $x_1|_{B_1}$ on $B_1$).
1. *Ambient polynomial bound:* By nested-return induction, $(T_{B_1})_{B'} = T_{B'}$. Since $0 \notin B'$, P1 gives $\dim \mathcal{O}_{\mathrm{lin}}(A, B') \le \sum_{i=1}^2 \binom{d}{i} = \frac{d(d+1)}{2}$ and $\tau_{B'}^{(T_{B_1})}(x) \le \tau_{B'}^{(A)}(x) \le \frac{d(d+1)}{2}$.
2. *Induced exponential lower bound:* On $\mathbb{F}_2^d \setminus \{0\}$, $A$ forms a single cycle of length $2^d - 1$ whose coordinate $s_t = x_0(A^t x)$ is an $m$-sequence. Since $|B_1| = 2^{d-1}$, $T_{B_1}$ is a single cycle of length $2^{d-1}$ on $B_1$. Let $t_0 < t_1 < \dots$ be the visit times to $B_1$ ($s_{t_n} = 1$), and let $u_n = 1_{B'}(T_{B_1}^n x) = s_{t_n + 1}$.
   - Whenever $u_m = 1$, we have $s_{t_m} = 1$ and $s_{t_m + 1} = 1$, which forces the very next visit to $B_1$ to be $t_{m+1} = t_m + 1$.
   - By induction, $r$ consecutive ones $u_m = u_{m+1} = \dots = u_{m+r-1} = 1$ occur if and only if $s_{t_m} = s_{t_m+1} = \dots = s_{t_m+r} = 1$ (a run of $r + 1$ consecutive ones in $(s_t)$).
   - Setting $r = d - 1$: in an $m$-sequence of degree $d$, the state $(1, 1, \dots, 1)$ of $d$ consecutive ones occurs **exactly once** per period $2^d - 1$. Therefore, the pattern $1^{d-1}$ occurs **exactly once** per cycle of length $2^{d-1}$ in $(u_n)$.
   - Consequently, no proper divisor of $2^{d-1}$ can be a period of $(u_n)$, so the least period of $(u_n)$ is **exactly $2^{d-1}$**.
   - Over $\mathbb{F}_2$, $(X^{2^{d-1}} + 1) = (X + 1)^{2^{d-1}}$, so the minimal polynomial of $(u_n)$ is $(X + 1)^L$ for some $1 \le L \le 2^{d-1}$. If $L \le 2^{d-2}$, then $(X + 1)^L \mid (X + 1)^{2^{d-2}} = X^{2^{d-2}} + 1$, forcing period $\mid 2^{d-2}$, a contradiction. Also the Hamming weight of $(u_n)$ over one period is $|B'| = 2^{d-2}$ (even for $d \ge 3$), so $(1 + X + \dots + X^{2^{d-1}-1}) = (X+1)^{2^{d-1}-1}$ annihilates $(u_n)$, giving $L \le 2^{d-1} - 1$.
   - Hence $2^{d-2} + 1 \le \dim \mathcal{O}_{\mathrm{lin}}(T_{B_1}, B') \le 2^{d-1} - 1$. (Identifying $A$ with $A^2$ via Frobenius conjugacy shows $(u_n)$ is a phase-shifted 1-self-shrinking sequence, so Blackburn's 1999 tighter upper bound $2^{d-1} - (d-2)$ also applies; verified in V6 for $d = 3 \dots 12$.) $\square$

---

### P7 — Complete exact classification of affine hyperplane inductions (Law L7 & Construction C3)

Let $A \in \mathrm{GL}_d(\mathbb{F}_2)$ ($d \ge 1$), $\ell \in V^* \setminus \{0\}$, $c \in \{0, 1\}$, $B_c = \{\ell(x) = c\}$, $W = \mathrm{span}\{(A^*)^t \ell : t \ge 0\}$, $m = \dim W = \deg \mu$ ($\mu = \mu_{A^*, \ell}$), and $K = W^\perp$ ($\dim K = d - m$). Choose any linear splitting $V = S \oplus K$ ($S \cong V/K \cong \mathbb{F}_2^m$), writing $x = (y, k)$ with $y \in \mathbb{F}_2^m$, $k \in K$, and
$$A(y, k) = (\overline{A} y,\ A_K k + \phi(y)),$$
where $\overline{A} = C_\mu$, $A_K = A|_K \in \mathrm{GL}(K)$, and $\phi : \mathbb{F}_2^m \to K$ is linear. Because $B_c$ depends only on $y$, the return time $\tau(y, k) = \tau(y)$ depends only on $y \in B_c/K$, and
$$T_{B_c}(y, k) = \Big(\overline{T}_{B_c}(y),\ A_K^{\tau(y)} k + \Phi(y)\Big), \qquad \Phi(y) = \sum_{j=0}^{\tau(y)-1} A_K^{\tau(y)-1-j} \phi(\overline{A}^j y).$$
A map of the form $(y, k) \mapsto (\overline{T}(y), L(y) k + \Phi(y))$ on $(B_c/K) \times K$ is affine iff:
(i) $\overline{T}_{B_c}$ is affine on $B_c/K$;
(ii) $L(y) = A_K^{\tau(y)}$ is **independent of $y \in B_c/K$** (any $y$-variation in $L(y)$ produces bilinear terms $y_i k_r$ of degree $\ge 2$); and
(iii) $\Phi : B_c/K \to K$ is affine.

Now examine all cases for $m = d_{\mathrm{obs}}(A, \ell)$:
- **$m \ge 4$:** By P5, $\deg(\overline{T}_{B_c}) = m - 2 \ge 2$, violating (i). Never affine.
- **$m = 1$:** $A^* \ell = \ell$, so $\tau \equiv 1$ and $T_{B_c} = A|_{B_c}$ is always affine.
- **$m = 2$:** $|B_c/K| = 2$, so every function $B_c/K \to K$ (and every bijection of $B_c/K$) is automatically affine: (i) and (iii) hold unconditionally! Only (ii) binds: $A_K^{t_1 - t_0} = \mathrm{id}_K$, where $\{t_0, t_1\}$ are the two return times of $C_\mu$ on $B_c/K$. For the two invertible degree-2 polynomials:
  - $\mu(X) = X^2 + 1$: return times are $\{1, 2\}$ for both $c = 0, 1$, so $\Delta t = 1$ ($A_K = \mathrm{id}_K$).
  - $\mu(X) = X^2 + X + 1$: on $c = 0$, $(0,0) \mapsto \tau=1$ and $(0,1) \to (1,1) \to (1,0) \to (0,1)$ gives $\tau = 3$, so $\Delta t = 2$ ($A_K^2 = \mathrm{id}_K$); on $c = 1$, $(1,1) \to (1,0)$ ($\tau = 1$) and $(1,0) \to (0,1) \to (1,1)$ ($\tau = 2$), so $\Delta t = 1$ ($A_K = \mathrm{id}_K$).
- **$m = 3$:** $B_c/K \cong \mathbb{F}_2^2$ has 4 elements; every bijection of $\mathbb{F}_2^2$ is affine, so (i) holds automatically. For all four invertible degree-3 polynomials ($\mu(X) \in \{X^3+X+1, X^3+X^2+1, X^3+1, X^3+X^2+X+1\}$) and both $c \in \{0, 1\}$, direct inspection of the 4 points of $\{y_0 = c\} \subset \mathbb{F}_2^3$ shows $\tau$ takes both $1$ and $2$ (hence $\gcd\{\tau(y) - \tau(y')\} = 1$). Therefore condition (ii) holds iff $A_K = \mathrm{id}_K$.
  Assuming $A_K = \mathrm{id}_K$, $\Phi(y) = \sum_{j=0}^{\tau(y)-1} \phi(\overline{A}^j y)$ is a function $\mathbb{F}_2^2 \to K$. A function on $\mathbb{F}_2^2$ is affine iff its unique quadratic term $y_1 y_2$ vanishes, i.e. iff $\sum_{y \in B_c/K} \Phi(y) = 0 \in K$.
  As $y$ ranges over $B_c/K$, the excursion segments $\{\overline{A}^j y : 0 \le j < \tau(y)\}$ partition $U_c = \bigcup_{y \in B_c/K} \mathrm{orb}_{\overline{A}}(y)$, the union of all $\overline{A}$-orbits meeting $B_c/K$. Since $\phi$ is linear on $\mathbb{F}_2^3$, $\sum_{v \in \mathbb{F}_2^3} \phi(v) = 0$, so
  $$\sum_{y \in B_c/K} \Phi(y) = \sum_{v \in U_c} \phi(v) = \sum_{v \in \mathbb{F}_2^3 \setminus U_c} \phi(v).$$
  A point $v \in \mathbb{F}_2^3$ lies in $\mathbb{F}_2^3 \setminus U_c$ iff its entire $\overline{A}$-orbit lies in $\{y_0 = 1 - c\}$, i.e. iff $v = (1 - c, 1 - c, 1 - c)$ is fixed by $\overline{A}$!
  - If $c = 1$: $1 - c = 0$, so $\mathbb{F}_2^3 \setminus U_1 = \{(0, 0, 0)\}$, and $\phi(0, 0, 0) = 0$ ALWAYS. Thus $T_{B_1}$ is affine iff $A_K = \mathrm{id}_K$.
  - If $c = 0$: $(1, 1, 1)$ is fixed by $C_\mu$ iff $\sum_{i=0}^2 c_i = 1 \iff \mu(1) = 1 + \sum_{i=0}^2 c_i = 0$. When $\mu(1) = 1$, $\mathbb{F}_2^3 \setminus U_0 = \emptyset$ and the sum is $0$ automatically. When $\mu(1) = 0$, $\mathbb{F}_2^3 \setminus U_0 = \{(1, 1, 1)\}$, so the sum equals $\phi(1, 1, 1)$. For ANY lift $\tilde{p} \in \pi^{-1}(1, 1, 1)$, $A\tilde{p} - \tilde{p} = \phi(1, 1, 1)$ (independent of the lift because $A_K = \mathrm{id}_K$), so $\phi(1, 1, 1) = 0 \iff (1, 1, 1) \in \pi(\ker(A - I))$.

**Polynomial-time complexity of C3:** Computing $W, \mu$ (Krylov on $A^* \ell$), $K = W^\perp$ (RREF), $A^{\Delta t}|_K$, and $\tilde{p}$ (linear solve) uses only $O(d^3)$ bit operations ($O(d^2)$ word ops for $d \le 64$). When affine, evaluating $T_{B_c}$ on one basepoint $p_0 \in B_c$ and $d - 1$ basis shifts $p_0 + b_j$ (each taking at most $\tau \le 4$ matrix-vector products since $m \le 3$) constructs the exact affine formula on all $2^{d-1}$ points of $B_c$ in $O(d^3)$ bit ops. $\square$

---

### P8 — Constant-on-orbits stability and separation of dimension bounds from computational cost (Law L8 & Constructions C1–C2)

1. **Constant-on-orbits clock sufficiency:** Suppose on $(X, T)$ with section $B$, the return time $\tau_B$ is constant on each $T_B$-orbit, taking values in a finite set $S \subset \mathbb{Z}_{>0}$, so $B = \bigsqcup_{r \in S} B_r$ with each $B_r = \{x \in B : \tau_B(x) = r\}$ invariant under $T_B$. Then the guards $g_r = 1_{B_r}$ satisfy $T_B^* g_r = g_r$ (central idempotents commuting with $T_B^*$). For any $T^*$-invariant linear subspace $\mathcal{V} \subseteq \mathbb{F}^X$, the finite-rank space $\mathcal{W} = \bigoplus_{r \in S} g_r (\mathcal{V}|_{B_r})$ satisfies $T_B^*(g_r f|_B) = g_r ((T^*)^r f)|_B \in g_r (\mathcal{V}|_{B_r})$, so $\mathcal{W}$ is $T_B^*$-invariant of dimension $\le |S| \cdot \dim \mathcal{V}$.
2. **Conditioned-linear return dissolves Theorem 6's affine-branch obstruction:** On $(\mathbb{F}_2^d, A, \lambda: \mathbb{F}_2^d \to \mathbb{F}_2^r)$ with codimension-$k$ affine section $B$, conditioned on the return time $\tau \in \{1, \dots, R\}$ ($R \le L = \dim \mathcal{O}_{\mathrm{lin}}(A, B) \le D_{\mathrm{RM}}(d, k)$), BOTH the destination $T_B(x) = A^\tau x$ AND the emitted word $w_B(x) = (\lambda(x), \lambda(Ax), \dots, \lambda(A^{\tau-1}x))$ are single linear operators of $x$, requiring at most $R \le L$ precomputed linear transitions regardless of how many disjoint affine flats are required to tile the non-affine cell $C_\tau$ (which Theorem 6 shows can exceed $\lceil (3/2)^{m-1} \rceil$).
3. **Why lift dimension is not computational cost:**
   - Initializing $\Phi_L(x) = (1_B(A^t x))_{0 \le t < L}$ from $x \in \mathbb{F}_2^d$ already performs $L$ evaluations of $1_B(A^t x)$, which equals or exceeds the $\tau_B(x) \le L$ steps of direct $d$-bit simulation (which requires only $d$ bits of state vs $d + L$ bits for the lifted register).
   - The lifted register $\Phi_L(x)$ tracks only $B$-membership (timing) and forgets every state distinction in the unobservable kernel (exemplified by Dot's arbitrary-return clock tower $X = \mathbb{Z}/h \times [m]$, where $\dim \mathcal{O}_{\mathrm{lin}} = h$, $\dim \mathcal{O}_{\mathrm{alg}}|_B = 1$, yet $T_B$ is an arbitrary permutation of $[m]$ and emission on $\mathbb{Z}/2 \times [m]^2$ produces $m^2$ words).
   - For coordinate/block permutations (Theorem 6, $d = 2m$, $k = 2|S|$), the erosion mask kernel computes the full $m$-bit hit vector simultaneously in $O(|S|)$ bitwise word ops using $d = 2m$ bits of state, whereas $D_{\mathrm{RM}}(2m, 2|S|)$ grows as $\binom{2m}{2|S|}$ (e.g. $83{,}278{,}001$ at $m = 32, |S| = 3$ vs $L \le 32$ and $64$ bits of state!). $\square$

---

## 4. Verification summary (`verify_all.py` / `results.txt`)

All ten frozen checks pass deterministically (`python3 verify_all.py`, runtime $8.9\text{ s}$):
- **V1:** 450 random linear systems ($d \in \{4, 5, 6\}$, $k \in \{1, 2, 3\}$, linear & shifted cosets) checked on all $2^d$ states for $\tau_B \le L$, exact hitting-time zero test, and affine-shift drop $L \le D_{\mathrm{RM}} - 1$; plus $\mathbb{F}_3^3$ codimension 1 & 2 degree-$(q-1)k$ checks (`dim O_lin = 7 <= 10`, `13 <= 23`).
- **V2:** Infinite 5-level strict separation family $P_d \oplus J_2(1)$ verified for $d = 3, 4, 5, 6$: $(6, 7, 11, 16, 23)$, $(8, 9, 16, 22, 47)$, $(10, 11, 22, 29, 95)$, $(12, 13, 29, 37, 191)$.
- **V3:** All three collapse laws verified: Theorem 6 block rotation $\dim \mathcal{O}_{\mathrm{lin}} = p(S)$ ($m = 2 \dots 5$ exhaustive, $m = 32$ exact); $J_d(1)$ on $\mathrm{RM}(k, d)$ ($d = 2 \dots 7$, all $1 \le k \le d$); codimension-2 subfield formula across all 18 $(d, e \mid d)$ pairs ($d \in \{4, 6, 8, 9, 10, 12\}$) and $\mathbb{F}_{2^k}$-hyperplane law $1 + (d/k)^k$ with Singer gap bounds across 10 $(d, k)$ pairs (up to $d = 12, k = 4$: $82$ vs Key's $794$, Singer max gap $62$).
- **V4:** Guarded-algebra duality & $2^{d-1}$ blowup verified for $d = 3 \dots 8$ plus explicit $T_B^*$-atom permutation check on $P_3 \oplus P_3$.
- **V5:** Universal maximal algebraic degree $\deg(T_{B_0}) = \deg(T_{B_1}) = d - 2$ and monomial $[x_1 \cdots x_{d-3} x_{d-1}] y_1 = 1$ verified exhaustively over all 124 invertible companion polynomials for $d = 3 \dots 7$ ($248$ cases) plus pure cyclic shift $X^d + 1$ ($d = 4 \dots 10$).
- **V6:** Exponential linear-complexity blowup $2^{d-2} + 1 \le \dim \mathcal{O}_{\mathrm{lin}}(T_{B_1}, B') \le 2^{d-1} - (d-2)$ verified for $d = 3 \dots 12$ (e.g. $d = 12$: ambient $\le 78$ vs induced $2{,}038$, linear-hyperplane $B_0$ reaching $2{,}046$).
- **V7:** Exact affine-induction classification L7 / C3 verified exhaustively over all $20{,}160 \times 2 = 40{,}320$ pairs in $\mathrm{GL}_4(\mathbb{F}_2)$ (0 errors; $B_0$: $6{,}496$ affine / $13{,}664$ nonaffine; $B_1$: $7{,}168$ affine / $12{,}992$ nonaffine), $1{,}300$ pairs in $\mathrm{GL}_5(\mathbb{F}_2)$, $1{,}460$ pairs in $\mathrm{GL}_6(\mathbb{F}_2)$, and polynomial-time high-$d$ tests at $d = 16, 32, 64$.
- **V8:** Constant-on-orbits central-idempotent module stability ($h_1 = 2, h_2 = 3$) and arbitrary-return clock-tower separation ($h = 3, m = 8$) verified.
- **V9:** 3-way exact agreement of Direct, Conditioned-Jump (C1/C2), and Mask-Kernel executors verified on block rotations ($m = 2 \dots 5$ exhaustive, $m = 16, 32$ sampled with $k = 2, 6$; at $m = 32, k = 6$: $D_{\mathrm{RM}} = 83{,}278{,}001$ vs $L \le 32$ and $64$ bits of state) and dense primitive LFSRs ($d = 4, 6, 8$).
- **V10:** Explicit closed span-$d$ NFSR cycles with all cyclic $d$-bit windows distinct and `00`-return gap exceeding $D_{\mathrm{RM}}(d, 2)$ verified for $d = 7, 8, 9, 10$ ($36 > 29$, $55 > 37$, $83 > 46$, $126 > 56$).

---

## 5. Open questions

1. **Exact codimension-$k \ge 2$ affine-induction classification:** Extend L7 / C3 from hyperplanes ($k = 1$) to arbitrary codimension-$k$ affine sections $B = \{\ell_1 = \dots = \ell_k = 0\}$ (where $m = \dim \mathrm{span}\{(A^*)^t \ell_i\}$ and the induced map on $B/K \cong \mathbb{F}_2^{m-k}$ can stay affine whenever $m - k \le 2$, or on special constant-clock codimension-$k$ sections such as $d = 2k$ $\mathbb{F}_{2^k}$-hyperplanes!).
2. **Tightness of maximum return time $\max_{x \in B} \tau_B(x)$ vs $\dim \mathcal{O}_{\mathrm{lin}}(A, B)$ for $k \ge 2$:** For $k = 1$, $\max \tau_B = \dim \mathcal{O}_{\mathrm{lin}}$ is attained; for $k = 2$ on primitive LFSRs, V9–V10 observed $\max \tau_B = 11, 15, 20, 23, 22, 27$ for $d = 4, 6, 7, 8, 9, 10$ (well below $D_{\mathrm{RM}}(d, 2) = 11, 22, 29, 37, 46, 56$). Determine the exact asymptotic growth rate of $\max_{A \text{ prim}} \max_{x \in B} \tau_B(x)$ for fixed $k \ge 2$ as $d \to \infty$ (does it grow as $\Theta(d^k)$ or strictly slower?).
3. **Extension to $\mathbb{F}_q$ ($q > 2$) for L5–L7:** Over $\mathbb{F}_q$, bijections on $\mathbb{F}_q^{d-1}$ have maximal degree $(q-1)(d-1) - 1$; determine the exact algebraic degree of hyperplane induction for companion matrices over $\mathbb{F}_q$ and the exact threshold $m_0(q)$ for affine hyperplane induction.
4. **Second-reader review:** Independent check of proofs P1–P8 and executable code `obs_envelopes.py` / `verify_all.py`.
