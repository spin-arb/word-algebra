```toml
id = "ebwt-multi-necklace-first-return"
kind = "law"
notation = "A = {a_0 < ... < a_{k-1}}; Parikh vector n = (n_0,...,n_{k-1}) with sum N; blocks B_c = [C_c, C_c + n_c); G(n) = block-increasing permutations in S_N (FL-maps / eBWT multisets of primitive necklaces); Phi_n : G(n) -> S_{n_0} x ... x S_{n_{k-1}} (local first-return projection); c(sigma) = global cycle count; Des(pi) = {i : pi(i) > pi(i+1)}"
standing = "independently-proved"
statement = "In the full Gessel-Reutenauer / extended BWT (eBWT) setting: (1) every cycle of sigma in G(n) spells a primitive necklace and every cycle of length >= 2 meets >= 2 blocks; (2) for k=2, Phi_{n_0,n_1} is injective everywhere except on the single identity pair (id_{n_0}, id_{n_1}) whose fibre has size min(n_0,n_1)+1 with distinct global cycle counts, giving exact image cardinality comb(n_0+n_1, n_0) - min(n_0,n_1) and strict injectivity at every fixed global cycle count c >= 1 (in particular on primitive binary necklaces); (3) for all k >= 1 and all single-cycle local tuples, multi-necklace eBWT realisability coincides with single-necklace realisability; (4) for arbitrary local cycle types at k >= 3, global cycle-count spectra inside a fibre can be non-contiguous (minimal witness {3, 5} at (4,4,1)) and fixed-point-free varying-c ternary fibres require N >= 12 (unique witness at (4,4,4))."
hypotheses = ["A finite totally ordered alphabet of size k >= 1", "Parikh vector n in Z_{>= 0}^k with N = sum_c n_c (empty and singleton boundary cases stated explicitly)"]
sources = [
  "I. M. Gessel and C. Reutenauer, Counting permutations with given cycle structure and descent set, J. Combin. Theory Ser. A 64(2) (1993), 189-215 (bijection between multisets of primitive necklaces and permutations with descent set contained in block boundaries)",
  "M. Burrows and D. J. Wheeler, A block-sorting lossless data compression algorithm, Digital Systems Research Center Tech. Rep. 124 (1994)",
  "M. Crochemore, J. Desarmenien, and D. Perrin, A note on the Burrows-Wheeler transformation, arXiv:cs/0502073 (2005)",
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino, An extension of the Burrows-Wheeler Transform, Theor. Comput. Sci. 387(3) (2007), 298-312 (surjective eBWT on multisets of primitive necklaces)",
  "P. M. Higgins, Burrows-Wheeler transformations and de Bruijn words, Theor. Comput. Sci. 457 (2012), 128-136 (eBWT as union of partial order-preserving maps)"
]
dependencies = ["library/constructions/ebwt-swap-surgery.md"]
evidence = [
  "research/transformations-and-realisations/ebwt-multi-necklace-first-return/log.md",
  "research/transformations-and-realisations/ebwt-multi-necklace-first-return/ebwt_first_return.py",
  "research/transformations-and-realisations/ebwt-multi-necklace-first-return/verify_all.py",
  "research/transformations-and-realisations/ebwt-multi-necklace-first-return/verification-output.txt"
]
```

# Multi-Necklace (eBWT) Local First-Return Realisability and Fibre Laws

## Setup and conventions

Let $A = \{a_0 < a_1 < \dots < a_{k-1}\}$ be a finite ordered alphabet ($k \ge 1$) and $\mathbf{n} = (n_0, \dots, n_{k-1}) \in \mathbb{Z}_{\ge 0}^k$ a Parikh vector of total length $N = \sum_{c=0}^{k-1} n_c$. Partition $[N] := \{0, 1, \dots, N-1\}$ into contiguous **first-letter blocks**
$$B_c := \{C_c, C_c + 1, \dots, C_c + n_c - 1\}, \qquad C_c := \sum_{j < c} n_j.$$
Write $F : [N] \to \{0, \dots, k-1\}$ for the block index ($F(x) = c \iff x \in B_c$).

Let $\mathcal{G}(\mathbf{n}) \subseteq S_N$ be the set of permutations $\sigma \in S_N$ strictly increasing on every block $B_c$:
$$\sigma(i) < \sigma(i+1) \quad \text{whenever } i, i+1 \in B_c.$$
Equivalently, $\mathrm{Des}(\sigma) \subseteq \{C_1 - 1, \dots, C_{k-1} - 1\}$. Setting $L[j] := F(\sigma^{-1}(j))$ gives a canonical bijection $\mathcal{G}(\mathbf{n}) \leftrightarrow A^{\mathbf{n}}$ (with $|\mathcal{G}(\mathbf{n})| = \binom{N}{n_0, \dots, n_{k-1}}$) whose inverse sends a word $L \in A^{\mathbf{n}}$ to the FL-map $\sigma = \mathrm{LF}_L^{-1}$ (inverse of the standard permutation of $L$). Under the Gessel–Reutenauer (1993) and extended Burrows–Wheeler Transform (eBWT; Mantaci–Restivo–Rosone–Sciortino 2007) bijection, $\mathcal{G}(\mathbf{n})$ is in canonical bijection with finite multisets of primitive necklaces over $A$ of total Parikh vector $\mathbf{n}$, where each cycle of $\sigma$ spells one primitive necklace via $x \mapsto F(x), F(\sigma(x)), \dots$.

