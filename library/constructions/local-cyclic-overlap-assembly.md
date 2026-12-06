```toml
id = "local-cyclic-overlap-assembly"
kind = "construction"
notation = "twoway_split_overlap_splice, oneway_fwd_overlap_splice, oneway_bwd_overlap_splice, prefix_subdivision, suffix_subdivision, assemble_pbr_fast, Phi(s), M(s), Phi_{pre}, Phi_{suf}"
standing = "independently-proved"   # soundness, bijectivity, block-monotonicity, single-cyclicity, exact local-cycle recovery, contraction transport, and complexity bounds proved in local-cyclic-overlap-compatibility.md (not yet second-reader checked)
statement = "Explicit O(N) constructive assembly operators for ternary local first-return cyclic orders in the overlap regime delta = m_{ab} + m_{bc} - n_b >= 0: (1) Two-Way Split Overlap Splice Phi(s) (with Forward/Backward One-Way Splices at endpoints and Chain Splice at delta = 0), routing delta_1 edges a -> c and delta_2 edges c -> a (delta_1 + delta_2 = delta, M_{bb} = 0) while recovering literally Phi_{ab} and Phi_{bc} under block contraction; (2) Prefix and Suffix Subdivisions Phi_{pre}, Phi_{suf} of a binary (a, c) realisation Phi_{ac}, realising (pi_a, pi_c|_{[0,n_b)}, pi_c) and (pi_a, pi_a|_{[n_a-n_b,n_a)}, pi_c) while recovering literally Phi_{ac} under B_b-contraction; (3) combined fast PBR assembler assemble_pbr_fast solving 100% of delta <= 1, single-descent, and middle-dominant (n_b > (n_a+n_c)/2) PBR triples unconditionally and 7,866/7,928 (99.22%) of large ternary PBR triples up to N = 30 without backtracking."
hypotheses = ["A = {a < b < c} totally ordered ternary alphabet", "Parikh vector n = (n_a, n_b, n_c) in Z_{>=1}^3, N = n_a + n_b + n_c", "Binary realisations Phi_{ab} in GR(n_a, n_b), Phi_{bc} in GR(n_b, n_c), or Phi_{ac} in GR(n_a, n_c)"]
sources = [
  "I. M. Gessel and C. Reutenauer (1993), J. Combin. Theory Ser. A 64(2), 189-215 (ambient bijection)",
  "M. Crochemore, J. Desarmenien, and D. Perrin (2005), Theor. Comput. Sci. 332(1-3), 567-572",
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino (2007), Theor. Comput. Sci. 387(3), 298-312"
]
dependencies = [
  "library/laws/local-cyclic-overlap-compatibility.md",
  "library/constructions/local-cycle-fibre-enumeration.md"
]
evidence = [
  "research/transformations-and-realisations/pbr-overlap-assembly/overlap_assembly.py",
  "research/transformations-and-realisations/pbr-overlap-assembly/verify_all.py",
  "research/transformations-and-realisations/pbr-overlap-assembly/results.txt",
  "research/transformations-and-realisations/pbr-overlap-assembly/log.md"
]
```

# Constructive $O(N)$ overlap assembly for ternary local cyclic orders

This record specifies the exact $O(N)$ assembly operators whose governing theorems are proved in [local-cyclic-overlap-compatibility.md](../laws/local-cyclic-overlap-compatibility.md). Reference implementations live in [overlap_assembly.py](../../research/transformations-and-realisations/pbr-overlap-assembly/overlap_assembly.py) and are verified in [verify_all.py](../../research/transformations-and-realisations/pbr-overlap-assembly/verify_all.py).

## 1. Two-Way Split Overlap Splice (`twoway_split_overlap_splice`)

### Input and domain
- Parikh vector $\mathbf{n} = (n_a, n_b, n_c) \in \mathbb{Z}_{\ge 1}^3$, $N = n_a + n_b + n_c$;
- Adjacent binary realisations $\Phi_{ab} \in \operatorname{GR}(n_a, n_b)$ (run count $m_{ab}$) and $\Phi_{bc} \in \operatorname{GR}(n_b, n_c)$ (run count $m_{bc}$) sharing local cycle $\pi_b \in \mathrm{Cyc}(n_b)$, with overlap $\delta := m_{ab} + m_{bc} - n_b \ge 0$;
- A cut $s \in [n_b - m_{bc},\, m_{ab}]$ splitting $M = [n_b - m_{bc}, m_{ab})$ into $M_1 = [n_b - m_{bc}, s)$ (size $\delta_1 = s - (n_b - m_{bc})$) and $M_2 = [s, m_{ab})$ (size $\delta_2 = m_{ab} - s$, $\delta_1 + \delta_2 = \delta$), satisfying the **Split-Separation Conditions** (`split_separation_holds`):
  1. $\pi_b$ is strictly increasing on $M_1$ and strictly increasing on $M_2$;
  2. $\max \pi_b(P \sqcup M_2) < \min \pi_b(M_1)$ (where $P = [0, n_b - m_{bc})$, vacuous if either side is empty);
  3. $\max \pi_b(M_2) < \min \pi_b(M_1 \sqcup Q)$ (where $Q = [m_{ab}, n_b)$, vacuous if either side is empty).

