```toml
id = "higher-order-marginal-compatibility-and-catalysis"
kind = "law"
notation = "A = {a_0 < ... < a_{k-1}}; n = (n_0,...,n_{k-1}); GR(n); L_n; MC_r(n); kappa_j(pi); Infl_c; pi_m^max; alpha_{n_0, s}; Des, maj, comaj, cdes; f(x,y)"
standing = "independently-proved"   # Theorems 1-5 independently proved here (unchecked by a second reader); exact finite witnesses verified in verify_all.py
statement = "In the Gessel-Reutenauer / BWT local first-return setting for k >= 2 ordered letters: (1) every block B_c of any sigma in GR(n) (N >= 2) admits an explicit O(N) rank-inflation preserving all other local cycles, making catalysis at every alphabet cut j an upward ray {n_* >= kappa_j(pi)}; (2) every arbitrary tuple pi in C(n) is universally catalysable at every cut j with kappa_j(pi) <= sum_{c<j} comaj(pi_c) + sum_{c>=j} maj(pi_c), and every marginally realisable binary pair on (m,m) satisfies kappa_mid <= 2m - 2 (making (rev_m, fwd_m)'s 2m - 5 asymptotically extremal); (3) dropping binary marginal realisability forces superlinear catalysis thresholds: the explicit max-descent cycle pi_m^max obeys kappa_j(pi_m^max, pi_b) = Omega(m^{1 + 1/(beta+1)}) at ratio beta = n_b/(m-1) via a Shannon-entropy word-budget bound, achieving exact Theta(m^{3/2}) single-block marginal scaling on (m,m,n_c); (4) for (rev_m, fwd_m), splitting a single-zone catalyst into d >= 1 letters leaves the total threshold invariant (m-2 outer, 2m-5 middle) whereas placing one catalyst on each outer side collapses the threshold to constant 2 (word x b^m z a^m), and for other profiles middle catalysis strictly beats both extremal cuts (already (2,1,2) and (4,2,4) on (5,5)); (5) for every k >= 3, on one explicit Parikh vector n_k all k-1 inclusions in the r-wise marginal compatibility hierarchy Glob = MC_k < MC_{k-1} < ... < MC_2 < MC_1 are simultaneously strict, supplemented by compact tight-hub Brunnian witnesses at k=3,4,5 and exact kappa_j = 1 catalysis of the minimal (3,5,3) Borromean obstruction at all four cuts."
hypotheses = ["A = {a_0 < ... < a_{k-1}} finite totally ordered alphabet", "Parikh vector n = (n_0, ..., n_{k-1}) in Z_{>=1}^k with N = sum_c n_c", "Primitive necklaces identified via Gessel-Reutenauer / BWT with block-monotone single N-cycles GR(n)"]
sources = [
  "I. M. Gessel and C. Reutenauer (1993), Counting permutations with given cycle structure and descent set, J. Combin. Theory Ser. A 64(2), 189-215 (classical bijection foundation; printed theorem numbers not re-read)",
  "M. Crochemore, J. Desarmenien, and D. Perrin (2005), A note on the Burrows-Wheeler transformation, Theor. Comput. Sci. 332(1-3), 567-572, arXiv:cs/0502073",
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino (2007), An extension of the Burrows-Wheeler transform, Theor. Comput. Sci. 387(3), 298-312",
  "cow / acow / appcw (Lothaire trilogy, background context on Lyndon words and conjugacy; printed locators not used as proof premises)"
]
dependencies = [
  "library/laws/local-cyclic-order-realisability.md",
  "library/laws/multi-letter-local-cyclic-compatibility.md",
  "library/laws/multiletter-local-cycle-compatibility.md",
  "library/constructions/local-cyclic-block-refinement.md",
  "library/constructions/universal-catalysis-and-brunnian-assembly.md"
]
evidence = [
  "research/transformations-and-realisations/higher-order-marginal-catalysis/log.md",
  "research/transformations-and-realisations/higher-order-marginal-catalysis/toolkit.py",
  "research/transformations-and-realisations/higher-order-marginal-catalysis/verify_all.py",
  "research/transformations-and-realisations/higher-order-marginal-catalysis/results.txt",
  "research/transformations-and-realisations/higher-order-marginal-catalysis/findings.tsv"
]
```

# Higher-order marginal compatibility, universal catalysis, and superlinear catalysis bounds for local cyclic orders

## Setting and notation

Let $A = \{a_0 < a_1 < \dots < a_{k-1}\}$ be a finite totally ordered alphabet ($k \ge 1$) and $\mathbf{n} = (n_0, \dots, n_{k-1}) \in \mathbb{Z}_{\ge 1}^k$ a Parikh vector of total length $N = \sum_{c=0}^{k-1} n_c$. Partition $[N] := \{0, \dots, N - 1\}$ into consecutive first-letter blocks $B_c = [s_c, s_c + n_c)$ ($s_c = \sum_{j < c} n_j$). Under the Gessel–Reutenauer / BWT bijection, primitive necklaces $\mathcal{N}_{\mathrm{prim}}(\mathbf{n})$ biject with the set $\operatorname{GR}(\mathbf{n})$ of single $N$-cycles $\sigma \in S_N$ strictly increasing on each block $B_c$, with block-transition counts $M_{c, d} := |S_{c, d}|$ where $S_{c, d} := \{x \in B_c : \sigma(x) \in B_d\}$.

Let $\mathcal{L}_{\mathbf{n}} : \operatorname{GR}(\mathbf{n}) \to \mathcal{C}(\mathbf{n}) := \prod_{c=0}^{k-1} \mathrm{Cyc}(n_c)$ extract the tuple $(\pi_0, \dots, \pi_{k-1})$ of standardised local first-return cycles on each block. For a single $m$-cycle $\pi \in \mathrm{Cyc}(m)$ on $[m] = \{0, \dots, m - 1\}$:
- $\operatorname{Des}(\pi) := \{i \in \{0, \dots, m - 2\} : \pi(i) > \pi(i + 1)\}$,
- $\operatorname{maj}(\pi) := \sum_{i \in \operatorname{Des}(\pi)} (i + 1)$, $\quad \operatorname{comaj}(\pi) := \sum_{i \in \operatorname{Des}(\pi)} (m - 1 - i)$,
- $\operatorname{cdes}(\pi) := |\{i \in [m] : \pi(i) < i\}|$,
- $\mathrm{fwd}_m(i) = (i + 1) \bmod m$, $\quad \mathrm{rev}_m(i) = (i - 1) \bmod m$,
- alphabet-reversal dual $\bar{\pi}(i) := (m - 1) - \pi(m - 1 - i)$ (swapping $\operatorname{maj} \leftrightarrow \operatorname{comaj}$ and $\mathrm{fwd}_m \leftrightarrow \mathrm{rev}_m$).

For an alphabet cut $j \in \{0, 1, \dots, k\}$, let $\mathbf{n}^{(j, n_*)} := (n_0, \dots, n_{j-1}, n_*, n_j, \dots, n_{k-1})$ insert an auxiliary catalyst letter $x_*$ with $a_0 < \dots < a_{j-1} < x_* < a_j < \dots < a_{k-1}$. For $\boldsymbol{\pi} \in \mathcal{C}(\mathbf{n})$, define its **catalysis threshold** at cut $j$:
$$\kappa_j(\boldsymbol{\pi}) := \inf\bigl\{n_* \in \mathbb{Z}_{\ge 1} : \exists \sigma \in \operatorname{GR}(\mathbf{n}^{(j, n_*)}) \text{ inducing } \boldsymbol{\pi} \text{ on the } k \text{ original blocks}\bigr\}$$
(or $0$ if $\boldsymbol{\pi} \in \operatorname{im}(\mathcal{L}_{\mathbf{n}})$ when $n_* = 0$ is permitted; in binary $(n_a, n_b)$ we write $\kappa_{\mathrm{bot}} = \kappa_0$, $\kappa_{\mathrm{mid}} = \kappa_1$, $\kappa_{\mathrm{top}} = \kappa_2$).