The **local first-return projection** is
$$\Phi_{\mathbf{n}} : \mathcal{G}(\mathbf{n}) \to S_{n_0} \times \dots \times S_{n_{k-1}}, \qquad \Phi_{\mathbf{n}}(\sigma) = (\pi_0, \dots, \pi_{k-1}),$$
where for each non-empty block $B_c$ and local rank $r \in [n_c]$,
$$\pi_c(r) := \sigma^{t_c(C_c + r)}(C_c + r) - C_c, \qquad t_c(x) := \min\{t \ge 1 : \sigma^t(x) \in B_c\}.$$
(For $n_c = 0$, $S_0$ has the unique empty permutation $\emptyset$. For $N = 0$, $\mathcal{G}(\mathbf{0}) = \{\emptyset\}$.) Let $\mathcal{C}_m \subseteq S_m$ denote the set of single $m$-cycles ($\mathcal{C}_0 = \{\emptyset\}, \mathcal{C}_1 = \{\mathrm{id}_1\}$), $c(\tau)$ the number of disjoint cycles of a permutation $\tau$, and $\mathrm{fix}(\tau)$ its number of fixed points.

---

## Summary of laws and standing

| Law | Statement | Standing | Proof / Evidence |
|---|---|---|---|
| **L1** | Primitivity, cycle-partition transport, and fixed-point-free ternary relation $c(\sigma) = \frac{c(\pi_0)+c(\pi_1)+c(\pi_2)-t(\sigma)}{2}$ | independently-proved | Proofs below; checked exhaustively on all binary words ($N \le 14$) and ternary words ($N \le 9$, plus $(4,4,4)$). |
| **L2** | Binary fixed-point prefix/suffix rigidity on $B_0$ and $B_1$ | independently-proved | Proof below; checked exhaustively on all $32{,}767$ binary words ($N \le 14$). |
| **L3** | Binary almost-global injectivity, exact image cardinality $\binom{n_0+n_1}{n_0} - \min(n_0, n_1)$, and cycle-stratified strict injectivity | independently-proved | Direct 7-step proof below; checked exhaustively on all $32{,}767$ binary words ($N \le 14$). |
| **L4** | Universal multi-to-single-necklace realisability equivalence for single-cycle tuples (all $k \ge 1$), exact multi-cycle occupancy threshold, and disjoint-alphabet super-additivity | independently-proved | Constructive proof via `library/constructions/ebwt-swap-surgery.md` (C3–C4); checked across $k \in \{2,3,4\}$. |
| **L5** | Gapped cycle-count spectra exist at $k = 3$: exact spectrum $\{3, 5\}$ at $(4,4,1)$ and $(1,4,4)$; minimal fixed-point-free varying-$c$ ternary fibre is at $N = 12$, $(4,4,4)$ | independently-proved | Complete analytic case proof for $(4,4,1)$ and exact $N \ge 12$ proof from L1; witnessed exhaustively in `verify_all.py`. |

---

## L1. Primitivity and cycle-partition rigidity

**Proposition L1.** Let $\sigma \in \mathcal{G}(\mathbf{n})$ with $\Phi_{\mathbf{n}}(\sigma) = (\pi_0, \dots, \pi_{k-1})$.
1. *(Primitivity of every cycle.)* For every cycle $C$ of $\sigma$, its cyclic first-letter word $w(C) = (F(x), F(\sigma(x)), \dots, F(\sigma^{|C|-1}(x)))$ is primitive.
2. *(Support rigidity.)* Every cycle $C$ of $\sigma$ of length $|C| \ge 2$ intersects at least two blocks: $|A(C)| \ge 2$, where $A(C) := \{F(x) : x \in C\}$. Every $1$-cycle $\{x\}$ of $\sigma$ lies in some $B_c$ and gives a fixed point $x - C_c$ of $\pi_c$.
3. *(Cycle-partition transport.)* For every cycle $C$ of $\sigma$ and every block $B_c$ with $C \cap B_c \ne \emptyset$, the set $C \cap B_c$ is a single cycle of $\pi_c^{\mathrm{glob}}$. Hence $\max_c c(\pi_c) \le c(\sigma) \le \sum_c c(\pi_c)$.
4. *(Binary cycle-count identity.)* For $k = 2$, let $f_c(\sigma)$ be the number of $1$-cycles of $\sigma$ in $B_c$ and $m(\sigma)$ the number of cycles of $\sigma$ of length $\ge 2$. Then $f_c(\sigma) \le \mathrm{fix}(\pi_c)$,
   $$c(\pi_0) - f_0(\sigma) = m(\sigma) = c(\pi_1) - f_1(\sigma), \qquad c(\sigma) = c(\pi_0) + c(\pi_1) - m(\sigma).$$
5. *(Fixed-point-free ternary identity.)* For $k = 3$, if $\mathrm{fix}(\pi_c) = 0$ for all $c \in \{0, 1, 2\}$, let $t(\sigma)$ be the number of cycles of $\sigma$ visiting all three blocks ($A(C) = \{0, 1, 2\}$). Then
   $$c(\sigma) = \frac{c(\pi_0) + c(\pi_1) + c(\pi_2) - t(\sigma)}{2}.$$
   In particular, changing $c(\sigma)$ within a fixed-point-free ternary fibre requires changing $t(\sigma)$ by a multiple of $2$, hence requires $c(\pi_c) \ge 2$ and $n_c \ge 4$ for every $c \in \{0, 1, 2\}$, so $N \ge 12$.

