```toml
id = "universal-catalysed-cycle-assembly"
kind = "construction"
notation = "GR(n), L_n([w]), kappa_j(pi), universal_catalyst_assemble, universal_d_catalyst_assemble, B_j(pi), I_z (inflate_catalyst), L_b(M), solve_profile_exact, exact_catalysis_threshold"
standing = "independently-proved"   # all proofs written here (unchecked by a second reader); verified exhaustively in verify_all.py (V1-V9)
statement = "Three exact constructive operators realise, inflate, and certify arbitrary tuples of local first-return cyclic orders pi = (pi_1, ..., pi_k) in the Gessel-Reutenauer / BWT setting: (1) Universal d-Catalyst Block-Chain Assembly (d >= 1) constructively realises every tuple pi at every alphabet cut j in {0, ..., k}, achieving exact descent-polarity bound B_j(pi) <= sum_{r<=j} comaj(pi_r) + sum_{r>j} maj(pi_r) for d = 1 and quasilinear O(sum_r n_r log_d(|Des(pi_r)| + 1)) catalyst length for d >= 2; (2) the O(N) Catalyst Inflation Operator I_z injects GR(..., n_z, ...) into GR(..., n_z + 1, ...) while preserving the entire induced first-return cycle on all original blocks; (3) exact BWT-L prefix backtracking with Lemma-0 and partial-return pruning certifies exact thresholds kappa_j(pi) and multi-catalyst synergy."
hypotheses = ["A = {a_1 < ... < a_k} finite totally ordered alphabet (k >= 1)", "Parikh vector n = (n_1, ..., n_k) in Z_{>=1}^k, N = sum_r n_r", "Target local single-cycle tuple pi = (pi_1, ..., pi_k) in prod_r Cyc(n_r)", "Alphabet cut j in {0, ..., k} placing d >= 1 catalyst letters z_1 < ... < z_d between a_j and a_{j+1}"]
sources = [
  "I. M. Gessel and C. Reutenauer (1993), Counting permutations with given cycle structure and descent set, J. Combin. Theory Ser. A 64(2), 189-215 (classical bijection foundation; printed theorem numbers not re-read)",
  "M. Crochemore, J. Desarmenien, and D. Perrin (2005), A note on the Burrows-Wheeler transformation, Theor. Comput. Sci. 332(1-3), 567-572 (arXiv:cs/0502073)",
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino (2007), An extension of the Burrows-Wheeler transform, Theor. Comput. Sci. 387(3), 298-312"
]
dependencies = [
  "library/laws/local-cycle-catalysis-thresholds.md",
  "library/constructions/local-cyclic-block-refinement.md",
  "library/constructions/local-cycle-fibre-enumeration.md"
]
evidence = [
  "research/transformations-and-realisations/local-cycle-catalysis-and-assembly/log.md",
  "research/transformations-and-realisations/local-cycle-catalysis-and-assembly/catalysis.py",
  "research/transformations-and-realisations/local-cycle-catalysis-and-assembly/verify_all.py",
  "research/transformations-and-realisations/local-cycle-catalysis-and-assembly/results.txt",
  "research/transformations-and-realisations/local-cycle-catalysis-and-assembly/findings.tsv"
]
```

# Universal catalysed assembly, catalyst inflation, and threshold certification for local cyclic orders

## Setting and notation

Let $A = \{a_1 < \dots < a_k\}$ ($k \ge 1$) be a finite totally ordered alphabet, $\mathbf{n} = (n_1, \dots, n_k) \in \mathbb{Z}_{\ge 1}^k$ a Parikh vector of total length $N = \sum_{r=1}^k n_r$, and $\boldsymbol{\pi} = (\pi_1, \dots, \pi_k) \in \prod_{r=1}^k \mathrm{Cyc}(n_r)$ a target tuple of single local first-return cycles on $[n_r] = \{0, \dots, n_r - 1\}$. For $\pi \in \mathrm{Cyc}(m)$, write
$$\operatorname{Des}(\pi) = \{i \in \{0, \dots, m - 2\} : \pi(i) > \pi(i + 1)\}, \qquad \operatorname{maj}(\pi) = \sum_{i \in \operatorname{Des}(\pi)} (i + 1), \qquad \operatorname{comaj}(\pi) = \sum_{i \in \operatorname{Des}(\pi)} (m - 1 - i).$$

