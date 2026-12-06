```toml
id = "multiletter-local-cycle-compatibility"
kind = "law"
notation = "A = {a_1 < ... < a_k}; n = (n_1, ..., n_k); B_c; Phi; L_n([w]) = (pi_1, ..., pi_k); rev_m, fwd_m; M_{c,d}; Glob, PW-bin, Adj-bin, Glob-sub, Glob-mono"
standing = "independently-proved"   # Theorems 1-7 proved here; overlap conjecture (PW-bin => Glob when m_{c-1}+m_c > n_c) is conjecture + computational-evidence; see 'Standing by part'
statement = "In the Gessel-Reutenauer / BWT setting, the local first-return cyclic-order map L_n from primitive necklaces of Parikh vector n to tuples of local cycles is universally injective for k <= 2 (giving |im(L_{(na,nb)})| = |N_prim(na,nb)|) and never injective for k >= 3. For k >= 3, global realisability fails to imply pairwise binary realisability (PW-bin is empty whenever n_b >= n_a + n_c + 1, and binary-impossible pairs are catalysed by a third letter with sharp position-dependent thresholds n_c >= m - 2 outer vs n_b >= 2m - 5 middle for (rev_m, fwd_m)). Conversely, balanced adjacent binary realisability (m_{c-1} + m_c = n_c) guarantees global realisability via an explicit tridiagonal Chain Splice, and strict inclusions Glob-mono < Glob-sub < PW-bin hold."
hypotheses = ["A = {a_1 < ... < a_k} totally ordered finite alphabet", "Parikh vector n = (n_1, ..., n_k) with n_c >= 1 and total length n = sum n_c", "Primitive necklaces (conjugacy classes of primitive words), corresponding to single n-cycles Phi increasing on each block B_c"]
sources = [
  "I. M. Gessel and C. Reutenauer (1993), Counting permutations with given cycle structure and descent set, J. Combin. Theory Ser. A 64(2), 189-215 (DOI 10.1016/0097-3165(93)90095-P): bijection between multisets of primitive necklaces and permutations by cycle structure and descent set; exact theorem numbers not re-read from print",
  "M. Burrows and D. J. Wheeler (1994), A block-sorting lossless data compression algorithm, DEC SRC Research Report 124: BWT and LF-mapping",
  "M. Crochemore, J. Desarmenien, and D. Perrin (2005), A note on the Burrows-Wheeler transformation, Theor. Comput. Sci. 332(1-3), 567-572 (DOI 10.1016/j.tcs.2004.11.014, arXiv:cs/0502073): explicit identification of the BWT standard permutation with Gessel-Reutenauer on primitive necklaces",
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino (2007), An extension of the Burrows-Wheeler transform, Theor. Comput. Sci. 387(3), 298-312: eBWT on multisets of primitive necklaces",
  "cow (Lothaire 1983/1997, ch. 1 & ch. 5) for Lyndon words and conjugacy; printed locators not re-read here"
]
dependencies = ["library/constructions/local-cycle-fibre-enumeration.md"]
evidence = [
  "research/transformations-and-realisations/multiletter-local-cycles-and-fibres/log.md",
  "research/transformations-and-realisations/multiletter-local-cycles-and-fibres/local_cycles.py",
  "research/transformations-and-realisations/multiletter-local-cycles-and-fibres/verify_all.py",
  "research/transformations-and-realisations/multiletter-local-cycles-and-fibres/results.txt",
  "research/transformations-and-realisations/multiletter-local-cycles-and-fibres/findings.tsv"
]
```

# Multi-letter local cyclic orders: injectivity, compatibility, catalysis, and splicing

## Setting and notation

Let $A = \{a_1 < a_2 < \dots < a_k\}$ be a totally ordered finite alphabet and let $\mathbf{n} = (n_1, \dots, n_k) \in \mathbb{Z}_{\ge 1}^k$ be a Parikh vector of total length $n = \sum_{c=1}^k n_c$. Partition $[n] := \{0, 1, \dots, n - 1\}$ into consecutive **first-letter blocks**
$$B_c = [s_c,\, s_c + n_c), \qquad s_c = \sum_{j < c} n_j, \qquad |B_c| = n_c,$$
and identify each $B_c$ order-isomorphically with $[n_c] = \{0, \dots, n_c - 1\}$ via local rank $r(x) = x - s_c$.

A permutation $\Phi \in S_n$ is a **block-monotone $n$-cycle** for $\mathbf{n}$ if:
1. $\Phi$ is a single $n$-cycle on $[n]$; and
2. for every $c \in \{1, \dots, k\}$ and all $x, y \in B_c$, $x < y \implies \Phi(x) < \Phi(y)$ (equivalently $\operatorname{Des}(\Phi) \subseteq \{s_2 - 1, \dots, s_k - 1\}$).

**Ambient bijection (Gessel–Reutenauer 1993; Crochemore–Désarménien–Perrin 2005; independently proved here for self-containment).** Block-monotone $n$-cycles $\Phi$ are in canonical bijection with the set $\mathcal{N}_{\mathrm{prim}}(\mathbf{n})$ of **primitive necklaces** (equivalently Lyndon words) of Parikh vector $\mathbf{n}$:
- *Forward:* Sort the $n$ distinct cyclic rotations of a primitive word $w$ lexicographically as $R_0 < \dots < R_{n-1}$, and let $\Phi(i) = j$ iff $R_j$ is the left cyclic shift of $R_i$ by one letter. Since $R_i = c u < c v = R_j$ in $B_c$ implies $u < v$ and $u \neq v$, $R_{\Phi(i)} = u c < v c = R_{\Phi(j)}$, so $\Phi$ is block-monotone; primitivity makes $\Phi$ a single $n$-cycle.
- *Inverse:* Let $\ell : [n] \to A$ assign $\ell(x) = a_c$ for $x \in B_c$, and set $w(\Phi) = \ell(0)\ell(\Phi(0))\cdots\ell(\Phi^{n-1}(0))$. For any $x < y$ in $[n]$, let $R'_x = \ell(x)\ell(\Phi(x))\cdots$ be the infinite periodic word along the cycle. If $R'_x = R'_y$, then $\ell(\Phi^t(x)) = \ell(\Phi^t(y))$ for all $t \ge 0$, so block-monotonicity propagates $x < y \implies \Phi^t(x) < \Phi^t(y)$ for all $t \ge 0$. Writing $y = \Phi^d(x)$ ($0 < d < n$) gives $x < \Phi^d(x) < \Phi^{2d}(x) < \dots$, impossible on finite $[n]$. Thus $R'_x \neq R'_y$, the word $w(\Phi)$ is primitive, and at the first index $t$ where $\ell(\Phi^t(x)) \neq \ell(\Phi^t(y))$ block-monotonicity forces $\Phi^t(x) < \Phi^t(y)$ and hence $\ell(\Phi^t(x)) < \ell(\Phi^t(y))$, so $R'_x < R'_y$. Therefore $0 < 1 < \dots < n-1$ is literally the lexicographic rotation order of $w(\Phi)$ and $R'_0 = w(\Phi)$ is its Lyndon representative.

**Block-transition matrix.** Because $\Phi$ is strictly increasing on each $B_c$, each block $B_c$ partitions into $k$ contiguous sub-intervals $S_{c,1} < S_{c,2} < \dots < S_{c,k}$ where $S_{c,d} = \{x \in B_c : \Phi(x) \in B_d\}$. Its size $M_{c,d} = |S_{c,d}|$ forms a nonnegative integer matrix $M = (M_{c,d})$ with row and column sums equal to $\mathbf{n}$ ($\sum_d M_{c,d} = \sum_d M_{d,c} = n_c$), whose off-diagonal support is strongly connected for $k \ge 2$. Let $T_{c,d} = \Phi(S_{c,d}) \subseteq B_d$ (so $T_{c,d}$ is the set of rows in $B_d$ whose BWT last-column letter is $a_c$).