**Proof.**
1. Suppose $w(C) = u^d$ for a primitive word $u$ of length $\ell = |C|/d$ with $d \ge 1$. For any $x \in C$, the $d$ elements $S := \{x, \sigma^\ell(x), \dots, \sigma^{(d-1)\ell}(x)\} \subseteq C$ all share the exact same letter sequence $u = (u_0, \dots, u_{\ell-1})$ for the next $\ell$ steps of $\sigma$. Since $\sigma$ is strictly increasing on each block $B_{u_j}$, the composition $\sigma^\ell$ is strictly increasing on $S$ and maps $S$ bijectively onto $S$. The only strictly increasing bijection of a finite totally ordered set to itself is the identity; hence $\sigma^\ell(x) = x$, forcing $|C| \mid \ell$ and thus $d = 1$.
2. If $A(C) = \{c\}$, then $w(C) = a_c^{|C|}$, which by (1) is primitive only when $|C| = 1$. For a $1$-cycle $\{x\} \subseteq B_c$, $\sigma(x) = x \in B_c$, so $t_c(x) = 1$ and $\pi_c(x - C_c) = x - C_c$.
3. Following $\sigma$ around $C$ visits the elements of $C \cap B_c$ in a single cyclic order, which is by definition one cycle of $\pi_c^{\mathrm{glob}}$. Each global cycle meets at least one block and at most one local cycle per block, yielding $\max_c c(\pi_c) \le c(\sigma) \le \sum_c c(\pi_c)$.
4. For $k = 2$, by (2) every cycle of length $\ge 2$ meets both $B_0$ and $B_1$, contributing $1$ cycle to $\pi_0$ and $1$ to $\pi_1$. Each $1$-cycle in $B_c$ contributes $1$ fixed point to $\pi_c$ (hence $f_c(\sigma) \le \mathrm{fix}(\pi_c)$) and $0$ to the other block. Thus $c(\pi_0) = f_0(\sigma) + m(\sigma)$, $c(\pi_1) = f_1(\sigma) + m(\sigma)$, and $c(\sigma) = f_0(\sigma) + f_1(\sigma) + m(\sigma) = c(\pi_0) + c(\pi_1) - m(\sigma)$.
5. When $k = 3$ and $\mathrm{fix}(\pi_c) = 0$ for all $c$, by (2) $\sigma$ has no $1$-cycles, so every global cycle has support size $2$ or $3$. Letting $a_{ij}$ be the number of cycles with support $\{i, j\}$, we have $c(\pi_0) = a_{01} + a_{02} + t$, $c(\pi_1) = a_{01} + a_{12} + t$, and $c(\pi_2) = a_{02} + a_{12} + t$. Summing gives $c(\pi_0) + c(\pi_1) + c(\pi_2) = 2(a_{01} + a_{02} + a_{12}) + 3t = 2c(\sigma) + t$, proving the formula. If $\sigma_1, \sigma_2$ lie in the same fibre with $c(\sigma_1) < c(\sigma_2)$, then $t(\sigma_1) \ge t(\sigma_2) + 2 \ge 2$; since each full-support cycle contributes a local cycle of length $\ge 2$ to every block (as $\mathrm{fix}(\pi_c) = 0$), each block has $c(\pi_c) \ge t(\sigma_1) \ge 2$ and $n_c \ge 4$, giving $N \ge 12$. $\square$

---

## L2. Binary fixed-point prefix/suffix rigidity

**Lemma L2.** For any $\sigma \in \mathcal{G}(n_0, n_1)$:
1. The fixed points of $\sigma$ in $B_0$ form a prefix $\{0, 1, \dots, f_0 - 1\}$, and $\sigma(i) > i$ for all $i \in \{f_0, \dots, n_0 - 1\}$.
2. The fixed points of $\sigma$ in $B_1$ form a suffix $\{N - f_1, \dots, N - 1\}$, and $\sigma(j) < j$ for all $j \in \{n_0, \dots, N - f_1 - 1\}$.

**Proof.**
1. If $\sigma(x) = x$ for $x \in B_0$, strict monotonicity on $B_0$ forces $\sigma(i) < \sigma(x) = x$ for all $0 \le i < x$, so $\sigma$ maps $\{0, \dots, x-1\}$ strictly increasingly into itself, forcing $\sigma(i) = i$ for all $0 \le i \le x$. Thus the fixed points in $B_0$ form a prefix $[0, f_0)$. If $f_0 < n_0$, then $\sigma(f_0) \notin [0, f_0)$ (already covered by $\sigma([0, f_0))$) and $\sigma(f_0) \ne f_0$, so $\sigma(f_0) \ge f_0 + 1$. By induction using $\sigma(i+1) \ge \sigma(i) + 1$, $\sigma(i) > i$ for all $f_0 \le i < n_0$.
2. Symmetrically, if $\sigma(y) = y$ for $y \in B_1$, strict monotonicity maps $\{y+1, \dots, N-1\}$ strictly increasingly into itself, forcing $\sigma(j) = j$ for all $j \ge y$; downward induction from $N - f_1 - 1$ gives $\sigma(j) < j$ for all $n_0 \le j < N - f_1$. $\square$

---

## L3. Binary almost-global injectivity, exact image count, and cycle-stratified strict injectivity