At an alphabet cut $j \in \{0, 1, \dots, k\}$ and catalyst count $d \ge 1$, form the extended ordered alphabet
$$A_{j, d} := \{a_1 < \dots < a_j < z_1 < \dots < z_d < a_{j+1} < \dots < a_k\}.$$
Under the Gessel–Reutenauer / BWT bijection $\mathcal{N}_{\mathrm{prim}}(\mathbf{m}) \xrightarrow{\sim} \operatorname{GR}(\mathbf{m})$, a primitive circular word $w$ over $A_{j, d}$ realises $\boldsymbol{\pi}$ if each $a_r$ occurs $n_r$ times and the local first-return cycle of $w$ on the first-letter block $B_{a_r}$ equals $\pi_r$ for all $1 \le r \le k$. Reference implementations live in [catalysis.py](../../research/transformations-and-realisations/local-cycle-catalysis-and-assembly/catalysis.py) and are verified in [verify_all.py](../../research/transformations-and-realisations/local-cycle-catalysis-and-assembly/verify_all.py).

---

## Construction 1: Universal $d$-Catalyst Block-Chain Assembly (`universal_d_catalyst_assemble`)

**Domain.** Any $k \ge 1$, any $\boldsymbol{\pi} = (\pi_1, \dots, \pi_k) \in \prod_{r=1}^k \mathrm{Cyc}(n_r)$, any cut $j \in \{0, \dots, k\}$, and any $d \ge 1$. (The $d = 1$ specialisation is also exposed directly as `universal_catalyst_assemble`.)

### Construction
For each letter $a_r$ ($1 \le r \le k$), equip $Z^* = \{z_1, \dots, z_d\}^*$ with the prefix-free order $\prec_{a_r}$ defined by $u \prec_{a_r} v \iff u a_r <_{\mathrm{lex}} v a_r$ in $A_{j, d}^*$:
- When $r \le j$ ($a_r < z_1 < \dots < z_d$), $\varepsilon$ is the minimum of $(Z^*, \prec_{a_r})$ and shorter prefixes precede longer extensions ($u \prec_{a_r} u c \cdots$).
- When $r > j$ ($z_1 < \dots < z_d < a_r$), $\varepsilon$ is the maximum of $(Z^*, \prec_{a_r})$ and longer extensions precede shorter prefixes ($u c \cdots \prec_{a_r} u$).

For a nonnegative integer $t$, let $V^+_d(t) = (v_1 \prec_{a_r} \dots \prec_{a_r} v_t)$ (for $r \le j$) and $V^-_d(t) = (v_1 \prec_{a_r} \dots \prec_{a_r} v_t)$ (for $r > j$) denote the $t$ shortest nonempty words in $Z^+$ sorted strictly in $\prec_{a_r}$ order (taking the BFS prefix-length order on $Z^+$).

For each $r \in \{1, \dots, k\}$, construct a block word $W_r \in (Z \cup \{a_r\})^*$ by choosing an exit rank $v_{\mathrm{last}}(r) \in [n_r]$ and a gap-word assignment $g_r : [n_r] \to Z^*$ according to the position of $a_r$ and its successor block letter $b_r := a_{r + 1}$ ($r < k$) or $b_k := a_1$ ($r = k$):