### Explicit assembly map $\Phi(s) : [N] \to [N]$
Identify $B_a = [0, n_a)$, $B_b = [n_a, n_a + n_b)$, $B_c = [n_a + n_b, N)$:
- **On $B_a$:**
  - $x \in [0,\, n_a - \delta_1)$: $\Phi(x) = \Phi_{ab}(x)$ (covering $S_{aa} = [0, n_a - m_{ab})$ into $B_a$ and $S_{ab} = [n_a - m_{ab}, n_a - \delta_1)$ into $B_b$);
  - $x = n_a - \delta_1 + i$ ($0 \le i < \delta_1$, i.e. $S_{ac}$): $\Phi(x) = n_a + \Phi_{bc}(n_b - m_{bc} + i) \in B_c$.
- **On $B_b$:**
  - $y \in [0,\, s)$ ($S_{ba}$): $\Phi(n_a + y) = \Phi_{ab}(n_a + y) \in B_a$;
  - $y \in [s,\, n_b)$ ($S_{bc}$): $\Phi(n_a + y) = n_a + \Phi_{bc}(y) \in B_c$.
- **On $B_c$:**
  - $z = i$ ($0 \le i < \delta_2$, i.e. $S_{ca}$): $\Phi(n_a + n_b + i) = \Phi_{ab}(n_a + s + i) \in B_a$;
  - $z \in [\delta_2,\, n_c)$ (covering $S_{cb} = [\delta_2, m_{bc})$ into $B_b$ and $S_{cc} = [m_{bc}, n_c)$ into $B_c$): $\Phi(n_a + n_b + z) = n_a + \Phi_{bc}(n_b + z)$.

Output: $\Phi(s) \in \operatorname{GR}(\mathbf{n})$ and its canonical Lyndon word $w(\Phi(s)) = \ell(0)\ell(\Phi(0))\cdots\ell(\Phi^{N-1}(0))$.

### Block-transition matrix and contraction inverses
- **Transition matrix:**
  $$M(s) = \begin{pmatrix} n_a - m_{ab} & m_{ab} - \delta_1 & \delta_1 \\ m_{ab} - \delta_2 & 0 & m_{bc} - \delta_1 \\ \delta_2 & m_{bc} - \delta_2 & n_c - m_{bc} \end{pmatrix}.$$
  Notice $M_{bb} = 0$ and $M_{ac} + M_{ca} = \delta_1 + \delta_2 = \delta$.
- **Exact contraction inverses (what is preserved vs forgotten):**
  - Contracting $B_c$ (first-return map on $B_a \cup B_b$) recovers $\Phi_{ab}$ **identically**; contracting $B_a$ (first-return map on $B_b \cup B_c$) recovers $\Phi_{bc}$ **identically** (Theorem 1). Thus both adjacent pairs satisfy ITBM.
  - Contracting $B_b$ (first-return map on $B_a \cup B_c$) preserves the local cycles $(\pi_a, \pi_c)$, though it need not be block-monotone on $B_a \cup B_c$ (as expected since $\text{Glob-mono} \subsetneq \text{PW-bin}$ already at $(3,3,3)$).
  - The operator is injective in $s$ (different cuts produce distinct transition matrices $M(s)$), while the global fibre $\mathcal{L}_{\mathbf{n}}^{-1}(\pi_a, \pi_b, \pi_c)$ may contain additional realisations outside $\{M(s)\}$.

