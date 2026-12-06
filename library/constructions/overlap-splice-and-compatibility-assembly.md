```toml
id = "overlap-splice-and-compatibility-assembly"
kind = "construction"
notation = "GR(n), exit_identity_bridge_c4, exit_identity_bridge_c3, c3_lift_word, c4_lift_word, uniform_saturation_lift, all_ones_contraction_lift, diagonal_lift_k, contract_min_rank, contract_max_rank, solve_profile_constrained"
standing = "independently-proved"   # all constructions and transport/inverse properties proved in investigation log (unchecked by a second reader)
statement = "Five exact constructions assemble and reduce multi-letter Gessel-Reutenauer local cyclic profiles in the overlap regime m_{c-1} + m_c > n_c: (C1) Exit-Identity Bridge Splice (c4/c3) assembles (pi_a, pi_b, pi_c) in O(N) time whenever m_ac <= m_ab and E_c(m_ac) = id (or dual), with exact contraction inverse Phi|_{B_a u B_b} = Phi_ab; (C2) Monotone Middle-Letter Insertion (c3/c4-Lift) lifts w_ac by weakly decreasing b-runs into 'ac' and a prefix of 'cc' while preserving (pi_a, pi_c) identically (erasure inverse w|_{a,c} = w_ac) and yielding closed-form pi_b, specialising in O(N) time to the Saturation Uniform Lift (m_ac = n_b) and All-Ones Subinterval Contraction Lift; (C3) Universal Diagonal Prefix-Code Morphism lifts any binary diagonal (pi, pi) to (pi,...,pi) in O(kn) time for all k >= 3; (C4) Extreme-Rank Run Contraction deletes rank 0 (when Phi(0) = 1) or N-1 (when Phi(N-1) = N-2) while preserving block-monotonicity and all other local cycles; (C5) Sparse-Matrix Constrained BWT-L Backtracking decides and enumerates fibres under forbidden block-transition sets."
hypotheses = ["A = {a_1 < ... < a_k} finite totally ordered alphabet", "Positive Parikh vectors n = (n_1, ..., n_k) with N = sum_r n_r", "Binary realisations Phi_ab, Phi_bc, Phi_ac and run counts m_ab, m_bc, m_ac as in library/laws/multiletter-local-cycle-compatibility.md"]
sources = [
  "I. M. Gessel and C. Reutenauer (1993), J. Combin. Theory Ser. A 64(2): 189-215 (bibliographic foundation)",
  "M. Burrows and D. J. Wheeler (1994), DEC SRC Research Report 124 (bibliographic foundation)",
  "Internal dependencies: library/laws/pbr-global-compatibility-and-obstructions.md, library/constructions/local-cyclic-block-refinement.md"
]
dependencies = [
  "library/laws/pbr-global-compatibility-and-obstructions.md",
  "library/constructions/local-cyclic-block-refinement.md"
]
evidence = [
  "research/transformations-and-realisations/pbr-global-compatibility-and-assembly/README.md",
  "research/transformations-and-realisations/pbr-global-compatibility-and-assembly/assembly.py",
  "research/transformations-and-realisations/pbr-global-compatibility-and-assembly/verify_all.py",
  "research/transformations-and-realisations/pbr-global-compatibility-and-assembly/results.txt"
]
```

# Constructive Overlap Assembly, Monotone Middle-Letter Lifts, and Extreme-Rank Contraction

All reference implementations live in [`assembly.py`](../../research/transformations-and-realisations/pbr-global-compatibility-and-assembly/assembly.py), proofs (`P2`, `P4`–`P7`) in [`README.md`](../../research/transformations-and-realisations/pbr-global-compatibility-and-assembly/README.md), and deterministic checks (`V5`–`V10`) in [`verify_all.py`](../../research/transformations-and-realisations/pbr-global-compatibility-and-assembly/verify_all.py).

---

## Construction 1: Exit-Identity Bridge Splice (`exit_identity_bridge_c4`, `exit_identity_bridge_c3`)