**Theorem L3.** Let $n_0, n_1 \ge 0$ and $N = n_0 + n_1$.
1. *(Almost-global injectivity.)* If $\sigma_1, \sigma_2 \in \mathcal{G}(n_0, n_1)$ satisfy $\Phi_{n_0, n_1}(\sigma_1) = \Phi_{n_0, n_1}(\sigma_2) = (\pi_0, \pi_1)$ and $\sigma_1 \ne \sigma_2$, then $(\pi_0, \pi_1) = (\mathrm{id}_{n_0}, \mathrm{id}_{n_1})$.
2. *(Exact identity fibre.)* For all $n_0, n_1 \ge 0$,
   $$\Phi_{n_0, n_1}^{-1}(\mathrm{id}_{n_0}, \mathrm{id}_{n_1}) = \{\sigma^{(s)} : 0 \le s \le \min(n_0, n_1)\},$$
   where $\sigma^{(s)}$ fixes $[0, n_0 - s)$ and $[n_0 + s, N)$ and swaps $(n_0 - s + t) \leftrightarrow (n_0 + t)$ for $0 \le t < s$. Its necklace multiset is $\{a_0^{n_0 - s}, (a_0 a_1)^s, a_1^{n_1 - s}\}$ (multiplicities $n_0 - s$, $s$, $n_1 - s$ of the primitive necklaces $[a_0]$, $[a_0 a_1]$, $[a_1]$), with global cycle count $c(\sigma^{(s)}) = N - s$.
3. *(Exact image cardinality.)*
   $$|\mathrm{Im}(\Phi_{n_0, n_1})| = \binom{n_0 + n_1}{n_0} - \min(n_0, n_1).$$
4. *(Cycle-stratified strict injectivity.)* For every fixed global cycle count $c \in \{1, \dots, N\}$, the restriction of $\Phi_{n_0, n_1}$ to $\mathcal{G}_c(n_0, n_1) := \{\sigma \in \mathcal{G}(n_0, n_1) : c(\sigma) = c\}$ is **strictly injective** (no exceptions). In particular ($c = 1$), every primitive binary necklace of Parikh vector $(n_0, n_1)$ is uniquely determined by its local first-return pair $(\pi_0, \pi_1)$, and the number of binary primitive-necklace-realisable single-cycle pairs equals the exact primitive necklace count $\frac{1}{N} \sum_{d \mid \gcd(n_0, n_1)} \mu(d) \binom{N/d}{n_0/d}$ (for $N \ge 1$).

**Proof.**
For any $\sigma \in \mathcal{G}(n_0, n_1)$, let $s(\sigma) := |\{i \in B_0 : \sigma(i) \in B_1\}| \in [0, \min(n_0, n_1)]$ be its crossing (run) count and $r(\sigma) := n_0 - s(\sigma)$. Because $\sigma$ is strictly increasing on $B_0$ and $B_1$, the preimages split into contiguous prefix/suffix pairs:
- $P_0(\sigma) = [0, r) \xrightarrow{\sigma} B_0$ and $S_0(\sigma) = [r, n_0) \xrightarrow{\sigma} B_1$,
- $P_1(\sigma) = [n_0, n_0 + s) \xrightarrow{\sigma} B_0$ and $S_1(\sigma) = [n_0 + s, N) \xrightarrow{\sigma} B_1$.

On $P_0(\sigma)$, $\sigma(i) = \pi_0(i)$; on $S_1(\sigma)$, $\sigma(n_0 + j) = n_0 + \pi_1(j)$. Because $\sigma$ is strictly increasing on $P_1(\sigma)$ onto $B_0 \setminus \sigma(P_0(\sigma))$ and on $S_0(\sigma)$ onto $B_1 \setminus \sigma(S_1(\sigma))$, the pair $(\pi_0, \pi_1)$ together with $s(\sigma)$ uniquely determines $\sigma$ (see also `library/constructions/ebwt-swap-surgery.md`, C1).