**Local first-return cycles.** For each $c$, the **local first-return map** $\pi_c : [n_c] \to [n_c]$ is defined by
$$\pi_c(r) = \Phi^{t(r)}(s_c + r) - s_c, \qquad t(r) = \min\{t \ge 1 : \Phi^t(s_c + r) \in B_c\}.$$
Since $\Phi$ is a single $n$-cycle, $\pi_c \in \mathrm{Cyc}(n_c)$ is a single $n_c$-cycle. This defines the **local-cycle projection**
$$\mathcal{L}_{\mathbf{n}} : \mathcal{N}_{\mathrm{prim}}(\mathbf{n}) \longrightarrow \mathcal{C}(\mathbf{n}) := \prod_{c=1}^k \mathrm{Cyc}(n_c), \qquad [w] \longmapsto (\pi_1, \dots, \pi_k).$$

**Distinguished cycles.** On $[m]$ ($m \ge 1$), write $\mathrm{fwd}_m(x) = (x + 1) \bmod m = (0\,1\,\dots\,m-1)$ and $\mathrm{rev}_m(x) = (x - 1) \bmod m = (0\,m-1\,\dots\,1)$.

**Compatibility classes for $\boldsymbol{\pi} = (\pi_1, \dots, \pi_k) \in \mathcal{C}(\mathbf{n})$ ($k \ge 3$):**
- $\text{Glob}(\mathbf{n}) := \operatorname{im}(\mathcal{L}_{\mathbf{n}})$ (globally realisable).
- $\text{PW-bin}(\mathbf{n})$: for every $1 \le c < d \le k$, $(\pi_c, \pi_d) \in \operatorname{im}(\mathcal{L}_{(n_c, n_d)})$ (pairwise binary realisable).
- $\text{Adj-bin}(\mathbf{n})$: for every adjacent pair $1 \le c \le k - 1$, $(\pi_c, \pi_{c+1}) \in \operatorname{im}(\mathcal{L}_{(n_c, n_{c+1})})$.
- $\text{Glob-sub}(\mathbf{n})$: realised by some $[w] \in \mathcal{N}_{\mathrm{prim}}(\mathbf{n})$ such that for every $c < d$, erasing all letters outside $\{a_c, a_d\}$ from $w$ yields a primitive binary necklace with $\mathcal{L}_{(n_c, n_d)}([w|_{\{a_c, a_d\}}]) = (\pi_c, \pi_d)$.
- $\text{Glob-mono}(\mathbf{n})$: realised by some $\Phi$ whose induced first-return map $\Phi_{c,d}$ on $B_c \cup B_d$ is block-monotone on both $B_c$ and $B_d$ for every $c < d$.

**Alphabet-reversal symmetry.** Replacing $a_c \mapsto a_{k+1-c}$ reverses lexicographic rotation order without changing cyclic positions, inducing a bijection between $\mathcal{N}_{\mathrm{prim}}(n_1, \dots, n_k)$ and $\mathcal{N}_{\mathrm{prim}}(n_k, \dots, n_1)$ that sends $(\pi_1, \dots, \pi_k) \mapsto (\bar{\pi}_k, \dots, \bar{\pi}_1)$ where $\bar{\pi}_c(r) = (n_c - 1) - \pi_c(n_c - 1 - r)$. All five classes above are equivariant under alphabet reversal.

---

## Standing by part

| Result | Standing |
|---|---|
| Ambient Gessel–Reutenauer / BWT bijection | `source-stated` (Gessel–Reutenauer 1993; Crochemore–Désarménien–Perrin 2005) and `independently-proved` |
| Theorem 1 (Global Binary Injectivity & Corollaries 1a–1c) | `independently-proved`; also checked exhaustively for $n \le 20$ ($62{,}047$ necklaces with $n_a \ge n_b$) |
| Theorem 2 (Sharp Binary-vs-Multiletter Injectivity Dichotomy) | `independently-proved`; checked on all $207$ Parikh vectors with $k \in \{3, 4\}, n \le 9$ |
| Theorem 3 (Empty Pairwise-Compatible Set Theorem & $m_{ab}+m_{bc} \ge n_b$) | `independently-proved` |
| Theorem 4 (Outer-Catalysis Threshold $n_c \ge m - 2$ for $(\mathrm{rev}_m, \mathrm{fwd}_m)$) | `independently-proved`; checked $m=3..5$ (necessity) and $m=3..10$ (sufficiency) |
| Theorem 5 (Middle-Catalysis Threshold $n_b \ge 2m - 5$ for $(\mathrm{rev}_m, \mathrm{fwd}_m)$) | `independently-proved`; checked $m=3..5$ (necessity) and $m=3..10$ (sufficiency) |
| Theorem 6 (Chain Splice Theorem) | `independently-proved`; checked on $23$ ternary and $1$ quaternary balanced instances |
| Theorem 7 (Strict Hierarchy $\text{Glob-mono} \subsetneq \text{Glob-sub} \subsetneq \text{PW-bin}$) | `independently-proved` with verified minimal witnesses |
| Conjecture 8 ($\text{PW-bin} \subseteq \text{Glob}$ and $\text{Adj-bin} \subseteq \text{Glob}$ in the overlap regime $m_{c-1}+m_c > n_c$) | `conjecture` + `computational-evidence` ($0$ counterexamples across $165+$ Parikh vectors, $500+$ $\text{PW-bin}$ tuples up to $n = 18$) |

---

## Lemma 0 (Boundary exceedances on extreme blocks)

For any $k \ge 2$ and any block-monotone $n$-cycle $\Phi$ (in fact any block-monotone permutation with no monochromatic cycles inside $B_1$ or $B_k$):
1. Every $x \in S_{1,1}$ satisfies $\Phi(x) = \pi_1(x) > x$ (local ranks in $B_1$).
2. Every $y \in S_{k,k}$ satisfies $\Phi(y) = \pi_k(y) < y$ (local ranks in $B_k$).

*Proof.* For $x \in S_{1,1}$, the rotation $R_x$ begins with $a_1^r a_d \cdots$ for some $r \ge 2$ and $d > 1$ (since the cycle is not monochromatic). Then $R_{\Phi(x)} = a_1^{r-1} a_d \cdots$ differs from $R_x$ at 0-based index $r - 1$, where $a_1 < a_d$, so $R_x < R_{\Phi(x)}$, i.e., $x < \Phi(x)$. Symmetrically, for $y \in S_{k,k}$, $R_y = a_k^r a_d \cdots$ ($r \ge 2, d < k$) and $R_{\Phi(y)} = a_k^{r-1} a_d \cdots < R_y$ since $a_d < a_k$, so $\Phi(y) < y$. $\square$

---

## Theorem 1 (Global Binary Injectivity)

For every binary Parikh vector $(n_a, n_b) \in \mathbb{Z}_{\ge 1}^2$, the local-cycle map
$$\mathcal{L}_{(n_a, n_b)} : \mathcal{N}_{\mathrm{prim}}(n_a, n_b) \longrightarrow \mathrm{Cyc}(n_a) \times \mathrm{Cyc}(n_b)$$
is **injective**. More generally, any two block-monotone permutations $\Phi_1, \Phi_2$ on $B_a \sqcup B_b$ having no monochromatic cycles and inducing the same pair of first-return permutations $(\pi_a, \pi_b)$ are equal.

*Proof.* Let $m_i = M_{a,b}^{(i)} = M_{b,a}^{(i)} \in \{1, \dots, \min(n_a, n_b)\}$ be the run count of $\Phi_i$ ($i = 1, 2$), using local ranks on $B_a = [n_a]$ and $B_b = [n_b]$.