- **Domain / preconditions (`c4`):** Ternary profile $(\pi_a, \pi_b, \pi_c)$ on $(n_a, n_b, n_c)$ such that $(\pi_a, \pi_b) \in \operatorname{im}(\mathcal{L}_{(n_a, n_b)})$ (run count $m_{ab}$, cycle $\Phi_{ab}$), $(\pi_a, \pi_c) \in \operatorname{im}(\mathcal{L}_{(n_a, n_c)})$ (run count $m_{ac}$, cycle $\Phi_{ac}$), $m_{ac} \le m_{ab}$, and $E_c(m_{ac}) = \mathrm{id}_{m_{ac}}$. *(No hypothesis on $(\pi_b, \pi_c)$ is required.)*
- **Forward construction:** Set $S_{ac} = [n_a - m_{ac}, n_a) \subseteq B_a$, $T_{ac}^{(ac)} = B_c \setminus \pi_c([m_{ac}, n_c)) \subseteq B_c$, and $T_{cb} = \Phi_{ab}(S_{ac}) \subseteq B_b$. Define $\Phi \in S_N$ by:
  - on $B_a$: $\Phi = \Phi_{ab}$ on $[0, n_a - m_{ac})$, and $\Phi : S_{ac} \xrightarrow{\mathrm{inc}} T_{ac}^{(ac)}$;
  - on $B_b$: $\Phi|_{B_b} = \Phi_{ab}|_{B_b}$;
  - on $B_c$: $\Phi : [0, m_{ac}) \xrightarrow{\mathrm{inc}} T_{cb}$, and $\Phi = \pi_c$ (shifted to $B_c$) on $[m_{ac}, n_c)$.
- **Exact inverse on its image:** Contracting $B_c$ (taking the induced first-return map $\Phi|_{B_a \cup B_b}$) recovers $\Phi_{ab}$ **identically** (Proof P5; verified 100% across 152 `c4` and 165 `c3` instances in `V6`).
- **Dual (`c3`):** Alphabet-reversal conjugate `rev_perm(exit_identity_bridge_c4(rev(pi_c), rev(pi_b), rev(pi_a)))`; succeeds whenever $(\pi_b, \pi_c), (\pi_a, \pi_c)$ are binary-realisable with $m_{ac} \le m_{bc}$ and $E_a(m_{ac}) = \mathrm{id}_{m_{ac}}$, with $M_{ba} = M_{ac} = 0$ and contraction inverse $\Phi|_{B_b \cup B_c} = \Phi_{bc}$.
- **Cost:** $O(N)$ time and space (after computing $\Phi_{ab}, \Phi_{ac}$ in $O(N)$ via `binary_realisation`); zero backtracking.
- **Boundary cases:** At $m_{ac} = m_{ab}$, $M_{ab} = 0$ and $\Phi$ is a pure 3-cycle $B_a \to B_c \to B_b \to B_a$ with internal self-loops. At $n_c = 1$ ($m_{ac} = 1$, $E_c(1) = \mathrm{id}_1$), `c4` reduces to canonical top-cut insertion (Construction 1 of `local-cyclic-block-refinement.md`).

---

## Construction 2: Monotone Middle-Letter Insertion (`c3_lift_word`, `c4_lift_word`) and $O(N)$ Specialisations

