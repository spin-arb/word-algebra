```toml
id = "derived-ebwt-branching-oracle"
kind = "construction"
notation = "M = {[T_1],...,[T_c]} multiset of primitive cyclic words; w in L(M); D_w(M) derived multiset over (B_w, <_w); eta_w : B_w^* -> A^*; x = eta_w(v) x' right extension of w; I_w(x') branching interval; Psi backward-LF run-boundary injection; kbonacci_bwt_rle(k, n) O(n) exact RLE generator for BWT(sigma_k^n(0))"
standing = "independently-proved"
statement = "Four exact constructive realisations of return-word derivation and BWT transport: (C1) multi-necklace eBWT derivation D_w(M) with strict composition transport and exact forgetting/recovery accounting; (C2) the Zero-Extra-Depth Branching Oracle computing D_x(M) and its complete-return alphabet order <_x from D_w(M) using only prefixes of eta_w(c) w of depth |x'| (|x'| - |w| bytes past w); (C3) the backward-LF run-boundary injection Psi certifying r(eBWT(D_w(M))) <= r(eBWT(M)) - b_fb(M) and clustering closure; (C4) an O(n)-time exact RLE generator for BWT(sigma_k^n(0)) avoiding materialisation of the exponentially long k-bonacci word."
hypotheses = ["A finite totally ordered alphabet of size d >= 1", "M finite multiset of nonempty primitive cyclic words", "w in L(M) and x in L(M) a right extension of w (including w = eps and x' = w)", "k >= 2, n >= 0 for C4"]
sources = [
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino, An extension of the Burrows-Wheeler Transform, Theor. Comput. Sci. 387(3) (2007), 298-312",
  "External journal provenance: lmmx/mibz2 docs/journal/2026-12-05-algebra-of-computational-structures/derivation-composition-and-branching.md (open questions #1 and #2 resolved constructively here)"
]
dependencies = [
  "library/laws/return-derivation-branching-bwt.md",
  "library/laws/ebwt-multi-necklace-first-return.md"
]
evidence = [
  "research/transformations-and-realisations/return-derivation-branching-bwt/return_derivation.py",
  "research/transformations-and-realisations/return-derivation-branching-bwt/verify_all.py",
  "research/transformations-and-realisations/return-derivation-branching-bwt/verification-output.txt"
]
```

# Exact Derived-eBWT, Zero-Extra-Depth Branching Oracle, and $O(n)$ $k$-Bonacci BWT-RLE Constructions

This record supplies the reusable algorithmic and structural constructions paired with [return-derivation-branching-bwt.md](../laws/return-derivation-branching-bwt.md) (laws L1–L4). Reference implementations live in `research/transformations-and-realisations/return-derivation-branching-bwt/return_derivation.py` and are verified in `verify_all.py`.

---

## C1. Multi-necklace eBWT return-word derivation operator $D_w(\mathcal{M})$