- **Case $m_1 = m_2 = m$.** Then $S_{aa}^{(1)} = S_{aa}^{(2)} = \{0, \dots, n_a - m - 1\}$, on which $\Phi_1 = \pi_a = \Phi_2$, forcing $T_{aa}^{(1)} = T_{aa}^{(2)}$ and hence $T_{ba}^{(1)} = B_a \setminus T_{aa}^{(1)} = T_{ba}^{(2)}$. Since $\Phi_i|_{S_{ba}}$ is the unique strictly increasing bijection from $S_{ba} = \{0, \dots, m - 1\}$ onto $T_{ba}$, $\Phi_1|_{S_{ba}} = \Phi_2|_{S_{ba}}$. Symmetrically $\Phi_1|_{S_{bb}} = \pi_b|_{S_{bb}} = \Phi_2|_{S_{bb}}$ forces $T_{ab}^{(1)} = T_{ab}^{(2)}$ and $\Phi_1|_{S_{ab}} = \Phi_2|_{S_{ab}}$. Hence $\Phi_1 = \Phi_2$.

- **Case $m_1 < m_2$ (for contradiction).** Set $\Delta = m_2 - m_1 \ge 1$ and define the two $\Delta$-element difference intervals
  $$D_a := S_{aa}^{(1)} \setminus S_{aa}^{(2)} = \{n_a - m_2, \dots, n_a - m_1 - 1\}, \qquad D_b := S_{bb}^{(1)} \setminus S_{bb}^{(2)} = \{m_1, \dots, m_2 - 1\}.$$
  Applying Lemma 0 to $\Phi_1$:
  - Every $x \in D_a \subseteq S_{aa}^{(1)}$ satisfies $\pi_a(x) = \Phi_1(x) > x \ge n_a - m_2$, so $\pi_a(D_a) \subseteq \{n_a - m_2 + 1, \dots, n_a - 1\} \subsetneq S_{ab}^{(2)}$. Set $x_{\min} := \min \pi_a(D_a) \ge n_a - m_2 + 1$.
  - Every $y \in D_b \subseteq S_{bb}^{(1)}$ satisfies $\pi_b(y) = \Phi_1(y) < y \le m_2 - 1$, so $\pi_b(D_b) \subseteq \{0, \dots, m_2 - 2\} \subsetneq S_{ba}^{(2)}$. Set $y_{\max} := \max \pi_b(D_b) \le m_2 - 2$.

  Since $S_{bb}^{(1)} = S_{bb}^{(2)} \sqcup D_b$ and $\pi_b$ is a bijection, we have the disjoint union $T_{ab}^{(2)} = B_b \setminus \pi_b(S_{bb}^{(2)}) = T_{ab}^{(1)} \sqcup \pi_b(D_b)$; symmetrically $T_{ba}^{(2)} = T_{ba}^{(1)} \sqcup \pi_a(D_a)$.

  Compare $\Phi_1$ and $\Phi_2$ on $S_{ab}^{(1)}$: for $x \in S_{ab}^{(1)}$ of 0-based rank $r$ in $S_{ab}^{(1)}$, $\Phi_1(x)$ has rank $r$ in $T_{ab}^{(1)}$, while in $S_{ab}^{(2)} = D_a \sqcup S_{ab}^{(1)}$ (with $D_a < S_{ab}^{(1)}$), $x$ has rank $r + \Delta$, so $\Phi_2(x)$ has rank $r + \Delta$ in $T_{ab}^{(2)} = T_{ab}^{(1)} \sqcup \pi_b(D_b)$. The rank of $\Phi_1(x)$ in $T_{ab}^{(2)}$ is $r + |\{w \in \pi_b(D_b) : w < \Phi_1(x)\}| \le r + \Delta$, with equality iff $\Phi_1(x) > y_{\max}$. Hence for every $x \in S_{ab}^{(1)}$:
  $$\Phi_2(x) = \Phi_1(x) \text{ if } \Phi_1(x) > y_{\max}, \qquad \Phi_2(x) > \Phi_1(x) \text{ if } \Phi_1(x) < y_{\max}.$$
  Symmetrically, on $S_{ba}^{(1)}$ (which is a prefix of $S_{ba}^{(2)} = S_{ba}^{(1)} \sqcup D_b$), for every $y \in S_{ba}^{(1)}$:
  $$\Phi_2(y) = \Phi_1(y) \text{ if } \Phi_1(y) < x_{\min}, \qquad \Phi_2(y) < \Phi_1(y) \text{ if } \Phi_1(y) > x_{\min}.$$

  Define the nonempty subsets
  $$V_a := D_a \sqcup \{x \in S_{ab}^{(1)} : \Phi_1(x) < y_{\max}\} \subseteq S_{ab}^{(2)}, \qquad V_b := \{y \in S_{ba}^{(1)} : \Phi_1(y) > x_{\min}\} \sqcup D_b \subseteq S_{ba}^{(2)}.$$
  Because $\Phi_2$ maps $S_{ab}^{(2)} \setminus V_a = \{x \in S_{ab}^{(1)} : \Phi_1(x) > y_{\max}\}$ bijectively onto $\{y \in T_{ab}^{(2)} : y > y_{\max}\}$ (all elements of $\pi_b(D_b)$ being $\le y_{\max}$), taking complements inside $T_{ab}^{(2)}$ yields
  $$\Phi_2(V_a) = \{y \in T_{ab}^{(2)} : y \le y_{\max}\} \subseteq \{0, \dots, y_{\max}\} \subseteq \{0, \dots, m_2 - 2\} \subsetneq S_{ba}^{(2)}.$$
  Symmetrically,
  $$\Phi_2(V_b) = \{x \in T_{ba}^{(2)} : x \ge x_{\min}\} \subseteq \{x_{\min}, \dots, n_a - 1\} \subseteq \{n_a - m_2 + 1, \dots, n_a - 1\} \subsetneq S_{ab}^{(2)}.$$

  We claim $\Phi_2(V_a) \subsetneq V_b$ and $\Phi_2(V_b) \subsetneq V_a$:
  - Take any $x \in V_a$ and set $y = \Phi_2(x) \in S_{ba}^{(2)}$. Since $y \in S_{ba}^{(2)}$, under $\Phi_2$ it exits $B_b$ in one step, so $\pi_a(x) = \Phi_2(y)$. Suppose for contradiction that $y \notin V_b$. Then $y \in S_{ba}^{(1)}$ and $\Phi_2(y) = \Phi_1(y) < x_{\min}$. If $x \in D_a$, then $\pi_a(x) \in \pi_a(D_a)$ forces $\pi_a(x) \ge x_{\min}$, contradiction. If $x \in V_a \setminus D_a$, then $\Phi_1(x) < \Phi_2(x) = y < m_1$, so $\Phi_1(x) \in S_{ba}^{(1)}$ exits $B_b$ in one step under $\Phi_1$ as well, giving $\Phi_1(\Phi_1(x)) = \pi_a(x) = \Phi_2(y) = \Phi_1(y)$; injectivity of $\Phi_1$ forces $\Phi_1(x) = y = \Phi_2(x)$, contradiction. Thus $\Phi_2(V_a) \subseteq V_b$. Moreover, $m_2 - 1 \in D_b \subseteq V_b$ while every element of $\Phi_2(V_a)$ is $\le y_{\max} \le m_2 - 2$, so $\Phi_2(V_a) \subsetneq V_b$.
  - By exact symmetry (take any $y \in V_b$, $x = \Phi_2(y) \in S_{ab}^{(2)}$, so $\pi_b(y) = \Phi_2(x)$; if $x \notin V_a$ then $x \in S_{ab}^{(1)}$ and $\Phi_2(x) = \Phi_1(x) > y_{\max}$, contradicting either $y \in D_b \implies \pi_b(y) \le y_{\max}$ or $y \in V_b \setminus D_b \implies \Phi_1(y) > x \ge n_a - m_1 \implies \Phi_1(\Phi_1(y)) = \pi_b(y) = \Phi_1(x) \implies \Phi_1(y) = x$), we obtain $\Phi_2(V_b) \subseteq V_a$. Moreover, $n_a - m_2 \in D_a \subseteq V_a$ while every element of $\Phi_2(V_b)$ is $\ge x_{\min} \ge n_a - m_2 + 1$, so $\Phi_2(V_b) \subsetneq V_a$.

  Since $\Phi_2$ is injective on finite sets, $|V_a| = |\Phi_2(V_a)| < |V_b| = |\Phi_2(V_b)| < |V_a|$, contradiction. $\square$