For $1 \le r \le k$, define the **$r$-wise marginal compatibility class** $\mathrm{MC}_r(\mathbf{n}) \subseteq \mathcal{C}(\mathbf{n})$:
$$\boldsymbol{\pi} \in \mathrm{MC}_r(\mathbf{n}) \iff \forall S \subseteq \{0, \dots, k - 1\} \text{ with } |S| = r,\ \exists \sigma^{(S)} \in \operatorname{GR}(\mathbf{n}) \text{ such that } \forall c \in S,\ \pi_c(\sigma^{(S)}) = \pi_c.$$
Thus $\mathrm{Glob}(\mathbf{n}) = \mathrm{MC}_k(\mathbf{n}) \subseteq \mathrm{MC}_{k-1}(\mathbf{n}) \subseteq \dots \subseteq \mathrm{MC}_2(\mathbf{n}) \subseteq \mathrm{MC}_1(\mathbf{n}) \subseteq \mathcal{C}(\mathbf{n})$. A tuple in $\mathrm{MC}_{k-1}(\mathbf{n}) \setminus \mathrm{MC}_k(\mathbf{n})$ is a **$k$-ary Brunnian obstruction** ($3$-ary = Borromean).

We invoke two laws established in prior records (`multi-letter-local-cyclic-compatibility.md`, `multiletter-local-cycle-compatibility.md`):
- **Lemma 0 (Extreme-block exceedances):** $\sigma(x) > x$ on $S_{0,0}$ and $\sigma(y) < y$ on $S_{k-1, k-1}$.
- **Return-Word Descent-Code (Law 1 of PR #18):** For any letter $a_c$, the $n_c$ gap words $g_0, \dots, g_{n_c - 1} \in (A \setminus \{a_c\})^*$ ordered by rank in $B_c$ satisfy $g_0 \preceq_c \dots \preceq_c g_{n_c - 1}$ with $g_i \prec_c g_{i+1}$ for all $i \in \operatorname{Des}(\pi_c)$, where $u \prec_c v \iff u a_c <_{\mathrm{lex}} v a_c$.
- **Cyclic-Descent Transition Bound (Law 2 of PR #18):** For all $c, d \in \{0, \dots, k - 1\}$ with $I = S_{c, d}$, $\operatorname{cdes}(\pi_c|_I) \le \operatorname{cdes}(\pi_d)$.

---

## Standing by part

| Result | Standing | Evidence |
|---|---|---|
| Theorem 1 (Universal Block-Inflation & Catalysis Ray Monotonicity) | `independently-proved` | Proof below; `verify_all.py` V1 (1,612 exhaustive inflations & contractions across 9 Parikh vectors) |
| Theorem 2 (Universal Catalysis & Asymptotic Extremality of $(\mathrm{rev}_m, \mathrm{fwd}_m)$ among Marginally Realisable Pairs) | `independently-proved` | Proof below; `verify_all.py` V2 (979 instances across all cuts $0 \dots k$ + exact $2m-4$ on $(\mathrm{rev}_m, \mathrm{fwd}_m)$) |
| Theorem 3 (Shannon-Entropy Word-Budget Lemma, Superlinear $\Omega(m^{1 + 1/(\beta+1)})$ Catalysis Lower Bound, and Exact $\Theta(m^{3/2})$ Balanced Marginal Scaling) | `independently-proved` | Proof below; `verify_all.py` V3 ($\pi_m^{\max}$ for $m=3..50$; 84 one-$b$ realisations $m=3..30$ across all 3 cuts) |
| Theorem 4 (Multi-Letter Single-Zone Invariance, Two-Sided Collapse to Constant $2$, and Middle-Beats-Extremal Reversal) | `independently-proved` | Proofs below + exact witnesses; `verify_all.py` V4 (400 two-sided words, 27 split-catalyst realisations, $(5,5,1,1)$ & $(4,1,1,4)$ refusals, $(2,1,2)$ & $(4,2,4)$ and 14 marginal witnesses on $(5,5)$) |
| Theorem 5 (Complete Simultaneous Strict Hierarchy $\mathrm{MC}_k \subsetneq \dots \subsetneq \mathrm{MC}_1$ for All $k \ge 3$, Minimum Block-Size Lemma, Compact Brunnian Witnesses & Borromean Catalysis) | `independently-proved` | Proof below; `verify_all.py` V5 (Key Lemma exhaustive $n_0=4..8$; 208 hierarchy words $k=3..10$; compact $k=3,4,5$ Brunnian & $(3,5,3)$ Borromean catalysis) |

*(All independent proofs above are written here and not yet independently checked by a second reader.)*

---

## Theorem 1 (Universal Block-Inflation and Catalysis Ray Monotonicity)

Let $k \ge 1$, $\mathbf{n} \in \mathbb{Z}_{\ge 1}^k$ with $N = \sum_{c=0}^{k-1} n_c \ge 2$, $\sigma \in \operatorname{GR}(\mathbf{n})$, and $c \in \{0, \dots, k - 1\}$ with block $B_c = [L, R)$ ($R = L + n_c$).

1. **Rank-inflation operator $\operatorname{Infl}_c$:** Because $\sigma$ is a single $N$-cycle with $N \ge 2$, it has no fixed points, so every $w \in B_c$ satisfies either $\sigma(w) > w$ or $\sigma(w) < w$. Define $(z, p)$ by:
   - if $\{w \in B_c : \sigma(w) > w\} \neq \emptyset$, set $z := \min\{w \in B_c : \sigma(w) > w\}$ and $p := z$;
   - otherwise ($\sigma(w) < w$ for all $w \in B_c$), set $z := R - 1$ and $p := R$.
   Let $u := \sigma^{-1}(z)$, let $\iota_p : [N] \hookrightarrow [N + 1] \setminus \{p\}$ shift values $\ge p$ by $+1$, and define $\hat{\sigma} \in S_{N+1}$ by subdividing the edge $u \to z$ through $p$:
   $$\hat{\sigma}(\iota_p(y)) := \iota_p(\sigma(y)) \;\;(y \neq u), \qquad \hat{\sigma}(\iota_p(u)) := p, \qquad \hat{\sigma}(p) := \iota_p(z).$$
   Then $\hat{\sigma} \in \operatorname{GR}(\mathbf{n} + \mathbf{e}_c)$, $\pi_d(\hat{\sigma}) = \pi_d(\sigma)$ for every $d \neq c$, and contracting rank $p$ recovers $\sigma$ identically.
2. **Catalysis ray monotonicity:** For every $k \ge 1$, $\mathbf{n} \in \mathbb{Z}_{\ge 1}^k$, $\boldsymbol{\pi} \in \mathcal{C}(\mathbf{n})$, and cut $j \in \{0, \dots, k\}$, the set of catalyst multiplicities $n_* \ge 1$ realising $\boldsymbol{\pi}$ in $\operatorname{GR}(\mathbf{n}^{(j, n_*)})$ is an upward ray $\{n_* \in \mathbb{Z}_{\ge 1} : n_* \ge \kappa_j(\boldsymbol{\pi})\}$.

*Proof.*
1. Since $\hat{\sigma}$ subdivides one directed edge $u \to z$ of the single $N$-cycle $\sigma$ into $u \to p \to z$, $\hat{\sigma}$ is a single $(N+1)$-cycle, and contracting $p$ recovers $\sigma$. Because $p$ lies in the inflated block $\hat{B}_c = [L, R + 1)$, the induced first-return cycle on every other block $B_d$ ($d \neq c$) is unchanged. It remains to check strict block-monotonicity of $\hat{\sigma}$:
   - *Away from position $p$:* Since $p \in \{z, z + 1\}$, the integers $p$ and $\iota_p(z)$ are consecutive ($\{z, z + 1\}$ in Case 1 and $\{R, R - 1\}$ in Case 2), and $\iota_p$ skips $p$. Hence for every $y \neq u$, $\iota_p(\sigma(y)) < \iota_p(z) \iff \iota_p(\sigma(y)) < p$, and $\iota_p(\sigma(y)) > \iota_p(z) \iff \iota_p(\sigma(y)) > p$. Thus replacing $\hat{\sigma}(\iota_p(u))$ from $\iota_p(z)$ to $p$ preserves all pairwise order relations among elements of $[N + 1] \setminus \{p\}$ within every block.
   - *At position $p$ inside $\hat{B}_c$:*
     - *Case 1 ($p = z$, $\sigma(z) > z$, and $\sigma(w) < w$ for all $w \in [L, z)$):* First note that if $u \in B_c$, then $\sigma(u) = z < \sigma(z)$ forces $u < z$ (by monotonicity of $\sigma$ on $B_c$), so $\iota_z(u) = u < z$ and $\hat{\sigma}(u) = z < z + 1 = \hat{\sigma}(z)$. Next check the immediate neighbours of $p = z$ in $\hat{B}_c$:
       - Right neighbour is $z + 1 = \iota_z(z)$ (with $z \neq u$ since $\sigma$ has no fixed points): $\hat{\sigma}(z + 1) = \iota_z(\sigma(z)) = \sigma(z) + 1 \ge z + 2 > z + 1 = \hat{\sigma}(z)$.
       - Left neighbour (if $z > L$) is $z - 1 = \iota_z(z - 1)$: by minimality of $z$, $\sigma(z - 1) < z - 1 < z$, so $z - 1 \neq u$ and $\hat{\sigma}(z - 1) = \iota_z(\sigma(z - 1)) = \sigma(z - 1) < z - 1 < z + 1 = \hat{\sigma}(z)$.
     - *Case 2 ($z = R - 1$, $p = R$, and $\sigma(w) < w$ for all $w \in B_c$):* First note $u \notin B_c$ (if $u \in B_c$, then $\sigma(u) = R - 1 \ge u$, contradicting $\sigma(w) < w$ on $B_c$). There is no right neighbour of $p = R$ in $\hat{B}_c = [L, R + 1)$. The left neighbour is $R - 1 = \iota_R(R - 1) \neq \iota_R(u)$, with $\hat{\sigma}(R - 1) = \iota_R(\sigma(R - 1)) = \sigma(R - 1) < R - 1 = \iota_R(R - 1) = \hat{\sigma}(R)$.
   Thus $\hat{\sigma}$ is strictly increasing on every block.
2. Immediate from iterating $\operatorname{Infl}_j$ on the catalyst block $B_*$ (noting $N + n_* \ge 2$ whenever $k \ge 1, n_* \ge 1$). $\square$

---

## Theorem 2 (Universal Catalysis and Asymptotic Extremality of $(\mathrm{rev}_m, \mathrm{fwd}_m)$)

Let $k \ge 2$, $\mathbf{n} = (n_0, \dots, n_{k-1}) \in \mathbb{Z}_{\ge 1}^k$, $\boldsymbol{\pi} = (\pi_0, \dots, \pi_{k-1}) \in \mathcal{C}(\mathbf{n})$ (completely arbitrary, not assumed marginally realisable), and $j \in \{0, \dots, k\}$.

1. **Universal catalysis bound:** $\kappa_j(\boldsymbol{\pi}) < \infty$, and an explicit $O(N + n_*)$ isolated-block construction achieves
   $$\kappa_j(\boldsymbol{\pi}) \;\le\; \sum_{c < j} \operatorname{comaj}(\pi_c) \;+\; \sum_{c \ge j} \operatorname{maj}(\pi_c).$$
2. **Sharp binary middle-cut bound:** For $k = 2$ at the middle cut $j = 1$ ($a < x_* < b$), the same construction achieves
   $$\kappa_{\mathrm{mid}}(\pi_a, \pi_b) \;\le\; \bigl(\operatorname{comaj}(\pi_a) - |\operatorname{Des}(\pi_a)|\bigr) \;+\; \bigl(\operatorname{maj}(\pi_b) - |\operatorname{Des}(\pi_b)|\bigr).$$
   In particular, for $(\mathrm{rev}_m, \mathrm{fwd}_m)$ on $(m, m)$, this gives $2m - 4$ (within $1$ of the exact optimum $2m - 5$).
3. **Asymptotic extremality among marginally realisable binary pairs:** For every binary marginally realisable pair $(\pi_a, \pi_b)$ on $(n_a, n_b)$ ($\operatorname{comaj}(\pi_a) \le n_b$ and $\operatorname{maj}(\pi_b) \le n_a$, with $n_a, n_b \ge 2$),
   $$\kappa_{\mathrm{mid}}(\pi_a, \pi_b) \;\le\; n_a + n_b - 2.$$
   Hence on balanced $(m, m)$, every marginally realisable binary pair has $\kappa_{\mathrm{mid}} \le 2m - 2$, so $(\mathrm{rev}_m, \mathrm{fwd}_m)$'s threshold $2m - 5$ is within an additive constant $3$ of the universal maximum over all marginally realisable pairs.

*Proof.* Relabel the original letters around $x_*$ as $a'_c < x_*$ for $c < j$ and $a'_c > x_*$ for $c \ge j$. Form a circular word $W = W_0 W_1 \cdots W_{k-1}$ concatenating one contiguous block $W_c$ per letter $a'_c$, where $W_c$ visits all $n_c$ occurrences of $a'_c$ in the cyclic order of $\pi_c$ ending at a designated exit rank $\ell_c \in [n_c]$, and follows the occurrence of rank $i \in [n_c]$ by $x_*^{e_c(i)}$. Write $a_{\mathrm{next}} := a'_{(c+1) \bmod k} \neq a'_c$ for the first letter of $W_{(c+1)\bmod k}$. Choose $\ell_c$ and $e_c$ as follows:

- **When $a'_c < x_*$** (larger powers of $x_*$ give larger rotations):
  - If $a_{\mathrm{next}} > x_*$: set $\ell_c = n_c - 1$, $e_c(0) = 0$, $e_c(i + 1) = e_c(i) + \mathbf{1}[i \in \operatorname{Des}(\pi_c)]$ for $0 \le i \le n_c - 3$, and $e_c(n_c - 1) = 0$. Cost $= \sum_{d \in \operatorname{Des}(\pi_c)} (n_c - 2 - d) = \operatorname{comaj}(\pi_c) - |\operatorname{Des}(\pi_c)|$.
  - If $a'_c < a_{\mathrm{next}} < x_*$: same on $0 \dots n_c - 2$, and set $e_c(n_c - 1) = e_c(n_c - 2)$ (or $0$ if $n_c = 1$). Cost $= \operatorname{comaj}(\pi_c) - |\operatorname{Des}(\pi_c)| + |\operatorname{Des}(\pi_c) \cap \{0, \dots, n_c - 3\}| \le \operatorname{comaj}(\pi_c)$.
  - If $a_{\mathrm{next}} < a'_c < x_*$: set $\ell_c = 0$, $e_c(0) = 0$, $e_c(1) = 0$, $e_c(i + 1) = e_c(i) + \mathbf{1}[i \in \operatorname{Des}(\pi_c)]$ for $1 \le i \le n_c - 2$. Cost $= \sum_{d \in \operatorname{Des}(\pi_c) \cap \{1, \dots, n_c - 2\}} (n_c - 1 - d) \le \operatorname{comaj}(\pi_c)$.
- **When $a'_c > x_*$** (by exact alphabet-reversal duality; larger powers of $x_*$ give smaller rotations):
  - If $a_{\mathrm{next}} < x_*$: set $\ell_c = 0$, $e_c(n_c - 1) = 0$, $e_c(i) = e_c(i + 1) + \mathbf{1}[i \in \operatorname{Des}(\pi_c)]$ for $n_c - 2 \ge i \ge 1$, and $e_c(0) = 0$. Cost $= \sum_{d \in \operatorname{Des}(\pi_c) \cap \{1, \dots, n_c - 2\}} d \le \operatorname{maj}(\pi_c) - |\operatorname{Des}(\pi_c)|$ (exact when $0 \notin \operatorname{Des}(\pi_c)$, and strictly smaller when $0 \in \operatorname{Des}(\pi_c)$).
  - If $x_* < a_{\mathrm{next}} < a'_c$: same on $1 \dots n_c - 1$ with $e_c(0) = e_c(1)$, cost $\le \operatorname{maj}(\pi_c)$.
  - If $x_* < a'_c < a_{\mathrm{next}}$: set $\ell_c = n_c - 1$, $e_c(n_c - 1) = 0$, $e_c(n_c - 2) = 0$, $e_c(i) = e_c(i + 1) + \mathbf{1}[i \in \operatorname{Des}(\pi_c)]$ for $n_c - 3 \ge i \ge 0$, cost $\le \operatorname{maj}(\pi_c)$.

*Correctness:* Because $k \ge 2$, the $k$ distinct letters $a'_0, \dots, a'_{k-1}$ occupy disjoint contiguous circular arcs of $W$, so $W$ is automatically primitive. To verify that the $n_c$ rotations of $W$ starting with $a'_c$ satisfy $R(x) < R(y)$ for all $0 \le x < y < n_c$, let $t(x) \in \{0, \dots, n_c - 1\}$ be the number of $\pi_c$-steps from $x$ to $\ell_c$, and induct on $\min(t(x), t(y))$:
- *Base case $\min(t(x), t(y)) = 0$:* In every case with $\ell_c = n_c - 1$, necessarily $y = n_c - 1$; comparing $a'_c x_*^{e_c(x)} a'_c \cdots$ against $a'_c x_*^{e_c(n_c-1)} a_{\mathrm{next}} \cdots$ yields $R(x) < R(n_c - 1)$ because either $a_{\mathrm{next}} > x_* > a'_c$ (immediate at index $1 + \min(e_c(x), e_c(n_c-1))$), or $a'_c < a_{\mathrm{next}} < x_*$ with $e_c(x) \le e_c(n_c-1)$ (at index $1 + e_c(x)$ we compare $a'_c$ against $x_*$ or $a_{\mathrm{next}}$, both $> a'_c$), or $x_* < a'_c < a_{\mathrm{next}}$ with $e_c(n_c-1) = 0$ (at index $1$ we compare $a'_c$ or $x_*$ against $a_{\mathrm{next}}$, both $< a_{\mathrm{next}}$). In every case with $\ell_c = 0$, necessarily $x = 0$, and the symmetric inequalities give $R(0) < R(y)$.
- *Inductive step $\min(t(x), t(y)) \ge 1$:* Both $x$ and $y$ are followed by $x_*^{e_c(\cdot)} a'_c$. If $e_c(x) \neq e_c(y)$, comparing $a'_c$ vs $x_*$ at index $1 + \min(e_c(x), e_c(y))$ yields $R(x) < R(y)$ directly. If $e_c(x) = e_c(y)$, by construction there is no descent of $\pi_c$ in $\{x, \dots, y - 1\}$, so $\pi_c(x) < \pi_c(y)$ with $\min(t(\pi_c(x)), t(\pi_c(y))) = \min(t(x), t(y)) - 1$; the induction hypothesis gives $R(\pi_c(x)) < R(\pi_c(y))$, whence $R(x) = a'_c x_*^{e_c(x)} R(\pi_c(x)) < a'_c x_*^{e_c(y)} R(\pi_c(y)) = R(y)$.

At the binary middle cut $j = 1$ ($a'_0 < x_* < a'_1$), block $0$ has $a_{\mathrm{next}} = a'_1 > x_*$ and block $1$ has $a_{\mathrm{next}} = a'_0 < x_*$, yielding part (2). For any $m \ge 2$, every single $m$-cycle has $|\operatorname{Des}(\pi)| \ge 1$, giving part (3). (If the minimal total $n_* = 0$, adding any $\Delta \ge 1$ to $e_c(\ell_c)$ on a crossing/increasing boundary preserves all inequalities; or apply Theorem 1.) $\square$

---

## Theorem 3 (Superlinear Catalysis Lower Bound and Exact $\Theta(m^{3/2})$ Marginal Scaling)

Define the perspective-entropy function $f(x, y) := (x + y)\log_2(x + y) - x\log_2 x - y\log_2 y$ on $\mathbb{R}_{\ge 0}^2$ (with $0\log_2 0 := 0$).

1. **Shannon-Entropy Word-Budget Lemma:** Let $S \subseteq \{b, c\}^*$ be any finite set of $M \ge 2$ pairwise distinct binary words with $\sum_{w \in S} |w|_b \le B$ and $\sum_{w \in S} |w|_c \le C$. Setting $\beta := B / M$ and $\alpha := C / M$,
   $$\log_2 M \;\le\; f(\beta, \alpha) + f(\beta, 1) + f(\alpha, 1).$$
   Consequently, for $\beta > 0$,
   $$M \;\le\; 2^{f(\beta, 1)}\, e^{\beta + 1}\, (1 + \alpha)\Bigl(1 + \frac{\alpha}{\beta}\Bigr)^{\beta}.$$
   In particular, for $\beta \ge 1$, $1 + \alpha \ge e^{-1}\, 2^{-f(\beta, 1)/(\beta + 1)}\, M^{1/(\beta + 1)}$, so $C = \alpha M = \Omega_{\beta}\!\bigl(M^{1 + \frac{1}{\beta + 1}}\bigr)$.

2. **Explicit Max-Descent Cycle Family $\pi_m^{\max} \in \mathrm{Cyc}(m)$ ($m \ge 3$):**
   - For odd $m = 2q + 1$: $\pi_m^{\max}(0) = q$, $\pi_m^{\max}(i) = m - i$ ($1 \le i \le q$), $\pi_m^{\max}(i) = m - 1 - i$ ($q + 1 \le i \le m - 1$).
   - For even $m = 2q$: $\pi_m^{\max}(i) = m - 1 - i$ ($0 \le i \le q - 1$), $\pi_m^{\max}(i) = m - 2 - i$ ($q \le i \le m - 2$), $\pi_m^{\max}(m - 1) = q - 1$.
   Then $\pi_m^{\max}$ is a single $m$-cycle with $|\operatorname{Des}(\pi_m^{\max})| = m - 2$ (the maximum possible on $\mathrm{Cyc}(m)$).

3. **Superlinear catalysis lower bound (all cuts):** For every $m \ge 3$, every $n_b \ge 1$ with ratio $\beta = n_b / (m - 1)$, every $\pi_b \in \mathrm{Cyc}(n_b)$, and every alphabet cut $j \in \{0, 1, 2\}$,
   $$\kappa_j(\pi_m^{\max}, \pi_b) \;=\; \Omega_{\beta}\!\left(m^{1 + \frac{1}{\beta + 1}}\right).$$
   In particular, on balanced $(m, m)$, $\kappa_j(\pi_m^{\max}, \pi_b) = \Omega(m^{3/2})$ for every $\pi_b \in \mathrm{Cyc}(m)$ and every cut $j \in \{0, 1, 2\}$ (contrasting sharply with the $O(m)$ upper bound of Theorem 2(3) for all marginally realisable binary pairs).

4. **Matching constructive upper bound ($\Theta(m^{3/2})$ exact scaling for balanced single-block marginal catalysis):** For every $m \ge 3$, every $\pi_a \in \mathrm{Cyc}(m)$, and every cut $j \in \{0, 1, 2\}$, there exists an explicit primitive word of Parikh vector $(m, m, n_c)$ (in the order determined by cut $j$) realising $\pi_a$ on $B_a$ with
   $$n_c \;\le\; \frac{2\sqrt{2}}{3}\, m^{3/2} + O(m).$$
   Hence the worst-case single-block marginal catalysis threshold on $(m, m, n_c)$ scales strictly as $\Theta(m^{3/2})$.

*Proof.*
1. Let $X$ be uniformly distributed on $S$, and $(I, J) = (|X|_b, |X|_c)$ with $\mathbb{E}[I] \le \beta$ and $\mathbb{E}[J] \le \alpha$. By the chain rule of Shannon entropy, $\log_2 M = H(X) = H(I, J) + H(X \mid I, J)$.
   - For every $(i, j) \in \mathbb{Z}_{\ge 0}^2$, the binomial term $(i+j)^{i+j} \ge \binom{i+j}{i} i^i j^j$ yields $\log_2 \binom{i+j}{i} \le f(i, j)$ (exact $0 \le 0$ when $i = 0$ or $j = 0$). On $\mathbb{R}_{>0}^2$, $f_{xx} = -\frac{y}{x(x+y)\ln 2} < 0$, $f_{yy} = -\frac{x}{y(x+y)\ln 2} < 0$, and $f_{xx} f_{yy} - f_{xy}^2 = 0$, so $f$ is concave (and increasing in both arguments, $f_x = \log_2(1 + y/x) \ge 0$). By Jensen's inequality, $H(X \mid I, J) \le \mathbb{E}[f(I, J)] \le f(\mathbb{E}[I], \mathbb{E}[J]) \le f(\beta, \alpha)$.
   - For any $\mathbb{Z}_{\ge 0}$-valued random variable $Z$ of mean $\mu \ge 0$, comparing against the geometric distribution $q_z = \frac{1}{1+\mu}(\frac{\mu}{1+\mu})^z$ via Gibbs' inequality gives $H(Z) \le -\sum_z \mathbb{P}(Z=z)\log_2 q_z = f(\mu, 1)$. Thus $H(I, J) \le H(I) + H(J) \le f(\beta, 1) + f(\alpha, 1)$.
   - Using $\ln(1 + u) \le u$ gives $f(x, y) = x\log_2(1 + y/x) + y\log_2(1 + x/y) \le x\log_2(e(1 + y/x))$, yielding the multiplicative bound and $C = \Omega_\beta(M^{1 + 1/(\beta+1)})$.
2. Direct cycle trace: for $m = 2q + 1$, $0 \to q \to q+1 \to q-1 \to q+2 \to \dots \to 1 \to 2q \to 0$ with $\operatorname{Des} = \{1, \dots, m - 2\}$; for $m = 2q$, $0 \to 2q-1 \to q-1 \to q \to q-2 \to q+1 \to \dots \to 1 \to 2q-2 \to 0$ with $\operatorname{Des} = \{0, \dots, m - 3\}$.
3. In any ternary realisation of $\pi_m^{\max}$ on $(m, n_b, n_c)$ (any cut $j$), the Return-Word Descent-Code (Law 1 of PR #18) requires $m$ gap words $g_0 \preceq_a \dots \preceq_a g_{m-1} \in \{b, c\}^*$ with $m - 2$ strict inequalities, hence a subset $S$ of $M = m - 1$ pairwise distinct gap words whose total letter counts satisfy $\sum_{w \in S} |w|_b \le n_b$ and $\sum_{w \in S} |w|_c \le n_c$. Applying part (1) gives the lower bound; on balanced $(m, m)$, $\beta = \frac{m}{m-1} \in (1, \frac{3}{2}]$ and $(m - 1)^{\frac{1}{\beta + 1}} = (m - 1)^{\frac{1}{2}} \cdot (m - 1)^{-\frac{1}{4m-2}} = \Theta(m^{1/2})$, yielding $n_c = \Omega(m^{3/2})$.
4. Let $J$ be minimal with $\binom{J+2}{2} \ge m$ (so $J = \sqrt{2m} + O(1)$), pick the $m$ words of smallest $c$-count from $\{c^r b c^s : r, s \ge 0,\ r + s \le J\}$, sort them strictly as $g_0 \prec_a g_1 \prec_a \dots \prec_a g_{m-1}$ under the total order $\prec_a$ for cut $j$, and spell $W = a g_{r_0} a g_{r_1} \cdots a g_{r_{m-1}}$ along $\pi_a$ ($r_{t+1} = \pi_a(r_t)$). Distinctness of all $m$ gap words guarantees primitivity and satisfies the descent code of $\pi_a$; total $b$-count is exactly $m$, and total $c$-count is at most $\sum_{t=0}^{J} t(t+1) = \frac{J(J+1)(J+2)}{3} = \frac{2\sqrt{2}}{3} m^{3/2} + O(m)$. $\square$

---

## Theorem 4 (Multi-Letter Catalysis Phase Diagram and Position-Order Reversal)

1. **Multi-letter single-zone invariance via Rank-Splitting Refinement:** For every $m \ge 3$ and every $d \ge 1$:
   - *(One-sided outer split:)* $(\mathrm{rev}_m, \mathrm{fwd}_m)$ on $(B_a, B_b)$ is realisable over $a < b < c_1 < \dots < c_d$ (or $c_1 < \dots < c_d < a < b$) with multiplicities $(m, m, n_1, \dots, n_d)$ **if and only if** $\sum_{r=1}^d n_r \ge m - 2$.
   - *(Middle split:)* $(\mathrm{rev}_m, \mathrm{fwd}_m)$ on $(B_a, B_c)$ is realisable over $a < b_1 < \dots < b_d < c$ with multiplicities $(m, n_1, \dots, n_d, m)$ **if and only if** $\sum_{r=1}^d n_r \ge 2m - 5$.
2. **Two-sided outer collapse to constant $2$:** Over $x < a < b < z$, for **every** $m_a, m_b \ge 1$ and **every** $n_x, n_z \ge 1$, the 4-run primitive word
   $$W^{\mathrm{2\text{-}side}}_{m_a, m_b, n_x, n_z} := x^{n_x}\, b^{m_b}\, z^{n_z}\, a^{m_a}$$
   realises $(\mathrm{rev}_{m_a}, \mathrm{fwd}_{m_b})$ on $(B_a, B_b)$. Thus placing one catalyst on each side of $\{a, b\}$ collapses the linear threshold ($2m - 5$ with two Lemma-0 walls intact; $m - 2$ with one Lemma-0 wall intact) to constant total catalyst count $n_x + n_z = 2$ (zero Lemma-0 walls intact).
3. **Middle-beats-extremal reversal:** Contrary to $(\mathrm{rev}_m, \mathrm{fwd}_m)$, the middle catalyst cut can be strictly cheaper than *both* extremal cuts simultaneously:
   - On $(5, 5)$, the self-dual pair $\bigl((2,4,3,1,0),\, (4,3,1,0,2)\bigr)$ has exact thresholds $(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{top}}) = (2, 1, 2)$ (middle witness `aacaccaaccb`), and $\bigl((3,2,0,4,1),\, (3,0,4,2,1)\bigr)$ has exact thresholds $(4, 2, 4)$ (middle witness `aacbcaccabac`).
   - Even among **marginally realisable** binary-impossible pairs on $(5, 5)$, exactly $14$ pairs satisfy $\kappa_{\mathrm{mid}} = 1 < \min(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{top}})$ (e.g., $(\mathrm{fwd}_5, (2,4,1,0,3))$).

*Proof.*
1. *Necessity:* In the proofs of Theorems 4 and 5 of `multiletter-local-cycle-compatibility.md`, replacing $M_{a,c}, M_{b,c}, M_{c,b}, M_{c,a}$ by the zone sums $\sum_{r=1}^d M_{a, c_r}$ etc. (respectively $M_{a,b} + M_{c,b}$ by $\sum_{r=1}^d (M_{a, b_r} + M_{c, b_r})$) preserves every inequality verbatim, because $S_{ab}$ remains a contiguous interval of $B_a$ (for outer splits) and $M_{aa} \le 1, M_{cc} \le 1, M_{ac} \le 2, M_{ca} \le 2, M_{aa}+M_{cc}+M_{ac}+M_{ca} \le 5$ depend only on the relative order $a < \{b_1, \dots, b_d\} < c$ (for middle splits).
   *Sufficiency:* Apply Rank-Splitting Block Refinement $R_{\pi, \mathbf{n}}$ (`local-cyclic-block-refinement.md`, Construction 2) to split the single catalyst block of size $N_{\mathrm{cat}}$ in $u_{m, N_{\mathrm{cat}}}$ (outer) or $v_{m, N_{\mathrm{cat}}}$ (middle) into $d$ consecutive blocks of any positive sizes $(n_1, \dots, n_d)$ summing to $N_{\mathrm{cat}}$; $R_{\pi, \mathbf{n}}$ preserves $\sigma$ identically and hence preserves $(\pi_a, \pi_b) = (\mathrm{rev}_m, \mathrm{fwd}_m)$.
2. $W^{\mathrm{2\text{-}side}}$ is primitive because $x^{n_x}$ occurs in a single contiguous run. The run $a^{m_a}$ is followed immediately by $x < a$, so $R(a_1) = a^{m_a} x \cdots > \dots > R(a_{m_a}) = a x \cdots$, yielding $\mathrm{rev}_{m_a}$. The run $b^{m_b}$ is followed immediately by $z > b$, so $R(b_1) = b^{m_b} z \cdots < \dots < R(b_{m_b}) = b z \cdots$, yielding $\mathrm{fwd}_{m_b}$.
3. Verified exhaustively by the exact BWT-$L$ backtracking solver `solve_profile_direct` in `verify_all.py` (V4). $\square$

---

## Theorem 5 (Complete Simultaneous Strict Marginal Compatibility Hierarchy $\mathrm{MC}_k \subsetneq \dots \subsetneq \mathrm{MC}_1$)

1. **Minimum Block-Size Lemma:** If $\mathrm{MC}_{k-1}(\mathbf{n}) \setminus \mathrm{MC}_k(\mathbf{n}) \neq \emptyset$ ($k \ge 2$), then $\min_{0 \le c \le k - 1} n_c \ge 3$.
2. **Key Suffix-Descent Lemma:** For $n_0 \ge 2$ and $2 \le s \le n_0$, define the single $n_0$-cycle $\alpha_{n_0, s} \in \mathrm{Cyc}(n_0)$ by
   $$\alpha_{n_0, s}(x) = \begin{cases} x + 1 & 0 \le x < n_0 - s, \\ n_0 - 1 & x = n_0 - s, \\ 0 & x = n_0 - s + 1, \\ x - 1 & n_0 - s + 1 < x \le n_0 - 1, \end{cases}$$
   with descent suffix $T := \{n_0 - s + 1, \dots, n_0 - 1\}$ ($|T| = s - 1$). Then for every subset $I \subseteq [n_0]$,
   $$\operatorname{cdes}\bigl(\alpha_{n_0, s}\big|_I\bigr) \;\ge\; |I \cap T| - 1.$$
3. **Simultaneous Strict Hierarchy Theorem (all $k \ge 3$):** For every $k \ge 3$, define the single explicit Parikh vector
   $$\mathbf{n}_k := \bigl(n_0,\; \underbrace{4k - 3, \dots, 4k - 3}_{k - 2 \text{ times}},\; 2k\bigr), \qquad n_0 := (k - 3)(4k - 3) + 2k + 4.$$
   Then **all $k - 1$ inclusions** in the $r$-wise marginal compatibility hierarchy on $\mathbf{n}_k$ are simultaneously strict:
   $$\mathrm{Glob}(\mathbf{n}_k) = \mathrm{MC}_k(\mathbf{n}_k) \;\subsetneq\; \mathrm{MC}_{k-1}(\mathbf{n}_k) \;\subsetneq\; \dots \;\subsetneq\; \mathrm{MC}_2(\mathbf{n}_k) \;\subsetneq\; \mathrm{MC}_1(\mathbf{n}_k).$$
   Explicitly, for each $r \in \{2, 3, \dots, k\}$, setting $s_r := 2r + \sum_{j=r}^{k-1} n_j \le n_0$, the profile
   $$\boldsymbol{\pi}^{(r)} := \bigl(\alpha_{n_0, s_r},\; \underbrace{\mathrm{fwd}_{n_1}, \dots, \mathrm{fwd}_{n_{r-1}}}_{r - 1},\; \underbrace{\mathrm{rev}_{n_r}, \dots, \mathrm{rev}_{n_{k-1}}}_{k - r}\bigr)$$
   belongs to $\mathrm{MC}_{r-1}(\mathbf{n}_k) \setminus \mathrm{MC}_r(\mathbf{n}_k)$.
4. **Compact $k$-ary Brunnian witnesses and Borromean catalysis:**
   - *(Tight-hub Brunnian witnesses for $k = 3, 4, 5$):* Over $(3, \dots, 3, 2k)$ with $\pi_{k-1} = \pi_{2k}^{\max}$ ($\operatorname{Des} = \{0, \dots, 2k-3\}$), gap-word length tightness ($0 + (k-1)\cdot 1 + (k-1)\cdot 2 = 3(k-1)$) forces every realisation to use $g_{2k-2} = g_{2k-1} = \varepsilon$, all $k - 1$ singletons, and $k - 1$ distinct length-$2$ words. Complete enumeration of these exact configurations proves Brunnian obstructions at $k = 3$ on $(3, 3, 6)$ ($N = 12$: $(\mathrm{fwd}_3, \mathrm{rev}_3, \pi_6^{\max})$ and $(\mathrm{rev}_3, \mathrm{fwd}_3, \pi_6^{\max})$), at $k = 4$ on $(3, 3, 3, 8)$ ($N = 17$: unique $(\mathrm{rev}_3, \mathrm{fwd}_3, \mathrm{fwd}_3, \pi_8^{\max})$), and at $k = 5$ on $(3, 3, 3, 3, 10)$ ($N = 22$: unique $(\mathrm{fwd}_3, \mathrm{fwd}_3, \mathrm{rev}_3, \mathrm{rev}_3, \pi_{10}^{\max})$); at $k = 6$ on $(3^5, 12)$ all $32/32$ profiles are realised.
   - *(Compact Law-2 $4$-ary Brunnian witness):* On $(8, 4, 4, 4)$ ($N = 20$), $(\mathrm{rev}_8, \mathrm{fwd}_4, \mathrm{fwd}_4, \mathrm{fwd}_4) \in \mathrm{MC}_3 \setminus \mathrm{MC}_4$.
   - *(Catalysis of the minimal $(3, 5, 3)$ Borromean obstruction):* The minimal ternary Borromean obstruction $(\mathrm{fwd}_3, \pi_5^{\max}, \mathrm{rev}_3)$ on $(3, 5, 3)$ (PR #16) has exact catalysis threshold $\kappa_j = 1$ at **every** alphabet cut $j \in \{0, 1, 2, 3\}$.

*Proof.*
1. If some $n_c \le 2$, then $|\mathrm{Cyc}(n_c)| = 1$, so any $\sigma \in \operatorname{GR}(\mathbf{n})$ matching the $(k-1)$-subset $A \setminus \{a_c\}$ automatically matches $a_c$ as well, forcing $\mathrm{MC}_{k-1}(\mathbf{n}) = \mathrm{MC}_k(\mathbf{n})$.
2. If $|I \cap T| \le 1$, the bound is $\le 0$, trivial. Otherwise, order $I \cap T$ as $t_1 < t_2 < \dots < t_q$ ($q = |I \cap T| \ge 2$). Starting from any $t_i$ with $i \ge 2$, iterating $\alpha_{n_0, s}$ steps downward by $1$ through $T$ ($t_i \to t_i - 1 \to \dots \to t_{i-1}$), hitting $t_{i-1} \in I$ *before* ever leaving $T$. Hence $\alpha_{n_0, s}|_I(t_i) = t_{i-1} < t_i$ for all $q - 1$ elements $t_2, \dots, t_q$, proving $\operatorname{cdes}(\alpha_{n_0, s}|_I) \ge q - 1$.
3. Fix $k \ge 3$ and $r \in \{2, \dots, k\}$. Note $s_r \le s_2 = 4 + \sum_{j=2}^{k-1} n_j = (k-3)(4k-3) + 2k + 4 = n_0$, so $\alpha_{n_0, s_r}$ is well-defined.
   - *Proof that $\boldsymbol{\pi}^{(r)} \notin \mathrm{MC}_r(\mathbf{n}_k)$:* Consider the $r$-subset $S_r = \{0, 1, \dots, r - 1\}$. Suppose $\sigma \in \operatorname{GR}(\mathbf{n}_k)$ matches $\boldsymbol{\pi}^{(r)}$ on $S_r$. On $T = \{n_0 - s_r + 1, \dots, n_0 - 1\}$ ($|T| = s_r - 1$), every $x \in T$ satisfies $\alpha_{n_0, s_r}(x) < x$, so Lemma 0 forces $S_{0, 0} \cap T = \emptyset$. For every $j \in \{1, \dots, r - 1\}$, $\pi_j = \mathrm{fwd}_{n_j}$ has $\operatorname{cdes}(\mathrm{fwd}_{n_j}) = 1$, so part (2) and the Cyclic-Descent Transition Bound (Law 2 of PR #18) give $|S_{0, j} \cap T| - 1 \le \operatorname{cdes}(\alpha_{n_0, s_r}|_{S_{0, j}}) \le 1$, i.e. $|S_{0, j} \cap T| \le 2$. For every $j \in \{r, \dots, k - 1\}$, trivially $|S_{0, j} \cap T| \le M_{0, j} \le n_j$. Summing over $j = 0, \dots, k - 1$ yields
     $$2r + \sum_{j=r}^{k-1} n_j - 1 \;=\; s_r - 1 \;=\; |T| \;=\; \sum_{j=1}^{k-1} |S_{0, j} \cap T| \;\le\; 2(r - 1) + \sum_{j=r}^{k-1} n_j \;=\; 2r + \sum_{j=r}^{k-1} n_j - 2,$$
     contradiction.
   - *Proof that $\boldsymbol{\pi}^{(r)} \in \mathrm{MC}_{r-1}(\mathbf{n}_k)$:* Any $(r - 1)$-subset $U \subseteq \{0, \dots, k - 1\}$ either omits $0$ (covered by $W^{(-0)}$ below, which realises all of $\{1, \dots, k - 1\}$) or contains $0$, in which case $|U \cap \{1, \dots, r - 1\}| \le r - 2$ so $U$ omits some $j \in \{1, \dots, r - 1\}$ (covered by $W^{(-j)}$ below, which realises all of $\{0, \dots, k - 1\} \setminus \{j\}$).
     - *Witness $W^{(-0)}$:*
       - If $r = k$: $W^{(-0)} = a_0^{n_0 - (2k - 2)}\, a_1^{n_1}\cdots a_{k-2}^{n_{k-2}}\, (a_{k-1} a_0)^{2k - 2}\, a_{k-1}^2$. Each $a_i^{n_i}$ ($1 \le i \le k - 2$) is followed by $a_{i+1} > a_i$ ($\implies \mathrm{fwd}_{n_i}$); for $a_{k-1}$, the final copy starts $a_{k-1} a_0^{n_0 - 2k + 2} \cdots$ (rank $0$, since $n_0 - 2k + 2 \ge 2$), the $2k - 2$ alternating copies satisfy $(a_{k-1} a_0)^{2k-2} a_{k-1}^2 < \dots < a_{k-1} a_0 a_{k-1}^2$ (ranks $1, \dots, 2k - 2$), and the penultimate copy starts $a_{k-1}^2$ (rank $2k - 1$), giving $\mathrm{fwd}_{2k}$.
       - If $r < k$: $W^{(-0)} = a_1^{n_1}\cdots a_{r-1}^{n_{r-1}}\, (a_r^{n_r} a_0)(a_{r+1}^{n_{r+1}} a_0)\cdots(a_{k-2}^{n_{k-2}} a_0)\, a_{k-1}^{n_{k-1}} a_0^{n_0 - (k - r - 1)}$ (note $n_0 - (k - r - 1) \ge 1$). Each $a_i$ ($1 \le i < r$) is followed by $a_{i+1} > a_i$ ($\implies \mathrm{fwd}_{n_i}$); each $a_i$ ($r \le i \le k - 1$) is followed by $a_0 < a_i$ ($\implies \mathrm{rev}_{n_i}$).
     - *Witness $W^{(-j)}$ ($1 \le j \le r - 1$):*
       - If $r = k$ and $j = k - 1$: $W^{(-(k-1))} = a_0^{n_0 - (2k - 2)}\, a_{k-1}\, a_1^{n_1}\cdots a_{k-2}^{n_{k-2}}\, a_{k-1}\, (a_0 a_{k-1})^{2k - 2}$. Unique maximal run $a_0^{n_0 - 2k + 2}$ gives ranks $0 \to \dots \to n_0 - 2k$ followed by $a_0 a_{k-1} a_1$ (rank $n_0 - 1$, since $a_1 > a_0$) and $(a_0 a_{k-1})^t a_0^2$ for $t = 2k - 2, \dots, 1$ (strictly decreasing ranks $n_0 - 2 \to \dots \to n_0 - 2k + 1$), giving $\alpha_{n_0, 2k}$; every $a_i^{n_i}$ ($1 \le i \le k - 2$) is followed by a strictly larger letter ($\implies \mathrm{fwd}_{n_i}$).
       - If $r = k$ and $1 \le j \le k - 2$: $W^{(-j)} = a_0^{n_0 - (2k - 2)}\, a_j\, \bigl(\prod_{i \in \{1..k-2\} \setminus \{j\}} a_i^{n_i}\bigr)\, (a_{k-1} a_j)^{2k - 2}\, a_{k-1}^2\, (a_0 a_j)^{2k - 2}$. The $a_j$-count is $1 + (2k - 2) + (2k - 2) = 4k - 3 = n_j$. On $B_0$, $a_0^{n_0 - 2k + 2}$ followed by $a_j a_{\dots}$ (with next letter $> a_0$) and $(a_0 a_j)^{2k - 2}$ yields $\alpha_{n_0, 2k}$; each $a_i^{n_i}$ ($i \neq j, k - 1$) is followed by a larger letter ($\implies \mathrm{fwd}_{n_i}$); on $B_{k-1}$, the final $a_{k-1}$ starts $a_{k-1} a_0$ (rank $0$, since $a_0 < a_j < a_{k-1}$), the $2k - 2$ alternating $(a_{k-1} a_j)$ copies increase in rank $1, \dots, 2k - 2$, and the penultimate starts $a_{k-1}^2$ (rank $2k - 1$), giving $\mathrm{fwd}_{2k}$.
       - If $r < k$ (so $1 \le j \le r - 1 \le k - 2$): set $\mathrm{rem}_j := n_j - 2r = (4k - 3) - 2r \ge 2k - 1 \ge 5$, and
         $$W^{(-j)} = a_0^{n_0 - s_r + 1}\, a_{k-1}\, a_j^{\mathrm{rem}_j}\, \Bigl(\prod_{\substack{1 \le i < r \\ i \neq j}} a_i^{n_i}\Bigr)\, (a_{k-1} a_0)^{n_{k-1} - 1}\, \Bigl(\prod_{i = k - 2}^{r} (a_i a_0)^{n_i}\Bigr)\, (a_j a_0)^{2r}.$$
         The trailing $a_0$ of $(a_j a_0)^{2r}$ wraps into the leading $a_0^{n_0 - s_r + 1}$ to form the unique longest $a_0$-run of length $L = n_0 - s_r + 2 \ge 2$ (ensuring primitivity). Its first $L - 1$ copies take ranks $0, \dots, n_0 - s_r$ in increasing order; its last copy starts $a_0 a_{k-1} a_j \cdots$ (rank $n_0 - 1$, strictly above $a_0 a_{k-1} a_0 \cdots$ since $a_j > a_0$); the remaining $s_r - 2$ isolated $a_0$'s precede $(a_{k-1} a_0)^{n_{k-1}-2}$, $(a_i a_0)^{n_i}$ ($i = k - 2$ down to $r$), and $(a_j a_0)^{2r}$ (followed by $a_0^2$), strictly decreasing in rank because $a_{k-1} > a_{k-2} > \dots > a_r > a_j > a_0$, yielding $\pi_0 = \alpha_{n_0, s_r}$. Every $a_i$ ($1 \le i < r, i \neq j$) is a single run followed by a strictly larger letter (ending before $a_{k-1}$), giving $\mathrm{fwd}_{n_i}$. On $B_{k-1}$, the first copy starts $a_{k-1} a_j \cdots$ (rank $n_{k-1} - 1$, above $a_{k-1} a_0$) and the remaining $n_{k-1} - 1$ copies in $(a_{k-1} a_0)^{n_{k-1} - 1}$ followed by a letter $< a_{k-1}$ decrease in rank $n_{k-1} - 2 \to \dots \to 0$, giving $\mathrm{rev}_{n_{k-1}}$. For each $r \le i \le k - 2$, $(a_i a_0)^{n_i}$ followed by a letter $< a_i$ gives $\mathrm{rev}_{n_i}$.
4. Verified directly and exhaustively in `verify_all.py` (V5). $\square$

---

## Boundary cases and open questions

- **Boundary cases:**
  - $N \le 1$: Theorem 1 requires $N \ge 2$ (for $N = 1$, $\operatorname{GR}(1) = \{(0)\}$ has a fixed point and $\operatorname{GR}(2) = \emptyset$; unary words of length $\ge 2$ are never primitive).
  - $k = 1$: For a single letter $a_0$ with catalyst $x_*$, realisability reduces to binary marginal realisability ($\kappa_1(\pi_0) = \operatorname{comaj}(\pi_0)$ for $a_0 < x_*$, $\kappa_0(\pi_0) = \operatorname{maj}(\pi_0)$ for $x_* < a_0$, PR #16 L3).
  - $n_c \le 2$: Never participates in a $k$-ary Brunnian obstruction (Theorem 5(1)).
- **Open questions:**
  1. **Exact joint catalysis exponent for $(\pi_m^{\max}, \mathrm{fwd}_m)$ on $(m, m)$:** Theorem 3 establishes $\Omega(m^{3/2})$ as a lower bound (and $\Theta(m^{3/2})$ for single-block marginal catalysis of $\pi_m^{\max}$ on $(m, m, n_c)$), while Theorem 2 gives an $O(m^2)$ joint upper bound. Does the joint threshold $\kappa_j(\pi_m^{\max}, \mathrm{fwd}_m)$ scale as $\Theta(m^{3/2})$ or $\Theta(m^2)$?
  2. **Minimum total length of a $k$-ary Brunnian obstruction for $k \ge 4$:** At $k = 3$ the exact minimum length is $N = 11$ on $(3, 5, 3)$, $(5, 3, 3)$, $(3, 3, 5)$ (PR #16). At $k = 4$, we establish $N \le 17$ on $(3, 3, 3, 8)$ (and $N \ge 12$ from Theorem 5(1) since $n_c \ge 3$); determining the exact minimal $N$ for $k = 4$ (between $12$ and $17$) remains open.
  3. **Infinite middle-beats-extremal family:** Theorem 4(3) exhibits exact $(2, 1, 2)$, $(4, 2, 4)$, and 14 marginally realisable witnesses on $(5, 5)$ where $\kappa_{\mathrm{mid}} < \min(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{top}})$. Can $\min(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{top}}) / \kappa_{\mathrm{mid}}$ grow unboundedly with $m$?