**Domain and operands.** Input: a finite multiset $\mathcal{M} = \{[T_1], \dots, [T_c]\}$ of primitive cyclic words over $(A, <)$ (total length $N = \sum_a |T_a|$) and a factor $w \in \mathcal{L}(\mathcal{M})$. Output: $(D_w(\mathcal{M}), \eta_w, \mathcal{A}_w)$ where $\mathcal{A}_w := \{a \in \{1, \dots, c\} : O_{T_a}(w) \neq \emptyset\}$ is the active necklace index set, $\eta_w : B_w \to A^+$ maps the ordered return alphabet $B_w = \{0 < 1 < \dots < |B_w|-1\}$ onto $\mathcal{R}_{\mathcal{M}}(w)$ sorted by $\eta_w(r) w <_{\mathrm{lex}} \eta_w(r') w$, and $D_w(\mathcal{M}) = \{[D_w(T_a)] : a \in \mathcal{A}_w\}$.

**Construction (`derive_multiset` in `return_derivation.py`).**
1. For each $[T_a] \in \mathcal{M}$, enumerate cyclic occurrences $O_{T_a}(w) = (i_0 < \dots < i_{k_a-1})$ by matching $w$ against $\mathrm{rot}(T_a, i)^\omega$ (handles $w = \varepsilon$, self-overlaps, and $|w| \ge |T_a|$ uniformly).
2. Discard inactive necklaces ($k_a = 0$). For each active necklace, extract cyclic return words $r_{a,j}$ of lengths $\ell_{a,j} = (i_{(j+1) \bmod k_a} - i_j) \bmod |T_a|$ (or $|T_a|$ when $k_a = 1$).
3. Deduplicate $\mathcal{R}_{\mathcal{M}}(w) = \{r_{a,j}\}$, sort by complete return word $r w$ in $A^*$, assign rank symbols $0, \dots, |B_w|-1$, and rewrite each active sequence $(r_{a,0}, \dots, r_{a, k_a - 1})$ over $B_w$.

**Exact transport, inverse, and forgetting.**
- *Forward/inverse on the active sub-multiset:* Applying $\eta_w$ cyclically to each necklace in $D_w(\mathcal{M})$ recovers $\{[T_a] : a \in \mathcal{A}_w\}$ **losslessly** (exact inverse on the active sub-multiset).
- *What is forgotten:* Exactly the inactive sub-multiset $\{[T_a] : a \notin \mathcal{A}_w\}$ (necklaces avoiding $w$) and the choice of starting rotation within each conjugacy class. For a single primitive necklace ($c = 1$), $w \in \mathcal{L}(T^\omega)$ implies $\mathcal{A}_w = \{1\}$, so $(D_w(T), \eta_w)$ is **losslessly invertible** back to $[T]$.
- *Primitivity and eBWT transport (L1):* Every necklace in $D_w(\mathcal{M})$ is primitive, $\mathrm{eBWT}(D_w(\mathcal{M}))$ is order-isomorphic to the $w$-block of $\mathrm{eBWT}(\mathcal{M})$, and derivation composes strictly: $D_v(D_w(\mathcal{M})) = D_{\eta_w(v)w}(\mathcal{M})$ with $\eta_{\eta_w(v)w} = \eta_w \circ \eta_v$.
- *Boundary cases:* $w = \varepsilon$ keeps all necklaces and returns $\mathcal{M}$ up to order-preserving alphabet renaming ($\eta_\varepsilon = \mathrm{id}$). $|w| \ge |T_a|$ yields $k_a \le 1$, turning active $[T_a]$ into a length-$1$ primitive necklace whose single return word is the unique conjugate of $T_a$ starting with $w$.

---

## C2. Zero-Extra-Depth Branching Oracle (`zero_extra_depth_branch`)

**Problem solved.** Given the parent derived multiset $D_w(\mathcal{M})$ (without reopening the base multiset $\mathcal{M}$) and a proper right extension $x$ of $w$, compute the child derived multiset $D_x(\mathcal{M})$ and its return-word map $\theta_x : B_x \to B_w^+$ (so $\eta_x = \eta_w \circ \theta_x$), reading the minimum possible prefix information from $\eta_w$.

This resolves open question #2 of the provenance note `derivation-composition-and-branching.md` (which asked how much of $\eta_w$ a child actually needs): **exact prefix depth $|x'| - |w|$ past $w$ suffices for BOTH locating the child row block $U$ AND sorting $B_x$ into its exact complete-return order $<_x$.**

**Input data required.**
1. The parent derived multiset $D_w(\mathcal{M})$ over $(B_w, <_w)$.
2. The factorisation $x = \eta_w(v) x'$ (via `decompose_right_extension`, splitting $x$ at all occurrences of $w$ inside $x$; if $x$ contains no second occurrence of $w$, $v = \varepsilon$ and $x' = x$, requiring **zero** symbol lookups for $v$).
3. The truncated complete-return table $\tilde{\eta}_w(c) := (\eta_w(c) w)[0 : |x'|]$ for $c \in B_w$ (reading at most $|x'| - |w|$ bytes past the shared prefix $w$, and $0$ bytes when $x' = w$).

**Algorithm (`zero_extra_depth_branch` in `return_derivation.py`).**
1. Compute the contiguous branching interval
   $$I_w(x') := \{c \in B_w : \tilde{\eta}_w(c) = x'\}$$
   (taking $I_w(w) = B_w$ when $x' = w$). Because $B_w$ is sorted by $\eta_w(c) w$, $I_w(x') = [c_{\min}, c_{\max}]$ is found by two binary searches in $O(|x'| \log |B_w|)$ character comparisons.
2. Locate the exact $x$-positions $U_a \subseteq [0, |D_w(T_a)|)$ in each active derived necklace $D_w(T_a)$:
   - if $x' = w$: $U_a = \{j : v \text{ is a prefix of } \mathrm{rot}(D_w(T_a), j)^\omega\}$;
   - if $x' \neq w$: $U_a = \{j : v \text{ is a prefix of } \mathrm{rot}(D_w(T_a), j)^\omega \text{ and } D_w(T_a)[(j + |v|) \bmod |D_w(T_a)|] \in [c_{\min}, c_{\max}]\}$.
3. Extract cyclic return words $s \in B_w^+$ between consecutive positions of $U_a$ in each necklace with $U_a \neq \emptyset$, forming $\mathcal{R}_{D_w(\mathcal{M})}(U) \subseteq B_w^+$.
4. **Zero-extra-depth alphabet ordering (by Theorem L2(3)):**
   - if $x' = w$: sort $\mathcal{R}_{D_w(\mathcal{M})}(U)$ lexicographically by the key $s \mapsto s \cdot v$ in $B_w^*$;
   - if $x' \neq w$: choose **any** single representative $c^* \in [c_{\min}, c_{\max}]$ (e.g. $c^* = c_{\min}$) and sort $\mathcal{R}_{D_w(\mathcal{M})}(U)$ lexicographically by the key $s \mapsto s \cdot v \cdot c^*$ in $B_w^*$.
5. Assign ranks $0, \dots, |B_x| - 1$ to the sorted return words to produce $(D_x(\mathcal{M}), \theta_x)$.

**Correctness and cost separation.**
- *Correctness:* Guaranteed identically by Theorem L2(2)–(3) for all single and multi-necklace inputs, including self-overlapping $v$, wrap-around $|v| \ge |D_w(T_a)|$, and multi-context unions $|I_w(x')| \ge 2$ where plain lexicographic sorting on $s$ fails.
- *Cost:* Let $K_w := \sum_{a \in \mathcal{A}_w} |D_w(T_a)|$ be the total derived length (number of $w$-occurrences in $\mathcal{M}$). Building $U$ and extracting $D_x(\mathcal{M})$ costs $O(K_w \cdot (|v| + 1))$ operations in $D_w(\mathcal{M})$ (linear $O(K_w)$ when $v = \varepsilon$, matching the $k_w$-row-operation bound of the provenance note) plus $O(|x'| \log |B_w|)$ truncated-dictionary comparisons, **independent of the base text length $N$** and **independent of the lengths $|\eta_w(c)|$ beyond $|x'|$**.
- *Verification:* Verified on 3,000 random single and multi-necklace cases with strictly truncated $\tilde{\eta}_w(c)$ of length $|x'|$ in `verify_all.py` (0 mismatches against direct derivation `derive_multiset(M, x)`).

---

## C3. Backward-LF run-boundary certificate $\Psi$ and clustering-preservation audit

**Construction.** Given $\mathcal{M}$ with eBWT last column $L$, first column $F$, backward map $\mathrm{LF}$, and factor $w \neq \varepsilon$ with contiguous row block $W = [lo_w, hi_w]$:
1. For each run boundary $i \in [lo_w, hi_w - 1]$ of $\mathrm{eBWT}(D_w(\mathcal{M}))$ (where $r(i) \neq r(i+1)$), iterate $(x_s, y_s) = (\mathrm{LF}^s(i), \mathrm{LF}^s(i+1))$ for $s = 0, 1, \dots$ until the first step $s^*(i)$ with $L[x_s] \neq L[y_s]$.
2. By Theorem L3(1), $s^*(i) < \min(t(i), t(i+1))$, $y_{s^*(i)} = x_{s^*(i)} + 1$, $F[x_{s^*(i)}] = F[x_{s^*(i)} + 1]$, and $\Psi : i \mapsto x_{s^*(i)}$ is an **explicit injection** from the run boundaries of $\mathrm{eBWT}(D_w(\mathcal{M}))$ into the non-block-boundary run boundaries of $\mathrm{eBWT}(\mathcal{M})$.

**Consequences and cost.**
- Certifies both $r(\mathrm{eBWT}(D_w(\mathcal{M}))) \le r(\mathrm{eBWT}(\mathcal{M})) - b_{\mathrm{fb}}(\mathcal{M})$ and $|\mathcal{R}_{\mathcal{M}}(w)| \le r(\mathrm{eBWT}(\mathcal{M})) - b_{\mathrm{fb}}(\mathcal{M})$ by a finite witness injection computable in $O(N)$ total steps across all $i \in W$ (since the backward trajectories of distinct $i$ before $s^*(i)$ are pairwise disjoint in $[N]$!).
- When $r(\mathrm{eBWT}(\mathcal{M})) = |\mathrm{alph}(\mathcal{M})|$ (clustering), every derived $D_w(\mathcal{M})$ automatically satisfies $r(\mathrm{eBWT}(D_w(\mathcal{M}))) = |B_w|$ (L3(3)), and inspecting whether $\mathrm{eBWT}(D_w(\mathcal{M}))$ is monotonically decreasing detects perfect-clustering preservation vs permutation drift (as in the minimal $d = 3, n = 9$ witness $T = 010110102$, $w = 10$).

---

## C4. $O(n)$ exact RLE generator for $\mathrm{BWT}(\sigma_k^n(0))$ (`kbonacci_bwt_rle`)

**Separation of build/representation cost vs materialisation cost.** The $k$-bonacci standard word $t_n = \sigma_k^n(0)$ has exponential length $|t_n| = T_n^{(k)} = \Theta(\alpha_k^n)$ ($\alpha_k \in (1, 2)$), so materialising $t_n$ or running a general BWT algorithm requires $\Omega(\alpha_k^n)$ time and space. By Theorem L4b, $\mathrm{BWT}(t_n)$ has at most $2(k-1)\lfloor n/k \rfloor + k = O(n)$ maximal equal-letter runs, and its complete run-length encoding is generated directly without ever materialising $t_n$.

**Algorithm (`kbonacci_bwt_rle(k, n)` in `return_derivation.py`).**
1. Compute the $k$-bonacci count table $C_r^{(k)}$ for $0 \le r \le n$ in $O(n)$ integer additions ($C_0 = C_1 = 1$, $C_r = 2^{r-1}$ for $2 \le r \le k$, $C_r = \sum_{i=1}^k C_{r-i}$ for $r > k$).
2. Recursively construct the RLE list `build(m)` of $\mathrm{BWT}(t_m)$:
   - *Base ($0 \le m < k$):* return `[(0, 1)]` if $m = 0$, else `[(m, 1), (m-1, 1), (m-2, 2), ..., (0, 2^(m-1))]`.
   - *Recursive shell ($m \ge k$):* compute the $k-1$ prefix runs $(j, a_j(m))$ ($j = 1, \dots, k-1$) and $k-1$ suffix runs $(j, b_j(m))$ ($j = k-2, \dots, 0$) via prefix sums of $C^{(k)}$ in $O(k)$ additions, concatenate `pref + build(m - k) + suff`, and merge adjacent runs of equal symbol (which occurs only at $k = 2$, or at the left boundary when $m = 2k - 1$).

**Cost analysis.**
- *Build / RLE generation cost:* $O(n)$ arithmetic operations on $O(n)$-bit integers (total bit complexity $O(n^2)$) and $O(n)$ runs stored, compared to $\Theta(\alpha_k^n)$ materialisation cost!
- *Query cost on the RLE:* Total length, exact letter frequencies, exact run count $r(\mathrm{BWT}(t_n))$, and rank/select at any arbitrary position $p \in [0, |t_n|)$ are answered directly from the $O(n)$ run list in $O(n)$ arithmetic operations without materialising $t_n$.
- *Verification:* Verified against materialised `bwt_string(standard_kbonacci(k, n))` across all $69$ pairs $(k, n)$ for $k \in \{2, \dots, 6\}$ up to length 5,768; also demonstrated at $k = 3, n = 100$, producing the exact 134-run RLE of $|t_{100}| = 331{,}800{,}673{,}921{,}785{,}084{,}815{,}380{,}861$ instantaneously (`verify_all.py`).