### Corollaries of Theorem 1

- **Corollary 1a (Exact binary realisable count).** For all $n_a, n_b \ge 1$,
  $$\bigl|\operatorname{im}(\mathcal{L}_{(n_a, n_b)})\bigr| = \bigl|\mathcal{N}_{\mathrm{prim}}(n_a, n_b)\bigr| = \frac{1}{n_a + n_b} \sum_{d \mid \gcd(n_a, n_b)} \mu(d)\binom{(n_a + n_b)/d}{n_a / d}.$$
  For $n_b = 1$, $|\operatorname{im}(\mathcal{L}_{(n_a, 1)})| = 1$ (unique realised pair $(\mathrm{fwd}_{n_a}, (0))$); for $n_b = 2$, $|\operatorname{im}(\mathcal{L}_{(n_a, 2)})| = \lfloor (n_a + 1)/2 \rfloor$.
- **Corollary 1b (Standardisation factorisation criterion).** Identifying $S_{ab}, T_{ba}, S_{ba}, T_{ab}$ order-isomorphically with $[m]$ for a candidate run count $m \in \{1, \dots, \min(n_a, n_b)\}$, let $P_a(m) := \operatorname{std}(\pi_a|_{S_{ab}} : S_{ab} \to T_{ba}) \in S_m$, $P_b(m) := \operatorname{std}(\pi_b|_{S_{ba}} : S_{ba} \to T_{ab}) \in S_m$, and let $\tilde{\pi}_a, \tilde{\pi}_b \in \mathrm{Cyc}(m)$ be the induced first-return $m$-cycles of $\pi_a$ on $S_{ab}$ and $\pi_b$ on $S_{ba}$. Then $(\pi_a, \pi_b)$ is realised at run count $m$ iff:
  1. $\pi_a$ is strictly increasing with $\pi_a(x) > x$ on $\{0, \dots, n_a - m - 1\}$;
  2. $\pi_b$ is strictly increasing with $\pi_b(y) < y$ on $\{m, \dots, n_b - 1\}$; and
  3. $P_a(m) \circ P_b(m) = \tilde{\pi}_b$ and $P_b(m) \circ P_a(m) = \tilde{\pi}_a$.
  (Equivalently, the unique candidate global map $\Phi_m$ is a single $n$-cycle inducing $(\pi_a, \pi_b)$.) By Theorem 1, at most one $m$ satisfies (1)–(3).
- **Corollary 1c (Structural certificate for the infinite binary obstruction family $(\mathrm{rev}_m, \mathrm{fwd}_m)$).** For every $m \ge 3$, $(\mathrm{rev}_m, \mathrm{fwd}_m) \notin \operatorname{im}(\mathcal{L}_{(m, m)})$ (recovering the motivating $(3, 3)$ obstruction $((0\,2\,1), (0\,1\,2))$ at $m = 3$).
  *Proof.* Since $0$ is the unique exceedance of $\mathrm{rev}_m$ and $m - 1$ is the unique anti-exceedance of $\mathrm{fwd}_m$, Lemma 0 forces $m_{\text{runs}} \in \{m - 1, m\}$. If $m_{\text{runs}} = m$, then $S_{aa} = S_{bb} = \emptyset$ and $\Phi_m$ swaps $B_a \leftrightarrow B_b$ order-preservingly, giving $m$ disjoint 2-cycles. If $m_{\text{runs}} = m - 1$, then $S_{aa} = \{0\} \mapsto \{m - 1\}$ gives $T_{ba} = \{0, \dots, m - 2\}$, and $S_{bb} = \{m - 1\} \mapsto \{0\}$ gives $T_{ab} = \{1, \dots, m - 1\}$; hence on $S_{ab} = \{1, \dots, m - 1\}$ and $S_{ba} = \{0, \dots, m - 2\}$ both $P_a(m - 1) = \mathrm{id}_{m - 1}$ and $P_b(m - 1) = \mathrm{id}_{m - 1}$, so $P_a(m - 1) P_b(m - 1) = \mathrm{id}_{m - 1} \neq \tilde{\pi}_b$ (explicitly, $\Phi_{m-1}(x) = m + x$ and $\Phi_{m-1}(m + x) = x$ yields $m - 2$ disjoint 2-cycles for $x = 1, \dots, m - 2$, plus one 4-cycle $(0, m-1, 2m-1, m)$). $\square$

---

## Theorem 2 (Sharp Binary-vs-Multiletter Injectivity Dichotomy)

Let $k \ge 1$ and $\mathbf{n} = (n_1, \dots, n_k) \in \mathbb{Z}_{\ge 1}^k$.
- For $k \le 2$, $\mathcal{L}_{\mathbf{n}}$ is **always injective** (for $k = 1$, $|\mathcal{N}_{\mathrm{prim}}(n_1)| \le 1$; for $k = 2$, Theorem 1).
- For $k \ge 3$, $\mathcal{L}_{\mathbf{n}}$ is **never injective**: for every $\mathbf{n} \in \mathbb{Z}_{\ge 1}^k$, there exist two non-conjugate primitive necklaces $[w_1] \neq [w_2]$ in $\mathcal{N}_{\mathrm{prim}}(\mathbf{n})$ with $\mathcal{L}_{\mathbf{n}}([w_1]) = \mathcal{L}_{\mathbf{n}}([w_2])$.

*Proof for $k \ge 3$.* Write letters $0 < 1 < \dots < k - 1$ and partition into four exhaustive cases:
1. **$n_0 \ge 2$.** Let $T = 2^{n_2} 3^{n_3} \cdots (k - 1)^{n_{k-1}}$, and set $w_1 = 0^{n_0} 1^{n_1} T$ and $w_2 = 0^{n_0 - 1} 1\, 0\, 1^{n_1 - 1} T$. Both are primitive (since $0^{n_0}$ is unique in $w_1$, and $0^{n_0 - 1} 1 0$ has a unique occurrence of $0^{n_0 - 1}$ followed by $1 0$ in $w_2$; even when $n_0 = 2, n_1 = 1$, $w_2 = 0 1 0 T$ has $T \neq \varepsilon$ and $0$ absent from $T$, so $w_2$ is primitive) and non-conjugate ($w_1$ has one $0$-run while $w_2$ has two). Check local cycles:
   - *Letter $0$:* In $w_1$, $0^{n_0} 1 \cdots < \dots < 0 1 \cdots$ gives $\mathrm{fwd}_{n_0}$. In $w_2$, $0^{n_0 - 1} 1 0 \cdots < \dots < 0 1 0 \cdots < 0 1^{n_1 - 1} T \cdots$ (at index 2, $0 < 1$ if $n_1 \ge 2$ or $0 < 2$ if $n_1 = 1$), so the isolated $0$ has rank $n_0 - 1$, again giving $\mathrm{fwd}_{n_0}$.
   - *Letter $1$:* In $w_1$, $1^{n_1} 2 \cdots < \dots < 1 2 \cdots$ gives $\mathrm{fwd}_{n_1}$. In $w_2$, the isolated $1$ starts with $1 0 \cdots$ (rank $0$, since $0 < 1 < 2$), followed by $1^{n_1 - 1} 2 \cdots < \dots < 1 2 \cdots$ (ranks $1, \dots, n_1 - 1$), again giving $\mathrm{fwd}_{n_1}$.
   - *Letters $c \ge 2$:* Each $c$ forms a single contiguous run $c^{n_c}$ followed by the same next letter $d \neq c$ in both $w_1$ and $w_2$ (for $c < k - 1$, $d = c + 1 > c$ gives $\mathrm{fwd}_{n_c}$; for $c = k - 1$, $d = 0 < k - 1$ gives $\mathrm{rev}_{n_{k-1}}$), so every $\pi_c$ agrees.
