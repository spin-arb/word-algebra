```toml
id = "ebwt-swap-surgery"
kind = "construction"
notation = "G(n) = block-increasing FL-permutations in S_N; L in A^n with L[j] = F(sigma^{-1}(j)); elementary BWT swap sigma' = (j j+1) o sigma for L[j] != L[j+1]; Phi_n(sigma) = (pi_0,...,pi_{k-1}); u_c(x), v_c(j) backward/forward hit maps into B_c; binary crossing count s = |{i in B_0 : sigma(i) in B_1}|"
standing = "independently-proved"
statement = "Exact constructive operators on G(n): (C1) O(N * min(n_0, n_1)) closed-form binary eBWT fibre reconstruction via crossing count s and descent-margin lower bound; (C2) exact algebraic transformation law of Phi_n under every elementary BWT adjacent swap sigma' = (j j+1) o sigma (intra-block swaps unconditionally satisfy pi'_c = (j j+1) o pi_c); (C3) exact IFF characterisation of fibre-preserving single BWT swaps (block-boundary disjoint-support merges and splits); (C4) O(N)-step constructive multi-to-single-necklace merger for single-cycle tuples; (C5) explicit surgery certificates for the (3,3) obstruction ((0 2 1),(0 1 2)) and the 3-swap commuting triangle surgery on (4,4,4)."
hypotheses = ["A finite totally ordered alphabet of size k >= 1", "Parikh vector n in Z_{>= 0}^k with N = sum_c n_c", "Valid swap positions j in {0,...,N-2} satisfy L[j] != L[j+1]"]
sources = [
  "I. M. Gessel and C. Reutenauer, Counting permutations with given cycle structure and descent set, J. Combin. Theory Ser. A 64(2) (1993), 189-215",
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino, An extension of the Burrows-Wheeler Transform, Theor. Comput. Sci. 387(3) (2007), 298-312",
  "P. M. Higgins, Burrows-Wheeler transformations and de Bruijn words, Theor. Comput. Sci. 457 (2012), 128-136"
]
dependencies = ["library/laws/ebwt-multi-necklace-first-return.md"]
evidence = [
  "research/transformations-and-realisations/ebwt-multi-necklace-first-return/log.md",
  "research/transformations-and-realisations/ebwt-multi-necklace-first-return/ebwt_first_return.py",
  "research/transformations-and-realisations/ebwt-multi-necklace-first-return/verify_all.py",
  "research/transformations-and-realisations/ebwt-multi-necklace-first-return/verification-output.txt"
]
```

# eBWT Adjacent-Swap Surgery and Closed-Form Binary Fibre Reconstruction

## Conventions

We use the notation of [`ebwt-multi-necklace-first-return`](../laws/ebwt-multi-necklace-first-return.md): $A = \{a_0 < \dots < a_{k-1}\}$, Parikh vector $\mathbf{n} = (n_0, \dots, n_{k-1})$ of sum $N$, blocks $B_c = [C_c, C_c + n_c)$, block-increasing FL-permutations $\mathcal{G}(\mathbf{n}) \subseteq S_N$, BWT word $L[j] = F(\sigma^{-1}(j)) \in A^{\mathbf{n}}$, and local first-return projection $\Phi_{\mathbf{n}}(\sigma) = (\pi_0, \dots, \pi_{k-1}) \in S_{n_0} \times \dots \times S_{n_{k-1}}$. Permutation composition acts right-to-left: $(\alpha \circ \beta)(x) = \alpha(\beta(x))$.

---

## C1. Closed-form binary eBWT reconstruction and exact fibre enumerator

### Domain and data
Input: arbitrary $(\pi_0, \pi_1) \in S_{n_0} \times S_{n_1}$ ($n_0, n_1 \ge 0$, $N = n_0 + n_1$).
Output: the complete eBWT fibre $\Phi_{n_0, n_1}^{-1}(\pi_0, \pi_1) \subseteq \mathcal{G}(n_0, n_1)$.

