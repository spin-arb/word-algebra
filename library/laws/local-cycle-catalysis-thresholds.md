```toml
id = "local-cycle-catalysis-thresholds"
kind = "law"
notation = "GR(n), L_n([w]), kappa_j(pi), kappa_bot, kappa_mid, kappa_top, B_j(pi), I_z, mu_m, L_b(M), pi_a^(t), pi_bot^(m), pi_syn^(t)"
standing = "independently-proved"   # Theorems 1-5 independently proved here (unchecked by a second reader); minimal finite witnesses verified exhaustively in verify_all.py
statement = "In the Gessel-Reutenauer / BWT local first-return cyclic-order setting: (1) every k-tuple pi in prod_r Cyc(n_r) is universally realisable by a single catalyst at every alphabet cut j in {0..k} with kappa_j(pi) <= B_j(pi) <= sum_{r<=j} comaj(pi_r) + sum_{r>j} maj(pi_r), and by d >= 2 adjacent catalysts in O(sum_r n_r log_d(|Des(pi_r)|+1)) total catalyst length; (2) realisable catalyst multiplicities form an exact upward-closed ray [kappa_j(pi), infty) with nondecreasing fibre sizes via the injective Catalyst Inflation Operator I_z; (3) all 6 strict orderings of (kappa_bot, kappa_mid, kappa_top) occur (minimal N = 5, 6, 7 unrestricted; minimal balanced (5,5)), and explicit infinite families realise exact (t, 1, t) on (2t+1, t) (middle strictly beating both outer positions by t - 1 -> infty) and exact (1, m-2, m-2) on (m, 2) (m >= 5); (4) the unique maximal-maj cycle mu_m (mu_m(0) = floor(m/2), Des = {1..m-2}) and Kraft gap-word counting yield superlinear worst-case scaling max kappa_j(m,...,m) >= L_k(m-2) - (k-1)m = m log_k m - Theta(m) for all k >= 2 (beating (rev_m, fwd_m) on (m,m) from m = 16 outer and m = 32 middle); (5) multi-catalyst alphabets achieve exact quadratic-to-logarithmic compression C(m-1,2) -> L_d(m-2) for k = 1 and unbounded two-catalyst synergy for k = 2 (total 2 catalysts vs min single-catalyst >= t + 1 on (2t+2, t); exact minima N = 6 on (5,1) and N = 7 on (5,2)), including adjacent two-catalyst synergy outside GR(N)."
hypotheses = ["A = {a_1 < ... < a_k} finite totally ordered alphabet (k >= 1)", "Parikh vector n = (n_1, ..., n_k) in Z_{>=1}^k with N = sum_r n_r", "Primitive necklaces identified with block-monotone single cycles in GR(n)"]
sources = [
  "I. M. Gessel and C. Reutenauer (1993), Counting permutations with given cycle structure and descent set, J. Combin. Theory Ser. A 64(2), 189-215 (classical bijection foundation; printed theorem numbers not re-read)",
  "M. Crochemore, J. Desarmenien, and D. Perrin (2005), A note on the Burrows-Wheeler transformation, Theor. Comput. Sci. 332(1-3), 567-572 (arXiv:cs/0502073)",
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino (2007), An extension of the Burrows-Wheeler transform, Theor. Comput. Sci. 387(3), 298-312",
  "Lothaire trilogy (sources/registry.tsv: cow, acow, appcw): background context on Lyndon words and descent statistics; printed locators not used as proof premises"
]
dependencies = [
  "library/constructions/universal-catalysed-cycle-assembly.md",
  "library/laws/local-cyclic-order-realisability.md",
  "library/laws/multi-letter-local-cyclic-compatibility.md",
  "library/laws/multiletter-local-cycle-compatibility.md",
  "library/constructions/local-cyclic-block-refinement.md"
]
evidence = [
  "research/transformations-and-realisations/local-cycle-catalysis-and-assembly/log.md",
  "research/transformations-and-realisations/local-cycle-catalysis-and-assembly/catalysis.py",
  "research/transformations-and-realisations/local-cycle-catalysis-and-assembly/verify_all.py",
  "research/transformations-and-realisations/local-cycle-catalysis-and-assembly/results.txt",
  "research/transformations-and-realisations/local-cycle-catalysis-and-assembly/findings.tsv"
]
```

# Universal catalysis thresholds, position polarity, superlinear scaling, and multi-catalyst synergy

## Setting and notation

Let $A = \{a_1 < \dots < a_k\}$ ($k \ge 1$) be a totally ordered alphabet, $\mathbf{n} = (n_1, \dots, n_k) \in \mathbb{Z}_{\ge 1}^k$ a Parikh vector of length $N = \sum_{r=1}^k n_r$, and $\boldsymbol{\pi} = (\pi_1, \dots, \pi_k) \in \prod_{r=1}^k \mathrm{Cyc}(n_r)$ a target tuple of local first-return single cycles on first-letter blocks $B_1, \dots, B_k$ under the Gessel–Reutenauer / BWT bijection $\mathcal{N}_{\mathrm{prim}}(\mathbf{n}) \xrightarrow{\sim} \operatorname{GR}(\mathbf{n})$.

For an alphabet cut $j \in \{0, 1, \dots, k\}$, insert a single catalyst letter $z$ between $a_j$ and $a_{j+1}$ ($a_1 < \dots < a_j < z < a_{j+1} < \dots < a_k$). Define the **position-$j$ catalysis threshold**
$$\kappa_j(\boldsymbol{\pi}) := \min\bigl\{n_z \in \mathbb{Z}_{\ge 0} : \exists\,\sigma \in \operatorname{GR}(n_1, \dots, n_j, n_z, n_{j+1}, \dots, n_k) \text{ inducing } \pi_r \text{ on } B_{a_r} \;\forall\,r\bigr\},$$
with $n_z = 0$ representing direct realisability in $\operatorname{GR}(\mathbf{n})$. For $k = 2$ ($A = \{a < b\}$), write $\kappa_{\mathrm{bot}} = \kappa_0$ ($z < a < b$), $\kappa_{\mathrm{mid}} = \kappa_1$ ($a < z < b$), and $\kappa_{\mathrm{top}} = \kappa_2$ ($a < b < z$). For $b \ge 1$ and $M \ge 0$, let $L_b(M)$ denote the minimum sum of lengths of $M$ distinct nonempty words over a $b$-letter alphabet ($L_1(M) = M(M + 1)/2$, and for $b \ge 2$, $L_b(M) = M \log_b M + O(M)$).

