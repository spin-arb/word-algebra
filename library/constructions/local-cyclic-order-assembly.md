```toml
id = "local-cyclic-order-assembly"
kind = "construction"
notation = "B_1 < ... < B_k (first-letter blocks), psi in P(n_1,...,n_k) (forward shift / FL-mapping), Phi_{n_1,...,n_k}([w]) = (sigma_1,...,sigma_k) (first-return local cycles), G_x (gap-word bijection with order <_x), tau_a, tau_b (block exit maps), std (standardisation), psi_r (binary four-piece reconstruction)"
standing = "independently-proved; second-reader checked (Constructions 1-3, correctness and complexity; see the second-reading log)"   # foundational BWT / Gessel-Reutenauer bijection is classical
statement = "The local first-return map Phi_{n_1,...,n_k} sends each primitive necklace [w] to its tuple of single-cycle first-return maps on first-letter blocks. For k = 2, Phi_{n_a,n_b} is inverted on its image in O(N) time by a four-piece closed-form reconstruction psi_r(sigma_a, sigma_b) at the uniquely forced run count r = max(1, n_a-1-min Des(sigma_a), 1+max Des(sigma_b)), yielding a structural certificate whenever unrealisable. For general k >= 1, each single block fibre is constructed bijectively via the gap-word map G_x, and joint fibres are constructed exactly via Eulerian bigram matrices with stay-block monotonicity and external-entry partitions."
hypotheses = ["Sigma = {c_1 < ... < c_k} finite totally ordered alphabet (k >= 1)", "Parikh vector n = (n_1, ..., n_k) with n_j >= 1 and N = sum_j n_j", "Prescribed local orders sigma_j in C_{n_j} (single n_j-cycles on local ranks 0..n_j-1)"]
sources = ["Gessel & Reutenauer (1993), J. Combin. Theory Ser. A 64(2), 189-215 (bijection between block-increasing permutations by cycle type and multisets of primitive necklaces; printed theorem numbers not directly verified)", "Burrows & Wheeler (1994), SRC Research Report 124; Crochemore, Desarmenien & Perrin (2005), arXiv:cs/0502073", "Mantaci, Restivo, Rosone & Sciortino (2003), Inform. Process. Lett. 86, 241-246; (2007), Theoret. Comput. Sci. 387(3), 298-312", "Higgins (2019), arXiv:1901.08392 (BWT standard permutation as union of partial order-preserving bijections)", "cow / cow-ch1-ms (primitive words and conjugacy); acow / acow-ms ch. 2 (Sturmian/Christoffel words) and ch. 10 (des, maj); printed locators unknown"]
dependencies = ["library/laws/local-cyclic-order-realisability.md"]
evidence = ["research/transformations-and-realisations/local-cyclic-orders-realisability/README.md", "research/transformations-and-realisations/local-cyclic-orders-realisability/local_cycles.py", "research/transformations-and-realisations/local-cyclic-orders-realisability/verify_all.py", "research/transformations-and-realisations/local-cyclic-orders-realisability/results.txt", "research/transformations-and-realisations/second-reader-local-cyclic-orders/README.md", "research/transformations-and-realisations/second-reader-local-cyclic-orders/independent_check.py"]
```

# Assembly of local first-return cyclic orders into a primitive necklace

## Objects and forward map

Let $\Sigma = \{c_1 < c_2 < \dots < c_k\}$ ($k \ge 1$) and fix a Parikh vector $n = (n_1, \dots, n_k) \in \mathbb{Z}_{>0}^k$ with $N = \sum_{j=1}^k n_j$. Partition $\{0, 1, \dots, N-1\}$ into contiguous ordered first-letter blocks $B_j = [o_j, o_j + n_j)$, where $o_j = \sum_{i < j} n_i$. Write $F(x) = c_j$ for $x \in B_j$.