### Construction (`construct_binary_candidate`, `binary_fibre_closed_form`)
Define the **descent-margin lower bound**:
$$s_{\min}(\pi_0, \pi_1) := \max\Big(\{0\} \cup \{n_0 - 1 - d : d \in \mathrm{Des}(\pi_0)\} \cup \{d + 1 : d \in \mathrm{Des}(\pi_1)\}\Big),$$
where $\mathrm{Des}(\tau) = \{i \in \{0, \dots, m-2\} : \tau(i) > \tau(i+1)\}$. Equivalently, $s_{\min} = \max(n_0 - 1 - \min \mathrm{Des}(\pi_0),\; \max \mathrm{Des}(\pi_1) + 1)$ (taking the respective term to be $0$ when the descent set is empty).

For each integer $s \in [s_{\min}(\pi_0, \pi_1),\; \min(n_0, n_1)]$, set $r := n_0 - s$ and form the unique candidate $\sigma^{(s)} \in \mathcal{G}(n_0, n_1)$ by:
1. On $P_0 := [0, r)$: $\sigma^{(s)}(i) := \pi_0(i) \in B_0$.
2. On $P_1 := [n_0, n_0 + s)$: $\sigma^{(s)}|_{P_1}$ is the unique strictly increasing bijection onto $B_0 \setminus \pi_0(P_0)$.
3. On $S_1 := [n_0 + s, N)$: $\sigma^{(s)}(n_0 + j) := n_0 + \pi_1(j) \in B_1$.
4. On $S_0 := [r, n_0)$: $\sigma^{(s)}|_{S_0}$ is the unique strictly increasing bijection onto $B_1 \setminus (n_0 + \pi_1([s, n_1)))$.

Finally test whether $\Phi_{n_0, n_1}(\sigma^{(s)}) = (\pi_0, \pi_1)$, collecting all passing $(s, \sigma^{(s)})$.

### Proof of soundness, completeness, and cost
- **Necessity of $s \ge s_{\min}$ and uniqueness per $s$:** For any $\sigma \in \Phi_{n_0, n_1}^{-1}(\pi_0, \pi_1)$ with crossing count $s = |\{i \in B_0 : \sigma(i) \in B_1\}|$ and $r = n_0 - s$, strict monotonicity of $\sigma$ on $B_0$ forces $\sigma^{-1}(B_0) \cap B_0 = [0, r) = P_0$ (since every element of $B_0$ is less than every element of $B_1$), so $\pi_0(i) = \sigma(i)$ is strictly increasing on $[0, r)$, forcing $r - 1 \le \min \mathrm{Des}(\pi_0)$ whenever $\mathrm{Des}(\pi_0) \ne \emptyset$, i.e. $s \ge n_0 - 1 - \min \mathrm{Des}(\pi_0)$. Symmetrically, $\sigma^{-1}(B_1) \cap B_1 = [n_0 + s, N) = S_1$ forces $\pi_1$ to be strictly increasing on $[s, n_1)$, so $s \ge \max \mathrm{Des}(\pi_1) + 1$ whenever $\mathrm{Des}(\pi_1) \ne \emptyset$. Since $\sigma$ is bijective and strictly increasing on $P_1$ and $S_0$, $\sigma$ MUST equal $\sigma^{(s)}$.
- **Sufficiency and early stopping:** Every $s \in [s_{\min}, \min(n_0, n_1)]$ makes $\pi_0|_{[0, r)}$ and $\pi_1|_{[s, n_1)}$ strictly increasing, so $\sigma^{(s)}$ is well-defined and lies in $\mathcal{G}(n_0, n_1)$ (strictly increasing on $B_0$ because $\sigma^{(s)}(P_0) \subseteq B_0 < B_1 \supseteq \sigma^{(s)}(S_0)$, and similarly on $B_1$). By Theorem L3 (`ebwt-multi-necklace-first-return.md`), whenever $(\pi_0, \pi_1) \ne (\mathrm{id}_{n_0}, \mathrm{id}_{n_1})$ at most ONE $s$ passes.
- **Cost:** Building $\sigma^{(s)}$ and checking $\Phi_{n_0, n_1}(\sigma^{(s)}) = (\pi_0, \pi_1)$ each take $O(N)$ time; scanning $s \in [s_{\min}, \min(n_0, n_1)]$ takes $O(N \cdot (\min(n_0, n_1) - s_{\min} + 1)) \le O(N \cdot \min(n_0, n_1))$ time and $O(N)$ space — avoiding any search over the $\binom{N}{n_0}$ words of $\mathcal{G}(n_0, n_1)$.
- **Boundary cases:** If $n_0 = 0$ or $n_1 = 0$, $s_{\min} = \min(n_0, n_1) = 0$; the unique candidate is $\mathrm{id}_N$, passing iff the non-empty $\pi_c = \mathrm{id}_N$.