1. Suppose $\sigma_1 \ne \sigma_2$ both realise $(\pi_0, \pi_1)$. Then $s_1 := s(\sigma_1) \ne s(\sigma_2) =: s_2$; without loss of generality $0 \le s_1 < s_2 \le \min(n_0, n_1)$ (so $n_0, n_1 \ge 1$ and $s_2 \ge 1$). Set $r_1 := n_0 - s_1 > n_0 - s_2 =: r_2 \ge 0$, and let $L_1, L_2 \in \{0, 1\}^N$ be the BWT words of $\sigma_1, \sigma_2$.
   - The positions of $0$ in $L_m[0..n_0-1]$ are $A_m := \{\pi_0(0) < \dots < \pi_0(r_m - 1)\}$ ($m = 1, 2$), so $A_2 \subsetneq A_1$.
   - The local positions of $1$ in $L_m[n_0..N-1]$ are $D_m := \{\pi_1(s_m) < \dots < \pi_1(n_1 - 1)\}$ ($m = 1, 2$), so $D_2 \subsetneq D_1$.
   - **Claim A:** $L_2[n_0] = 0$. Indeed, either $0 \notin D_1$ (hence $0 \notin D_2$), or $0 \in D_1$ in which case $0 = \min D_1 = \pi_1(s_1)$ (by strict monotonicity of $\pi_1$ on $[s_1, n_1)$), and since $s_1 < s_2$ we have $0 = \pi_1(s_1) \notin D_2$. In both cases $0 \notin D_2$, so $L_2[n_0] = 0$.
   - Because $r_2 < r_1 \le n_0$, $r_2$ is the minimum element of $S_0(\sigma_2)$. Since $\sigma_2|_{S_0(\sigma_2)}$ maps strictly increasingly onto the $0$-positions of $L_2[n_0..N-1]$ and $L_2[n_0] = 0$, we obtain $\sigma_2(r_2) = n_0$.
   - Because $s_2 \ge 1$, $n_0 \in P_1(\sigma_2)$ is the minimum element of $P_1(\sigma_2)$, so $\sigma_2(n_0) = \min(B_0 \setminus A_2) \in B_0$. Hence the first return of $r_2$ to $B_0$ under $\sigma_2$ is
     $$\pi_0(r_2) = \sigma_2(\sigma_2(r_2)) = \min(B_0 \setminus A_2).$$
     On the other hand, since $r_2 \in P_0(\sigma_1)$ and $\pi_0$ is strictly increasing on $[0, r_1)$, every element of $A_2 = \{\pi_0(0), \dots, \pi_0(r_2 - 1)\}$ is strictly less than $\pi_0(r_2)$, whereas every element of $B_0 \setminus A_2$ is $\ge \pi_0(r_2)$. Therefore $A_2 = \{0, 1, \dots, \pi_0(r_2) - 1\}$. Comparing cardinalities ($|A_2| = r_2$) yields $\pi_0(r_2) = r_2$ and $A_2 = \{0, 1, \dots, r_2 - 1\}$ (also valid when $r_2 = 0$, where $A_2 = \emptyset$).
   - **Claim B:** $L_2[n_0 - 1] = 1$. Either $n_0 - 1 \notin A_1$ (hence $\notin A_2$), or $n_0 - 1 = \max A_1 = \pi_0(r_1 - 1) \notin A_2$ since $r_2 \le r_1 - 1$. In both cases $n_0 - 1 \notin A_2$, so $L_2[n_0 - 1] = 1$.
   - Because $s_2 \ge 1$, $n_0 + s_2 - 1$ is the maximum element of $P_1(\sigma_2)$, so $\sigma_2(n_0 + s_2 - 1) = n_0 - 1 = \max S_0(\sigma_2)$, and $\sigma_2(n_0 - 1) = n_0 + \max([n_1] \setminus D_2) \in B_1$. Hence the first return of $s_2 - 1$ to $B_1$ under $\sigma_2$ is
     $$\pi_1(s_2 - 1) = \max([n_1] \setminus D_2).$$
     Since $s_2 - 1 \ge s_1$, $\pi_1$ is strictly increasing on $[s_2 - 1, n_1)$, so every element of $D_2 = \{\pi_1(s_2), \dots, \pi_1(n_1 - 1)\}$ is strictly greater than $\pi_1(s_2 - 1)$ while every element of $[n_1] \setminus D_2$ is $\le \pi_1(s_2 - 1)$. Therefore $D_2 = \{\pi_1(s_2 - 1) + 1, \dots, n_1 - 1\}$; comparing cardinalities ($|D_2| = n_1 - s_2$) gives $\pi_1(s_2 - 1) = s_2 - 1$ and $D_2 = \{s_2, s_2 + 1, \dots, n_1 - 1\}$ (also valid when $s_2 = n_1$, where $D_2 = \emptyset$).
   - **Conclusion:** Knowing $A_2 = [0, r_2)$ and $D_2 = [s_2, n_1)$ determines $\sigma_2$ completely: $\sigma_2(i) = i$ on $[0, r_2)$, $\sigma_2(r_2 + t) = n_0 + t$ and $\sigma_2(n_0 + t) = r_2 + t$ for $0 \le t < s_2$, and $\sigma_2(n_0 + j) = n_0 + j$ on $[s_2, n_1)$. Thus $\sigma_2^2 = \mathrm{id}_N$ and $\Phi_{n_0, n_1}(\sigma_2) = (\mathrm{id}_{n_0}, \mathrm{id}_{n_1})$.
2. Direct check shows every $\sigma^{(s)}$ ($0 \le s \le \min(n_0, n_1)$) lies in $\mathcal{G}(n_0, n_1)$ and satisfies $\Phi_{n_0, n_1}(\sigma^{(s)}) = (\mathrm{id}_{n_0}, \mathrm{id}_{n_1})$ with $c(\sigma^{(s)}) = (n_0 - s) + s + (n_1 - s) = N - s$; uniqueness per $s$ shows there are no other elements in the fibre.
3. Since $|\mathcal{G}(n_0, n_1)| = \binom{N}{n_0}$, all fibres outside $(\mathrm{id}_{n_0}, \mathrm{id}_{n_1})$ have size $1$, and the identity fibre has size $\min(n_0, n_1) + 1$, the image size is $\binom{N}{n_0} - \min(n_0, n_1)$ (valid also when $n_0 = 0$ or $n_1 = 0$, giving $1 - 0 = 1$).
4. Within the unique non-singleton fibre $\Phi_{n_0, n_1}^{-1}(\mathrm{id}_{n_0}, \mathrm{id}_{n_1})$, the global cycle counts $c(\sigma^{(s)}) = N - s$ are pairwise distinct across $s \in [0, \min(n_0, n_1)]$. Thus for every fixed $c$, at most one element of $\mathcal{G}_c(n_0, n_1)$ maps to $(\mathrm{id}_{n_0}, \mathrm{id}_{n_1})$, and by (1) at most one maps to any other pair. $\square$