- **Gessel–Reutenauer / BWT bijection $\Theta$.** Let $\mathrm{PrimNeck}(n)$ be the set of primitive necklaces (conjugacy classes of primitive words) of Parikh vector $n$, represented canonically by their lexicographically least rotation (Lyndon representative). Let $\mathcal{P}(n) \subset S_N$ be the set of single $N$-cycles $\psi$ that are strictly increasing on each block $B_j$ (equivalently, $\operatorname{Des}(\psi) \subseteq \{o_2 - 1, \dots, o_k - 1\}$). Sorting the $N$ distinct rotations $R_0 < \dots < R_{N-1}$ of $[w]$ and setting $\psi(i)$ to be the rank of the left shift of $R_i$ gives a bijection $\Theta : \mathrm{PrimNeck}(n) \xrightarrow{\sim} \mathcal{P}(n)$. Its inverse $\Theta^{-1}(\psi)$ reads $F(0) F(\psi(0)) \cdots F(\psi^{N-1}(0))$ around the single cycle (Proof P1 in the investigation log proves that block-monotonicity forces any periodic word $u^d$ with $d \ge 2$ to split into $\ge d$ cycles, so every $\psi \in \mathcal{P}(n)$ yields a primitive word).
- **Local first-return map $\Phi_n$.** For $\psi \in \mathcal{P}(n)$ and each block $B_j$, the first-return map $\sigma_j \in \mathcal{C}_{n_j}$ on local ranks $\{0, \dots, n_j - 1\}$ is
  $$\sigma_j(u) = \psi^{t(o_j + u)}(o_j + u) - o_j, \qquad t(x) = \min\{t \ge 1 : \psi^t(x) \in B_j\}.$$
  Because $\psi$ is a single $N$-cycle, each $\sigma_j$ is a single $n_j$-cycle. Setting $\Phi_n([w]) = (\sigma_1, \dots, \sigma_k)$ maps $\mathrm{PrimNeck}(n) \to \mathcal{C}_{n_1} \times \dots \times \mathcal{C}_{n_k}$.
- **Standardisation and block exit maps.** For a bijection $f : X \to Y$ between $r$-element subsets of linearly ordered sets, $\operatorname{std}(f) \in S_r$ records the relative ranks of $(f(x_0), \dots, f(x_{r-1}))$ for $x_0 < \dots < x_{r-1}$. Given a single cycle $\sigma \in \mathcal{C}_m$ and a proper contiguous stay interval $S \subsetneq \{0, \dots, m-1\}$, the external entry set is $E = \{0, \dots, m-1\} \setminus \sigma(S)$ and the exit set is $X = \{0, \dots, m-1\} \setminus S$ (both of size $r = m - |S| \ge 1$). Because $\sigma$ is a single cycle, $S$ contains no cycle of $\sigma$, so iterating $\sigma$ from each $e \in E$ until first hitting $X$ defines a bijection $\tau(\sigma, S) : E \to X$. The iteration takes zero steps when $e \in X$ ($\tau(e) = e$); Theorem D's necessity argument requires this convention, which the second reader made explicit.

## Construction 1: Binary $O(N)$ decision, unique reconstruction, and impossibility certificate (`k = 2`)

Given $(\sigma_a, \sigma_b) \in \mathcal{C}_{n_a} \times \mathcal{C}_{n_b}$ ($n_a, n_b \ge 1$, $N = n_a + n_b$):

1. **Forced run count.** Compute the 0-based descent sets $\operatorname{Des}(\sigma_a)$ and $\operatorname{Des}(\sigma_b)$ and set
   $$r = r_{\text{lo}}(\sigma_a, \sigma_b) := \max\!\big(1,\;\; r_a,\;\; r_b\big),$$
   where $r_a = n_a - 1 - \min\operatorname{Des}(\sigma_a)$ if $n_a \ge 2$ (else $1$), and $r_b = 1 + \max\operatorname{Des}(\sigma_b)$ if $n_b \ge 2$ (else $1$).
   - If $r > \min(n_a, n_b)$: reject with structural certificate `run_count_exceeds_min_block`.
2. **Exit-pattern compatibility checks.** Set $A_{aa} = [0, n_a - r)$, $A_{ab} = [n_a - r, n_a)$ in $B_a$-local ranks, and $B_{ba} = [0, r)$, $B_{bb} = [r, n_b)$ in $B_b$-local ranks. Compute $\tau_a = \tau(\sigma_a, A_{aa})$ and $\tau_b = \tau(\sigma_b, B_{bb})$, and test:
   - **(C1):** $\operatorname{std}(\sigma_a|_{A_{ab}}) = \operatorname{std}(\tau_b)$,
   - **(C2):** $\operatorname{std}(\sigma_b|_{B_{ba}}) = \operatorname{std}(\tau_a)$.
   - If either fails: reject with the exact mismatched standardisations at the uniquely forced $r$ as a structural impossibility certificate.
3. **Four-piece unique global shift.** If (1)–(2) pass, define $\psi_r \in S_N$ by:
   - $\psi_r(x) = \sigma_a(x)$ for $x \in [0, n_a - r)$;
   - $\psi_r|_{[n_a - r, n_a)} =$ unique strictly increasing bijection onto $n_a + (B_b \setminus \sigma_b(B_{bb}))$;
   - $\psi_r|_{[n_a, n_a + r)} =$ unique strictly increasing bijection onto $B_a \setminus \sigma_a(A_{aa})$;
   - $\psi_r(n_a + y) = n_a + \sigma_b(y)$ for $y \in [r, n_b)$.
   Return $\psi_r$ and the unique primitive necklace $[w] = \Theta^{-1}(\psi_r)$.