Write $\mathrm{fwd}_m = (0, 1, \dots, m - 1)$, $\mathrm{rev}_m = (0, m - 1, \dots, 1)$, and $\bar{\pi}(i) = (m - 1) - \pi(m - 1 - i)$ for order reversal on $[m]$. All proofs below are self-contained; finite cross-checks live in [verify_all.py](../../research/transformations-and-realisations/local-cycle-catalysis-and-assembly/verify_all.py) (`V1`–`V9`, `results.txt`).

---

## Standing by part

| Result | Standing | Evidence |
|---|---|---|
| Theorem 1 (Universal Single- and $d$-Catalyst Realisability & Polarity Bound $B_j$) | `independently-proved` | Proof P1 in `universal-catalysed-cycle-assembly.md`; `V2` (714 cases $k=1..4$), `V3` (1,653 cases $d=1..3$) |
| Theorem 2 (Catalyst Upward-Closure / No-Gap & Fibre-Monotonicity Law) | `independently-proved` | Proof P2 in `universal-catalysed-cycle-assembly.md`; `V4` (420 applications) |
| Theorem 3 (Polarity Duality, Complete $S_3$ Ordering Realisation, & Infinite $(t, 1, t)$ and $(1, m-2, m-2)$ Families) | `independently-proved` (duality & both infinite families) + `computational-evidence` (exact minimal $N$ and balanced $(5, 5)$ tables) | Proofs below; `V5`, `V6`, `V7` |
| Theorem 4 (Unique Maximal-`maj` Cycle $\mu_m$, Kraft Gap-Word Lower Bound, & Superlinear Balanced Scaling $\Omega(m \log m)$) | `independently-proved` | Proofs below; `V8` ($m = 3..20$, crossover $m = 16, 32$) |
| Theorem 5 (Quadratic-to-Logarithmic Multi-Catalyst Compression & Unbounded Two-Catalyst Synergy, Adjacent and Non-Adjacent) | `independently-proved` (compression & unbounded family) + `computational-evidence` (exact minima $N = 6, 7$) | Proofs below; `V8`, `V9` |

---

## Theorem 1 (Universal Single- and $d$-Catalyst Realisability)

For every $k \ge 1$, every $\mathbf{n} \in \mathbb{Z}_{\ge 1}^k$, every local profile $\boldsymbol{\pi} = (\pi_1, \dots, \pi_k) \in \prod_{r=1}^k \mathrm{Cyc}(n_r)$, and every alphabet cut $j \in \{0, 1, \dots, k\}$:
1. *(Finite single-catalyst threshold everywhere.)* $\kappa_j(\boldsymbol{\pi}) \le B_j(\boldsymbol{\pi}) \le \sum_{r=1}^j \operatorname{comaj}(\pi_r) + \sum_{r=j+1}^k \operatorname{maj}(\pi_r) < \infty$, where $B_j(\boldsymbol{\pi})$ is the exact boundary-saved catalyst count of Construction 1 (`universal_catalyst_assemble`) in [universal-catalysed-cycle-assembly.md](../constructions/universal-catalysed-cycle-assembly.md).
2. *(Quasilinear $d$-catalyst assembly.)* Placing $d \ge 2$ adjacent catalyst letters $z_1 < \dots < z_d$ at cut $j$, $\boldsymbol{\pi}$ is constructively realisable with total catalyst multiplicity at most
   $$\sum_{r=1}^k n_r \bigl(\lfloor \log_d(|\operatorname{Des}(\pi_r)| + 1) \rfloor + 1\bigr) \;=\; O\!\left(\sum_{r=1}^k n_r \log_d n_r\right).$$

*Proof.* Immediate from Construction 1 and Proof P1 of [universal-catalysed-cycle-assembly.md](../constructions/universal-catalysed-cycle-assembly.md). $\square$

---

## Theorem 2 (Catalyst Upward-Closure / No-Gap & Fibre-Monotonicity Law)

For every $k \ge 1$, every $\boldsymbol{\pi} \in \prod_{r=1}^k \mathrm{Cyc}(n_r)$, and every cut $j \in \{0, \dots, k\}$:
1. *(No-gap ray.)* There exists $\sigma \in \operatorname{GR}(n_1, \dots, n_j, n_z, n_{j+1}, \dots, n_k)$ realising $\boldsymbol{\pi}$ if and only if $n_z \ge \kappa_j(\boldsymbol{\pi})$.
2. *(Fibre-size monotonicity.)* Let $F_j(\boldsymbol{\pi}; n_z)$ be the fibre of cycles in $\operatorname{GR}(n_1, \dots, n_j, n_z, n_{j+1}, \dots, n_k)$ realising $\boldsymbol{\pi}$ on $A$ (with $F_j(\boldsymbol{\pi}; 0) = \mathcal{L}_{\mathbf{n}}^{-1}(\boldsymbol{\pi})$). Then $|F_j(\boldsymbol{\pi}; n_z)| \le |F_j(\boldsymbol{\pi}; n_z + 1)|$ for every $n_z \ge 0$ (excluding the unary length-1 boundary $k = 1, n_1 = 1, n_z = 0 \to 1$ where $|F_j((0); 0)| = 1 = |F_j((0); 1)|$).