---

## L4. Universal multi-to-single-necklace equivalence for single-cycle tuples

**Theorem L4.** Let $k \ge 1$, $\mathbf{n} = (n_0, \dots, n_{k-1}) \in \mathbb{Z}_{\ge 1}^k$, and $(\pi_0, \dots, \pi_{k-1}) \in \mathcal{C}_{n_0} \times \dots \times \mathcal{C}_{n_{k-1}}$ (every local first-return map is a single cycle).
1. *(Universal realisability equivalence.)* There exists $\sigma \in \mathcal{G}(\mathbf{n})$ (arbitrary $c(\sigma) \ge 1$, i.e. a multiset of primitive necklaces) with $\Phi_{\mathbf{n}}(\sigma) = (\pi_0, \dots, \pi_{k-1})$ **if and only if** there exists a single-cycle $\sigma^* \in \mathcal{G}_1(\mathbf{n})$ (one primitive necklace) with $\Phi_{\mathbf{n}}(\sigma^*) = (\pi_0, \dots, \pi_{k-1})$.
2. *(Exact multi-cycle occupancy threshold.)*
   - If $k \in \{2, 3\}$ and $n_c \ge 2$ for every $c$, then **every** $\sigma \in \Phi_{\mathbf{n}}^{-1}(\pi_0, \dots, \pi_{k-1})$ automatically has $c(\sigma) = 1$ (no multi-necklace realisations exist in the fibre).
   - If $k \ge 4$ (with all $n_c \ge 2$) or if $k \ge 2$ and $n_c = 1$ for some $c$, multi-necklace realisations ($c(\sigma) \ge 2$) exist inside $\Phi_{\mathbf{n}}^{-1}(\pi_0, \dots, \pi_{k-1})$ precisely when $\{0, \dots, k-1\}$ admits a non-trivial partition $A_1 \sqcup \dots \sqcup A_m$ ($m \ge 2$) such that each sub-tuple $(\pi_c)_{c \in A_r}$ is realisable on $A_r$ (requiring $|A_r| \ge 2$ whenever all $n_c \ge 2$ in $A_r$). Every such multi-necklace realisation is constructively merged into a single primitive necklace in the same fibre by $m - 1$ fibre-preserving block-boundary BWT swaps.
3. *(Disjoint-alphabet realisability super-additivity.)* Let $\{0, \dots, k-1\} = A_1 \sqcup \dots \sqcup A_m$ be any partition into non-empty subsets (not necessarily contiguous in alphabet order). If for each $r \in \{1, \dots, m\}$ the sub-tuple $(\pi_c)_{c \in A_r}$ is realisable by a primitive necklace on $A_r$ (preserving the induced alphabet order on $A_r$), then $(\pi_0, \dots, \pi_{k-1})$ is realisable by a single primitive necklace on $A$.