**Correctness and inverse verification.** By Theorems C–E of [local-cyclic-order-realisability.md](../laws/local-cyclic-order-realisability.md) (Proofs P4–P5 in the log), $\Phi_{n_a, n_b}$ is injective and this algorithm is an exact left inverse on $\operatorname{im}(\Phi_{n_a, n_b})$: it accepts iff $(\sigma_a, \sigma_b) \in \operatorname{im}(\Phi_{n_a, n_b})$, and when it accepts, $\Phi_{n_a, n_b}(\Theta^{-1}(\psi_r)) = (\sigma_a, \sigma_b)$ uniquely.

**Complexity.** Every step — finding descents, tracing disjoint paths in $A_{aa}$ and $B_{bb}$ to evaluate $\tau_a$ and $\tau_b$, standardising via bucket/rank arrays over $\{0, \dots, N-1\}$, assembling $\psi_r$, and reading $[w]$ — takes $O(N)$ worst-case time and $O(N)$ space. (Note: the reference Python `std_perm` uses comparison sorting for readability, $O(N \log N)$, while bucket ranking gives $O(N)$ directly.)

## Construction 2: General $k$-letter gap-word bijection $G_x$ (single-block fibres)

Fix a letter $x \in \Sigma$ ($n_x \ge 1$). Order the free monoid $(\Sigma \setminus \{x\})^*$ by the strict total order
$$u \prec_x v \iff u x <_{\text{lex}} v x \quad \text{in } \Sigma^*.$$
Factoring any primitive necklace $[w]$ at its $n_x$ occurrences of $x$ yields a primitive cyclic sequence $G_x(w) = [u_0, \dots, u_{n_x - 1}]$ over $((\Sigma \setminus \{x\})^*, \prec_x)$ whose forward shift permutation equals $\sigma_x(w)$ (Theorem A, Proof P2).

**Inverse on the single-block fibre of $\sigma_x \in \mathcal{C}_{n_x}$:**
The fibre $\{[w] \in \mathrm{PrimNeck}(n) : \sigma_x(w) = \sigma_x\}$ is in bijection with chains $(g_0, \dots, g_{n_x - 1}) \in ((\Sigma \setminus \{x\})^*)^{n_x}$ of total Parikh vector $(n_j)_{j \neq x}$ satisfying
$$g_0 \preceq_x g_1 \preceq_x \dots \preceq_x g_{n_x - 1}, \qquad g_i \prec_x g_{i+1} \text{ for all } i \in \operatorname{Des}(\sigma_x),$$
with reconstruction $w = \prod_{t=0}^{n_x - 1} x \, g_{\sigma_x^t(0)}$.

- **Binary specialisation ($k = 2$):** For $x = a$, $(\{b\}^*, \prec_a) \cong (\mathbb{Z}_{\ge 0}, <)$, so subtracting the minimal step function $v_{\min}(i) = \#\{j \in \operatorname{Des}(\sigma_a) : j < i\}$ bijects the fibre with all integer partitions of $n_b - \operatorname{comaj}(\sigma_a)$ into at most $n_a$ parts (`binary_single_block_fibre_a`). Symmetrically, for $x = b$, $(\{a\}^*, \prec_b) \cong (\mathbb{Z}_{\ge 0}, >)$ bijects the fibre with partitions of $n_a - \operatorname{maj}(\sigma_b)$ into at most $n_b$ parts (`binary_single_block_fibre_b`).

## Construction 3: General $k$-letter exact solver via bigram matrices and external-entry partitions