1. **Letters below catalysts ($1 \le r \le j$, $a_r < z_1$):**
   - *Case 1a ($r < j$, so $a_r < b_r < z_1$):* Set $v_{\mathrm{last}}(r) = n_r - 1$, $D_r = \operatorname{Des}(\pi_r) \cap [0, n_r - 3]$, $(u_0, \dots, u_{|D_r|}) = (\varepsilon) + V^+_d(|D_r|)$, and $g_r(i) = u_{\#\{t \in D_r : t < i\}}$ for all $i \in [n_r]$.
   - *Case 1b ($r = j < k$, so $a_j < z_1 \le z_d < b_j$):* Set $v_{\mathrm{last}}(j) = n_j - 1$, $D_j = \operatorname{Des}(\pi_j) \cap [0, n_j - 3]$, $(u_0, \dots, u_{|D_j|}) = (\varepsilon) + V^+_d(|D_j|)$, $g_j(i) = u_{\#\{t \in D_j : t < i\}}$ for $0 \le i < n_j - 1$, and $g_j(n_j - 1) = \varepsilon$.
   - *Case 1c ($r = j = k \ge 2$, so $b_k < a_k < z_1$):* Set $v_{\mathrm{last}}(k) = 0$, $D_k = \operatorname{Des}(\pi_k) \cap [1, n_k - 2]$, $(u_0, \dots, u_{|D_k|}) = (\varepsilon) + V^+_d(|D_k|)$, $g_k(0) = \varepsilon$, and $g_k(i) = u_{\#\{t \in D_k : 1 \le t < i\}}$ for $1 \le i < n_k$.
   - *Case 1d ($r = j = k = 1$):* Set $v_{\mathrm{last}}(1) = n_1 - 1$, $D_1 = \operatorname{Des}(\pi_1)$, $(u_0, \dots, u_{|D_1|}) = (\varepsilon) + V^+_d(|D_1|)$, and $g_1(i) = u_{\#\{t \in D_1 : t < i\}}$.

2. **Letters above catalysts ($j < r \le k$, $z_d < a_r$):**
   - *Case 2a ($j < r < k$, so $z_d < a_r < b_r$):* Set $v_{\mathrm{last}}(r) = n_r - 1$, $D_r = \operatorname{Des}(\pi_r) \cap [0, n_r - 3]$, $(u_0, \dots, u_{|D_r|}) = V^-_d(|D_r|) + (\varepsilon)$, $g_r(i) = u_{\#\{t \in D_r : t < i\}}$ for $0 \le i < n_r - 1$, and $g_r(n_r - 1) = \varepsilon$.
   - *Case 2b ($r = k$ and $j \ge 1$, so $b_k < z_1 \le z_d < a_k$):* Set $v_{\mathrm{last}}(k) = 0$, $D_k = \operatorname{Des}(\pi_k) \cap [1, n_k - 2]$, $(u_0, \dots, u_{|D_k|}) = V^-_d(|D_k|) + (\varepsilon)$, $g_k(0) = \varepsilon$, and $g_k(i) = u_{\#\{t \in D_k : 1 \le t < i\}}$ for $1 \le i < n_k$.
   - *Case 2c ($r = k \ge 2$ and $j = 0$, so $z_d < b_k < a_k$):* Set $v_{\mathrm{last}}(k) = 0$, $D_k = \operatorname{Des}(\pi_k) \cap [1, n_k - 2]$, $(u_0, \dots, u_{|D_k|}) = V^-_d(|D_k|) + (\varepsilon)$, $g_k(0) = u_0$, and $g_k(i) = u_{\#\{t \in D_k : 1 \le t < i\}}$ for $1 \le i < n_k$.
   - *Case 2d ($r = k = 1$ and $j = 0$):* Set $v_{\mathrm{last}}(1) = 0$, $D_1 = \operatorname{Des}(\pi_1)$, $(u_0, \dots, u_{|D_1|}) = V^-_d(|D_1|) + (\varepsilon)$, and $g_1(i) = u_{\#\{t \in D_1 : t < i\}}$.

Emit each block by walking the cycle $\pi_r$ starting from $u_{\mathrm{start}}(r) := \pi_r(v_{\mathrm{last}}(r))$ so that $v_{\mathrm{last}}(r)$ appears last in $W_r$:
$$W_r := \prod_{s=0}^{n_r - 1} a_r \, g_r\bigl(\pi_r^s(u_{\mathrm{start}}(r))\bigr), \qquad w := W_1 W_2 \cdots W_k.$$

### Exactness, primitivity, and verification (Proof P1)
- **Strict rotation order on every block $B_{a_r}$:** Label the $n_r$ occurrences of $a_r$ in $W_r$ by their target rank $i \in [n_r]$, so the next occurrence of $a_r$ after $a_r^{(i)}$ (for $i \neq v_{\mathrm{last}}(r)$) is $a_r^{(\pi_r(i))}$ separated by $g_r(i) \in Z^*$, while $a_r^{(v_{\mathrm{last}}(r))}$ is followed by $g_r(v_{\mathrm{last}}(r)) b_r$.
  - First compare any $i < i'$ in $[n_r]$ whose gap words differ ($g_r(i) \neq g_r(i')$), or where one equals $v_{\mathrm{last}}(r)$ with $b_r$ on the opposite side of $Z$:
    - In Case 1b ($a_j < Z < b_j$): $v_{\mathrm{last}} = n_j - 1$ has $g_j(n_j - 1) = \varepsilon$, so $R(a_j^{(n_j - 1)}) = a_j b_j \cdots$ strictly exceeds every $R(a_j^{(i)}) = a_j g_j(i) a_j \cdots$ ($i < n_j - 1$) since $a_j, z_c < b_j$. For $i < i' < n_j - 1$, both following non-catalyst letters are $a_j < Z$, so $g_j(i) \prec_{a_j} g_j(i') \implies R(a_j^{(i)}) <_{\mathrm{lex}} R(a_j^{(i')})$.
    - In Cases 1a, 1c, 1d: every non-catalyst letter immediately following any $g_r(i)$ lies in $\{a_r, b_r\}$ with $a_r, b_r < Z$. Thus whenever $g_r(i) \prec_{a_r} g_r(i')$, the first mismatch either occurs inside $Z$ (at a common index) or compares a letter in $\{a_r, b_r\}$ against a letter in $Z$; in both cases $R(a_r^{(i)}) <_{\mathrm{lex}} R(a_r^{(i')})$. Furthermore, in Case 1c ($b_k < a_k < Z$, $v_{\mathrm{last}} = 0$, $g_k(0) = \varepsilon$), $R(a_k^{(0)}) = a_k b_k \cdots <_{\mathrm{lex}} a_k a_k \cdots, a_k Z \cdots = R(a_k^{(i)})$ for all $i \ge 1$.
    - In Cases 2a–2d: dual by alphabet reversal ($Z < a_r$). In Case 2a ($Z < a_r < b_r$), $R(a_r^{(n_r - 1)}) = a_r b_r \cdots$ exceeds all $R(a_r^{(i)})$ ($i < n_r - 1$). In Case 2b ($b_k < Z < a_k$), $R(a_k^{(0)}) = a_k b_k \cdots$ precedes all $R(a_k^{(i)})$ ($i \ge 1$). In Cases 2c–2d, every following non-catalyst letter lies in $\{a_r, b_r\} > Z$, so $g_r(i) \prec_{a_r} g_r(i') \implies R(a_r^{(i)}) <_{\mathrm{lex}} R(a_r^{(i')})$.
  - Next compare any $i < i'$ in $[n_r]$ with $g_r(i) = g_r(i') = u$ (note this never occurs with $i' = n_r - 1$ in Cases 1b/2a, nor with $i = 0$ in Cases 1c/2b):
    - If $i' = v_{\mathrm{last}} = n_r - 1$ (Case 1a, $a_r < b_r$): $R(a_r^{(i)})$ begins $a_r u a_r$ while $R(a_r^{(n_r - 1)})$ begins $a_r u b_r$, giving $R(a_r^{(i)}) <_{\mathrm{lex}} R(a_r^{(n_r - 1)})$ immediately.
    - If $i = v_{\mathrm{last}} = 0$ (Case 2c, $b_k < a_k$): $R(a_k^{(0)})$ begins $a_k u b_k$ while $R(a_k^{(i')})$ begins $a_k u a_k$, giving $R(a_k^{(0)}) <_{\mathrm{lex}} R(a_k^{(i')})$ immediately.
    - Otherwise neither $i$ nor $i'$ is $v_{\mathrm{last}}$, and $g_r(i) = g_r(i')$ forces $\{i, i + 1, \dots, i' - 1\} \cap \operatorname{Des}(\pi_r) = \emptyset$, so $\pi_r(i) < \pi_r(i')$. Comparing $R(a_r^{(i)})$ and $R(a_r^{(i')})$ after the identical prefix $a_r u$ reduces to comparing $R(a_r^{(\pi_r(i))})$ and $R(a_r^{(\pi_r(i'))})$ with $\pi_r(i) < \pi_r(i')$. Because $\pi_r$ is a single $n_r$-cycle, iterating $(i, i') \mapsto (\pi_r(i), \pi_r(i'))$ must reach either a pair with $g_r \neq g_r$ or a pair containing $v_{\mathrm{last}}$ within $< n_r$ steps (in Case 1d/2d where $k = 1$, $n_1 \ge 2$ forces $\operatorname{Des}(\pi_1) \neq \emptyset$, so it must hit $g_1 \neq g_1$ within $< n_1$ steps), resolving strictly in favour of $R(a_r^{(i)}) <_{\mathrm{lex}} R(a_r^{(i')})$.
  - Hence $R(a_r^{(0)}) <_{\mathrm{lex}} \dots <_{\mathrm{lex}} R(a_r^{(n_r - 1)})$ for every $r$, and since the occurrences of $a_r$ appear cyclically in the orbit order of $\pi_r$, the local first-return cycle on $B_{a_r}$ equals $\pi_r$.
- **Primitivity:** For $k \ge 2$, erasing $Z$ from $w$ yields $a_1^{n_1} \cdots a_k^{n_k}$, which has $k \ge 2$ maximal monochromatic runs and is primitive; hence $w$ is primitive. For $k = 1$, if $n_1 = 1$ then $w = a_1$ is primitive; if $n_1 \ge 2$, the strict ordering $R(a_1^{(0)}) < \dots < R(a_1^{(n_1 - 1)})$ proves all $n_1$ rotations starting with $a_1$ are distinct, so any period of $w$ must contain all $n_1$ occurrences of $a_1$ and therefore equals $|w|$. $\square$

### Exact cost and build-vs-materialisation distinction
- **For $d = 1$:** Each $V^\pm_1(t)$ consists of $z^1, z^2, \dots, z^t$, so the exact catalyst multiplicity used is
  $$B_j(\boldsymbol{\pi}) = \sum_{r=1}^j \bigl(\operatorname{comaj}(\pi_r) - \delta^+_{r,j,k}(\pi_r)\bigr) + \sum_{r=j+1}^k \bigl(\operatorname{maj}(\pi_r) - \delta^-_{r,j,k}(\pi_r)\bigr),$$
  where the boundary savings are:
  - $\delta^+_{r,j,k}(\pi_r) = \mathbf{1}[n_r - 2 \in \operatorname{Des}(\pi_r)]$ if $r < j$; $|\operatorname{Des}(\pi_r)|$ if $r = j < k$; $(n_r - 1)\mathbf{1}[0 \in \operatorname{Des}(\pi_r)]$ if $r = j = k \ge 2$; $0$ if $k = 1$;
  - $\delta^-_{r,j,k}(\pi_r) = (n_r - 1)\mathbf{1}[n_r - 2 \in \operatorname{Des}(\pi_r)]$ if $j < r < k$; $|\operatorname{Des}(\pi_r)|$ if $r = k, j \ge 1$; $\mathbf{1}[0 \in \operatorname{Des}(\pi_r)]$ if $r = k \ge 2, j = 0$; $0$ if $k = 1$.
  Note $B_j(\boldsymbol{\pi}) = 0$ is possible when $\boldsymbol{\pi}$ is already realised by $a_1^{n_1}\cdots a_k^{n_k}$ (e.g. $(\mathrm{fwd}_{n_a}, \mathrm{rev}_{n_b})$ at $j = 1$).
- **For $d \ge 2$:** Every word in $V^\pm_d(t)$ has length $\le \lfloor \log_d(t + 1) \rfloor + 1$ (for $t \le n_r - 2$, at most $\lceil \log_d n_r \rceil$), so the total catalyst multiplicity satisfies
  $$N_Z \;\le\; \sum_{r=1}^k n_r \bigl(\lfloor \log_d(|\operatorname{Des}(\pi_r)| + 1) \rfloor + 1\bigr) \;=\; O\!\left(\sum_{r=1}^k n_r \log_d n_r\right).$$
- **Build vs materialisation cost:** Constructing the compact per-rank gap-word table `(g_r(i))` takes $O\!\left(N + \sum_r |\operatorname{Des}(\pi_r)| \log_d(|\operatorname{Des}(\pi_r)| + 2)\right)$ time (for $d = 1$, storing run-lengths takes $O(N)$ time and space regardless of $B_j(\boldsymbol{\pi})$!). Materialising the explicit word $w$ of length $N_{\mathrm{out}} = N + N_Z$ takes $O(N_{\mathrm{out}})$ time and space.
- **What the construction forgets / unused catalysts:** For $d \ge 2$, if $\max_r |D_r| < d$, only the first $\max_r |D_r|$ catalyst symbols may appear in $w$; if every catalyst letter is required to have multiplicity $\ge 1$, adjoin unused singletons via Canonical Cut Insertion (`local-cyclic-block-refinement.md`, Construction 1).

---

## Construction 2: Exact Catalyst Inflation Operator $\mathcal{I}_z$ (`inflate_catalyst`)

**Domain.** Any Parikh vector $\mathbf{m} = (m_0, \dots, m_{s-1})$ with total length $M = \sum_r m_r \ge 1$, any $\sigma \in \operatorname{GR}(\mathbf{m})$, and any target block index $z \in \{0, \dots, s - 1\}$ with $m_z \ge 0$, excluding the impossible unary-length-2 case ($M = 1, m_z = 1$).

### Construction
Let $B_z = [s_z, s_z + m_z)$ be block $z$ inside $[M]$.
- **If $m_z = 0$:** Apply Canonical Cut Insertion (`local-cyclic-block-refinement.md`, Construction 1) at cut $q = s_z$ with side $t = s_z$ (if $s_z < M$) or $t = s_z - 1$ (if $s_z = M$).
- **If $m_z \ge 1$ (hence $M \ge 2$, so $\sigma$ is fixed-point-free):** Choose $(q, t)$ in three exhaustive cases:
  - *Case A ($\sigma(s_z) > s_z$):* $q := s_z$, $t := s_z$.
  - *Case B ($\sigma(s_z) < s_z$ and $\sigma(s_z + m_z - 1) < s_z + m_z - 1$):* $q := s_z + m_z$, $t := s_z + m_z - 1$.
  - *Case C ($\sigma(s_z) < s_z$ and $\sigma(s_z + m_z - 1) > s_z + m_z - 1$, hence $m_z \ge 2$):* Let $p := \max\{y \in B_z : \sigma(y) < y\}$ (so $p \le s_z + m_z - 2$ and $\sigma(p + 1) > p + 1$), and set $q := p + 1$, $t := p$.

Let $x := \sigma^{-1}(t)$ and let $\iota_q : [M] \hookrightarrow [M + 1] \setminus \{q\}$ be $\iota_q(y) = y$ ($y < q$) and $\iota_q(y) = y + 1$ ($y \ge q$). Define $\hat{\sigma} \in S_{M+1}$ by subdividing the single arc $x \to t$ through $q$:
$$\hat{\sigma}(\iota_q(y)) = \iota_q(\sigma(y)) \;\;(y \neq x), \qquad \hat{\sigma}(\iota_q(x)) = q, \qquad \hat{\sigma}(q) = \iota_q(t),$$
and return $\mathbf{m}' = (m_0, \dots, m_z + 1, \dots, m_{s-1})$ and $\hat{\sigma}$.

### Exactness, injectivity, and left inverse (Proof P2)
- **Single $(M+1)$-cycle & induced-cycle preservation:** Subdividing one arc $x \to t$ of the single $M$-cycle $\sigma$ through a new vertex $q \in B_z^{\mathrm{new}}$ produces a single $(M+1)$-cycle $\hat{\sigma}$ whose first-return map on $[M+1] \setminus \{q\}$ is $\iota_q \circ \sigma \circ \iota_q^{-1}$, so its standardised first-return map on $\bigsqcup_{r \neq z} B_r$ equals $\sigma|_{\bigsqcup_{r \neq z} B_r}$ identically.
- **Block-monotonicity on $B_z^{\mathrm{new}}$:**
  - Case A: $q = s_z$ sits at the bottom of $B_z^{\mathrm{new}}$; $\hat{\sigma}(q) = s_z + 1 < \sigma(s_z) + 1 = \hat{\sigma}(q + 1)$ since $\sigma(s_z) \ge s_z + 1$, and $x = \sigma^{-1}(s_z) \notin B_z$ since $\sigma(y) > s_z$ for all $y \in B_z$.
  - Case B: $q = s_z + m_z$ sits at the top of $B_z^{\mathrm{new}}$; $\hat{\sigma}(q - 1) = \sigma(s_z + m_z - 1) < s_z + m_z - 1 = \hat{\sigma}(q)$, and $x \notin B_z$ since $\sigma(y) < s_z + m_z - 1$ for all $y \in B_z$.
  - Case C: $q = p + 1$ lies strictly inside $B_z^{\mathrm{new}}$ between $p$ and $q + 1$ (old $p + 1$). Since $\sigma(p) < p$ and $\sigma(p + 1) > p + 1$, no $y \in B_z$ has $\sigma(y) = p$, so $x \notin B_z$. Moreover,
    $$\hat{\sigma}(p) = \sigma(p) \le p - 1 \;<\; p = \hat{\sigma}(q) \;<\; p + 3 \le \sigma(p + 1) + 1 = \hat{\sigma}(q + 1).$$
- **Block-monotonicity on $x$'s block $B_c$ ($c \neq z$):** In all three cases, $q$ and $\iota_q(t)$ are consecutive in $[M + 1]$ ($\iota_q(t) = q + 1$ in Case A; $\iota_q(t) = q - 1$ in Cases B–C). For any $y < x$ in $B_c$, $\sigma(y) < t \implies \hat{\sigma}(\iota_q(y)) = \iota_q(\sigma(y)) < \min(q, \iota_q(t)) \le q = \hat{\sigma}(\iota_q(x))$; for any $y > x$ in $B_c$, $\sigma(y) > t \implies \hat{\sigma}(\iota_q(y)) = \iota_q(\sigma(y)) > \max(q, \iota_q(t)) \ge q = \hat{\sigma}(\iota_q(x))$. Hence $\hat{\sigma} \in \operatorname{GR}(\mathbf{m}')$.
- **Injectivity and left inverse:** On $\operatorname{im}(\mathcal{I}_z)$, the inserted rank $q$ is uniquely recoverable as the unique element of $B_z^{\mathrm{new}}$ satisfying $\hat{\sigma}(q) = q + 1$ at $q = s_z$ (Case A), $\hat{\sigma}(q) = q - 1$ at $q = s_z + m_z$ (Case B), or $\hat{\sigma}(q) = q - 1$ inside $B_z^{\mathrm{new}}$ (Case C, where $\hat{\sigma}(y) \le y - 1$ for $y \le p$ has $\hat{\sigma}(p) \le p - 1$ with $\hat{\sigma}(q) = p = q - 1$ and $\hat{\sigma}(y) \ge y + 2$ for $y \ge q + 1$, so $q$ is the unique largest element of $B_z^{\mathrm{new}}$ with $\hat{\sigma}(y) < y$!). Contracting out $q$ recovers $\sigma$ identically in $O(M)$ time. (Cost: $O(M)$ time and space.) $\square$