*Proof.* Construction 2 (`inflate_catalyst`, Proof P2 of [universal-catalysed-cycle-assembly.md](../constructions/universal-catalysed-cycle-assembly.md)) defines an explicit injection $\mathcal{I}_z : \operatorname{GR}(n_1, \dots, n_z, \dots, n_k) \hookrightarrow \operatorname{GR}(n_1, \dots, n_z + 1, \dots, n_k)$ for every $n_z \ge 0$ (reducing to Canonical Cut Insertion at $n_z = 0$) that preserves the entire induced first-return cycle $\sigma|_A$ and hence every local cycle $\pi_1, \dots, \pi_k$. Therefore $\mathcal{I}_z$ maps $F_j(\boldsymbol{\pi}; n_z)$ injectively into $F_j(\boldsymbol{\pi}; n_z + 1)$, proving both (1) and (2). $\square$

---

## Theorem 3 (Polarity Duality, Complete $S_3$ Ordering Realisation, and Three-Way Infinite Position Separations)

### Part 1 (Polarity duality & $\varepsilon$-position geometry)
For every $k \ge 1$, $\boldsymbol{\pi} = (\pi_1, \dots, \pi_k)$, and $j \in \{0, \dots, k\}$,
$$\kappa_j(\pi_1, \dots, \pi_k) \;=\; \kappa_{k - j}(\bar{\pi}_k, \dots, \bar{\pi}_1).$$
For $k = 2$ ($A = \{a < b\}$), alphabet reversal swaps $(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{top}}) \mapsto (\kappa_{\mathrm{top}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{bot}})$.

The three catalyst positions differ structurally in where the empty gap word $\varepsilon$ lies in the two gap-word orders $(\{b, z\}^*, \prec_a)$ and $(\{a, z\}^*, \prec_b)$ (Law 1 of [multi-letter-local-cyclic-compatibility.md](multi-letter-local-cyclic-compatibility.md)):

| Catalyst position | Extended order | Role of $\varepsilon$ in $\prec_a$ | Role of $\varepsilon$ in $\prec_b$ |
|---|---|---|---|
| **Bottom** ($j = 0$) | $z < a < b$ | **Interior** ($z\cdots \prec_a \varepsilon \prec_a b\cdots$) | **Top** ($\{z,a\}^+ \prec_b \varepsilon$) |
| **Middle** ($j = 1$) | $a < z < b$ | **Bottom** ($\varepsilon \prec_a z \prec_a b$) | **Top** ($a \prec_b z \prec_b \varepsilon$) |
| **Top** ($j = 2$) | $a < b < z$ | **Bottom** ($\varepsilon \prec_a b \prec_a z$) | **Interior** ($a\cdots \prec_b \varepsilon \prec_b z\cdots$) |

### Part 2 (Complete $S_3$ strict-ordering realisation)
All $3! = 6$ strict orderings of $(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{top}})$ are realised by binary-impossible pairs:
- **Unrestricted minimal lengths $N = n_a + n_b$** (exhaustively verified in `V6`):
  - $\kappa_{\mathrm{bot}} < \kappa_{\mathrm{mid}} < \kappa_{\mathrm{top}}$: minimal $N = 5$ on $(4, 1)$, $((0\ 2\ 3\ 1), (0)) \mapsto (1, 2, 3)$ (dual $\kappa_{\mathrm{top}} < \kappa_{\mathrm{mid}} < \kappa_{\mathrm{bot}}$ at $(1, 4) \mapsto (3, 2, 1)$).
  - $\kappa_{\mathrm{bot}} < \kappa_{\mathrm{top}} < \kappa_{\mathrm{mid}}$: minimal $N = 6$ on $(5, 1)$, $((0\ 3\ 4\ 1\ 2), (0)) \mapsto (3, 5, 4)$ (dual $\kappa_{\mathrm{top}} < \kappa_{\mathrm{bot}} < \kappa_{\mathrm{mid}}$ at $(1, 5) \mapsto (3, 5, 2)$).
  - $\kappa_{\mathrm{mid}} < \kappa_{\mathrm{bot}} < \kappa_{\mathrm{top}}$: minimal $N = 7$ on $(1, 6)$, $((0), (0\ 1\ 3\ 5\ 4\ 2)) \mapsto (5, 4, 6)$ (dual $\kappa_{\mathrm{mid}} < \kappa_{\mathrm{top}} < \kappa_{\mathrm{bot}}$ at $(6, 1) \mapsto (6, 4, 5)$).
  - Minimal $\kappa_{\mathrm{mid}} < \min(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{top}})$ (allowing $\kappa_{\mathrm{bot}} = \kappa_{\mathrm{top}}$): exact minimum $N = 7$ (on $(5, 2)$, $(2, 5)$, $(6, 1)$, $(1, 6)$, e.g. $((0\ 1\ 4\ 2\ 3), (0\ 1)) \mapsto (2, 1, 2)$).
- **Balanced minimal size $(n, n)$:** Zero strict orderings occur on $(3, 3)$ or $(4, 4)$ (all $28$ binary-impossible pairs on $(4, 4)$ have at least two equal thresholds; see `V5`), while **all $6$ strict orderings** occur on $(5, 5)$ (`V6`):
  - `B<M<T`: $((0\ 1\ 4\ 3\ 2), (0\ 1\ 4\ 2\ 3)) \mapsto (1, 2, 3)$;
  - `B<T<M`: $((0\ 1\ 3\ 4\ 2), (0\ 3\ 4\ 2\ 1)) \mapsto (1, 3, 2)$;
  - `M<B<T`: $((0\ 1\ 4\ 2\ 3), (0\ 4\ 2\ 1\ 3)) \mapsto (2, 1, 3)$;
  - `M<T<B`: $((0\ 1\ 3\ 4\ 2), (0\ 2\ 4\ 1\ 3)) \mapsto (3, 1, 2)$;
  - `T<B<M`: $((0\ 1\ 2\ 3\ 4), (0\ 3\ 4\ 2\ 1)) \mapsto (2, 3, 1)$;
  - `T<M<B`: $((0\ 1\ 2\ 4\ 3), (0\ 1\ 3\ 4\ 2)) \mapsto (3, 2, 1)$.