---

## C2. Elementary BWT adjacent-swap surgery calculus

### Operator definition
Given $\sigma \in \mathcal{G}(\mathbf{n})$ with BWT word $L \in A^{\mathbf{n}}$ and an index $j \in \{0, \dots, N-2\}$ with $L[j] \ne L[j+1]$, the **elementary BWT adjacent swap** at $j$ swaps $L[j] \leftrightarrow L[j+1]$ to form $L' = L \circ (j\ j+1)$.

**Lemma C2a.** $\sigma' := \mathrm{LF}_{L'}^{-1} = (j\ j+1) \circ \sigma$, and $\sigma' \in \mathcal{G}(\mathbf{n})$. Conversely, $(j\ j+1) \circ \sigma \in \mathcal{G}(\mathbf{n})$ if and only if $L[j] \ne L[j+1]$.

*Proof.* Let $x := \sigma^{-1}(j) \in B_{L[j]}$ and $y := \sigma^{-1}(j+1) \in B_{L[j+1]}$. Swapping two adjacent distinct letters in $L$ preserves the occurrence rank of every letter at every position, so $\mathrm{LF}_{L'} = \mathrm{LF}_L \circ (j\ j+1)$ and hence $\sigma' = \mathrm{LF}_{L'}^{-1} = (j\ j+1) \circ \sigma$. Since $L[j] \ne L[j+1]$, $x$ and $y$ lie in distinct blocks; on $B_{L[j]}$ the sole value change is $j \mapsto j+1$ (which cannot collide with or invert any other image of $B_{L[j]}$ since $\sigma^{-1}(j+1) = y \notin B_{L[j]}$), and symmetrically on $B_{L[j+1]}$. Conversely, if $L[j] = L[j+1] = c$, then $x < y$ both lie in $B_c$ (in fact $y = x + 1$) and $((j\ j+1)\circ\sigma)(x) = j+1 > j = ((j\ j+1)\circ\sigma)(y)$, violating block monotonicity. $\square$

The valid elementary BWT swaps generate a connected undirected graph on $\mathcal{G}(\mathbf{n})$ (the adjacent-transposition graph on the multiset rearrangement class $A^{\mathbf{n}}$). A swap at $j$ is **intra-block** (inside $B_c$) if $j, j+1 \in B_c$, and **block-boundary** if $j = C_d - 1 \in B_{d-1}$ and $j + 1 = C_d \in B_d$ for some $d \in \{1, \dots, k-1\}$ (with $n_{d-1}, n_d \ge 1$).

### Exact algebraic action on $\Phi_{\mathbf{n}}(\sigma)$

For any block $B_c$ ($n_c \ge 1$) and any node $z \in [N]$, define (when the $\sigma$-cycle of $z$ intersects $B_c$):
- $u_c(z) \in [n_c]$: local rank of the first hit of $B_c$ walking backward from $z$ along $\sigma^{-1}$ (starting at $z$ itself, $t \ge 0$);
- $v_c(z) \in [n_c]$: local rank of the first hit of $B_c$ walking forward from $z$ along $\sigma$ (starting at $z$ itself, $t \ge 0$).

Write $u_c(z) = \bot$ (resp. $v_c(z) = \bot$) if the cycle of $z$ is disjoint from $B_c$.

**Theorem C2b (BWT Swap Surgery Law).** Let $\sigma \in \mathcal{G}(\mathbf{n})$, $L[j] \ne L[j+1]$, $x = \sigma^{-1}(j)$, $y = \sigma^{-1}(j+1)$, and $\sigma' = (j\ j+1) \circ \sigma$ with $\Phi_{\mathbf{n}}(\sigma) = (\pi_0, \dots, \pi_{k-1})$ and $\Phi_{\mathbf{n}}(\sigma') = (\pi'_0, \dots, \pi'_{k-1})$. For **every** block $B_c$ ($0 \le c < k$):
1. The condition $(u_c(x) \ne \bot \text{ and } u_c(y) \ne \bot \text{ and } u_c(x) \ne u_c(y))$ is equivalent to $(v_c(j) \ne \bot \text{ and } v_c(j+1) \ne \bot \text{ and } v_c(j) \ne v_c(j+1))$.
2. If this condition holds, then $\pi'_c$ differs from $\pi_c$ by a single explicit transposition:
   $$\pi'_c = \pi_c \circ \big(u_c(x)\;\; u_c(y)\big) = \big(v_c(j)\;\; v_c(j+1)\big) \circ \pi_c.$$
3. Otherwise (either at least one of the cycles of $j, j+1$ is disjoint from $B_c$, or $u_c(x) = u_c(y) \ne \bot$), $\pi_c$ is **unchanged**:
   $$\pi'_c = \pi_c.$$
4. *(Unconditional intra-block law.)* Whenever $j, j+1 \in B_c$ (with local ranks $\ell, \ell+1 \in [n_c]$), $v_c(j) = \ell \ne \ell+1 = v_c(j+1)$, so **unconditionally**:
   $$\pi'_c = (\ell\;\;\ell+1) \circ \pi_c, \qquad \mathrm{sgn}(\pi'_c) = -\mathrm{sgn}(\pi_c).$$