---

## Construction 3: Exact Catalysis Threshold & Synergy Certifier (`solve_profile_exact`, `exact_catalysis_threshold`)

- **Algorithm:** For a target profile $\boldsymbol{\pi}$ at cut $j$:
  1. Test $n_z = 0$ (using the $O(N)$ binary four-piece test when $k = 2$, or `solve_profile_exact` when $k \ge 3$).
  2. Compute the certified upper bound $U = B_j(\boldsymbol{\pi})$ from Construction 1.
  3. For $n_z = 1, 2, \dots, U - 1$, run exact BWT-$L$ prefix backtracking (`solve_profile_exact`) over `parikh = (n_1, ..., n_j, n_z, n_{j+1}, ..., n_k)` with online pruning: (i) no self-loops ($n > 1$); (ii) Lemma-0 extreme-block inequalities ($r = 0$ stay edges satisfy $p > u$; $r = k$ stay edges satisfy $p < u$ when $n > 1$); (iii) premature-cycle pruning ($s + 1 < n$); and (iv) backward/forward partial first-return consistency against every prescribed $\pi_r$. Return the first $n_z$ admitting a witness, or return Construction 1's witness at $n_z = U$.
- **Soundness, completeness, and cost:** By Theorem 2 of [local-cycle-catalysis-thresholds.md](../laws/local-cycle-catalysis-thresholds.md), the realisable $n_z$ form an exact ray $[\kappa_j(\boldsymbol{\pi}), \infty)$ bounded above by $B_j(\boldsymbol{\pi})$, so linear scan (or binary search) finds $\kappa_j(\boldsymbol{\pi})$ exactly. Cross-validated in `verify_all.py` (`V1`) against exact Möbius primitive-necklace counts across 12 Parikh vectors plus empty and unary boundaries with 0 discrepancies. Worst-case backtracking time remains exponential in $N + n_z$, whereas Constructions 1 and 2 run in polynomial/output-linear time.