### Part 3 (Exact middle-beats-both-outer infinite family)
For every $t \ge 2$, let $\pi_a^{(t)} \in \mathrm{Cyc}(2t + 1)$ be the single $(2t + 1)$-cycle
$$\pi_a^{(t)} := (0, 1, \dots, t - 1, 2t, 2t - 1, \dots, t + 2, t, t + 1)$$
(one-line: $\pi_a^{(t)}(i) = i + 1$ for $0 \le i \le t - 2$; $\pi_a^{(t)}(t - 1) = 2t$; $\pi_a^{(t)}(t) = t + 1$; $\pi_a^{(t)}(t + 1) = 0$; $\pi_a^{(t)}(t + 2) = t$; $\pi_a^{(t)}(i) = i - 1$ for $t + 3 \le i \le 2t$). Then $\operatorname{Des}(\pi_a^{(t)}) = \{t - 1, t\}$, and on Parikh vector $(2t + 1, t)$ the pair $(\pi_a^{(t)}, \mathrm{rev}_t)$ has exact catalysis thresholds
$$\bigl(\kappa_{\mathrm{bot}},\; \kappa_{\mathrm{mid}},\; \kappa_{\mathrm{top}}\bigr) \;=\; \bigl(t,\; 1,\; t\bigr).$$
In particular, $\min(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{top}}) - \kappa_{\mathrm{mid}} = t - 1 \to +\infty$, reversing the $(\mathrm{rev}_m, \mathrm{fwd}_m)$ middle-penalty $(m - 2, 2m - 5, m - 2)$ of PRs #18 and #21 by an unbounded linear margin.

*Proof.*
1. *Binary impossibility ($\kappa_j \ge 1$):* $\operatorname{comaj}(\pi_a^{(t)}) = (2t - (t - 1)) + (2t - t) = 2t + 1 > t = n_b$, so $\pi_a^{(t)}$ is not even marginally realisable in $(2t + 1, t)$ (Law 3 of [local-cyclic-order-realisability.md](local-cyclic-order-realisability.md)).
2. *Middle ($\kappa_{\mathrm{mid}} = 1$, $a < z < b$):* Consider $W_{\mathrm{mid}}^{(t)} := a^t (ab)^{t - 1} a z a b$. It has Parikh vector $(2t + 1, 1, t)$ and is primitive (unique $z$). Its $2t + 1$ $a$-gap words along the cycle $\pi_a^{(t)}$ are $g_0 = \dots = g_{t - 1} = \varepsilon$, $g_t = z$, and $g_{t + 1} = \dots = g_{2t} = b$. Since $\varepsilon \prec_a z \prec_a b$ in $a < z < b$, the Return-Word Descent-Code law certifies local $a$-cycle $\pi_a^{(t)}$. For $b$, the $t$ occurrences $b_0, \dots, b_{t - 2}$ (in $(ab)^{t - 1}$) and $b_{t - 1}$ (final $b$) have rotations $R(b_{t - 1}) = b a^{t + 1} b \cdots <_{\mathrm{lex}} R(b_{t - 2}) = b a z a b \cdots <_{\mathrm{lex}} R(b_{t - 3}) = b a b a z \cdots <_{\mathrm{lex}} \dots <_{\mathrm{lex}} R(b_0) = (ba)^{t - 1} a z \cdots$ (comparing $a < z < b$), so $b_0 \to b_1 \to \dots \to b_{t - 1} \to b_0$ has ranks $t - 1 \to t - 2 \to \dots \to 0 \to t - 1 = \mathrm{rev}_t$.
3. *Bottom ($\kappa_{\mathrm{bot}} = t$, $z < a < b$):*
   - *Lower bound ($n_z \ge t$):* By $\operatorname{Des}(\pi_a^{(t)}) = \{t - 1, t\}$, the $a$-gap words satisfy $g_0 \preceq_a \dots \preceq_a g_{t - 1} \prec_a g_t \prec_a g_{t + 1} \preceq_a \dots \preceq_a g_{2t}$ in $(\{z, b\}^*, \prec_a)$ where $z\cdots \prec_a \varepsilon \prec_a b\cdots$. If $g_t \succ_a \varepsilon$, then all $t + 1$ words $g_t, g_{t + 1}, \dots, g_{2t}$ are $\succ_a \varepsilon$ and hence must each start with $b$, forcing $n_b \ge t + 1$, contradicting $n_b = t$. Thus $g_t \preceq_a \varepsilon$, so all $t$ words $g_0, \dots, g_{t - 1}$ are $\prec_a \varepsilon$ and must each start with $z$, forcing $n_z \ge t$.
   - *Upper bound ($n_z \le t$):* $W_{\mathrm{bot}}^{(t)} := (az)^t (ab)^{t - 1} a^2 b$ (unique $a^2$, hence primitive) assigns $a$-gap words $g_0 = \dots = g_{t - 1} = z$, $g_t = \varepsilon$, $g_{t + 1} = \dots = g_{2t} = b$ along $\pi_a^{(t)}$ (valid since $z \prec_a \varepsilon \prec_a b$), and its $b$-rotations satisfy $R(b_{t - 1}) = b a z \cdots <_{\mathrm{lex}} R(b_{t - 2}) = b a a b \cdots <_{\mathrm{lex}} R(b_{t - 3}) = b a b a a \cdots <_{\mathrm{lex}} \dots <_{\mathrm{lex}} R(b_0)$ (since $z < a < b$), giving $\mathrm{rev}_t$.