2. **$n_{k-1} \ge 2$.** Apply alphabet-reversal symmetry ($c \mapsto k - 1 - c$) to Case 1.
3. **$n_0 = n_{k-1} = 1$ and some interior $j \in \{1, \dots, k - 2\}$ has $n_j \ge 2$.** Let $U = \prod_{i \in \{1, \dots, k-2\} \setminus \{j\}} i^{n_i}$ and set $w_1 = 0\, U\, j^{n_j}\, (k - 1)$ and $w_2 = 0\, U\, j^{n_j - 1}\, (k - 1)\, j$. Both are primitive (unique $0$) and non-conjugate ($w_1$ has one $j$-run, $w_2$ has two). Letters $0$ and $k - 1$ have $\pi_0 = \pi_{k-1} = (0)$; every $i \in \{1, \dots, k - 2\} \setminus \{j\}$ occurs in one contiguous run $i^{n_i}$ followed by the exact same next letter ($\neq i$) in both words; and for letter $j$, $w_1$ gives $\mathrm{fwd}_{n_j}$ (since $j < k - 1$), while in $w_2$ the isolated $j$ starts with $j 0 \cdots$ (rank $0$, since $0 < j < k - 1$) and the run $j^{n_j - 1} (k - 1) \cdots$ takes ranks $1, \dots, n_j - 1$ in cyclic order, again giving $\mathrm{fwd}_{n_j}$.
4. **$n_0 = n_1 = \dots = n_{k-1} = 1$.** Take $w_1 = 0\,1\,2\cdots(k - 1)$ and $w_2 = 0\,2\,1\,3\cdots(k - 1)$; both are primitive, non-conjugate, and map to $((0), \dots, (0))$. $\square$

---

## Theorem 3 (Failure of Necessity: Empty Pairwise-Compatible Set Theorem)

Let $\mathbf{n} = (n_a, n_b, n_c) \in \mathbb{Z}_{\ge 1}^3$.
1. For every $(\pi_a, \pi_b, \pi_c) \in \text{PW-bin}(n_a, n_b, n_c)$, let $m_{ab}$ and $m_{bc}$ be the unique binary run counts of $(\pi_a, \pi_b)$ and $(\pi_b, \pi_c)$ (Theorem 1). Then
   $$m_{ab} + m_{bc} \ge n_b.$$
2. Consequently, whenever $n_b \ge n_a + n_c + 1$ (minimal instance $(1, 3, 1)$), $\text{PW-bin}(n_a, n_b, n_c) = \emptyset$, whereas $\text{Glob}(n_a, n_b, n_c) \neq \emptyset$ (e.g., $a^{n_a} b^{n_b} c^{n_c}$ is primitive). Thus global realisability does not imply pairwise binary realisability.

*Proof.* In the binary realisation of $(\pi_a, \pi_b)$, $b$ is the larger letter, so by Lemma 0 every $y \in \{m_{ab}, \dots, n_b - 1\}$ satisfies $\pi_b(y) < y$. In the binary realisation of $(\pi_b, \pi_c)$, $b$ is the smaller letter, so by Lemma 0 every $y \in \{0, \dots, n_b - m_{bc} - 1\}$ satisfies $\pi_b(y) > y$. These two subsets of $[n_b]$ must be disjoint, forcing $n_b - m_{bc} - 1 < m_{ab}$, i.e., $m_{ab} + m_{bc} \ge n_b$. Since $m_{ab} \le n_a$ and $m_{bc} \le n_c$, $n_b \ge n_a + n_c + 1$ makes this impossible. $\square$

---

## Theorem 4 (Sharp Outer-Catalysis Threshold for $(\mathrm{rev}_m, \mathrm{fwd}_m)$)