### Distinguished specialisations
- **$\delta = 0$ ($s = m_{ab} = n_b - m_{bc}$):** Recovers the tridiagonal Chain Splice (`local-cycle-fibre-enumeration.md` §4).
- **Forward One-Way Overlap Splice (`oneway_fwd_overlap_splice`, $s = m_{ab}$, $\delta_1 = \delta, \delta_2 = 0$):** Valid iff $\min\operatorname{Des}(\pi_b) \ge m_{ab} - 1$.
- **Backward One-Way Overlap Splice (`oneway_bwd_overlap_splice`, $s = n_b - m_{bc}$, $\delta_1 = 0, \delta_2 = \delta$):** Valid iff $\max\operatorname{Des}(\pi_b) \le n_b - m_{bc} - 1$.
- **Guaranteed regimes (Theorems 2–3 & Corollary 1b):**
  - Every $\text{PW-bin}$ triple with $\delta \le 1$ succeeds at $s = m_{ab}$ or $s = n_b - m_{bc}$.
  - Every $\text{PW-bin}$ triple with $|\operatorname{Des}(\pi_b)| \le 1$ (including all $\text{PW-bin}$ triples with $n_b > (n_a + n_c)/2$) succeeds at $s = \min(\max(d + 1, n_b - m_{bc}), m_{ab})$.
  - Every $\text{Adj-bin}$ triple with $\min(n_a, n_c) \le 2$ or $n_b \le 3$ succeeds at an explicit cut $s$.

---

## 2. Prefix and Suffix Subdivision of $\Phi_{ac}$ (`prefix_subdivision`, `suffix_subdivision`)

### Input and domain
- A binary realisation $\Phi_{ac} \in \operatorname{GR}(n_a, n_c)$ of $(\pi_a, \pi_c)$ with run count $m_{ac}$;
- A middle block size $n_b$ satisfying $m_{ac} \le n_b \le n_c$ (Prefix Subdivision) or $m_{ac} \le n_b \le n_a$ (Suffix Subdivision).

### Construction
- **Prefix Subdivision $\Phi_{\mathrm{pre}}$ ($m_{ac} \le n_b \le n_c$):** Let $\iota_{n_b}(u) = u$ if $u < n_a$ and $u + n_b$ if $u \ge n_a$. Set
  - $\Phi_{\mathrm{pre}}(x) = \iota_{n_b}(\Phi_{ac}(x))$ for $x \in [0, n_a)$;
  - $\Phi_{\mathrm{pre}}(n_a + r) = \iota_{n_b}(\Phi_{ac}(n_a + r))$ for $r \in [0, n_b)$;
  - $\Phi_{\mathrm{pre}}(n_a + n_b + z) = n_a + z$ for $z \in [0, n_b)$ and $\Phi_{\mathrm{pre}}(n_a + n_b + z) = \Phi_{ac}(n_a + z) + n_b$ for $z \in [n_b, n_c)$.
  - **Transition matrix:** $M_{aa} = n_a - m_{ac}$, $M_{ab} = 0$, $M_{ac} = m_{ac}$; $M_{ba} = m_{ac}$, $M_{bb} = 0$, $M_{bc} = n_b - m_{ac}$; $M_{ca} = 0$, $M_{cb} = n_b$, $M_{cc} = n_c - n_b$.
  - **Local cycles & contraction:** Realises $(\pi_a,\, \pi_c|_{[0, n_b)},\, \pi_c)$ and contracts on $B_a \cup B_c$ to $\Phi_{ac}$ identically (Theorem 4). On the Lyndon word $w_{ac}$, this inserts $b$ immediately after each of the $n_b$ lexicographically smallest $c$-rotations.
- **Suffix Subdivision $\Phi_{\mathrm{suf}}$ ($m_{ac} \le n_b \le n_a$):** Alphabet-reversal conjugate $\Phi_{\mathrm{suf}}(x) = (N - 1) - \Phi_{\mathrm{pre}}^{\mathrm{dual}}(N - 1 - x)$ applied to $(\bar{\pi}_c, \bar{\pi}_a)$. Realises $(\pi_a,\, \pi_a|_{[n_a - n_b, n_a)},\, \pi_c)$ and contracts on $B_a \cup B_c$ to $\Phi_{ac}$ identically.

---

## 3. Combined PBR Assembler (`assemble_pbr_fast`) and Cost Distinction

Given $(\mathbf{n}, \pi_a, \pi_b, \pi_c)$:
1. Solve the adjacent binary pairs $(\Phi_{ab}, m_{ab})$ and $(\Phi_{bc}, m_{bc})$ in $O((n_a + n_b)\min(n_a, n_b) + (n_b + n_c)\min(n_b, n_c))$ time (`binary_solve`).
2. Search cuts $s \in [n_b - m_{bc}, m_{ab}]$ for `split_separation_holds`:
   - Checking a fixed cut $s$ and assembling $\Phi(s)$ takes **$O(N)$ time and $O(N)$ space** (no backtracking).
   - For $|\operatorname{Des}(\pi_b)| \le 1$ or $\delta \le 1$, the exact cut is known in $O(n_b)$ time, so assembly takes **$O(N)$** time once $\Phi_{ab}, \Phi_{bc}$ are given.
   - Checking all $\delta + 1 \le n_b + 1$ cuts naively takes $O(n_b^2)$ time (reducible to $O(n_b)$ via prefix-max / suffix-min arrays).