4. *Top ($\kappa_{\mathrm{top}} = t$, $a < b < z$):*
   - *Lower bound ($n_z \ge t$):* In $(\{b, z\}^*, \prec_a)$ with $a < b < z$, every pure $b$-word $b^k$ ($k \ge 0$) is strictly less than every word containing at least one $z$ (at the index $r$ of the first $z$ in $b^r z \cdots$, comparing $b^k a$ against $b^r z a$ gives $a < b$ if $k < r$, $a < z$ if $k = r$, and $b < z$ if $k > r$). Hence in the weakly increasing tuple $g_{t + 1} \preceq_a \dots \preceq_a g_{2t}$, any $z$-free words form a prefix. If none of $g_{t + 1}, \dots, g_{2t}$ is $z$-free, then each of these $t$ gap words contains at least one $z$, giving $n_z \ge t$. Suppose for contradiction that $g_{t + 1}$ is $z$-free, i.e., $g_{t + 1} = b^{k_1}$ ($k_1 \ge 1$). Since $\varepsilon \preceq_a g_{t - 1} \prec_a g_t \prec_a g_{t + 1} = b^{k_1}$, $g_t$ must also be $z$-free: $g_t = b^{k_0}$ with $1 \le k_0 < k_1$ (hence $k_1 \ge 2$). Along the cycle $\pi_a^{(t)}$, rank $t$ is immediately followed by rank $t + 1$, which is immediately followed by $0 \to 1 \to \dots \to t - 1$ (whose $a$-gap words are $z$-free and $\prec_a b^{k_0}$; indeed if $g_0 = \dots = g_{t-1} = \varepsilon$, then $g_{t+1} = b^{k_1}$ is followed by $a^{t+1}$, and in general even if some $g_i = b^{r_i}$ with $r_i < k_0 < k_1$, let $b_*$ be the last $b$ of $g_t = b^{k_0}$, $b_{\mathrm{first}}$ the first $b$ of $g_{t + 1} = b^{k_1}$, and $b_{\mathrm{last}}$ the last $b$ of $g_{t + 1} = b^{k_1}$). Comparing their $b$-rotations:
     - $R(b_{\mathrm{first}}) = b^{k_1} a \cdots$ begins $b b \cdots$ (since $k_1 \ge 2$);
     - $R(b_*) = b a b^{k_1} a \cdots$ begins $b a b^{k_1} a$;
     - $R(b_{\mathrm{last}}) = b a g_0 a g_1 \cdots$: since $g_0 = b^{r_0}$ with $0 \le r_0 < k_0 < k_1$, at the first difference between $b a b^{k_1}$ and $b a b^{r_0} a$ (index $2 + r_0$) we have $a < b$, so $R(b_{\mathrm{last}}) <_{\mathrm{lex}} R(b_*) <_{\mathrm{lex}} R(b_{\mathrm{first}})$!
     Thus three distinct $b$-ranks $r_{\mathrm{last}} < r_* < r_{\mathrm{first}}$ appear in cyclic order $r_* \to r_{\mathrm{first}} \to r_{\mathrm{last}}$ around the necklace. Yet in $\mathrm{rev}_t = (0, t - 1, \dots, 1)$, every triple $x < y < w$ appears in cyclic order $y \to x \to w$, never $y \to w \to x$. Contradiction! Therefore every $g_{t + 1}, \dots, g_{2t}$ contains at least one $z$, forcing $n_z \ge t$.
   - *Upper bound ($n_z \le t$):* $W_{\mathrm{top}}^{(t)} := a^{t + 1} z b^{t - 1} (az)^{t - 2} a b a z$ (primitive via unique $a^{t + 1}$) assigns $a$-gap words $g_0 = \dots = g_{t - 1} = \varepsilon$, $g_t = b$, $g_{t + 1} = \dots = g_{2t - 1} = z$, $g_{2t} = z b^{t - 1}$ along $\pi_a^{(t)}$ (valid since $\varepsilon \prec_a b \prec_a z \prec_a z b^{t - 1}$ in $a < b < z$). For $b$: the $t - 1$ letters in $b^{t - 1}$ followed by $a z$ have strictly decreasing rotations $b^{t - 1} a \cdots > \dots > b a z \cdots$, while the isolated $b$ starts with $b a z a^{t + 1} \cdots <_{\mathrm{lex}} b a z a z \cdots$ ($t \ge 3$; for $t = 2$, $\mathrm{Cyc}(2) = \{\mathrm{rev}_2\}$), taking rank $0$ and yielding $\mathrm{rev}_t$. $\square$

### Part 4 (Exact one-outer-beats-both infinite family)
For every $m \ge 4$, let $\pi_{\mathrm{bot}}^{(m)} := (0, 2, 3, \dots, m - 1, 1) \in \mathrm{Cyc}(m)$ (so $\operatorname{Des}(\pi_{\mathrm{bot}}^{(m)}) = \{0, m - 2\}$). On $(m, 2)$, the pair $(\pi_{\mathrm{bot}}^{(m)}, \mathrm{rev}_2)$ has exact catalysis thresholds
$$\bigl(\kappa_{\mathrm{bot}},\; \kappa_{\mathrm{mid}},\; \kappa_{\mathrm{top}}\bigr) \;=\; \begin{cases} (1, 2, 1) & m = 4, \\ (1,\; m - 2,\; m - 2) & m \ge 5. \end{cases}$$
(By Part 1, its alphabet-reversal dual on $(2, m)$ has exact thresholds $(m - 2, m - 2, 1)$ for $m \ge 5$.)

