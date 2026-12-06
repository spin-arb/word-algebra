```toml
id = "universal-catalysis-and-brunnian-assembly"
kind = "construction"
notation = "block_inflate, contract_rank, universal_catalyse, one_b_marginal_catalyse, two_sided_catalyse_rev_fwd, rank_split_refine, hierarchy_witnesses"
standing = "independently-proved"   # correctness, left-inverses, and complexity bounds proved here (unchecked by a second reader); verified in verify_all.py
statement = "Five exact constructive operators for assembling, inflating, and catalysing Gessel-Reutenauer / BWT local cyclic-order realisations: (1) O(N) Universal Block-Inflation Infl_c with exact left-inverse contraction preserving all other local cycles; (2) O(N + n_*) Universal Catalysis at any alphabet cut j in {0..k} realising any arbitrary profile pi in C(n); (3) O(m^{3/2} log m) One-b Gap-Word Marginal Catalysis achieving the exact Theta(m^{3/2}) exponent on (m,m,n_c); (4) O(N) Two-Sided Outer Collapse and Rank-Splitting Multi-Letter Catalysis; (5) closed-form Simultaneous Strict MC_k < ... < MC_1 Hierarchy Witness Generator for all k >= 3."
hypotheses = ["A = {a_0 < ... < a_{k-1}} finite totally ordered alphabet", "Parikh vector n in Z_{>=1}^k", "Prescribed single cycles pi_c in Cyc(n_c)"]
sources = [
  "I. M. Gessel and C. Reutenauer (1993), Counting permutations with given cycle structure and descent set, J. Combin. Theory Ser. A 64(2), 189-215",
  "M. Crochemore, J. Desarmenien, and D. Perrin (2005), Theor. Comput. Sci. 332(1-3), 567-572, arXiv:cs/0502073",
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino (2007), Theor. Comput. Sci. 387(3), 298-312"
]
dependencies = [
  "library/laws/higher-order-marginal-compatibility-and-catalysis.md",
  "library/constructions/local-cyclic-block-refinement.md"
]
evidence = [
  "research/transformations-and-realisations/higher-order-marginal-catalysis/toolkit.py",
  "research/transformations-and-realisations/higher-order-marginal-catalysis/verify_all.py",
  "research/transformations-and-realisations/higher-order-marginal-catalysis/results.txt"
]
```

# Constructive operators for block inflation, universal catalysis, and $k$-ary Brunnian assembly

Reference implementations of all five operators live in [toolkit.py](../../research/transformations-and-realisations/higher-order-marginal-catalysis/toolkit.py) and are cross-verified in [verify_all.py](../../research/transformations-and-realisations/higher-order-marginal-catalysis/verify_all.py). Governing theorems and proofs live in [higher-order-marginal-compatibility-and-catalysis.md](../laws/higher-order-marginal-compatibility-and-catalysis.md).

---

## 1. Universal Block-Inflation (`block_inflate`) and Left-Inverse Contraction (`contract_rank`)

- **Domain:** Any $\mathbf{n} \in \mathbb{Z}_{\ge 1}^k$ with $N = \sum_c n_c \ge 2$, $\sigma \in \operatorname{GR}(\mathbf{n})$, and block index $c \in \{0, \dots, k - 1\}$ ($B_c = [L, R)$).
- **Forward construction (`block_inflate`):**
  1. Scan $B_c = [L, R)$ for the smallest $z \in [L, R)$ with $\sigma(z) > z$. If found, set $p := z$; otherwise ($\sigma(w) < w$ on all of $B_c$), set $z := R - 1$ and $p := R$.
  2. Find $u := \sigma^{-1}(z)$.
  3. Let $\iota_p : [N] \hookrightarrow [N + 1] \setminus \{p\}$ send $y \mapsto y$ ($y < p$) and $y \mapsto y + 1$ ($y \ge p$). Define $\hat{\sigma} \in S_{N+1}$ by $\hat{\sigma}(\iota_p(y)) = \iota_p(\sigma(y))$ ($y \neq u$), $\hat{\sigma}(\iota_p(u)) = p$, and $\hat{\sigma}(p) = \iota_p(z)$.
  4. Return $(\mathbf{n} + \mathbf{e}_c, \hat{\sigma}, p)$.