---

## Boundary cases and standing by part

- **Empty word ($N = 0$):** `universal_d_catalyst_assemble((), 0, d) = ((), 0)`; `solve_profile_exact((), ()) = [()]`.
- **Unary singleton ($k = 1, n_1 = 1$):** $\pi_1 = (0)$, $\kappa_0 = \kappa_1 = 0$, Construction 1 returns `w = (a_1,)`, $n_z = 0$; `inflate_catalyst` refuses $n_z = 1 \to 2$ on unary alphabet since no primitive unary word of length $2$ exists.
- **Unary $k = 1, n_1 \ge 2$:** $\operatorname{Des}(\pi_1) \neq \emptyset$; Construction 1 with $d = 1$ achieves the exact binary thresholds $\kappa_0(\pi_1) = \operatorname{maj}(\pi_1)$ and $\kappa_1(\pi_1) = \operatorname{comaj}(\pi_1)$.

| Part | Standing | Evidence |
|---|---|---|
| Construction 1: Universal $d$-Catalyst Block-Chain Assembly ($d \ge 1$) | `independently-proved` | Proof P1; `verify_all.py` `V2` (714 cases $k=1..4$), `V3` (1,653 cases $d=1,2,3$) |
| Construction 2: Exact Catalyst Inflation Operator $\mathcal{I}_z$ (injectivity, exact induced cycle, left inverse) | `independently-proved` | Proof P2; `verify_all.py` `V4` (420 applications across 9 Parikh vectors) |
| Construction 3: Exact Threshold & Synergy Certifier (`solve_profile_exact`) | `independently-proved` | Soundness/completeness + `verify_all.py` `V1`, `V5`, `V6`, `V9` (0 discrepancies) |