*Proof.* Binary impossibility follows from $\operatorname{comaj}(\pi_{\mathrm{bot}}^{(m)}) = (m - 1) + 1 = m > 2 = n_b$.
- *Bottom ($\kappa_{\mathrm{bot}} = 1$, $z < a < b$):* Witness $z a^{m - 2} b^2 a^2$ assigns $a$-gap words $g_0 = z$, $g_1 = \dots = g_{m - 2} = \varepsilon$, $g_{m - 1} = b^2$ along $\pi_{\mathrm{bot}}^{(m)}$ (valid since $z \prec_a \varepsilon \prec_a b^2$).
- *Middle ($\kappa_{\mathrm{mid}} = m - 2$ for $m \ge 4$, $a < z < b$):* Since $\varepsilon$ is minimal in $\prec_a$ and $0 \in \operatorname{Des}(\pi_{\mathrm{bot}}^{(m)})$, all $m - 1$ gap words $g_1, \dots, g_{m - 1}$ are nonempty, forcing $n_b + n_z = 2 + n_z \ge m - 1$, i.e. $n_z \ge m - 3$. If $n_z = m - 3$, then $g_0 = \varepsilon$ and $|g_1| = \dots = |g_{m - 1}| = 1$; sorting $m - 3$ copies of $z$ and $2$ copies of $b$ in $z \prec_a b$ order uniquely forces $g_{m - 2} = b = g_{m - 1}$, violating the strict jump $g_{m - 2} \prec_a g_{m - 1}$ ($m - 2 \in \operatorname{Des}$). Hence $\kappa_{\mathrm{mid}} \ge m - 2$, attained by $a (az)^{m - 3} a b^2 a z$ ($g_0 = \varepsilon, g_1 = \dots = g_{m - 2} = z, g_{m - 1} = b^2$).
- *Top ($\kappa_{\mathrm{top}} = m - 2$ for $m \ge 5$, $a < b < z$):* Identically $n_z \ge m - 3$. If $n_z = m - 3$ and $m \ge 5$, sorting $2$ copies of $b$ and $m - 3 \ge 2$ copies of $z$ in $b \prec_a z$ order uniquely forces $g_{m - 2} = z = g_{m - 1}$, violating $g_{m - 2} \prec_a g_{m - 1}$. Hence $\kappa_{\mathrm{top}} \ge m - 2$, attained for $m \ge 5$ by $a^2 b (az)^{m - 4} a z^2 a b$ ($g_0 = \varepsilon, g_1 = g_2 = b, g_3 = \dots = g_{m - 2} = z, g_{m - 1} = z^2$). (At $m = 4$, $n_z = 1$ succeeds via $g_0 = \varepsilon, g_1 = g_2 = b, g_3 = z$.) $\square$

---

## Theorem 4 (Unique Maximal-`maj` Cycle $\mu_m$, Kraft Gap-Word Lower Bound, and Superlinear Balanced Scaling)

1. *(Unique maximal-`maj` single cycle.)* For every $m \ge 3$, $\max_{\pi \in \mathrm{Cyc}(m)} \operatorname{maj}(\pi) = \binom{m}{2} - 1$, achieved by a **unique** single $m$-cycle $\mu_m \in \mathrm{Cyc}(m)$ defined by $\mu_m(0) = h := \lfloor m / 2 \rfloor$ and $\mu_m(1) > \mu_m(2) > \dots > \mu_m(m - 1)$ listing $[m] \setminus \{h\}$ in decreasing order (so $\operatorname{Des}(\mu_m) = \{1, 2, \dots, m - 2\}$ and $\operatorname{comaj}(\mu_m) = \binom{m - 1}{2}$). Symmetrically, $\bar{\mu}_m$ is the unique single $m$-cycle achieving $\max_{\pi \in \mathrm{Cyc}(m)} \operatorname{comaj}(\pi) = \binom{m}{2} - 1$.
2. *(Kraft / word-counting gap-word lower bound.)* In any realisation over an alphabet of total size $b + 1$ of a profile containing a block $B_r$ with local cycle $\pi_r$ having $t_r = |\operatorname{Des}(\pi_r)|$ descents, the total count of all letters outside $B_r$ satisfies
   $$\sum_{s \neq r} n_s \;\ge\; L_b(t_r).$$
3. *(Superlinear worst-case balanced catalysis scaling.)* For every $k \ge 2$, every $m \ge 3$, every cut $j \in \{0, \dots, k\}$, and any profile $\boldsymbol{\pi} \in \mathrm{Cyc}(m)^k$ containing $\mu_m$ (or $\bar{\mu}_m$) on at least one block,
   $$\kappa_j(\boldsymbol{\pi}) \;\ge\; L_k(m - 2) - (k - 1) m \;=\; m \log_k m - \Theta(m).$$
   In particular, for balanced binary pairs $(m, m)$, $\max_{(\pi_a, \pi_b) \in \mathrm{Cyc}(m)^2} \kappa_j(\pi_a, \pi_b) \ge L_2(m - 2) - m = m \log_2 m - \Theta(m)$ at all three positions simultaneously — strictly exceeding $(\mathrm{rev}_m, \mathrm{fwd}_m)$'s outer threshold $m - 2$ from $m = 16$ onward ($18 > 14$) and middle threshold $2m - 5$ from $m = 32$ onward ($66 > 59$).

*Proof.*
1. The unique permutation in $S_m$ with all $m - 1$ descents is the order-reversing involution $[m - 1, \dots, 0]$, which is never a single $m$-cycle for $m \ge 3$. Thus $|\operatorname{Des}(\pi)| \le m - 2$ for every $\pi \in \mathrm{Cyc}(m)$, so $\operatorname{maj}(\pi) \le \sum_{i=1}^{m-2} (i + 1) = \binom{m}{2} - 1$, with equality iff $\operatorname{Des}(\pi) = \{1, \dots, m - 2\}$. Any permutation $\pi_v$ with $\operatorname{Des}(\pi_v) = \{1, \dots, m - 2\}$ is uniquely determined by $v = \pi_v(0) \in \{0, \dots, m - 2\}$ via $\pi_v(i) = m - i$ ($1 \le i \le m - 1 - v$) and $\pi_v(i) = m - 1 - i$ ($m - v \le i \le m - 1$).
   - If $v + 1 \le m - 1 - v$, every $i \in [v + 1, m - 1 - v]$ satisfies $\pi_v(m - i) = i$, forming a 1- or 2-cycle (impossible for $m \ge 3$); hence $2v \ge m - 1$.
   - If $m - v \le v - 1$, every $i \in [m - v, v - 1]$ satisfies $\pi_v(m - 1 - i) = i$, forming a 1- or 2-cycle; hence $2v \le m$.
   Thus $v = \lfloor m / 2 \rfloor = h$ is uniquely forced. Conversely, at $v = h$, direct evaluation gives the single $m$-cycle
   $$0 \to h \to h - 1 \to h + 1 \to h - 2 \to h + 2 \to \dots \to 1 \to 2h - 1 \to 0 \quad (m = 2h),$$
   $$0 \to h \to h + 1 \to h - 1 \to h + 2 \to h - 2 \to \dots \to 1 \to 2h \to 0 \quad (m = 2h + 1).$$