For $k \ge 3$, every $\psi \in \mathcal{P}(n)$ realising $(\sigma_1, \dots, \sigma_k)$ determines an Eulerian, strongly connected $k \times k$ nonnegative integer bigram matrix $R = (r_{ij})$ ($r_{ij} = \#\{x \in B_i : \psi(x) \in B_j\}$) with $\sum_j r_{ij} = \sum_j r_{ji} = n_i$.
Each block $B_i$ splits into $k$ contiguous sub-blocks $B_{i,1} \sqcup \dots \sqcup B_{i,k}$ of lengths $r_{i,1}, \dots, r_{i,k}$:
1. **Stay-block monotonicity filter:** On the diagonal sub-block $B_{i, i}$, $\psi$ must agree with $\sigma_i$, so $B_{i, i}$ can contain no descent of $\sigma_i$ (and $r_{ii} < n_i$ for $k \ge 2$).
2. **External-entry partitioning:** Into each block $B_j$, the external entry set $E_j = B_j \setminus \sigma_j(B_{j, j})$ of size $n_j - r_{jj} = \sum_{i \neq j} r_{ij}$ is partitioned into $k - 1$ disjoint subsets $E_j = \bigsqcup_{i \neq j} I_{i \to j}$ with $|I_{i \to j}| = r_{ij}$.
3. **Unique completion given $(R, \{I_{i \to j}\})$:** Mapping each $B_{i, j}$ ($i \neq j$) strictly order-preservingly onto $I_{i \to j}$ and setting $\psi|_{B_{j, j}} = \sigma_j|_{B_{j, j}}$ yields a candidate $\psi \in S_N$ strictly increasing on every block $B_i$; it belongs to the fibre of $(\sigma_1, \dots, \sigma_k)$ iff $\psi$ is a single $N$-cycle whose first-return map on every $B_i$ equals $\sigma_i$.

Reference implementation: `general_bigram_partition_solve` in `local_cycles.py` (cross-validated exhaustively in `C9`). Worst-case runtime is exponential in $N$ for $k \ge 3$; whether a polynomial-time decision algorithm exists for $k \ge 3$ is **unknown**.

## Boundary and empty cases

- **Empty word ($N = 0$):** Outside the domain ($n_j \ge 1$).
- **Unary alphabet ($k = 1$):** For $n_1 = 1$, $w = c_1$ is the unique primitive word, $\psi = (0)$, $\sigma_1 = (0)$. For $n_1 \ge 2$, $c_1^{n_1}$ is not primitive, so $\mathrm{PrimNeck}(n_1) = \emptyset$ and no cycle in $\mathcal{C}_{n_1}$ is realisable.
- **Singleton blocks ($n_j = 1$):** $\mathcal{C}_1 = \{(0)\}$ has empty descent set; in Construction 1, the corresponding term in $r_{\text{lo}}$ defaults to $1$, and if $n_a = 1$ then $r = 1$ forces $A_{aa} = \emptyset$, $\tau_a = \mathrm{id}_1$, and realisability holds iff $\operatorname{Des}(\sigma_b) = \{0\}$ (i.e. $\sigma_b = (0, n_b - 1, \dots, 1)$, realised by $a b^{n_b}$).
- **Doubleton blocks ($n_j = 2$):** $|\mathcal{C}_2| = 1$ (unique cycle $(0\ 1)$), so adding a constraint on a block of size $1$ or $2$ imposes no extra local-cycle choice beyond the Parikh count.

## Transport and forgetting

- **Alphabet reversal.** Reversing the alphabet order $c_j \mapsto c_{k+1-j}$ reverses global ranks $i \mapsto N - 1 - i$ and intertwines $\Phi_{n_1, \dots, n_k}$ with $\Phi_{n_k, \dots, n_1}$ via $(\sigma_1, \dots, \sigma_k) \mapsto (\operatorname{rev}(\sigma_k), \dots, \operatorname{rev}(\sigma_1))$, where $\operatorname{rev}(\sigma)(u) = (m - 1) - \sigma(m - 1 - u)$ (Proposition 3, `C7`).
- **Word reversal.** $[w] \mapsto [w^R]$ does **not** descend to $\Phi$: on $(4, 4)$, `aaababbb` has $\sigma_a = [1, 2, 3, 0]$ ($\operatorname{comaj} = 1$), while its reversal `aaabbbab` has $\sigma_a = [1, 3, 0, 2]$ ($\operatorname{comaj} = 2$) (`C7`).
- **What $\Phi_n$ preserves and forgets.**
  - For $k = 2$, $\Phi_{n_a, n_b}$ **forgets nothing**: it is injective, and Construction 1 recovers $[w]$ in $O(N)$ time.
  - For $k \ge 3$, $\Phi_n$ **forgets the interleaving partitions** $E_j = \bigsqcup_{i \neq j} I_{i \to j}$ (and sometimes even the bigram matrix $R$): fibres grow rapidly (e.g. size $2$ at $(1,1,1)$, $14$ at $(2,2,2)$, up to $30$ at $(3,3,3)$, up to $55$ at $(4,4,4)$).
  - Deleting letters from a $k$-letter word does **not** transport local cycles: the binary $(3, 3)$ obstruction $((0\ 2\ 1), (0\ 1\ 2))$ becomes realisable in $(3, 3, 1)$ via `aabbcab` (`C8`).