**Proof.**
Replacing $\sigma$ by $\sigma' = (j\ j+1) \circ \sigma$ modifies the functional digraph of $\sigma$ only by replacing the two directed edges $e_1 = (x \to j)$ and $e_2 = (y \to j+1)$ with $e'_1 = (x \to j+1)$ and $e'_2 = (y \to j)$. Consider the decomposition of the cycles meeting $B_c$ into directed first-return arcs $\gamma_r : (C_c + r) \to \dots \to (C_c + \pi_c(r))$ whose internal vertices all lie outside $B_c$:
- Notice that $e_1$ lies on $\gamma_r$ iff $r = u_c(x)$ (and then $\pi_c(u_c(x)) = v_c(j)$), and $e_2$ lies on $\gamma_s$ iff $s = u_c(y)$ (and then $\pi_c(u_c(y)) = v_c(j+1)$). Since $\pi_c$ is a bijection, $u_c(x) = u_c(y) \iff v_c(j) = v_c(j+1)$ whenever both exist, establishing (1).
- **Case 1 ($e_1$ and $e_2$ lie on two distinct first-return arcs $\gamma_{u_c(x)}$ and $\gamma_{u_c(y)}$):** Every other first-return arc $\gamma_r$ ($r \notin \{u_c(x), u_c(y)\}$) uses neither $e_1$ nor $e_2$, so $\pi'_c(r) = \pi_c(r)$. The arc starting at $C_c + u_c(x)$ reaches $x$, takes $e'_1 = (x \to j+1)$, and follows the remainder of $\gamma_{u_c(y)}$ to $C_c + v_c(j+1) = C_c + \pi_c(u_c(y))$, so $\pi'_c(u_c(x)) = \pi_c(u_c(y))$. Symmetrically $\pi'_c(u_c(y)) = \pi_c(u_c(x))$. Hence $\pi'_c = \pi_c \circ (u_c(x)\ u_c(y)) = (v_c(j)\ v_c(j+1)) \circ \pi_c$.
- **Case 2 (at least one of $e_1, e_2$ lies on a cycle $D$ disjoint from $B_c$):** If both lie on $B_c$-disjoint cycles, no first-return arc of $B_c$ is touched, so $\pi'_c = \pi_c$. If exactly one (say $e_1$) lies on a first-return arc $\gamma_r$ while $e_2$ lies on a $B_c$-disjoint cycle $D$, rewiring $e_1, e_2 \mapsto e'_1, e'_2$ splices the entire $B_c$-avoiding loop $D$ into the interior of $\gamma_r$ before returning to $j$ and continuing to $C_c + \pi_c(r)$; hence every first-return endpoint is preserved and $\pi'_c = \pi_c$.
- **Case 3 (both $e_1$ and $e_2$ lie on the SAME first-return arc $\gamma_r$, i.e. $u_c(x) = u_c(y) = r$):** Along $\gamma_r$, one edge precedes the other; without loss of generality $\gamma_r$ has the form $(C_c + r) \rightsquigarrow x \xrightarrow{e_1} j \rightsquigarrow y \xrightarrow{e_2} (j+1) \rightsquigarrow (C_c + \pi_c(r))$ with no internal vertex in $B_c$. Under $\sigma'$, the segment $j \rightsquigarrow y \xrightarrow{e'_2} j$ pinches off as a $B_c$-disjoint cycle, while the path from $C_c + r$ goes $(C_c + r) \rightsquigarrow x \xrightarrow{e'_1} (j+1) \rightsquigarrow (C_c + \pi_c(r))$, preserving $\pi'_c(r) = \pi_c(r)$ and all other arcs.
- **Part (4):** If $j, j+1 \in B_c$, then $j = C_c + \ell$ and $j+1 = C_c + \ell + 1$ are already in $B_c$, so $v_c(j) = \ell \ne \ell+1 = v_c(j+1)$ and (2) gives $\pi'_c = (\ell\ \ell+1) \circ \pi_c$. $\square$

---

## C3. Exact IFF characterisation of fibre-preserving single BWT swaps

**Theorem C3.** Let $\sigma \in \mathcal{G}(\mathbf{n})$, $L[j] \ne L[j+1]$, and $\sigma' = (j\ j+1) \circ \sigma$. Then $\Phi_{\mathbf{n}}(\sigma') = \Phi_{\mathbf{n}}(\sigma)$ **if and only if**:
1. $j$ is a **block boundary** ($F(j) < F(j+1)$), and
2. Either:
   - *(Disjoint-support merge)* $j$ and $j+1$ lie in distinct cycles $C_p \ne C_q$ of $\sigma$ with $A(C_p) \cap A(C_q) = \emptyset$, or
   - *(Disjoint-support split)* $j$ and $j+1$ lie in the same cycle $C$ of $\sigma$, and the two cycles $C'_1, C'_2$ of $\sigma'$ containing $j$ and $j+1$ satisfy $A(C'_1) \cap A(C'_2) = \emptyset$.

**Proof.**
By Theorem C2b(4), an intra-block swap inside $B_c$ always changes $\pi_c$ by $(\ell\ \ell+1) \ne \mathrm{id}$, so (1) is necessary.
- Suppose $j$ and $j+1$ lie in distinct cycles $C_p \ne C_q$ of $\sigma$. For any block $B_c$, $u_c(x) \in C_p$ and $u_c(y) \in C_q$ can never be equal when both exist; hence by Theorem C2b, $\pi'_c = \pi_c$ iff at least one of $C_p, C_q$ is disjoint from $B_c$ (i.e. $c \notin A(C_p) \cap A(C_q)$). Holding for all $c$ is equivalent to $A(C_p) \cap A(C_q) = \emptyset$ (which also automatically forces $F(j) \ne F(j+1)$).
- Suppose $j$ and $j+1$ lie in the same cycle $C$ of $\sigma$. Then $\sigma' = (j\ j+1) \circ \sigma$ splits $C$ into two distinct cycles $C'_1 \ni j$ and $C'_2 \ni j+1$. Since $\sigma = (j\ j+1) \circ \sigma'$ is the inverse swap, $\Phi_{\mathbf{n}}(\sigma') = \Phi_{\mathbf{n}}(\sigma)$ holds iff the reverse merge from $\sigma'$ to $\sigma$ is fibre-preserving, which by the first bullet holds iff $A(C'_1) \cap A(C'_2) = \emptyset$. $\square$

**Corollary C3a (No single-swap same-$c$ move inside a fibre).** Every fibre-preserving elementary BWT swap changes $c(\sigma)$ by $\pm 1$. Therefore any two distinct $\sigma_1, \sigma_2 \in \Phi_{\mathbf{n}}^{-1}(\pi)$ with $c(\sigma_1) = c(\sigma_2)$ (in particular, two distinct primitive necklaces with the same local first-return cycles for $k \ge 3$) have BWT-swap distance at least $2$ (every path between them must leave the fibre on its first step).

---

## C4. Constructive multi-to-single-necklace merge algorithm

**Algorithm (`merge_multi_to_single`):**
- **Input:** $\sigma \in \mathcal{G}(\mathbf{n})$ with $m = c(\sigma) \ge 1$ cycles such that $\Phi_{\mathbf{n}}(\sigma) = (\pi_0, \dots, \pi_{k-1}) \in \mathcal{C}_{n_0} \times \dots \times \mathcal{C}_{n_{k-1}}$ (every local first-return map is a single cycle).
- **Loop:** While $c(\sigma) > 1$:
  1. Compute the cycle id of each index $i \in [N]$.
  2. Find any $j \in \{0, \dots, N-2\}$ with $j$ and $j+1$ in distinct cycles (such $j$ exists because $c(\sigma) \ge 2$ and is automatically a block boundary with $L[j] \ne L[j+1]$).
  3. Update $\sigma \leftarrow (j\ j+1) \circ \sigma$ and record $j$.
- **Output:** $\sigma^* \in \mathcal{G}_1(\mathbf{n})$ (a single primitive necklace) with $\Phi_{\mathbf{n}}(\sigma^*) = (\pi_0, \dots, \pi_{k-1})$, together with the sequence of $m - 1$ fibre-preserving block-boundary swap positions.
- **Correctness and cost:** Proven in Theorem L4(1) via Theorem C3; executes $m - 1 \le k - 1$ swaps (each taking $O(N)$ naive time, or $O(N)$ total with union-find over the $k$ block-boundaries).
- **Worked interleaved composition witness (`verify_all.py`):** Taking the disjoint-alphabet binary primitive necklaces $w_{02} = a^3 c^3$ on $\{a < c\}$ and $w_{13} = bbdbdd$ on $\{b < d\}$ over $\{a < b < c < d\}$, their eBWT disjoint union has $\mathbf{n} = (3, 3, 3, 3)$ and $c(\sigma) = 2$. A single block-boundary swap at $j = 2$ (between $B_a$ and $B_b$) merges them into the single length-$12$ primitive necklace `aabbdbddaccc` preserving all four local $3$-cycles identically.

---

## C5. Worked surgery certificates

### 1. Constructive surgery certificate for the $(3, 3)$ obstruction
Take $\mathbf{n} = (3, 3)$ over $\{a < b\}$ and local $3$-cycles $\pi_a = (0\,2\,1) = [2, 0, 1]$, $\pi_b = (0\,1\,2) = [1, 2, 0]$.
1. **Closed-form descent-margin reduction (C1):** $\mathrm{Des}(\pi_a) = \{0\}$ gives $s \ge 3 - 1 - 0 = 2$; $\mathrm{Des}(\pi_b) = \{1\}$ gives $s \ge 1 + 1 = 2$. Hence $s \in \{2, 3\}$.
   - $s = 3$ yields $\sigma^{(3)} = (0\,3)(1\,4)(2\,5)$ ($L = bbb|aaa$, $\{[ab]^3\}$, $\Phi = (\mathrm{id}_3, \mathrm{id}_3)$).
   - $s = 2$ yields the **unique** candidate $\sigma^{(2)} = (0\,2\,5\,3)(1\,4)$ ($L = bba|baa$, $\{[aabb], [ab]\}$, $c = 2$), whose actual local returns are $\Phi(\sigma^{(2)}) = ((0\,2)(1),\; (0)(1\,2))$.
   This certifies impossibility in two $O(N)$ evaluations without enumerating $\mathcal{G}(3, 3)$.
2. **Swap-neighbourhood explanation (C2):** Starting from $\sigma^{(2)}$ ($L = bba|baa$), merging its two cycles into a $6$-cycle with $\pi_a = (0\,2\,1)$ via an intra-$B_a$ swap requires left-multiplying $(0\,2)(1)$ by $(0\,1)$ (since $(0\,1)(0\,2)(1) = (0\,2\,1)$), which by Lemma C2a requires $L[0] \ne L[1]$. **Obstruction:** $\pi_a(0) = 2$ forced $L[2] = a$, consuming the sole $a$ in $L[0..2]$ and leaving $L[0] = L[1] = b$, so the swap $(0\,1)$ is forbidden by block-monotonicity. All three valid swaps from $L = bba|baa$ miss $((0\,2\,1), (0\,1\,2))$:
   - $j = 1$ (intra-$B_a$): $bab|baa$ ($[aababb]$, $c = 1$), $\Phi = ((0\,1\,2), (0\,1\,2))$;
   - $j = 2$ (boundary): $bbb|aaa$ ($\{[ab]^3\}$, $c = 3$), $\Phi = (\mathrm{id}_3, \mathrm{id}_3)$;
   - $j = 3$ (intra-$B_b$): $bba|aba$ ($[aabbab]$, $c = 1$), $\Phi = ((0\,2\,1), (0\,2\,1))$.
   Meanwhile the remaining three single-cycle pairs of $(3, 3)$ are uniquely realised by $[aaabbb]$ ($s = 1$), $[aababb]$ ($s = 2$), and $[aabbab]$ ($s = 2$).

### 2. Commuting $3$-swap triangle surgery on $(4, 4, 4)$
In the unique minimal fixed-point-free varying-$c$ ternary fibre $\Phi_{(4,4,4)}^{-1}((0\,2)(1\,3), (0\,1)(2\,3), (0\,2)(1\,3))$ (Proposition L5b), the unique $c = 3$ realisation $\{[aabb], [aacc], [bbcc]\}$ ($L = \mathbf{bc}aa\mid b\mathbf{ac}b\mid cc\mathbf{ab}$) has pairwise overlapping supports $\{a,b\}, \{a,c\}, \{b,c\}$, so by Theorem C3 NO single swap is fibre-preserving. Applying the three disjoint (hence commuting) intra-block swaps $j = 0 \in B_a$, $j = 5 \in B_b$, $j = 10 \in B_c$ traverses:
- Start ($c = 3$): `bcaabacbccab`, $\{[aabb], [aacc], [bbcc]\}$, $\Phi = ((0\,2)(1\,3), (0\,1)(2\,3), (0\,2)(1\,3))$;
- After $j = 0$ ($c = 2$): `cbaabacbccab`, $\{[aabbaacc], [bbcc]\}$ ($\pi_a$ merges into a $4$-cycle; $\pi_b, \pi_c$ unchanged because $[aabb]$ avoids $B_c$ and $[aacc]$ avoids $B_b$);
- After $j = 5$ ($c = 1$): `cbaabcabccab`, $\{[aabbccbbaacc]\}$ ($\pi_b, \pi_c$ merge into $4$-cycles; $\pi_a$ unchanged);
- After $j = 10$ ($c = 2$): `cbaabcabccba`, $\{[aabbcc], [aaccbb]\}$ (all three $4$-cycles split simultaneously back to the exact original tuple $((0\,2)(1\,3), (0\,1)(2\,3), (0\,2)(1\,3))$).