2. By the Return-Word Descent-Code law, the $n_r$ gap words $g_0 \preceq_r \dots \preceq_r g_{n_r - 1}$ in $((A' \setminus \{r\})^*, \prec_r)$ make $t_r$ strict jumps and hence contain at least $t_r + 1$ distinct words. Since $\varepsilon$ is the unique word of length $0$, at least $t_r$ distinct nonempty words over the $b$-letter alphabet $A' \setminus \{r\}$ occur among $g_0, \dots, g_{n_r - 1}$, so $\sum_{s \neq r} n_s = \sum_{i = 0}^{n_r - 1} |g_i| \ge L_b(t_r)$.
3. Apply (2) to a block of size $m$ carrying $\mu_m$ ($t_r = m - 2$) in a $(k + 1)$-letter realisation of $(m, \dots, m)$ with one catalyst letter ($b = k$): $(k - 1) m + n_z \ge L_k(m - 2)$. $\square$

---

## Theorem 5 (Quadratic-to-Logarithmic Multi-Catalyst Compression and Unbounded Two-Catalyst Synergy)

1. *(Exact quadratic-to-logarithmic compression for $k = 1$.)* For every $m \ge 3$ and $\mu_m \in \mathrm{Cyc}(m)$:
   - With a single catalyst letter, $\kappa_{\mathrm{bot}}(\mu_m) = \binom{m}{2} - 1$ and $\kappa_{\mathrm{top}}(\mu_m) = \binom{m - 1}{2} = \Theta(m^2)$.
   - With $d \ge 2$ adjacent top catalyst letters ($a < z_1 < \dots < z_d$), the **exact** minimum total catalyst multiplicity equals $L_d(m - 2) = \Theta(m \log_d m)$, achieved by Construction 1 (`universal_d_catalyst_assemble`).
2. *(Unbounded non-adjacent two-catalyst synergy for $k = 2$.)* For every $t \ge 2$, let $\pi_{\mathrm{syn}}^{(t)} \in \mathrm{Cyc}(2t + 2)$ be the single $(2t + 2)$-cycle
   $$\pi_{\mathrm{syn}}^{(t)} := (0, 2, 3, \dots, t, 2t + 1, 2t, \dots, t + 3, t + 1, t + 2, 1)$$
   (which has $\operatorname{Des}(\pi_{\mathrm{syn}}^{(t)}) = \{0, t, t + 1\}$). On $(2t + 2, t)$, the pair $(\pi_{\mathrm{syn}}^{(t)}, \mathrm{rev}_t)$ satisfies:
   - Every single-catalyst position requires at least $t + 1$ catalyst letters: $\min(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{top}}) \ge t + 1$;
   - Yet two non-adjacent catalyst singletons $(z_0 < a < z_1 < b)$ of total multiplicity $1 + 1 = 2$ realise $(\pi_{\mathrm{syn}}^{(t)}, \mathrm{rev}_t)$ via the primitive word $S^{(t)} := a z_0 a^{t - 1} (ab)^{t - 1} a z_1 a b a$.
   Exact minimal binary two-catalyst synergy occurs at $N = 6$ on $(5, 1)$ and $(1, 5)$ (e.g. $((0\ 2\ 4\ 3\ 1), (0))$: single $(4, 4, 5)$, two-catalyst `bot+top` $= 2$), and with both blocks nontrivial ($\min(n_a, n_b) \ge 2$) at $N = 7$ on $(5, 2)$ and $(2, 5)$ ($((0\ 4\ 2\ 1\ 3), (0\ 1))$: single $(3, 3, 3)$, two-catalyst `bot+mid` $= 2$).
3. *(Adjacent two-catalyst synergy for $k = 2$, strictly outside $\operatorname{GR}(\mathbf{N})$.)* Even two adjacent top catalysts ($a < b < z_1 < z_2$) strictly beat a single top catalyst ($a < b < z$) of the same total multiplicity: on $(5, 1)$, $((0\ 1\ 3\ 4\ 2), (0))$ has $\kappa_{\mathrm{top}} = 3$ yet is realised at $(5, 1, 1, 1)$ (total $2$); on $(5, 2)$, $((0\ 2\ 3\ 4\ 1), (0\ 1))$ has $\kappa_{\mathrm{top}} = 3$ yet is realised at $(5, 2, 1, 1)$ (total $2$). By Construction 2 of [local-cyclic-block-refinement.md](../constructions/local-cyclic-block-refinement.md), any such witness necessarily has a descent across the merged boundary $B_{z_1} \mid B_{z_2}$ (lying outside $\operatorname{GR}(\mathbf{N})$).

*Proof.*
1. Single-catalyst exact values are Law 3 of [local-cyclic-order-realisability.md](local-cyclic-order-realisability.md). For $d \ge 2$ adjacent top catalysts, Theorem 4(2) gives the lower bound $N_Z \ge L_d(m - 2)$, while Construction 1 (`universal_d_catalyst_assemble((mu_m,), 1, d)`) assigns $g_0 = g_1 = \varepsilon$ and assigns the $m - 2$ shortest nonempty words of $\{z_1, \dots, z_d\}^+$ sorted in $\prec_a$ order to ranks $2, \dots, m - 1$ (each of multiplicity $1$), achieving total catalyst length $L_d(m - 2)$ identically.
2. Check $\pi_{\mathrm{syn}}^{(t)}$: its one-line image is $\{2, 0\} \cup \{3, \dots, t\} \cup \{2t + 1, t + 2, 1, t + 1\} \cup \{t + 3, \dots, 2t\} = [2t + 2]$, its orbit from $0$ visits all $2t + 2$ elements, and its descents are precisely $\{0, t, t + 1\}$.
   - *Single-catalyst lower bound:*
     - At middle ($a < z < b$) or top ($a < b < z$): $\varepsilon$ is minimal in $\prec_a$ and $0 \in \operatorname{Des}(\pi_{\mathrm{syn}}^{(t)})$, so all $2t + 1$ gap words $g_1, \dots, g_{2t + 1}$ are nonempty, forcing $t + n_z = n_b + n_z \ge 2t + 1 \implies n_z \ge t + 1$.
     - At bottom ($z < a < b$): $g_0 \prec_a g_1 \preceq_a \dots \preceq_a g_t \prec_a g_{t + 1} \prec_a g_{t + 2} \preceq_a \dots \preceq_a g_{2t + 1}$. If $g_{t + 1} \succ_a \varepsilon$, then all $t + 1$ words $g_{t + 1}, \dots, g_{2t + 1}$ start with $b$, contradicting $n_b = t$. Thus $g_{t + 1} \preceq_a \varepsilon$, so all $t + 1$ words $g_0, \dots, g_t$ are $\prec_a \varepsilon$ and must start with $z$, forcing $n_z \ge t + 1$.
   - *Two-catalyst witness ($n_{z_0} = n_{z_1} = 1$, $z_0 < a < z_1 < b$):* $S^{(t)} = a z_0 a^{t - 1} (ab)^{t - 1} a z_1 a b a$ is primitive (unique $z_0$) and assigns $a$-gap words $g_0 = z_0$, $g_1 = \dots = g_t = \varepsilon$, $g_{t + 1} = z_1$, $g_{t + 2} = \dots = g_{2t + 1} = b$ along $\pi_{\mathrm{syn}}^{(t)}$, valid since $z_0 \prec_a \varepsilon \prec_a z_1 \prec_a b$. Its $t$ occurrences of $b$ ($b_0, \dots, b_{t - 2}$ in $(ab)^{t - 1}$ and final $b_{t - 1}$) satisfy $R(b_{t - 1}) = b a^2 z_0 \cdots <_{\mathrm{lex}} R(b_{t - 2}) = b a z_1 a b \cdots <_{\mathrm{lex}} R(b_{t - 3}) = b a b a z_1 \cdots <_{\mathrm{lex}} \dots <_{\mathrm{lex}} R(b_0)$ (since $a < z_1 < b$), giving $\mathrm{rev}_t$.
3. Minimal witnesses and adjacent synergy witnesses are verified directly in `verify_all.py` (`V9`); if an adjacent-catalyst witness lay in $\operatorname{GR}(\mathbf{N})$ (no descent at $B_{z_1} \mid B_{z_2}$), letter-merging $\{z_1, z_2\} \mapsto z$ would preserve all local cycles on $A$ (`local-cyclic-block-refinement.md`, Construction 2), contradicting $\kappa_{\mathrm{top}} = 3 > 2$. $\square$

---

## Reference table: exact single-catalyst thresholds on small binary Parikh vectors (`V5`)

| $(n_a, n_b)$ | Binary-impossible pairs | $\max(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{top}})$ | Distinct $(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{top}})$ triples observed |
|---|---:|---:|---|
| $(3, 3)$ | $1$ | $(1, 1, 1)$ | `(1,1,1): 1` |
| $(4, 3)$ | $7$ | $(1, 2, 2)$ | `(1,1,1): 4`, `(1,1,2): 1`, `(1,2,1): 1`, `(1,2,2): 1` |
| $(3, 4)$ | $7$ | $(2, 2, 1)$ | `(1,1,1): 4`, `(1,2,1): 1`, `(2,1,1): 1`, `(2,2,1): 1` |
| $(4, 4)$ | $28$ | $(2, 3, 2)$ | `(1,1,1): 10`, `(1,1,2): 3`, `(1,2,1): 6`, `(1,2,2): 2`, `(2,1,1): 3`, `(2,2,1): 2`, `(2,3,2): 2` |
| $(5, 2)$ | $21$ | $(3, 4, 3)$ | 10 distinct triples including `(2,1,2): 2` (`mid < bot = top`) and `(3,3,3): 1` |
| $(5, 3)$ | $41$ | $(3, 4, 3)$ | 20 distinct triples including `(1,2,3)`, `(1,3,2)`, `(2,1,2)`, `(3,2,3)` |
| $(3, 5)$ | $41$ | $(3, 4, 3)$ | exact reverse-dual of $(5, 3)$ under $(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{top}}) \leftrightarrow (\kappa_{\mathrm{top}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{bot}})$ |