3. If no split cut satisfies Split-Separation, solve $(\Phi_{ac}, m_{ac})$ in $O((n_a + n_c)\min(n_a, n_c))$ time and test $\pi_b = \pi_c|_{[0, n_b)}$ ($m_{ac} \le n_b \le n_c$) or $\pi_b = \pi_a|_{[n_a - n_b, n_a)}$ ($m_{ac} \le n_b \le n_a$); if matched, assemble $\Phi_{\mathrm{pre}}$ or $\Phi_{\mathrm{suf}}$ in **$O(N)$ time**.
4. **Build vs materialisation / fallback cost:** Building $\Phi$ and its Lyndon word $w(\Phi)$ takes $O(N)$ time and $O(N)$ space after the polynomial binary inversions (total worst-case $O(N^2)$), versus exponential worst-case backtracking in `direct_bwt_solver` or `block_flow_solver_ternary`. Across 7,928 large ternary $\text{PW-bin}$ triples up to $N = 30$ (`verify_all.py` V8), `assemble_pbr_fast` succeeds on **7,866 / 7,928 (99.22%)** without backtracking (5,791 via Two-Way Split, 2,075 via Prefix/Suffix Subdivision; only 62 triples at $(11,6,11)$ and $(12,6,12)$ fall back to `direct_bwt_solver`, all 62 globally realisable).

## 4. Boundary cases and exact witness table

- **$n_b = 1$:** $\pi_b = (0)$, $m_{ab} = m_{bc} = 1$, $\delta = 1$; $\Phi_{\mathrm{fwd}}$ reduces to subdividing the maximal $a$-exit edge through $B_b$ and always succeeds for all $\text{Adj-bin}(n_a, 1, n_c)$.
- **$\delta = 0$:** $M = \emptyset$, $M_1 = M_2 = \emptyset$, $M_{ac} = M_{ca} = 0$; $\Phi(s)$ is identical to `chain_splice`.
- **$m_{ac} = n_b = n_c$ in Prefix Subdivision:** $S_{cc} = \emptyset$, $M_{cb} = n_c$, $M_{bc} = 0$, $\pi_b = \pi_c$; on words, $w = w_{ac}[c \mapsto cb]$.

### Exact minimal $\text{Adj-bin} \cap \text{PMC} \setminus \text{Glob}$ witnesses (`verify_all.py` V6)

| Case | $\mathbf{n}$ | $(\pi_a, \pi_b, \pi_c)$ | $(m_{ab}, m_{bc}, \delta)$ | Binary $(w_{ab}, w_{bc})$ | Ternary PMC witnesses in $\mathcal{N}_{\mathrm{prim}}(\mathbf{n})$ | Empty-fibre certification |
|---|---|---|---|---|---|---|
| Ex. 1 ($N = 18$, minimal) | $(5, 6, 7)$ | `((2,4,1,0,3), (1,5,3,0,2,4), (6,2,4,5,0,1,3))` | $(3, 4, 1)$ | `aabaabbbabb`, `bbbccbccbcbcc` | `aabaacccccccbbbabb`, `aaaaabbccbccbcbccb`, `aabccbaaccbccbacbb` | BWT: 6,641 nodes; flow: 47,125 partitions |
| Ex. 2 ($N = 18$, minimal) | $(5, 6, 7)$ | `((2,4,3,1,0), (2,5,4,0,1,3), (3,6,4,5,0,1,2))` | $(3, 4, 1)$ | `aababbaabbb`, `bbcbccbbccbcc` | `aababbaacccccccbbb`, `aaaaabcbccbbccbccb`, `aabacbccbbaaccbccb` | BWT: 6,945 nodes; flow: 47,125 partitions |
| Ex. 3 ($N = 19$, single-descent) | $(6, 5, 8)$ | `((3,5,0,1,2,4), (1,4,0,2,3), (1,4,5,6,7,0,2,3))` | $(4, 5, 4)$ | `aabaabbabab`, `bcbcbccbccbcc` | `aabaaccccccccbbabab`, `aaaaaacbcbccbccbccb`, `aacbccbbaaccbaccacb` | BWT: 8,943 nodes; flow: 61,922 partitions |