For every $m \ge 3$ and $n_c \ge 1$, there exists a primitive ternary necklace of Parikh vector $(m, m, n_c)$ over $\{a < b < c\}$ (equivalently, by alphabet reversal, $(n_c, m, m)$ over $\{c' < a' < b'\}$) whose local cycles on the two size-$m$ blocks are $(\pi_a, \pi_b) = (\mathrm{rev}_m, \mathrm{fwd}_m)$ **if and only if**
$$n_c \ge m - 2.$$

*Proof.*
- **Necessity ($n_c \ge m - 2$).** Suppose a block-monotone $(2m + n_c)$-cycle $\Phi$ on $(B_a, B_b, B_c)$ realises $(\mathrm{rev}_m, \mathrm{fwd}_m, \pi_c)$. By Lemma 0 on $B_a$, $S_{aa} \subseteq \{0\}$ (the unique exceedance of $\mathrm{rev}_m$), so $M_{aa} \le 1$ and $M_{ab} + M_{ac} = m - M_{aa} \ge m - 1$. If $M_{ab} = 0$, then $n_c \ge M_{ac} \ge m - 1 > m - 2$. Assume $M_{ab} \ge 1$, and set
  $$S'_{ab} := \{x \in S_{ab} : x \ge 1 \text{ and } x - 1 \in S_{ab}\}, \qquad T'_{ab} := \Phi(S'_{ab}) \subseteq B_b.$$
  Because $S_{ab}$ is a contiguous interval of $[m]$, $|T'_{ab}| = |S'_{ab}| \ge M_{ab} - 1$.
  - *Disjointness lemma:* $T'_{ab} \cap (S_{ba} \setminus \{m - 1\}) = \emptyset$. Indeed, if $x \in S'_{ab}$ had $y := \Phi(x) \in S_{ba} \setminus \{m - 1\}$, then $y$ exits $B_b$ to $B_a$ in one step, so $\Phi(y) = \pi_a(x) = x - 1 \in S_{ab}$; then $x - 1$ immediately enters $B_b$, so $\pi_b(y) = \Phi(x - 1) < \Phi(x) = y$ by block-monotonicity on $B_a$, contradicting $\pi_b(y) = \mathrm{fwd}_m(y) = y + 1 > y$.
  - *Case 1 ($M_{bc} \ge 1$):* Then $m - 1 \in S_{bc}$, so $m - 1 \notin S_{ba}$ and $S_{bb} = \{M_{ba}, \dots, m - M_{bc} - 1\} \subseteq \{0, \dots, m - 2\}$. Hence $T_{bb} = \mathrm{fwd}_m(S_{bb}) = \{M_{ba} + 1, \dots, m - M_{bc}\}$ is disjoint from $S_{ba} = \{0, \dots, M_{ba} - 1\}$. Because $T'_{ab} \subseteq T_{ab}$ is disjoint from $T_{bb}$ and (by the lemma) from $S_{ba}$, the three sets $T'_{ab}, S_{ba}, T_{bb}$ are pairwise disjoint inside $B_b$ ($|B_b| = m$), giving $(M_{ab} - 1) + M_{ba} + M_{bb} \le m$. Substituting $M_{ba} + M_{bb} = m - M_{bc}$ yields $M_{ab} \le M_{bc} + 1$, whence $m - 1 \le M_{ab} + M_{ac} \le M_{bc} + M_{ac} + 1 \le n_c + 1$, so $n_c \ge m - 2$.
  - *Case 2 ($M_{bc} = 0$):* Then $S_{bb} = \{M_{ba}, \dots, m - 1\}$. Since $\mathrm{fwd}_m(m - 2) = m - 1 > 0 = \mathrm{fwd}_m(m - 1)$, $S_{bb}$ cannot contain both $m - 2$ and $m - 1$, so $M_{bb} \le 1$.
    - If $M_{bb} = 0$ ($M_{ba} = m$), then $|S_{ba} \setminus \{m - 1\}| = m - 1$, so $|T'_{ab}| \le 1$, giving $M_{ab} \le 2$; column $b$ gives $n_c \ge M_{cb} = m - M_{ab} \ge m - 2$.
    - If $M_{bb} = 1$ ($M_{ba} = m - 1$), then $S_{ba} = \{0, \dots, m - 2\}$, so $|T'_{ab}| \le 1$ and $M_{ab} \le 2$. If $M_{ab} \le 1$, then $n_c \ge M_{ac} \ge m - 2$. If $M_{ab} = 2$ and $M_{ca} \ge 1$, then $M_{cb} \le n_c - 1$ while column $b$ gives $M_{cb} = m - M_{ab} - M_{bb} = m - 3$, so $n_c \ge m - 2$. Finally, if $M_{ab} = 2$ and $M_{ca} = 0$ (with $n_c = m - 3$ forcing $M_{aa} = 1$, $S_{aa} = \{0\}$, $T_{aa} = \{m - 1\}$), then $T_{ba} = B_a \setminus T_{aa} = \{0, \dots, m - 2\}$, so $\Phi|_{S_{ba}} = \mathrm{id}$ gives $\Phi(0) = 0$; yet $S_{ab} = \{1, 2\}$ has $2 \in S'_{ab}$, forcing $\Phi(2) = m - 1 \in S_{bb}$, whence $2 \xrightarrow{\Phi} m - 1 \xrightarrow{\Phi} 0 \xrightarrow{\Phi} \Phi(0) = 0$ gives $\pi_a(2) = 0 \neq 1$, contradiction.

- **Sufficiency ($n_c \ge m - 2$).** Set $r := n_c - m + 3 \ge 1$ and consider
  $$u_{m, n_c} := a_0 a_1 (c a_2 c a_3 \cdots c a_{m-2})\, b_0 b_1 \cdots b_{m-2}\, c^r a_{m-1} b_{m-1}$$
  (where the parenthesised block $(ca)^{m-3}$ is empty for $m = 3$). It has Parikh vector $(m, m, n_c)$ and is primitive because $a^2$ occurs uniquely.
  - *$a$-rotations:* $R(a_0) = a a \cdots$ has rank $0$; $R(a_{m-1}) = a b a \cdots < a b b \cdots = R(a_{m-2})$ (since $m - 1 \ge 2$) have ranks $1$ and $2$; for $m \ge 4$ and $1 \le j \le m - 3$, $R(a_j) = (a c)^{m - 2 - j} a b^{m - 1} \cdots$, and since $(ac)^t a b < (ac)^t a c$ ($b < c$), fewer `ac` pairs give smaller rotations: $R(a_{m-3}) < \dots < R(a_1)$ take ranks $3, \dots, m - 1$. The cyclic order $a_0 \to a_1 \to \dots \to a_{m-1} \to a_0$ is therefore $0 \to m - 1 \to m - 2 \to \dots \to 1 \to 0 = \mathrm{rev}_m$.
  - *$b$-rotations:* $R(b_{m-1}) = b a \cdots$ has rank $0$; $R(b_j) = b^{m - 1 - j} c^r \cdots$ ($0 \le j \le m - 2$) satisfy $R(b_0) < R(b_1) < \dots < R(b_{m-2})$ (since $b < c$), taking ranks $1, \dots, m - 1$. The cyclic order $b_{m-1} \to b_0 \to \dots \to b_{m-2} \to b_{m-1}$ is therefore $0 \to 1 \to \dots \to m - 1 \to 0 = \mathrm{fwd}_m$. $\square$

---

## Theorem 5 (Sharp Middle-Catalysis Threshold for $(\mathrm{rev}_m, \mathrm{fwd}_m)$)

For every $m \ge 3$ and $n_b \ge 1$, there exists a primitive ternary necklace of Parikh vector $(m, n_b, m)$ over $\{a < b < c\}$ whose local cycles on the extreme blocks are $(\pi_a, \pi_c) = (\mathrm{rev}_m, \mathrm{fwd}_m)$ **if and only if**
$$n_b \ge 2m - 5.$$
In particular, for every $m \ge 4$, catalysing $(\mathrm{rev}_m, \mathrm{fwd}_m)$ from *between* $a$ and $c$ requires strictly more catalyst letters ($2m - 5$) than from *outside* ($m - 2$).

*Proof.*
- **Necessity ($n_b \ge 2m - 5$).** For $m = 3$, $2m - 5 = 1 \le n_b$ holds trivially. Assume $m \ge 4$, and suppose a primitive necklace $[w]$ of Parikh vector $(m, n_b, m)$ realises $(\mathrm{rev}_m, \pi_b, \mathrm{fwd}_m)$. By Lemma 0 on the extreme blocks $B_a$ and $B_c$, $M_{aa} \le 1$ and $M_{cc} \le 1$.
  - *Bound $M_{ac} \le 2$:* Around the cyclic word $w$, the $m$ occurrences of $a$ appear in cyclic order of ranks $0 \to m - 1 \to m - 2 \to \dots \to 1 \to 0$. The $k := M_{ac}$ occurrences of $a$ followed immediately by $c$ occupy the top $k$ ranks $m - 1, m - 2, \dots, m - k$, so they occur consecutively along the cyclic sequence of $a$'s: let $a^{(1)}, \dots, a^{(k)}$ denote them in cyclic order ($\operatorname{rank}(a^{(j)}) = m - j$), and let $c^{(j)}$ be the $c$ immediately following $a^{(j)}$. By block-monotonicity of $\Phi$ on $B_a$, $\operatorname{rank}(c^{(1)}) > \operatorname{rank}(c^{(2)}) > \dots > \operatorname{rank}(c^{(k)})$. Yet $c^{(1)}, \dots, c^{(k)}$ appear in that cyclic order inside the cyclic order $\mathrm{fwd}_m = (0\,1\,\dots\,m-1)$ of all $c$'s in $w$, which has only *one* cyclic descent ($m - 1 \to 0$). A cyclic sequence with one descent admits no strictly decreasing cyclic subsequence of length $3$; hence $k = M_{ac} \le 2$.
  - *Bound $M_{ca} \le 2$:* By exact alphabet-reversal symmetry ($a \leftrightarrow c$, $\mathrm{rev}_m \leftrightarrow \mathrm{fwd}_m$), the $\ell := M_{ca}$ occurrences $c_0, \dots, c_{\ell - 1}$ of $c$ followed by $a$ occupy consecutive ranks $0, 1, \dots, \ell - 1$ in cyclic order, and the immediately following $a$'s have strictly increasing ranks inside $\mathrm{rev}_m$ (which has only *one* cyclic ascent, $0 \to m - 1$); hence $\ell = M_{ca} \le 2$.
  - *Exclusion of $M_{aa} + M_{cc} + M_{ac} + M_{ca} \ge 6$ for $m \ge 4$:* Since $M_{aa}, M_{cc} \le 1$ and $M_{ac}, M_{ca} \le 2$, the sum can exceed $5$ only when $M_{ac} = M_{ca} = 2$ and $M_{aa} + M_{cc} \ge 1$. Assume $M_{ac} = M_{ca} = 2$. Then $c^{(1)}, c^{(2)}$ (immediately following $a^{(1)}$ of rank $m - 1$ and $a^{(2)}$ of rank $m - 2$) satisfy $\operatorname{rank}(c^{(1)}) > \operatorname{rank}(c^{(2)}) \ge 0$, so $c^{(1)} \neq c_0$ and the unique descent $m - 1 \to 0$ of $\mathrm{fwd}_m$ lies on the forward cyclic arc from $c^{(1)}$ to $c^{(2)}$; hence $c_0$ (rank $0$) lies in the half-open cyclic arc $(c^{(1)}, c^{(2)}]$. Let $a_{\text{after}}(c_0), a_{\text{after}}(c_1)$ be the $a$'s immediately following $c_0$ and $c_1$; since $M_{ca} = 2$, $\operatorname{rank}(a_{\text{after}}(c_0)) < \operatorname{rank}(a_{\text{after}}(c_1))$, so the unique ascent $0 \to m - 1$ of $\mathrm{rev}_m$ lies on the forward cyclic arc from $a_{\text{after}}(c_0)$ to $a_{\text{after}}(c_1)$, forcing $a^{(1)}$ (rank $m - 1$) to lie in the arc $(a_{\text{after}}(c_0), a_{\text{after}}(c_1)]$.
    - *Subcase (i): $c_0$ lies strictly between $c^{(1)}$ and $c^{(2)}$.* Because $a^{(2)}$ is the immediately next $a$ after $a^{(1)}$, the $a$ immediately following $c_0$ must be $a^{(2)}$ (rank $m - 2$), leaving $a^{(1)}$ (rank $m - 1$) as the only $a$ of strictly larger rank: hence $a_{\text{after}}(c_1) = a^{(1)}$. Then $a^{(2)} c^{(2)}$ follows $c_0 a^{(2)}$ before wrapping around to $c_1 a^{(1)}$, so $c^{(2)}$ lies strictly between $c_0$ and $c_1$, contradicting that $c_1$ is the immediately next $c$ after $c_0$ in $\mathrm{fwd}_m$.
    - *Subcase (ii): $c_0 = c^{(2)}$.* Then $a_{\text{after}}(c_0)$ is the immediately next $a$ after $a^{(2)}$, namely $a_3$ of rank $m - 3 \ge 1$ (using $m \ge 4$). Going forward from $a_3$ to $a_{\text{after}}(c_1)$ must pass $a^{(1)}$ (rank $m - 1$). If $a_{\text{after}}(c_1) \neq a^{(1)}$, then $a^{(1)} c^{(1)}$ occurs strictly before $c_1 a_{\text{after}}(c_1)$, placing $c^{(1)}$ strictly between $c_0$ and $c_1$ — contradicting that $c_1$ immediately follows $c_0$ in $\mathrm{fwd}_m$. Therefore $a_{\text{after}}(c_1) = a^{(1)}$. Then no $c$ occurs between $c_0$ and $c_1$, so the cyclic word factors as $c_1\, a^{(1)}\, c^{(1)}\, u\, a^{(2)}\, c_0\, v$, where $v \in \{a, b\}^*$ begins with $a_3$ and contains all remaining $m - 2$ occurrences of $a$ (in descending rank order $m - 3 \to \dots \to 1 \to 0$) and no $c$. In particular, $a_0$ (rank $0$, the only possible element of $S_{aa}$) is the *last* $a$ in $v$, so the letter immediately following $a_0$ cannot be $a$ (its next $a$ is $a^{(1)}$, which is preceded by $c_1$). Hence $M_{aa} = 0$, giving $M_{aa} + M_{cc} + M_{ac} + M_{ca} \le 0 + 1 + 2 + 2 = 5$. (By exact alphabet-reversal symmetry, $M_{cc} = 0$ as well.)

  In every case for $m \ge 4$, $M_{aa} + M_{cc} + M_{ac} + M_{ca} \le 5$. Since column $b$ has $n_b \ge M_{ab} + M_{cb} = (m - M_{aa} - M_{ac}) + (m - M_{cc} - M_{ca}) = 2m - (M_{aa} + M_{cc} + M_{ac} + M_{ca})$, we obtain
  $$n_b \ge 2m - 5.$$

- **Sufficiency ($n_b \ge 2m - 5$).** Set $e := n_b - 2m + 6 \ge 1$ and define
  $$v_{m, n_b} := a_0 a_1 c_0 a_2 b^e (c_1 b c_2 b \cdots c_{m-3} b)\, c_{m-2} c_{m-1} (a_3 b a_4 b \cdots a_{m-1} b).$$
  It has Parikh vector $(m, n_b, m)$ and is primitive (unique factor $a^2$).
  - *$a$-rotations:* $R(a_0) = aa\cdots$ (rank $0$); $R(a_{m-t}) = (ab)^t aa\cdots$ for $1 \le t \le m - 3$ satisfy $R(a_{m-1}) < R(a_{m-2}) < \dots < R(a_3)$ (comparing $a$ vs $b$ at index $2t + 1$, ranks $1, \dots, m - 3$); $R(a_2) = ab^e c\cdots$ starts with $ab^2$ ($e \ge 2$) or $abc$ ($e = 1$), strictly above $aba\cdots$ and below $ac\cdots$ (rank $m - 2$); $R(a_1) = ac\cdots$ (rank $m - 1$). Cyclic order $a_0 \to a_1 \to \dots \to a_{m-1} \to a_0$ is $\mathrm{rev}_m$.
  - *$c$-rotations:* $R(c_{m-1}) = c a b a\cdots$ (or $c a a\cdots$ for $m = 3$) $<$ $R(c_0) = c a b^e c\cdots$ (ranks $0$ and $1$); for $1 \le j \le m - 3$, $R(c_j) = (cb)^{m - 2 - j} c c \cdots$ satisfy $R(c_1) < R(c_2) < \dots < R(c_{m-3})$ (comparing $b < c$, ranks $2, \dots, m - 2$); $R(c_{m-2}) = c c \cdots$ (rank $m - 1$). Cyclic order $c_{m-1} \to c_0 \to \dots \to c_{m-2} \to c_{m-1}$ is $\mathrm{fwd}_m$. $\square$

---

## Theorem 6 (Chain Splice Theorem)

Let $k \ge 3$ and $\boldsymbol{\pi} = (\pi_1, \dots, \pi_k) \in \mathcal{C}(\mathbf{n})$. Suppose that for every adjacent pair $c \in \{1, \dots, k - 1\}$, $(\pi_c, \pi_{c+1}) \in \operatorname{im}(\mathcal{L}_{(n_c, n_{c+1})})$, with unique binary realisation $\Phi_{c, c+1}$ and run count $m_c$. If the **exact splice balance**
$$m_{c-1} + m_c = n_c \qquad \text{holds for every interior block } c \in \{2, \dots, k - 1\},$$
then $\boldsymbol{\pi} \in \text{Glob}(\mathbf{n})$ (regardless of whether any non-adjacent pair $(\pi_c, \pi_d)$ with $|c - d| \ge 2$ is binary-realisable).

*Proof.* Define $\Phi : [n] \to [n]$ block by block:
- On $B_1$, $\Phi|_{B_1} = \Phi_{1,2}|_{B_1}$ (sending $S_{1,1} = [0, n_1 - m_1)$ into $B_1$ and $S_{1,2} = [n_1 - m_1, n_1)$ into $T_{1,2} = \pi_2([0, m_1)) \subseteq B_2$).
- On each interior block $B_c$ ($2 \le c \le k - 1$), partition $B_c = S_{c, c-1} \sqcup S_{c, c+1}$ with $S_{c, c-1} = [0, m_{c-1})$ and $S_{c, c+1} = [m_{c-1}, n_c)$ (size $n_c - m_{c-1} = m_c$). Set $\Phi|_{S_{c, c-1}} = \Phi_{c-1, c}|_{S_{c, c-1}}$ (mapping into $B_{c-1}$) and $\Phi|_{S_{c, c+1}} = \Phi_{c, c+1}|_{S_{c, c+1}}$ (mapping into $B_{c+1}$).
- On $B_k$, $\Phi|_{B_k} = \Phi_{k-1, k}|_{B_k}$ (mapping $[0, m_{k-1})$ into $B_{k-1}$ and $[m_{k-1}, n_k)$ into $B_k$).

Check the three properties:
1. *Bijectivity:* Into each interior $B_c$, the incoming images are $T_{c-1, c} = \pi_c([0, m_{c-1}))$ and $T_{c+1, c} = \pi_c([m_{c-1}, n_c))$, which partition $B_c$ because $\pi_c$ is a bijection. Into $B_1$ and $B_k$, the incoming images coincide with those of $\Phi_{1,2}$ and $\Phi_{k-1, k}$, hence partition $B_1$ and $B_k$.
2. *Block-monotonicity:* On $B_1$ and $B_k$, $\Phi$ agrees with $\Phi_{1,2}$ and $\Phi_{k-1, k}$. On each interior $B_c$, $\Phi$ is strictly increasing on $S_{c, c-1}$ (values in $B_{c-1}$) and on $S_{c, c+1}$ (values in $B_{c+1}$), and $B_{c-1} < B_{c+1}$.
3. *Single cycle and local cycles (induction on $k$):* Block $B_k$ communicates exclusively with $B_{k-1}$. Every excursion from $x \in S_{k-1, k} = [m_{k-2}, n_{k-1})$ into $B_k$ follows $\Phi_{k-1, k}$ inside $B_k$ and returns to $B_{k-1}$ at $\pi_{k-1}(x)$. Contracting out $B_k$ therefore yields the induced first-return map on $B_1 \cup \dots \cup B_{k-1}$, which on $B_{k-1}$ sends $S_{k-1, k}$ by $\pi_{k-1}$ — literally the $(k - 1)$-letter Chain Splice for $(\pi_1, \dots, \pi_{k-1})$ (and for $k = 3$, literally $\Phi_{1,2}$). By induction, the induced map on $B_1 \cup \dots \cup B_{k-1}$ is a single cycle with local cycles $(\pi_1, \dots, \pi_{k-1})$. Because every $z \in B_k$ reaches $B_{k-1}$ (as $\Phi_{k-1, k}$ is a single cycle), $\Phi$ is a single $n$-cycle, and every excursion from $B_k$ into $B_1 \cup \dots \cup B_{k-1}$ follows $\pi_{k-1}$ until returning to $S_{k-1, k}$ identically to $\Phi_{k-1, k}$, inducing $\pi_k$ on $B_k$. $\square$

---

## Theorem 7 (Strict Hierarchy of Multi-letter Compatibility)

For every $k \ge 3$ and $\mathbf{n} \in \mathbb{Z}_{\ge 1}^k$,
$$\text{Glob-mono}(\mathbf{n}) \;\subseteq\; \text{Glob-sub}(\mathbf{n}) \;\subseteq\; \text{PW-bin}(\mathbf{n}),$$
and both inclusions are strict in general, whereas $\text{Glob}(\mathbf{n}) \not\subseteq \text{PW-bin}(\mathbf{n})$ (Theorems 3–5).

*Proof.*
- $\text{Glob-mono} \subseteq \text{Glob-sub}$: If $\Phi$ has block-monotone induced first-return map $\Phi_{c,d}$ on $B_c \cup B_d$, then $\Phi_{c,d}$ is a block-monotone $(n_c + n_d)$-cycle whose letter sequence along its cycle is literally the subword $w|_{\{a_c, a_d\}}$. By the ambient Gessel–Reutenauer bijection, $w|_{\{a_c, a_d\}}$ is primitive and its local cycles are $(\pi_c, \pi_d)$.
- $\text{Glob-sub} \subseteq \text{PW-bin}$: Immediate, since $[w|_{\{a_c, a_d\}}]$ witnesses $(\pi_c, \pi_d) \in \operatorname{im}(\mathcal{L}_{(n_c, n_d)})$.
- *Strictness of $\text{Glob-mono} \subsetneq \text{Glob-sub}$:* At $\mathbf{n} = (3, 3, 3)$, the triple $(\mathrm{fwd}_3, \mathrm{fwd}_3, \mathrm{fwd}_3)$ has global fibre size $30$, contains a unique subword-exact witness `aabcacbbc` (whose three pairwise erasures are `aababb`, `aacacc`, and `bccbbc` $\sim$ `bbcbcc`, each isomorphic to `aababb` with local cycles $(\mathrm{fwd}_3, \mathrm{fwd}_3)$), and $0$ induced-monotone witnesses (exhaustively verified over all $30$ fibre elements).
- *Strictness of $\text{Glob-sub} \subsetneq \text{PW-bin}$:* At $\mathbf{n} = (4, 4, 3)$, the triple $(\mathrm{fwd}_4, \mathrm{fwd}_4, \mathrm{fwd}_3) \in \text{PW-bin}(4, 4, 3)$ has global fibre size $44$, with $0$ subword-exact witnesses; symmetrically at $\mathbf{n} = (4, 4, 4)$, $((0\,2\,3\,1), (0\,2\,3\,1), (0\,2\,3\,1)) \in \text{PW-bin}(4, 4, 4)$ has global fibre size $17$, with $0$ subword-exact witnesses (exhaustively verified over the entire fibre in `verify_all.py`). $\square$

---

## Conjecture 8 (Sufficiency of Pairwise / Adjacent Compatibility in the Overlap Regime)

- **Standing:** `conjecture` + `computational-evidence`.
- **Statement:** For every $k \ge 3$ and every $\mathbf{n} \in \mathbb{Z}_{\ge 1}^k$, $\text{PW-bin}(\mathbf{n}) \subseteq \text{Glob}(\mathbf{n})$ (and possibly even $\text{Adj-bin}(\mathbf{n}) \subseteq \text{Glob}(\mathbf{n})$).
- **What is proved vs open:** The balanced boundary $m_{c-1} + m_c = n_c$ is completely proved by Theorem 6 (even for $\text{Adj-bin}$). The overlapping regime $m_{c-1} + m_c > n_c$ remains open as a general theorem.
- **Computational evidence:** Zero counterexamples across all $134$ Parikh vectors in our systematic ternary/quaternary sweep ($n \le 11$ exhaustive ternary plus asymmetric ternary/quaternary up to $n = 16$) and $167$ additional $\text{PW-bin}$ tuples across $10$ larger vectors up to $(6, 5, 6)$, $(7, 3, 7)$, and $(4, 3, 3, 3)$, as well as $0$ counterexamples to $\text{Adj-bin} \subseteq \text{Glob}$ on all tested ternary vectors up to $(5, 5, 5)$, $(6, 3, 6)$, and $(7, 2, 7)$.

## Boundary cases and classical precedents

- **Empty word and length $1$:** For $n = 0$, $\Phi$ is empty. For $k = 1$, $\mathcal{N}_{\mathrm{prim}}(n_1)$ has size $1$ if $n_1 = 1$ (unique word $a_1$, $\Phi = (0)$, $\pi_1 = (0)$) and size $0$ for $n_1 \ge 2$ ($a_1^{n_1}$ is non-primitive).
- **Classical precedents:** The ambient correspondence between primitive necklaces and block-monotone $n$-cycles is classical (Gessel–Reutenauer 1993; Burrows–Wheeler 1994; Crochemore–Désarménien–Perrin 2005; Mantaci–Restivo–Rosone–Sciortino 2007; see also Mantaci–Restivo–Sciortino 2003 for binary Sturmian/Christoffel BWT clustering). Our literature search did not locate prior results on the local first-return projection $\mathcal{L}_{\mathbf{n}}$, its binary injectivity, the binary-vs-multiletter dichotomy, the Chain Splice Theorem, or the position-dependent catalysis thresholds.