*(On $(4, 4)$, the maximum $(2, 3, 2)$ is attained by two self-dual pairs: $(\mathrm{rev}_4, \mathrm{fwd}_4)$ and $((0\ 3\ 1\ 2), (0\ 2\ 1\ 3))$.)*

## Open problems

1. **Exact asymptotic worst-case scaling of $\max_{\boldsymbol{\pi} \in \mathrm{Cyc}(m)^2} \kappa_j(\boldsymbol{\pi})$:** Theorems 1 and 4 sandwich $\max \kappa_j(m, m)$ between $\Omega(m \log m)$ and $O(m^2)$. Does a single catalyst achieve $O(m \log m)$ universally on balanced $(m, m)$ (by coding gap words over $\{b, z\}$ while simultaneously controlling $\pi_b$), or does the true worst-case scaling exceed $\Theta(m \log m)$?
2. **Exact optimal $d$-catalyst cost for arbitrary single-block descent profiles ($k = 1$):** Theorem 5(1) evaluates the exact minimum $L_d(m - 2)$ when all non-initial descent blocks have size $1$ (as in $\mu_m$). For arbitrary block-size vectors $(s_0, \dots, s_t)$, characterising the exact minimum $\sum_{q=0}^t s_q |v_q|$ over strictly $\prec_a$-increasing chains in $\{z_1, \dots, z_d\}^*$ (where word lengths are constrained by the order topology of $\prec_a$, e.g. $z_1$ being the unique minimum nonempty word) remains open.