- **Left inverse (`contract_rank`):** Given $(\mathbf{n} + \mathbf{e}_c, \hat{\sigma}, p)$, bypass rank $p$ ($\sigma'(y) = \hat{\sigma}(p)$ at $y = \hat{\sigma}^{-1}(p)$) and shift indices $> p$ down by $1$. Recovers $(\mathbf{n}, \sigma)$ identically.
- **What is preserved / modified:** Single-cyclicity, strict block-monotonicity on all $k$ blocks, and every local first-return cycle $\pi_d$ for $d \neq c$ are preserved identically; on $B_c$, one occurrence of $a_c$ is inserted immediately before rotation $z$, increasing $n_c \mapsto n_c + 1$.
- **Cost:** $O(N)$ time and space (single pass to find $z$ and $u$, single pass to build $\hat{\sigma}$).
- **Boundary cases:** Fails for $N = 1$ ($\sigma = (0)$ has a fixed point, and $\operatorname{GR}(2) = \emptyset$). Verified exhaustively on all $1{,}612$ block inflations across $9$ Parikh vectors in V1.

---

## 2. Universal Catalysis at Any Alphabet Cut (`universal_catalyse`)

- **Domain:** Any $k \ge 2$, $\mathbf{n} \in \mathbb{Z}_{\ge 1}^k$, arbitrary $\boldsymbol{\pi} = (\pi_0, \dots, \pi_{k-1}) \in \mathcal{C}(\mathbf{n})$ (no realisability assumption), alphabet cut $j \in \{0, \dots, k\}$, and optional padding `extra_catalyst` $\Delta \ge 0$.
- **Construction:**
  1. Relabel original letters around catalyst $x_* = j$ ($a'_c = c$ for $c < j$, $a'_c = c + 1$ for $c \ge j$).
  2. For each block $c \in \{0, \dots, k - 1\}$ with cyclic successor letter $a_{\mathrm{next}} = a'_{(c+1)\bmod k}$, compute the designated exit rank $\ell_c \in \{0, n_c - 1\}$ and minimal catalyst-exponent vector $e_c[0 \dots n_c - 1]$ directly from $\operatorname{Des}(\pi_c)$ (Theorem 2).
  3. Walk each single cycle $\pi_c$ ending at $\ell_c$, emitting $a'_c\, x_*^{e_c(r)}$ per rank $r$, and add $\Delta$ extra copies of $x_*$ at one designated exit boundary (always available at any cut $j \in \{0, \dots, k\}$).
  4. Concatenate $W = W_0 W_1 \cdots W_{k-1}$.
- **Output & cost:** Returns $(\mathbf{n}^{(j, n_*)}, W)$ where $n_* \le \Delta + \sum_{c < j} \operatorname{comaj}(\pi_c) + \sum_{c \ge j} \operatorname{maj}(\pi_c)$ (and for $k = 2, j = 1$, $n_* \le \Delta + (\operatorname{comaj}(\pi_a) - |\operatorname{Des}(\pi_a)|) + (\operatorname{maj}(\pi_b) - |\operatorname{Des}(\pi_b)|)$). Runs in $O(N + n_*)$ time and space, directly outputting a primitive circular word without backtracking or rotation sorting.
- **Boundary cases:** For $k = 1$, reduces to binary marginal construction ($\kappa_1 = \operatorname{comaj}(\pi_0)$, $\kappa_0 = \operatorname{maj}(\pi_0)$). If minimal $n_* = 0$ (e.g., all $\mathrm{fwd}$ with compatible transitions), setting $\Delta \ge 1$ ensures $n_* \ge 1$. Verified across $979$ instances in V2.

---

## 3. Optimal-Exponent One-$b$ Marginal Catalysis (`one_b_marginal_catalyse`)

- **Domain:** Any $m \ge 3$, arbitrary $\pi_a \in \mathrm{Cyc}(m)$, and cut $j \in \{0, 1, 2\}$.
- **Construction:**
  1. Generate the $m$ words of smallest $c$-count in $\{c^r b c^s : r, s \ge 0\}$ (total $b$-count $= m$, total $c$-count $= \frac{2\sqrt{2}}{3} m^{3/2} + O(m)$).
  2. Sort these $m$ distinct gap words strictly under $\prec_a$ ($u \prec_a v \iff u a <_{\mathrm{lex}} v a$) as $g_0 \prec_a g_1 \prec_a \dots \prec_a g_{m-1}$.
  3. Walk the single cycle $\pi_a$ from $0$, outputting $W = a g_{r_0} a g_{r_1} \cdots a g_{r_{m-1}}$.
- **Cost:** Building the gap pool takes $O(m^{3/2})$ total word length; sorting $m$ words of length $O(\sqrt{m})$ takes $O(m^{3/2} \log m)$ comparisons (or $O(m^{3/2})$ via radix/trie sort); spelling $W$ takes $O(m^{3/2})$.
- **Guarantee:** Realises $\pi_a$ on balanced $(m, m, n_c)$ at any cut $j \in \{0, 1, 2\}$ with $n_c = \frac{2\sqrt{2}}{3} m^{3/2} + O(m)$, matching the Shannon-entropy lower bound $\Omega(m^{3/2})$ of Theorem 3(3) up to a multiplicative constant. Verified across $84$ instances ($m = 3 \dots 30$, all $3$ cuts) in V3.

---

## 4. Two-Sided Collapse (`two_sided_catalyse_rev_fwd`) and Rank-Splitting Multi-Letter Catalysis (`rank_split_refine`)

- **Two-sided collapse:** For any $m_a, m_b, n_x, n_z \ge 1$, output the 4-run primitive word $x^{n_x} b^{m_b} z^{n_z} a^{m_a}$ over $x < a < b < z$ in $O(m_a + m_b + n_x + n_z)$ time, realising $(\mathrm{rev}_{m_a}, \mathrm{fwd}_{m_b})$ with constant minimum catalyst budget $n_x = n_z = 1$.
- **Single-zone multi-letter split:** Given $u_{m, N}$ (outer, $N \ge m - 2$) or $v_{m, N}$ (middle, $N \ge 2m - 5$) and any positive composition $(n_1, \dots, n_d)$ of $N$, apply Rank-Splitting Refinement $R_{\pi, \mathbf{n}}$ (`local-cyclic-block-refinement.md`) to split the catalyst block into $d$ distinct consecutive letters while keeping $\sigma$ and $(\mathrm{rev}_m, \mathrm{fwd}_m)$ invariant. Cost: $O(N_{\mathrm{tot}}^2 \log N_{\mathrm{tot}})$ via direct rotation sort (or $O(N_{\mathrm{tot}})$ from $\sigma$ directly). Verified in V4.

---

## 5. Simultaneous Strict $\mathrm{MC}_k \subsetneq \dots \subsetneq \mathrm{MC}_1$ Hierarchy Witness Generator (`hierarchy_witnesses`)

- **Domain:** Any alphabet size $k \ge 3$.
- **Construction:**
  1. Set $\mathbf{n}_k = (n_0, 4k - 3, \dots, 4k - 3, 2k)$ with $n_0 = (k - 3)(4k - 3) + 2k + 4$ (total length $N_k = (k-2)(4k-3) + (k-3)(4k-3) + 4k + 4 = \Theta(k^2)$).
  2. For every level $r \in \{2, \dots, k\}$, compute $s_r = 2r + \sum_{j=r}^{k-1} n_j$ and emit:
     - the target profile $\boldsymbol{\pi}^{(r)} = (\alpha_{n_0, s_r}, \mathrm{fwd}^{r-1}, \mathrm{rev}^{k-r}) \notin \mathrm{MC}_r(\mathbf{n}_k)$ (certified without search by $|T| = s_r - 1 > 2(r-1) + \sum_{j \ge r} n_j$), and
     - the $r$ explicit closed-form primitive circular words $W^{(-0)}, W^{(-1)}, \dots, W^{(-(r-1))}$ (Theorem 5(3)) witnessing $\boldsymbol{\pi}^{(r)} \in \mathrm{MC}_{r-1}(\mathbf{n}_k)$.
- **Cost:** Constructing all $r$ witnesses at level $r$ takes $O(r N_k) = O(r k^2)$ time; constructing the entire simultaneous separation across all $k - 1$ levels takes $O(k^4)$ total time ($O(k^2)$ per witness word), with zero backtracking. Verified across $k = 3 \dots 10$ ($208$ explicit words) in V5.