**Proof.**
1. The "if" direction is immediate. Conversely, suppose $\sigma \in \mathcal{G}(\mathbf{n})$ satisfies $\Phi_{\mathbf{n}}(\sigma) = (\pi_0, \dots, \pi_{k-1})$ with $m = c(\sigma) \ge 2$. Because each $\pi_c$ is a single cycle, every block $B_c$ is contained entirely in a single cycle of $\sigma$. Hence the cycles $C_1, \dots, C_m$ of $\sigma$ have pairwise disjoint letter supports $A(C_1) \sqcup \dots \sqcup A(C_m) = \{0, \dots, k-1\}$. Since $m \ge 2$ and $C_1, \dots, C_m$ partition $[N]$ into unions of complete blocks, there exists an adjacent pair $(j, j+1)$ (necessarily a block boundary) with $j \in C_p$ and $j+1 \in C_q$ for $p \ne q$. Because $A(C_p) \cap A(C_q) = \emptyset$, the BWT letters $L[j] \in A(C_p)$ and $L[j+1] \in A(C_q)$ are distinct, so $\sigma' := (j\ j+1) \circ \sigma \in \mathcal{G}(\mathbf{n})$ is a valid elementary BWT swap. It merges $C_p$ and $C_q$ ($c(\sigma') = m - 1$), and by the Fibre-Preserving Swap Theorem (`library/constructions/ebwt-swap-surgery.md`, C3), $\Phi_{\mathbf{n}}(\sigma') = \Phi_{\mathbf{n}}(\sigma)$ because $A(C_p) \cap A(C_q) = \emptyset$. Repeating $m - 1$ times yields $\sigma^* \in \mathcal{G}_1(\mathbf{n})$ with $\Phi_{\mathbf{n}}(\sigma^*) = (\pi_0, \dots, \pi_{k-1})$.
2. If $k \in \{2, 3\}$ and all $n_c \ge 2$, any partition of $\{0, \dots, k-1\}$ into $m \ge 2$ non-empty parts contains a singleton part $\{c\}$; a cycle supported solely on $B_c$ would force $\sigma|_{B_c} = \mathrm{id}_{B_c}$ by L1(2), contradicting that $\pi_c$ is a single $n_c$-cycle for $n_c \ge 2$. When a valid partition $A_1 \sqcup \dots \sqcup A_m$ with realisable sub-tuples exists, the disjoint union construction in (3) produces an $m$-cycle realisation in the fibre.
3. For each $r$, let $\sigma_r \in \mathcal{G}((n_c)_{c \in A_r})$ realise $(\pi_c)_{c \in A_r}$. Define $\sigma \in S_N$ by transporting each $\sigma_r$ via the unique order-preserving bijection from $[\sum_{c \in A_r} n_c]$ onto $\bigcup_{c \in A_r} B_c \subseteq [N]$. Because this embedding is strictly order-preserving on every block $B_c$ ($c \in A_r$), $\sigma$ is strictly increasing on every $B_c$, so $\sigma \in \mathcal{G}(\mathbf{n})$; its cycles are the images of the cycles of $\sigma_r$, giving $\Phi_{\mathbf{n}}(\sigma) = (\pi_0, \dots, \pi_{k-1})$. Applying (1) merges $\sigma$ into a single primitive necklace $\sigma^* \in \mathcal{G}_1(\mathbf{n})$ in the same fibre. $\square$

*Boundary remark ($n_c = 0$):* Empty blocks contribute no elements to $[N]$ and can be deleted before applying L4.

---

## L5. Non-contiguous cycle-count spectra and fixed-point-free varying-$c$ threshold

For arbitrary local cycle types at $k \ge 3$, the global cycle-count spectrum $\mathrm{Spec}_{\mathbf{n}}(\pi) := \{c(\sigma) : \sigma \in \Phi_{\mathbf{n}}^{-1}(\pi)\}$ need not be an interval of integers.

**Proposition L5a (Gapped cycle-count spectrum at $N = 9$).**
For $\mathbf{n} = (4, 4, 1)$ over $\{a < b < c\}$ and $\pi = ((0)(1)(2\,3),\; (0)(1)(2\,3),\; (0))$ (in one-line notation $((0,1,3,2), (0,1,3,2), (0))$):
$$\mathrm{Spec}_{(4,4,1)}(\pi) = \{3, 5\}.$$
Specifically:
- $c = 3$ is realised by $3$ multisets: $\{[ab], [ab], [ababc]\}$, $\{[ab], [ab], [abacb]\}$, $\{[ab], [ab], [abbac]\}$.
- $c = 5$ is realised by $2$ multisets: $\{[a], [a], [aab], [b], [bbc]\}$ and $\{[a], [a], [aabbc], [b], [b]\}$.
- $c = 4$ is **impossible** (and no $c \notin \{3, 5\}$ exists).
- By order reversal ($a \leftrightarrow c$ with reversed local ranks), $\mathbf{n} = (1, 4, 4)$ with $\pi^{\mathrm{rev}} = ((0), (0\,1)(2)(3), (0\,1)(2)(3))$ also has exact spectrum $\{3, 5\}$. Moreover, the binary pair $((0)(1)(2\,3), (0)(1)(2\,3))$ is unrealisable in $\mathcal{G}(4, 4)$, so the single auxiliary letter $c$ catalyses both $c = 3$ and $c = 5$ multi-necklace realisations while leaving a gap at $c = 4$.

**Proof.**
By L1(3), $c(\sigma) \ge \max(3, 3, 1) = 3$. Since $\pi_a$ and $\pi_b$ each contain a $2$-cycle, at least one cycle of $\sigma$ meets $B_a$ with length $\ge 2$ and at least one meets $B_b$ with length $\ge 2$; with $7$ local cycles in total and no $1$-letter cycle able to carry a $2$-cycle, any decomposition has at most $5$ global cycles (attained by the two explicit $c=5$ witnesses above, and $c=3$ by the three explicit witnesses above).

Suppose for contradiction that $\sigma \in \mathcal{G}(4, 4, 1)$ realises $\pi$ with $c(\sigma) = 4$. Let $s_1, s_2, s_3$ be the numbers of global cycles of support sizes $1, 2, 3$. Then $s_1 + s_2 + s_3 = 4$ and $s_1 + 2s_2 + 3s_3 = 7$, so $s_2 + 2s_3 = 3$. Since $s_3 \le c(\pi_c) = 1$, there are exactly two cases:
- **Case 1: $(s_1, s_2, s_3) = (2, 1, 1)$.** The $3$-letter cycle uses $(0)_c$, so the two $1$-letter cycles come from $\{[a], [b]\}$. Neither $\{[a], [a]\}$ nor $\{[b], [b]\}$ is possible, because the remaining $2$ global cycles cannot cover $3$ local cycles of the opposite block. Hence the $1$-letter cycles are $\{[a], [b]\}$, leaving one $1$-cycle and one $2$-cycle in each of $B_a, B_b$ plus $(0)_c$ for one $\{a, b\}$-cycle and one $\{a, b, c\}$-cycle:
  - *Subcase 1a:* $\{[a], [b], [ab], [w]\}$ with $w$ of Parikh vector $(2, 2, 1)$. To place the two fixed points of $\pi_a$ at ranks $0, 1$ in $B_a$, both $a$-rotations of $w$ must exceed $(ab)^\omega$, forbidding factor $aa$ in $w$. To place the two fixed points of $\pi_b$ at ranks $0, 1$ in $B_b$, both $b$-rotations of $w$ must exceed $b^\omega$, forbidding factor $ba$ in $w$. Since $w$ has two $a$'s and only one $c$, by pigeonhole at least one $a$ is preceded by $a$ or $b$, contradiction.
  - *Subcase 1b:* $\{[a], [b], [aab], [w]\}$ with $w$ of Parikh vector $(1, 2, 1)$. The unique $a$-rotation of $w$ starts $ab\dots$ or $ac\dots$ and is strictly greater than both $a$-rotations $aab, aba$ of $[aab]$ (since $w$ contains $c > b$), placing its fixed point at rank $3$ in $B_a$, contradicting $\pi_a = (0)(1)(2\,3)$.
  - *Subcase 1c:* $\{[a], [b], [abb], [w]\}$ with $w$ of Parikh vector $(2, 1, 1)$. Both $b$-rotations $bab < bba$ of $[abb]$ are strictly less than $b^\omega$, placing $[b]$ at rank $\ge 2$ in $B_b$, contradicting $\pi_b = (0)(1)(2\,3)$.
- **Case 2: $(s_1, s_2, s_3) = (1, 3, 0)$.**
  - *Subcase 2a:* The $1$-letter cycle is $[c]$. Deleting the fixed point $[c]$ at row $8$ yields a binary realisation in $\mathcal{G}(4, 4)$ of $((0)(1)(2\,3), (0)(1)(2\,3))$. By the binary descent-margin construction (`library/constructions/ebwt-swap-surgery.md`, C1), $\mathrm{Des}(\pi_b) = \{2\}$ forces $s \ge 3$; $s = 4$ yields $(\mathrm{id}_4, \mathrm{id}_4)$, while $s = 3$ yields $\sigma^{(3)} = (0)(1\,4)(2\,5)(3\,7\,6)$ with $\pi_a(\sigma^{(3)}) = \mathrm{id}_4 \ne (0)(1)(2\,3)$. Thus no binary realisation exists.
  - *Subcase 2b:* The $1$-letter cycle is $[a]$, forcing two $\{a, b\}$-cycles and one $\{b, c\}$-cycle:
    - With $[bc]$: either $\{[a], [ab], [aabb], [bc]\}$ (in $B_a$, $a^\omega < aabb < (ab)^\omega < abba$ puts $(ab)^\omega$ at rank $2$, giving $\pi_a = (0)(1\,3)(2)$), or $\{[a], [aab], [abb], [bc]\}$ (in $B_b$, $bab < bba < bca$ puts $[bc]$ at rank $3$, contradicting $\pi_b$).
    - With $[bbc]$: $\{[a], [ab], [aab], [bbc]\}$, where in $B_a$ we have $a^\omega < aab < (ab)^\omega < aba$, again giving $\pi_a = (0)(1\,3)(2)$.
  - *Subcase 2c:* The $1$-letter cycle is $[b]$, forcing two $\{a, b\}$-cycles and one $\{a, c\}$-cycle. Every $b$-rotation of the two $\{a, b\}$-cycles contains $a$ and hence is strictly less than $b^\omega$, placing $[b]$ at rank $3$ in $B_b$, contradicting $\pi_b = (0)(1)(2\,3)$.

Every case leads to contradiction, so $4 \notin \mathrm{Spec}_{(4,4,1)}(\pi)$. $\square$

**Proposition L5b (Minimal fixed-point-free varying-$c$ ternary fibre).**
By L1(5), $N = 12$ with $\mathbf{n} = (4, 4, 4)$ is the minimum possible length for a ternary fibre with $\mathrm{fix}(\pi_0) = \mathrm{fix}(\pi_1) = \mathrm{fix}(\pi_2) = 0$ and $|\mathrm{Spec}_{\mathbf{n}}(\pi)| \ge 2$. Exhaustive enumeration of all $34{,}650$ words in $\mathcal{G}(4, 4, 4)$ shows this threshold is attained by a **unique** fibre:
$$\pi = \big((0\,2)(1\,3),\; (0\,1)(2\,3),\; (0\,2)(1\,3)\big), \qquad \mathrm{Spec}_{(4,4,4)}(\pi) = \{2, 3\},$$
realised uniquely at $c = 3$ by $\{[aabb], [aacc], [bbcc]\}$ ($L = bcaabacbccab$) and by $9$ distinct multisets at $c = 2$, including $\{[aabbcc], [aaccbb]\}$ ($L = cbaabcabccba$).

---

## Classical precedents and scope boundary

- **Gessel–Reutenauer (1993)** and **Mantaci–Restivo–Rosone–Sciortino (2007)** establish the bijection $\mathcal{G}(\mathbf{n}) \leftrightarrow A^{\mathbf{n}} \leftrightarrow \{\text{multisets of primitive necklaces of Parikh vector }\mathbf{n}\}$; **Crochemore–Désarménien–Perrin (2005)** connect BWT explicitly to Gessel–Reutenauer; **Higgins (2012)** studies the partial order-preserving maps $\sigma|_{B_c}$ in $\mathrm{POI}_N$.
- The local first-return projection $\Phi_{\mathbf{n}}$ on the full eBWT space $\mathcal{G}(\mathbf{n})$, binary almost-global injectivity (L3), the universal multi-to-single-necklace merge theorem for single-cycle tuples (L4), and the gapped cycle-count spectrum / fixed-point-free threshold results (L5) are independently proved here.
- **Open questions left open:**
  1. For $k \ge 3$, what is the exact maximum size of a gap in $\mathrm{Spec}_{\mathbf{n}}(\pi)$ (can gaps of width $\ge 2$ occur)?
  2. For $k \ge 3$, is there a polynomial-time decision algorithm for eBWT realisability of arbitrary $(\pi_0, \dots, \pi_{k-1})$, or does multi-letter fixed-bigram allocation become NP-hard?