- **Domain / preconditions (`c3`-Lift):** A binary primitive necklace $w_{ac} \in \mathcal{N}_{\mathrm{prim}}(n_a, n_c)$ realising $(\pi_a, \pi_c)$ with run count $m = m_{ac}$, an integer $t \in \{0, \dots, n_c - m\}$, and two weakly decreasing sequences of positive integers $r_0 \ge \dots \ge r_{m-1} \ge 1$ and $s_0 \ge \dots \ge s_{t-1} \ge 1$ summing to $n_b$.
- **Forward construction:** Sort the $n_a + n_c$ rotations of $w_{ac}$. Insert $b^{r_i}$ immediately after the $a$ at rotation rank $n_a - m + i$ ($0 \le i < m$, inside `ac`), and insert $b^{s_j}$ immediately after the $c$ at rotation rank $n_a + m + j$ ($0 \le j < t$, inside `cc`).
- **Exact inverse on its image:** Erasing the middle letter $b$ recovers $w_{ac}$ identically ($w|_{\{a, c\}} = w_{ac}$); the run vectors $(r, s)$ are recovered directly by reading the $b$-run lengths following $S_{ac}$ and $[m, m+t)$.
- **Transport (Proof P6):** The output $w$ is always primitive, has $M_{ba} = M_{ac} = 0$, preserves $\pi_a(w) = \pi_a$ and $\pi_c(w) = \pi_c$ identically, and induces the exact closed-form middle cycle $\pi_b(w)$ computed by `pb_from_c3_lift` on $\{(k, z) : z \in Z_t,\; 1 \le k \le \ell(z)\}$ sorted by $(-k, z)$, where $Z_t = B_c \setminus \pi_c([m + t, n_c))$.
- **Dual (`c4`-Lift):** Alphabet-reversal conjugate inserting $b^{r_i}$ into `ca` and $b^{s_j}$ into the suffix of `aa` ($M_{bc} = M_{ca} = 0$, $w|_{\{a, c\}} = w_{ac}$).
- **Two $O(N)$ closed-form specialisations:**
  1. **`uniform_saturation_lift` ($m_{ac} = n_b$):** Sets $t = 0, r = (1, \dots, 1)$ (`ac -> abc` when $m_{ab} = n_b$, or `ca -> cba` when $m_{bc} = n_b$). Proves global realisability at the upper overlap boundary $m_{ac} = n_b$ (Proof P4).
  2. **`all_ones_contraction_lift` ($m_{ac} \le n_b \le n_c$ or $n_a$):** Sets $t = n_b - m_{ac}$ and $r = (1, \dots, 1), s = (1, \dots, 1)$ whenever $\pi_b = \operatorname{std}(\pi_c|_{B_c \setminus \pi_c([n_b, n_c))})$ (or dual on $B_a$). Covers 91.9% (4,669/5,078) of all $N \le 21$ ternary $\text{PW-bin}$ overlap triples (`V9`).
- **Cost distinction:** Materialising a word given $(r, s)$ takes $O(N \log N)$ (rotation sort of $w_{ac}$) or $O(N)$ from $\Phi_{ac}$; searching for a matching $(r, s)$ via `find_monotone_lift` enumerates pairs of weakly decreasing integer partitions of $n_b$ of lengths $m_{ac}$ and $t$ (fast for small slack $n_b - m_{ac}$, exponential in $n_b - m_{ac}$ in the worst case).
- **Delimiting boundary:** Does **not** exhaust all of $\text{PW-bin}$: on $(8, 10, 9)$ with $\pi_a = (1,2,5,7,0,3,4,6)$, $\pi_b = (3,5,6,7,8,9,0,1,2,4)$, $\pi_c = (6,4,5,7,8,0,1,2,3)$, neither `c3`-Lift nor `c4`-Lift (nor any `c3`/`c4`/`c1`/`tridiag` matrix) realises the triple, whereas a `c2` ($M_{ac} = M_{cb} = 0$) solution exists (`V10`).

---

## Construction 3: Universal $k$-Letter Diagonal Prefix-Code Morphism (`diagonal_lift_k`, `six_ternary_diagonal_lifts`)

- **Domain / preconditions:** Any $k \ge 2$ and any $\pi \in \mathrm{Cyc}(n)$ with $(\pi, \pi) \in \operatorname{im}(\mathcal{L}_{(n, n)})$.
- **Forward construction:** Compute the unique binary word $w_{ab} \in \mathcal{N}_{\mathrm{prim}}(n, n)$ realising $(\pi, \pi)$ and apply the prefix-code morphism $\mu(a) = a_1$, $\mu(b) = a_2 a_3 \cdots a_k$.
- **Exact inverse on its image:** Contracting each factor $a_2 \cdots a_k \mapsto b$ (equivalently erasing $a_3, \dots, a_k$ and renaming $a_1 \mapsto a, a_2 \mapsto b$) recovers $w_{ab}$ identically.
- **Transport (Proof P7):** Always primitive of Parikh vector $(n, \dots, n)$ with local profile $(\pi, \dots, \pi)$, in $O(kn)$ time. For $k = 3$ and $n \ge 2$, the six prefix-code morphisms yield six pairwise non-conjugate realisations (`V8`).
- **Boundary cases:** For $n = 1$, $\pi = (0)$ and $w_{ab} = ab$ lifts to $a_1 a_2 \cdots a_k$; for $k = 3, n = 1$ the six morphisms collapse to the $2$ distinct cyclic orders `abc` and `acb` (the six-distinct count requires $n \ge 2$).

---

## Construction 4: Extreme-Rank Run Contraction (`contract_min_rank`, `contract_max_rank`)

- **Domain / preconditions:** Any $\Phi \in \operatorname{GR}(n_1, \dots, n_k)$ ($k \ge 2$) with $n_1 \ge 2$ and $\Phi(0) = 1$ (resp. $n_k \ge 2$ and $\Phi(N - 1) = N - 2$).
- **Forward construction (`contract_min_rank`):** Let $x = \Phi^{-1}(0)$. Redirect $x \mapsto 1$, delete $0$, and shift all remaining labels down by $1$ to obtain $\Phi' \in \operatorname{GR}(n_1 - 1, n_2, \dots, n_k)$ in $O(N)$ time. (`contract_max_rank` is its alphabet-reversal conjugate.)
- **Transport and what is forgotten (Proof P2):** Preserves block-monotonicity, single-cyclicity, and $\pi_2, \dots, \pi_k$ identically, while mapping $\pi_1 \mapsto \operatorname{std}(\pi_1|_{B_1 \setminus \{0\}})$. On words, this deletes the first letter of the lexicographically minimal $a_1$-run. It is **not** injective on $\operatorname{GR}(\mathbf{n})$ when multiple $a_1$-runs tie for the new maximum length after contraction, and fails when $\Phi(0) \neq 1$ (either $M_{1, 1} = 0$, or $\Phi(0) \ge 2$, where redirecting $x \mapsto \Phi(0)$ can violate block-monotonicity if $\Phi(x + 1) < \Phi(0)$).

---

## Construction 5: Sparse-Matrix Constrained BWT-$L$ Solver (`solve_profile_constrained`)

- **Domain:** Any Parikh vector $\mathbf{n}$, partial or full local profile $\boldsymbol{\pi}$, and set $F \subseteq [k]^2$ of forbidden block transitions $(i, j)$ (enforcing $M_{i, j} = 0$).
- **Algorithm:** Extends `solve_profile_direct` (`local-cyclic-block-refinement.md`) by skipping source block $r$ at destination position $p \in B_d$ whenever $(r, d) \in F$, while retaining online premature-cycle and partial-first-return pruning.
- **Cost distinction:** Sound and complete for $\Phi_{\mathbf{n}}^{-1}(\boldsymbol{\pi}) \cap \{\Phi : M_{i, j}(\Phi) = 0 \text{ for } (i, j) \in F\}$. Used both to certify non-existence under $M_{aa} = 0$ / $M_{cc} = 0$ in the 35-case base box of L1 (220,235 nodes in 0.98 s, versus scanning $> 10^{11}$ necklaces at $(11, 6, 11)$) and to construct 2-off-diagonal-zero sparse realisations (`c1`–`c4`, `tridiag`) in milliseconds (`V2`, `V10`). Worst-case runtime remains exponential in $N$.
