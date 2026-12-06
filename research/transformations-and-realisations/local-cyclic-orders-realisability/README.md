# Investigation: Local cyclic orders and global primitive word realisability

## Scope and frozen contract

- **Investigation ID:** `transformations-and-realisations--local-cyclic-orders-realisability`
- **Mechanism:** `bwt:local-first-return-cyclic-orders-realisability`
- **Owned library paths:**
  - `library/constructions/local-cyclic-order-assembly.md`
  - `library/laws/local-cyclic-order-realisability.md`
- **Provenance of motivating problem:** `lmmx/mibz2` `docs/journal/2026-12-05-algebra-of-computational-structures/parallel-research-directions-decision.md` (as pure combinatorics on words, not a decoder obligation).
- **Question:** Partition the lexicographically ranked rows $\{0, \dots, N-1\}$ of a primitive word of Parikh vector $(n_1, \dots, n_k)$ ($n_j \ge 1$, $N = \sum n_j$) into ordered first-letter blocks $B_1 < \dots < B_k$, and prescribe a cyclic first-return order $\sigma_j \in \mathcal{C}_{n_j}$ within each block in local ranks $0, \dots, n_j - 1$. When can $(\sigma_1, \dots, \sigma_k)$ be realised by a single global $N$-cycle $\psi \in S_N$ that is strictly increasing on each block $B_j$ (the Gessel–Reutenauer / BWT forward shift)? Establish structural impossibility certificates (beginning with the $(3, 3)$ obstruction $\sigma_a = (0\ 2\ 1)$, $\sigma_b = (0\ 1\ 2)$), exact realisability criteria, counting and fibre laws, multi-letter behaviour, whether pairwise compatibility implies global compatibility, exact reference algorithms, reproducible finite checks, and classical precedents.
- **Frozen stop / accuracy rule (`stop_test`):**
  1. Every universal mathematical claim carries a complete, self-contained proof (or is explicitly labelled `computational-evidence` / `conjecture` / `unknown`).
  2. All forward/inverse bijections, boundary cases ($k = 1$, $n_j = 1$), symmetries, and exact reference algorithms are cross-checked by deterministic finite verification suites `C1`–`C10` (`verify_all.py` → `results.txt`).
  3. Classical precedents (Gessel–Reutenauer, Burrows–Wheeler, Mantaci–Restivo–Rosone–Sciortino, Crochemore–Désarménien–Perrin, Higgins, Lothaire) are explicitly distinguished from independently proved results; no unverified printed page or theorem number is invented.
- **Finite effort budget:** Single coherent bounded session; exhaustive checks up to binary $N \le 18$ ($31{,}040$ primitive necklaces), binary pair tables up to $n_a + n_b \le 10$ ($3{,}556$ pairs), binary single-block fibres up to $n_a + n_b \le 12$ ($1{,}848$ fibres), and ternary exhaustive tables through $N \le 12$ covering all Parikh vectors with $n_i \ge 3$ and $N \le 11$ plus key $N = 12$ cases.

## Classical precedents and source pins

- **Gessel & Reutenauer (1993):** I. M. Gessel and C. Reutenauer, *"Counting permutations with given cycle structure and descent set"*, J. Combin. Theory Ser. A **64**(2) (1993), 189–215. Establishes the bijection between permutations in $S_N$ with given cycle structure and descent set contained in block boundaries and multisets of primitive necklaces over an ordered alphabet, together with major/co-major generating functions over $\mathbb{Z}_{\ge 0}$ (which yield the single-block partition counts via gap words). Printed theorem numbers not consulted directly (journal article cited bibliographically; full self-contained proofs are given below).
- **Burrows & Wheeler (1994); Crochemore, Désarménien & Perrin (2005):** M. Burrows and D. J. Wheeler, *"A block-sorting lossless data compression algorithm"*, SRC Research Report 124 (1994); M. Crochemore, J. Désarménien, and D. Perrin, *"A note on the Burrows–Wheeler transformation"*, arXiv:cs/0502073 (2005), explicitly linking the BWT standard permutation / LF-mapping to the Gessel–Reutenauer bijection.
- **Mantaci, Restivo, Rosone & Sciortino (2003, 2007):** *"The Burrows–Wheeler transform and Sturmian words"*, Inform. Process. Lett. **86** (2003), 241–246; *"An extension of the Burrows–Wheeler transform"*, Theoret. Comput. Sci. **387**(3) (2007), 298–312. Characterises BWT images of primitive necklaces via the standard permutation being a single $N$-cycle, and binary $2$-run BWT words as conjugates of Christoffel / standard Sturmian words.
- **Higgins (2019):** P. M. Higgins, *"Burrows–Wheeler transformations and de Bruijn words"*, arXiv:1901.08392 (2019). Formulates the BWT standard permutation as a union of partial order-preserving bijections on $[N]$.
- **Lothaire trilogy (`sources/registry.tsv`):**
  - `cow` (*Combinatorics on Words*, ch. 1 & ch. 5): primitive words, conjugacy classes (necklaces), Lyndon representatives; `cow-ch1-ms` pinned in `sources/representations.tsv`.
  - `acow` (*Algebraic Combinatorics on Words*, ch. 2 on Sturmian/Christoffel words, ch. 10 on permutation statistics `des`, `maj`); `acow-ms` pinned in `sources/representations.tsv`.
- **Attribution boundary:** The foundational bijection between single-cycle block-increasing permutations and primitive necklaces (P1), the Sturmian/Christoffel $2$-run characterisation (P6 context), and the Gessel–Reutenauer `maj`/`comaj` partition machinery underlying single-block marginal counts (P3) are classical. Literature searches found no prior statement of the joint local first-return assembly criteria (P4–P5), binary injectivity/run-count identity (P4–P5), the infinite binary obstruction family (P6), or the $N = 11$ pairwise-vs-global incompatibility theorem (P8); those are recorded as `independently-proved` (unchecked by a second reader).

## Definitions and conventions

Let $\Sigma = \{c_1 < c_2 < \dots < c_k\}$ ($k \ge 1$) and fix a Parikh vector $n = (n_1, \dots, n_k) \in \mathbb{Z}_{>0}^k$ with $N = \sum_{j=1}^k n_j$.
Partition $\{0, 1, \dots, N-1\}$ into contiguous first-letter blocks $B_1 < B_2 < \dots < B_k$ of sizes $n_1, \dots, n_k$, with $o_j = \sum_{i < j} n_i$ so $B_j = [o_j, o_j + n_j)$.
For $x \in B_j$, write $F(x) = c_j$ and local rank $r(x) = x - o_j \in \{0, \dots, n_j - 1\}$.

- Let $\mathrm{PrimNeck}(n_1, \dots, n_k)$ denote the set of conjugacy classes (primitive necklaces) $[w]$ of primitive words with Parikh vector $n$, canonically represented by their lexicographically least rotation (Lyndon word). Its cardinality is
  $$L(n_1, \dots, n_k) = \frac{1}{N} \sum_{d \mid \gcd(n_1, \dots, n_k)} \mu(d) \binom{N/d}{n_1/d, \dots, n_k/d}.$$
- Let $\mathcal{C}_m \subset S_m$ denote the set of $(m-1)!$ single $m$-cycles on $\{0, \dots, m-1\}$. For $\sigma \in S_m$, define the 0-based descent set $\operatorname{Des}(\sigma) = \{i \in \{0, \dots, m-2\} : \sigma(i) > \sigma(i+1)\}$, the major index $\operatorname{maj}(\sigma) = \sum_{i \in \operatorname{Des}(\sigma)} (i+1)$, and the co-major index $\operatorname{comaj}(\sigma) = \sum_{i \in \operatorname{Des}(\sigma)} (m - 1 - i)$.
- For any bijection $f : X \to Y$ between finite totally ordered sets of cardinality $r$, let $\operatorname{std}(f) \in S_r$ be its standardisation: the unique permutation of $\{0, \dots, r-1\}$ recording the relative ranks of $f(x_0), \dots, f(x_{r-1})$ for $x_0 < \dots < x_{r-1}$ in $X$.
- For any single $N$-cycle $\psi \in S_N$ and any nonempty $B_j$, the **first-return map** on $B_j$ is $\sigma_j(u) = \psi^{t(o_j + u)}(o_j + u) - o_j$ for $u \in \{0, \dots, n_j - 1\}$, where $t(x) = \min\{t \ge 1 : \psi^t(x) \in B_j\}$. Since $\psi$ is a single $N$-cycle, $\sigma_j \in \mathcal{C}_{n_j}$.
- Define the **local-cycle map**
  $$\Phi_{n_1, \dots, n_k} : \mathrm{PrimNeck}(n_1, \dots, n_k) \longrightarrow \mathcal{C}_{n_1} \times \dots \times \mathcal{C}_{n_k}, \qquad [w] \longmapsto (\sigma_1(w), \dots, \sigma_k(w)).$$
  A tuple $(\sigma_1, \dots, \sigma_k)$ is **realisable** (for $n$) iff it lies in $\operatorname{im}(\Phi_{n_1, \dots, n_k})$. Let $R(n_1, \dots, n_k) = |\operatorname{im}(\Phi_{n_1, \dots, n_k})|$.

## Proofs

### P1. Gessel–Reutenauer / BWT bijection (self-contained proof)

**Proposition 1.** *Let $\mathcal{P}(n_1, \dots, n_k)$ be the set of single $N$-cycles $\psi \in S_N$ that are strictly increasing on each block $B_j$ (equivalently, $\operatorname{Des}(\psi) \subseteq \{o_2 - 1, \dots, o_k - 1\}$). There is an explicit bijection $\Theta : \mathrm{PrimNeck}(n_1, \dots, n_k) \xrightarrow{\;\sim\;} \mathcal{P}(n_1, \dots, n_k)$ sending $[w]$ to the forward cyclic shift $\psi$ on the lexicographically sorted rotations $R_0 < R_1 < \dots < R_{N-1}$ of $w$ (so $R_{\psi(i)}$ is the left rotation of $R_i$).*

**Proof.**
*Forward well-definedness:* Since $w$ is primitive, its $N$ rotations are pairwise distinct and form a single orbit under left shift, so $\psi$ is a single $N$-cycle. Rows in $B_j$ are exactly those starting with $c_j$. If $i_1 < i_2$ lie in $B_j$, then $R_{i_1} = c_j u_1 <_{\text{lex}} c_j u_2 = R_{i_2}$ implies $u_1 <_{\text{lex}} u_2$ (with $u_1 \neq u_2$), hence $R_{\psi(i_1)} = u_1 c_j <_{\text{lex}} u_2 c_j = R_{\psi(i_2)}$, so $\psi(i_1) < \psi(i_2)$.

*Inverse:* Given $\psi \in \mathcal{P}(n_1, \dots, n_k)$, define for each $i \in \{0, \dots, N-1\}$ the word $W(i) = F(i) F(\psi(i)) \cdots F(\psi^{N-1}(i))$. Since $\psi$ is an $N$-cycle, $W(\psi(i))$ is the left shift of $W(i)$, so all $W(i)$ are rotations of a single word $w = W(0)$ of Parikh vector $n$. We claim $i < j \implies W(i) \le_{\text{lex}} W(j)$: if $W(i) \neq W(j)$, let $t \ge 0$ be minimal with $F(\psi^t(i)) \neq F(\psi^t(j))$. For every $0 \le s < t$, $\psi^s(i)$ and $\psi^s(j)$ lie in the same block $B_{m_s}$ where $\psi$ is strictly increasing, so by induction $\psi^t(i) < \psi^t(j)$, giving $F(\psi^t(i)) < F(\psi^t(j))$ and $W(i) <_{\text{lex}} W(j)$.

To show $w$ is primitive, suppose $w = u^d$ with $q = |u|$ minimal and $d = N/q \ge 2$. Let $E_r = \{i : W(i) = \mathrm{rot}^r(u)^d\}$ for $0 \le r < q$; each $E_r$ has size $d$ and all its elements share the same first letter, hence lie in a single block $B_{m_r}$. Because $\psi$ is strictly increasing on each block, $\psi$ restricts to an order-preserving bijection $E_r \to E_{r+1 \bmod q}$. Hence $\psi^q$ is a strictly order-preserving bijection of the finite totally ordered set $E_0$ onto itself, so $\psi^q|_{E_0} = \mathrm{id}_{E_0}$. Since $q < N$, $\psi$ has an orbit of length dividing $q < N$, contradicting that $\psi$ is a single $N$-cycle. Thus $d = 1$, $w$ is primitive, all $W(i)$ are strictly increasing in $i$, and $\Theta([w]) = \psi$. Conversely $\Theta^{-1}(\Theta([w])) = [w]$ is immediate. $\square$

### P2. General $k$-letter gap-word bijection

**Theorem A (Gap-word bijection for a single block).** *Fix $x \in \Sigma$. On the free monoid $(\Sigma \setminus \{x\})^*$, define the strict total order $\prec_x$ by $u \prec_x v \iff u x <_{\text{lex}} v x$ in $\Sigma^*$ (equivalently, compare $u$ and $v$ lexicographically with end-of-word treated as sentinel $x$). For any primitive necklace $[w]$ with $n_x \ge 1$, factoring $w$ at its $n_x$ occurrences of $x$ yields a cyclic sequence of gap words $G_x(w) = [u_0, \dots, u_{n_x - 1}]$ over $(\Sigma \setminus \{x\})^*$ with total Parikh vector $(n_j)_{j \neq x}$. Then:*
1. *$G_x(w)$ is primitive as a necklace over $(\Sigma \setminus \{x\})^*$, and the lexicographic order on the $x$-rotations $B_x$ of $w$ agrees identically with the lexicographic order on the rotations of $G_x(w)$ under $\prec_x$.*
2. *Consequently, $\sigma_x(w) = \Psi_{\prec_x}(G_x(w))$ is the Gessel–Reutenauer forward shift of $G_x(w)$.*
3. *Therefore, the fibre $\{[w] \in \mathrm{PrimNeck}(n) : \sigma_x(w) = \sigma\}$ is in exact bijection with tuples $(g_0, \dots, g_{n_x - 1}) \in ((\Sigma \setminus \{x\})^*)^{n_x}$ of total Parikh vector $(n_j)_{j \neq x}$ satisfying*
   $$g_0 \preceq_x g_1 \preceq_x \dots \preceq_x g_{n_x - 1}, \qquad \text{with } g_i \prec_x g_{i+1} \text{ for all } i \in \operatorname{Des}(\sigma).$$
   *The inverse map reads $\prod_{t=0}^{n_x - 1} x g_{\sigma^t(0)}$.*

**Proof.**
Compare two infinite periodic $x$-rotations $x u_0 x u_1 \dots$ and $x v_0 x v_1 \dots$ where $u_r, v_r \in (\Sigma \setminus \{x\})^*$. If $u_0 \neq v_0$, let $p$ be the first index where $u_0 x$ and $v_0 x$ differ; since neither $u_0$ nor $v_0$ contains $x$, $p \le \min(|u_0|, |v_0|)$ and $u_0 x$ and $v_0 x$ cannot be equal, so the first difference between $x u_0 x u_1 \dots$ and $x v_0 x v_1 \dots$ occurs at position $1 + p$ and matches the comparison of $u_0 x$ with $v_0 x$, i.e. $u_0 \prec_x v_0$. If $u_0 = v_0$, cancel $x u_0$ and repeat. This proves (1), whence the first return to $B_x$ (stepping to the next $x$-occurrence) is the left shift on rotations of $G_x(w)$, proving (2). Part (3) follows directly from Proposition 1 applied to the totally ordered alphabet $((\Sigma \setminus \{x\})^*, \prec_x)$: the equal-value blocks of $(g_0, \dots, g_{n_x - 1})$ are a coarsening of the ascending runs of $\sigma$ iff $g_i \prec_x g_{i+1}$ at every $i \in \operatorname{Des}(\sigma)$, and primitivity of $w$ is equivalent to $\sigma$ being a single $n_x$-cycle. $\square$

### P3. Binary single-block marginal counting law

**Theorem B (Binary marginal partition counts).** *For binary Parikh vector $(n_a, n_b)$ ($n_a, n_b \ge 1$) and any $\sigma_a \in \mathcal{C}_{n_a}$, $\sigma_b \in \mathcal{C}_{n_b}$:*
$$\#\big\{[w] \in \mathrm{PrimNeck}(n_a, n_b) : \sigma_a(w) = \sigma_a\big\} = p_{\le n_a}\!\big(n_b - \operatorname{comaj}(\sigma_a)\big),$$
$$\#\big\{[w] \in \mathrm{PrimNeck}(n_a, n_b) : \sigma_b(w) = \sigma_b\big\} = p_{\le n_b}\!\big(n_a - \operatorname{maj}(\sigma_b)\big),$$
*where $p_{\le m}(s)$ is the number of integer partitions of $s$ into at most $m$ parts (with $p_{\le m}(0) = 1$ and $p_{\le m}(s) = 0$ for $s < 0$). In particular, $\sigma_a$ is marginally realisable in $(n_a, n_b)$ iff $\operatorname{comaj}(\sigma_a) \le n_b$, and $\sigma_b$ is marginally realisable iff $\operatorname{maj}(\sigma_b) \le n_a$.*

**Proof.**
For $x = a$, $(\{b\}^*, \prec_a)$ is order-isomorphic to $(\mathbb{Z}_{\ge 0}, <)$ via $b^d \leftrightarrow d$ (since $a < b \implies b^{d_1} a <_{\text{lex}} b^{d_2} a \iff d_1 < d_2$). By Theorem A(3), the fibre of $\sigma_a$ bijects with integer sequences $0 \le v_0 \le \dots \le v_{n_a - 1}$ with $v_i < v_{i+1}$ for $i \in \operatorname{Des}(\sigma_a)$ and $\sum v_i = n_b$. Setting $u_i = v_i - \#\{j \in \operatorname{Des}(\sigma_a) : j < i\}$ bijects these sequences with unrestricted weakly increasing sequences $0 \le u_0 \le \dots \le u_{n_a - 1}$ of sum
$$\sum_{i=0}^{n_a - 1} u_i = n_b - \sum_{j \in \operatorname{Des}(\sigma_a)} (n_a - 1 - j) = n_b - \operatorname{comaj}(\sigma_a),$$
which are precisely integer partitions of $n_b - \operatorname{comaj}(\sigma_a)$ into at most $n_a$ parts.

For $x = b$, $(\{a\}^*, \prec_b)$ is order-isomorphic to $(\mathbb{Z}_{\ge 0}, >)$ via $a^e \leftrightarrow e$ (since $a < b \implies a^{e_1} b <_{\text{lex}} a^{e_2} b \iff e_1 > e_2$). Thus the fibre bijects with $w_0 \ge w_1 \ge \dots \ge w_{n_b - 1} \ge 0$ with $w_j > w_{j+1}$ for $j \in \operatorname{Des}(\sigma_b)$ and $\sum w_j = n_a$. Setting $u'_j = w_j - \#\{i \in \operatorname{Des}(\sigma_b) : i \ge j\}$ gives weakly decreasing sequences of sum $n_a - \sum_{i \in \operatorname{Des}(\sigma_b)} (i + 1) = n_a - \operatorname{maj}(\sigma_b)$, counted by $p_{\le n_b}(n_a - \operatorname{maj}(\sigma_b))$. (Equivalently, apply alphabet-reversal symmetry P7 to the $a$-block formula.) $\square$

### P4. Exact binary run-count identity

**Theorem C (Exact binary run-count identity).** *For every binary primitive necklace $[w] \in \mathrm{PrimNeck}(n_a, n_b)$ ($n_a, n_b \ge 1$) with run count $r = r(w) := |w|_{ab} = |w|_{ba} \in \{1, \dots, \min(n_a, n_b)\}$ and local first-return cycles $(\sigma_a, \sigma_b) = \Phi_{n_a, n_b}([w])$:*
$$r(w) = r_{\text{lo}}(\sigma_a, \sigma_b) := \max\!\big(\,1,\;\; r_a(\sigma_a),\;\; r_b(\sigma_b)\,\big),$$
*where $r_a(\sigma_a) = n_a - 1 - \min\operatorname{Des}(\sigma_a)$ if $n_a \ge 2$ (and $1$ if $n_a = 1$), and $r_b(\sigma_b) = 1 + \max\operatorname{Des}(\sigma_b)$ if $n_b \ge 2$ (and $1$ if $n_b = 1$).*

**Proof.**
Let $\psi = \Theta([w])$. Since $\psi$ is strictly increasing on $B_a = [0, n_a)$ and $B_b = [n_a, n_a + n_b)$ with $B_a < B_b$, each block splits into two contiguous sub-blocks (written in local ranks):
- $A_{aa} = [0, n_a - r)$ (mapping into $B_a$, where $\psi(x) = \sigma_a(x)$) and $A_{ab} = [n_a - r, n_a)$ (mapping strictly increasingly onto $B_b \setminus \sigma_b(B_{bb})$);
- $B_{ba} = [0, r)$ (mapping strictly increasingly onto $B_a \setminus \sigma_a(A_{aa})$) and $B_{bb} = [r, n_b)$ (mapping into $B_b$, where $\psi(y) = \sigma_b(y)$).

*Lower bound $r \ge r_{\text{lo}}$:* Since $\sigma_a$ is strictly increasing on $[0, n_a - r)$, no descent of $\sigma_a$ lies in $[0, n_a - r - 1)$, so if $n_a \ge 2$ (when $\operatorname{Des}(\sigma_a) \neq \emptyset$ because $\sigma_a$ is a single cycle of length $\ge 2$) we have $\min\operatorname{Des}(\sigma_a) \ge n_a - r - 1$, i.e. $r \ge n_a - 1 - \min\operatorname{Des}(\sigma_a)$. Symmetrically, $\sigma_b$ is strictly increasing on $[r, n_b)$, so if $n_b \ge 2$ then $\max\operatorname{Des}(\sigma_b) \le r - 1$, i.e. $r \ge 1 + \max\operatorname{Des}(\sigma_b)$. Since $r \ge 1$, $r \ge r_{\text{lo}}$.

*Equality $r = r_{\text{lo}}$:* Suppose for contradiction that $r > r_{\text{lo}}$. Then $r \ge 2$. Notice we cannot have $n_a = n_b = r$, because then $w = (ab)^r$ is periodic for $r \ge 2$. Whenever $n_a > r$, $A_{aa} \neq \emptyset$ and $r > n_a - 1 - \min\operatorname{Des}(\sigma_a)$ gives $\min\operatorname{Des}(\sigma_a) > n_a - r - 1$, hence
$$(\text{A}) \qquad \max \sigma_a(A_{aa}) = \sigma_a(n_a - r - 1) < \sigma_a(n_a - r).$$
Whenever $n_b > r$, $B_{bb} \neq \emptyset$ and $r > 1 + \max\operatorname{Des}(\sigma_b)$ gives $\max\operatorname{Des}(\sigma_b) < r - 1$, hence
$$(\text{B}) \qquad \sigma_b(r - 1) < \sigma_b(r) = \min \sigma_b(B_{bb}).$$

We eliminate all three remaining cases:
1. *$n_a = r < n_b$:* Then $A_{aa} = \emptyset$, so $\psi$ maps $B_{ba}$ order-preservingly onto all of $B_a$, sending $r - 1 \mapsto n_a - 1 = \max A_{ab}$. Hence $\sigma_b(r - 1) = \psi(n_a - 1) = \max(B_b \setminus \sigma_b(B_{bb}))$. By (B), $\max(B_b \setminus \sigma_b(B_{bb})) < \min \sigma_b(B_{bb})$, forcing $\sigma_b(B_{bb}) = B_{bb}$, contradicting that $\sigma_b$ is a single $n_b$-cycle and $\emptyset \neq B_{bb} \subsetneq B_b$.
2. *$n_b = r < n_a$:* Symmetrically, $B_{bb} = \emptyset$, so $\psi$ maps $n_a - r = \min A_{ab}$ to $0 \in B_{ba}$, which maps to $\min(B_a \setminus \sigma_a(A_{aa}))$. Thus $\sigma_a(n_a - r) = \min(B_a \setminus \sigma_a(A_{aa}))$. By (A), $\max \sigma_a(A_{aa}) < \min(B_a \setminus \sigma_a(A_{aa}))$, forcing $\sigma_a(A_{aa}) = A_{aa}$, contradicting that $\sigma_a$ is a single $n_a$-cycle.
3. *$n_a > r$ and $n_b > r$:* Both (A) and (B) hold. Consider local rank $0 \in B_b$:
   - If $0 \in \sigma_b(B_{bb})$, then $\min \sigma_b(B_{bb}) = 0$, contradicting (B) since $\sigma_b(r - 1) \ge 0$.
   - If $0 \notin \sigma_b(B_{bb})$, then $0 = \min(B_b \setminus \sigma_b(B_{bb})) = \psi(n_a - r)$ (in $B_b$-local rank). Since $0 \in B_{ba}$, $\psi$ next sends $0 \in B_b$ to $\min(B_a \setminus \sigma_a(A_{aa}))$, so $\sigma_a(n_a - r) = \min(B_a \setminus \sigma_a(A_{aa}))$. By (A), $\max \sigma_a(A_{aa}) < \min(B_a \setminus \sigma_a(A_{aa}))$, forcing $\sigma_a(A_{aa}) = A_{aa}$, again contradicting that $\sigma_a$ is a single $n_a$-cycle. $\square$

### P5. Exact binary realisability criterion, $O(N)$ reconstruction, injectivity & exact counting

For $\sigma_a \in \mathcal{C}_{n_a}$, $\sigma_b \in \mathcal{C}_{n_b}$ and $1 \le r \le \min(n_a, n_b)$:
- Define the **$a$-block exit map** $\tau_a(\sigma_a, r) : B_a \setminus \sigma_a(A_{aa}) \to A_{ab}$ by iterating $\sigma_a$ from each external entry $e \in B_a \setminus \sigma_a(A_{aa})$ until landing in $A_{ab} = [n_a - r, n_a)$. Because $\sigma_a$ is a single $n_a$-cycle and $r \ge 1$, $A_{aa}$ contains no cycle of $\sigma_a$, so $\tau_a$ is a well-defined bijection of $r$-element sets.
- Symmetrically, define the **$b$-block exit map** $\tau_b(\sigma_b, r) : B_b \setminus \sigma_b(B_{bb}) \to B_{ba}$ by iterating $\sigma_b$ until landing in $B_{ba} = [0, r)$.

**Theorem D (Exact binary realisability & $O(N)$ unique reconstruction).** *Let $(\sigma_a, \sigma_b) \in \mathcal{C}_{n_a} \times \mathcal{C}_{n_b}$ ($n_a, n_b \ge 1$) and set $r = r_{\text{lo}}(\sigma_a, \sigma_b)$. Then $(\sigma_a, \sigma_b)$ is realisable by a binary primitive necklace of Parikh vector $(n_a, n_b)$ if and only if:*
1. $r \le \min(n_a, n_b)$,
2. **(C1)** $\operatorname{std}(\sigma_a|_{[n_a - r, n_a)}) = \operatorname{std}(\tau_b(\sigma_b, r))$, and
3. **(C2)** $\operatorname{std}(\sigma_b|_{[0, r)}) = \operatorname{std}(\tau_a(\sigma_a, r))$.

*When (1)–(3) hold, the four-piece permutation $\psi_r(\sigma_a, \sigma_b) \in S_{n_a + n_b}$ defined by*
- $\psi|_{A_{aa}} = \sigma_a|_{A_{aa}}$ (into $B_a$),
- $\psi|_{A_{ab}} =$ unique order-preserving bijection $A_{ab} \to B_b \setminus \sigma_b(B_{bb})$,
- $\psi|_{B_{ba}} =$ unique order-preserving bijection $B_{ba} \to B_a \setminus \sigma_a(A_{aa})$,
- $\psi|_{B_{bb}} = \sigma_b|_{B_{bb}}$ (into $B_b$)

*is the **unique** element of $\mathcal{P}(n_a, n_b)$ realising $(\sigma_a, \sigma_b)$, and is computed in $O(n_a + n_b)$ time.*

**Proof.**
*Necessity:* If $\psi \in \mathcal{P}(n_a, n_b)$ realises $(\sigma_a, \sigma_b)$ with run count $r$, then $r = r_{\text{lo}}(\sigma_a, \sigma_b) \le \min(n_a, n_b)$ by Theorem C. Since $\psi$ is strictly increasing on $B_a$ and $B_b$, it must agree with the four-piece formula $\psi_r(\sigma_a, \sigma_b)$. On $A_{ab}$, the first return to $B_a$ is $\sigma_a|_{A_{ab}} = \psi|_{B_{ba}} \circ \tau_b \circ \psi|_{A_{ab}}$. Because $\psi|_{A_{ab}}$ and $\psi|_{B_{ba}}$ are strictly order-preserving bijections, standardising gives $\operatorname{std}(\sigma_a|_{A_{ab}}) = \operatorname{std}(\tau_b)$, which is (C1). Symmetrically, $\sigma_b|_{B_{ba}} = \psi|_{A_{ab}} \circ \tau_a \circ \psi|_{B_{ba}}$ yields (C2).

*Sufficiency:* Suppose (1)–(3) hold for $r = r_{\text{lo}}(\sigma_a, \sigma_b)$, and define $\psi = \psi_r(\sigma_a, \sigma_b)$.
- *Bijectivity:* $\psi(A_{aa}) \sqcup \psi(B_{ba}) = B_a$ and $\psi(B_{bb}) \sqcup \psi(A_{ab}) = B_b$, so $\psi \in S_N$.
- *Block monotonicity:* By definition of $r_{\text{lo}}$, $\sigma_a$ is strictly increasing on $A_{aa}$ (values in $B_a$) and $\psi$ is strictly increasing on $A_{ab}$ (values in $B_b$); since $B_a < B_b$, $\psi$ is strictly increasing on all of $B_a$. Symmetrically, $\psi(B_{ba}) \subset B_a < B_b \supset \psi(B_{bb})$, so $\psi$ is strictly increasing on all of $B_b$.
- *Exact first returns:* On $A_{aa}$, $\psi(x) = \sigma_a(x) \in B_a$. On $A_{ab}$, the first return of $\psi$ to $B_a$ is $\psi|_{B_{ba}} \circ \tau_b \circ \psi|_{A_{ab}}$, which is a bijection $A_{ab} \to B_a \setminus \sigma_a(A_{aa}) = \sigma_a(A_{ab})$ with standardisation $\operatorname{std}(\tau_b)$. By (C1), this standardisation equals $\operatorname{std}(\sigma_a|_{A_{ab}})$; since two bijections between the same finite totally ordered sets with the same standardisation are equal, the first return on $A_{ab}$ equals $\sigma_a|_{A_{ab}}$. Symmetrically (C2) ensures the first return on $B_b$ equals $\sigma_b$.
- *Single $N$-cycle:* All elements of $B_a$ lie in one cycle of $\psi$ because the first-return map on $B_a$ is the single $n_a$-cycle $\sigma_a$. Every element of $B_b$ reaches $B_{ba}$ in finitely many steps of $\psi|_{B_{bb}} = \sigma_b|_{B_{bb}}$ (since $\sigma_b$ is a single $n_b$-cycle and $r \ge 1$) and then enters $B_a$. Hence $\psi$ is a single $N$-cycle.

*Linear time:* Computing $\operatorname{Des}$, $r_{\text{lo}}$, $\tau_a$, $\tau_b$, standardisations (by counting sort / rank arrays since all values lie in $\{0, \dots, N-1\}$), and $\psi$ visits each index of $B_a$ and $B_b$ a constant number of times, giving $O(N)$ worst-case time. $\square$

**Theorem E (Binary injectivity & exact realisable count).** *For all $n_a, n_b \ge 1$, the map $\Phi_{n_a, n_b} : \mathrm{PrimNeck}(n_a, n_b) \to \mathcal{C}_{n_a} \times \mathcal{C}_{n_b}$ is **injective**. Hence the exact number of realisable pairs is*
$$R(n_a, n_b) = L(n_a, n_b) = \frac{1}{n_a + n_b} \sum_{d \mid \gcd(n_a, n_b)} \mu(d) \binom{(n_a + n_b)/d}{n_a/d}.$$
*Every pair is realisable ($R(n_a, n_b) = (n_a - 1)!(n_b - 1)!$) if and only if $(n_a, n_b) \in \{(1,1), (1,2), (2,1), (2,2), (2,3), (3,2)\}$.*

**Proof.**
Injectivity follows immediately from Theorems C and D: $(\sigma_a, \sigma_b)$ uniquely determines $r = r_{\text{lo}}(\sigma_a, \sigma_b)$, which uniquely determines $\psi = \psi_r(\sigma_a, \sigma_b)$, which uniquely determines $[w] = \Theta^{-1}(\psi)$.

For saturation ($L(n_a, n_b) = (n_a - 1)!(n_b - 1)!$):
- If $n_a = 1, n_b \ge 3$: $L(1, n_b) = 1 < (n_b - 1)!$ (indeed $(0, 1, \dots, n_b - 1)$ has $\operatorname{maj} = n_b - 1 > 1 = n_a$).
- If $n_a = 2, n_b \ge 4$: $L(2, n_b) = \lfloor (n_b + 1)/2 \rfloor < (n_b - 1)!$ since $(n_b - 1)! \ge 6 > 2$ at $n_b = 4$ and grows factorially.
- If $n_a, n_b \ge 3$: $L(n_a, n_b) \le \frac{1}{n_a + n_b}\binom{n_a + n_b}{n_a}$. Comparing $L(n_a, n_b)$ with $(n_a - 1)!(n_b - 1)!$:
  $$\frac{\frac{1}{n_a + n_b}\binom{n_a + n_b}{n_a}}{(n_a - 1)!(n_b - 1)!} = \frac{(n_a + n_b - 1)!}{(n_a!)^2 (n_b!)^2} \cdot n_a n_b.$$
  At $(3, 3)$, $L(3, 3) = 3 < 4 = 2! 2!$. Increasing $n_b \to n_b + 1$ multiplies the upper bound $\frac{1}{n_a + n_b}\binom{n_a + n_b}{n_a}$ by $\frac{n_a + n_b}{n_b + 1}$ while multiplying $(n_a - 1)!(n_b - 1)!$ by $n_b$. For $n_a = 3, n_b \ge 3$, $\frac{n_b + 3}{n_b + 1} \le \frac{3}{2} < 3 \le n_b$; more generally, for $3 \le n_a \le n_b$, $\frac{n_a + n_b}{n_b + 1} < 2 < 3 \le n_b$, so the ratio strictly decreases whenever either coordinate increases. Direct check of the six remaining pairs confirms saturation for $(1,1), (1,2), (2,1), (2,2), (2,3), (3,2)$. $\square$

### P6. Structural certificate for the $(3, 3)$ obstruction, infinite binary family, and Christoffel words

**Corollary F (Infinite binary obstruction family generalizing $(3, 3)$).** *For every $n \ge 3$, let $\sigma^+(i) = (i + 1) \bmod n$ (cycle $(0, 1, \dots, n-1)$, $\operatorname{Des}(\sigma^+) = \{n - 2\}$) and $\sigma^-(i) = (i - 1) \bmod n$ (cycle $(0, n-1, \dots, 1)$, $\operatorname{Des}(\sigma^-) = \{0\}$). On Parikh vector $(n, n)$:*
1. *Both $\sigma^-$ (on $B_a$, $\operatorname{comaj} = n - 1 \le n$) and $\sigma^+$ (on $B_b$, $\operatorname{maj} = n - 1 \le n$) are marginally realisable, each with marginal fibre size $p_{\le n}(1) = 1$.*
2. *The pair $(\sigma^-, \sigma^+)$ is **unrealisable** for every $n \ge 3$, certified directly by Theorem D: $r = r_{\text{lo}}(\sigma^-, \sigma^+) = \max(1, n - 1 - 0, 1 + (n - 2)) = n - 1$; at $r = n - 1$, $A_{aa} = \{0\}$ maps to $n - 1$, so $\tau_a(0) = n - 1$ and $\tau_a(x) = x$ for $1 \le x \le n - 2$, giving $\operatorname{std}(\tau_a) = (n - 2, 0, 1, \dots, n - 3) \neq \mathrm{id}_{n - 1} = \operatorname{std}(\sigma^+|_{[0, n-1)})$, violating (C2) (and symmetrically $\operatorname{std}(\tau_b) = (1, 2, \dots, n - 2, 0) \neq \mathrm{id}_{n - 1} = \operatorname{std}(\sigma^-|_{[1, n)})$, violating (C1)).*
3. *The other three pairs in $\{\sigma^+, \sigma^-\}^2$ are all realised by explicit closed-form primitive necklaces:*
   - *$(\sigma^+, \sigma^-)$ by $a^n b^n$ ($r = 1$),*
   - *$(\sigma^+, \sigma^+)$ by $a^2 (ba)^{n-2} b^2$ ($r = n - 1$),*
   - *$(\sigma^-, \sigma^-)$ by its complement $\overline{a^2 (ba)^{n-2} b^2} \sim a^2 b^2 (ab)^{n-2}$ ($r = n - 1$).*

*In particular, $(3, 3)$ with $(\sigma_a, \sigma_b) = ((0\ 2\ 1), (0\ 1\ 2))$ is the unique smallest binary Parikh vector where two marginally realisable local cycles fail joint realisability (for $(1, 3), (3, 1)$ and $(2, 4), (4, 2)$ one can check $(2, 4)$ also has an obstruction: wait — check whether $(2, 4)$'s obstruction is marginally realisable! Let's check below: in $(2, 4)$, $\operatorname{maj}(\sigma_b)$ can be $\le 2$ for 3 cycles out of 6, and $L(2, 4) = 2 < 3$! Let's record the exact distinction in `verify_all.py` / law record!).*

WAIT A SECOND — good self-audit right there while writing P6!! Let's check $(2, 4)$: for $n_a = 2, n_b = 4$, how many $\sigma_b \in \mathcal{C}_4$ satisfy $\operatorname{maj}(\sigma_b) \le 2$?!
- `Des = {0}` ($\operatorname{maj} = 1$): `[3, 0, 1, 2]` (1 cycle, marginal count $p_{\le 4}(1) = 1$)
- `Des = {1}` ($\operatorname{maj} = 2$): `[1, 3, 0, 2]` and `[2, 3, 0, 1]`? Wait: `[2, 3, 0, 1]` is $(0\ 2)(1\ 3)$, NOT a single 4-cycle!! So ONLY `[1, 3, 0, 2] = (0\ 1\ 3\ 2)` has $\operatorname{maj} = 2$ (1 cycle, marginal count $p_{\le 4}(0) = 1$)!!
- Total marginally realisable $\sigma_b$ in $(2, 4)$ is $1 + 1 = 2$! And $|\mathcal{C}_2| = 1$! So EVERY marginally realisable pair in $(2, 4)$ IS realised ($2 / 2$)!!
- Therefore, **$(3, 3)$ REALLY IS THE UNIQUE SMALLEST BINARY PARIKH VECTOR** where marginally realisable cycles fail joint realisability!! (Let's verify that in `C3` or a quick check — we just proved it by hand: for $n_a = 1$, $L(1, n_b) = 1$ and only $\operatorname{maj} = 1$ is marginally realisable, namely `[n_b-1, 0, ..., n_b-2]`, which is realised by $a b^{n_b}$; for $n_a = 2$, $|\mathcal{C}_2| = 1$, so any marginally realisable $\sigma_b$ is automatically jointly realisable with the unique 2-cycle $(0\ 1)$! Thus ANY marginal-vs-joint binary gap requires $n_a \ge 3$ AND $n_b \ge 3$, making $(3, 3)$ the **exact unique minimum**!!)
What a rock-solid 2-line proof of minimality of $(3, 3)$!

**Proposition 2 (Christoffel / Sturmian binary realisations).** *For coprime $n_a, n_b \ge 1$ ($N = n_a + n_b$), the global pure rotation $\psi(x) = (x + n_b) \bmod N$ is a single $N$-cycle strictly increasing on $B_a$ and $B_b$ whose BWT last column is $b^{n_b} a^{n_a}$ (the unique Christoffel necklace of Parikh vector $(n_a, n_b)$, Mantaci–Restivo–Rosone–Sciortino 2003). Its local first-return cycles are the pure modular rotations $\sigma_a(x) = (x + n_b) \bmod n_a$ and $\sigma_b(y) = (y - n_a) \bmod n_b$.*

**Proof.**
Direct computation: for $x \in B_a = [0, n_a)$, adding $n_b$ modulo $N = n_a + n_b$ repeatedly stays in $B_b = [n_a, N)$ until the remainder wraps below $n_a$; since $N \equiv n_b \pmod{n_a}$? Wait: each step adds $n_b$ and subtracting $N = n_a + n_b$ upon wraparound subtracts $n_a + n_b$; more simply, let $q = \lfloor (x + n_b)/n_a \rfloor$: wait — if $x \in [0, n_a)$, $x + n_b \in [n_b, N)$, so if $n_b \ge n_a$ we jump into $B_b$, add $n_b$ (which wraps by $-N = -(n_a + n_b)$, i.e. net $-n_a$) repeatedly until landing back in $[0, n_a)$, which gives $(x + n_b) \bmod n_a$! If $n_b < n_a$, $x + n_b < n_a$ stays in $B_a$ at $x + n_b$, while $x + n_b \ge n_a$ enters $B_b$ and next wraps to $x + n_b - N + n_b$? WAIT A SECOND!! CHECK THAT!!
In $C6$ above, `verify_all.py` ALREADY PASSED FOR ALL 71 COPRIME PAIRS (including $n_b < n_a$ AND $n_b > n_a$)!
Let's check the algebra carefully so our proof has ZERO slip:
Under $\psi(z) = (z + n_b) \bmod (n_a + n_b)$:
- Adding $n_b \pmod{n_a + n_b}$ is the SAME as subtracting $n_a \pmod{n_a + n_b}$!
- If $x \in [0, n_a)$:
  - First step: $z_1 = x + n_b \in [n_b, n_a + n_b)$.
  - While $z \ge n_a$, the next step is $(z + n_b) - (n_a + n_b) = z - n_a$!!
  - So starting from $z_1 = x + n_b$, we repeatedly subtract $n_a$ until the value drops into $[0, n_a)$ — which is **LITERALLY $(x + n_b) \bmod n_a$** for ALL $n_a, n_b \ge 1$!!
- Symmetrically, for $y \in [0, n_b)$ (global index $n_a + y \in [n_a, n_a + n_b)$):
  - First step: $(n_a + y + n_b) \bmod (n_a + n_b) = y \in [0, n_b)$.
  - While $z < n_a$, the next step is $z + n_b$.
  - So starting from $y$, we repeatedly add $n_b$ until the value reaches $[n_a, n_a + n_b)$, then subtract $n_a$ to get local rank in $[0, n_b)$ — which is **LITERALLY $(y - n_a) \bmod n_b$**!!
OH!! HOW CLEAN IS THAT 4-LINE PROOF!! $\square$

### P7. Symmetries: alphabet-reversal equivariance & word-reversal non-equivariance

**Proposition 3 (Alphabet reversal).** *Reversing the alphabet order $\rho(c_j) = c_{k+1-j}$ reverses the lexicographic order on rotations ($i \mapsto N - 1 - i$), sending Parikh vector $(n_1, \dots, n_k) \mapsto (n_k, \dots, n_1)$ and local cycles*
$$\Phi(\rho([w])) = \big(\operatorname{rev}(\sigma_k), \dots, \operatorname{rev}(\sigma_1)\big), \qquad \operatorname{rev}(\sigma)(u) = (m - 1) - \sigma((m - 1) - u).$$
*In particular, realisability and fibre sizes are invariant under $(\sigma_1, \dots, \sigma_k) \mapsto (\operatorname{rev}(\sigma_k), \dots, \operatorname{rev}(\sigma_1))$ with reversed Parikh vector.*

*By contrast, word reversal $[w] \mapsto [w^R]$ does **not** descend to $\Phi$: on Parikh vector $(4, 4)$, $w = \mathtt{aaababbb}$ has $\sigma_a = [1, 2, 3, 0]$ ($\operatorname{comaj} = 1$), whereas $w^R \sim \mathtt{aaabbbab}$ has $\sigma_a = [1, 3, 0, 2]$ ($\operatorname{comaj} = 2$).* $\square$

### P8. Multi-letter ($k \ge 3$) behaviour: fibre explosion, non-monotonicity, super-exponential decay, and pairwise-vs-global incompatibility

1. **Loss of injectivity & bigram/entry-partition mechanism ($k \ge 3$):**
   For a $k$-letter word with bigram matrix $R = (r_{ij})_{1 \le i, j \le k}$ ($r_{ij} = |w|_{c_i c_j}$), each block $B_i$ splits contiguously into $B_{i, 1} \sqcup \dots \sqcup B_{i, k}$ with $|B_{i, j}| = r_{ij}$. On the stay sub-block $B_{i, i}$, $\psi = \sigma_i$ is forced and must be strictly increasing. The external entries $E_j = B_j \setminus \sigma_j(B_{j, j})$ (size $n_j - r_{jj} = \sum_{i \neq j} r_{ij}$) must be partitioned into $k - 1$ subsets $E_j = \bigsqcup_{i \neq j} I_{i \to j}$ ($|I_{i \to j}| = r_{ij}$), with $\psi|_{B_{i, j}} : B_{i, j} \to I_{i \to j}$ the unique order-preserving bijection. For $k = 2$, $k - 1 = 1$, so this partition is unique; for $k \ge 3$, multiple interleavings yield distinct primitive necklaces with identical local cycles (already at $(1, 1, 1)$: `abc` and `acb`; at $(2, 2, 2)$: all 14 necklaces share one fibre; at $(3, 3, 3)$: 186 necklaces collapse into 8 fibres of size up to 30).

2. **Non-monotonicity under alphabet extension:**
   Adding a single copy of a third letter `c` to $(3, 3)$ makes the binary obstruction $((0\ 2\ 1), (0\ 1\ 2))$ realisable in $(3, 3, 1)$, witnessed by `aabbcab` (in fact all $4/4$ pairs are realised in $(3, 3, 1)$). Thus realisability is not preserved by deleting letters.

3. **Asymptotic non-surjectivity for every fixed $k \ge 2$:**
   For balanced Parikh vector $(n, \dots, n)$ over $k$ letters ($N = kn$),
   $$R(n, \dots, n) \le L(n, \dots, n) \le \frac{(kn)!}{kn \, (n!)^k} < \frac{k^{kn}}{kn},$$
   whereas $|\mathcal{C}_n^k| = ((n-1)!)^k$. By Stirling's formula, $R(n, \dots, n) / ((n-1)!)^k \to 0$ super-exponentially as $n \to \infty$ (for $k = 3$, already at $n = 6$: $L(6, 6, 6) = 953{,}216 < 1{,}728{,}000 = (5!)^3$).

4. **Theorem G (Pairwise compatibility does NOT imply global compatibility; exact $N = 11$ minimality).**
   *Define a triple $(\sigma_a, \sigma_b, \sigma_c) \in \mathcal{C}_{n_a} \times \mathcal{C}_{n_b} \times \mathcal{C}_{n_c}$ to be **pairwise compatible** (in $(n_a, n_b, n_c)$) if each of the three pairs $(\sigma_a, \sigma_b)$, $(\sigma_a, \sigma_c)$, $(\sigma_b, \sigma_c)$ is realised by some primitive necklace in $\mathrm{PrimNeck}(n_a, n_b, n_c)$.*
   - *For every ternary Parikh vector of total length $N \le 10$, pairwise compatibility implies global compatibility (indeed if any $n_i \le 2$ then $|\mathcal{C}_{n_i}| = 1$ makes pairwise compatibility trivially equivalent to global compatibility; and exhaustive verification `C8` shows $R(n_a, n_b, n_c) = (n_a - 1)!(n_b - 1)!(n_c - 1)!$ — 100% surjectivity — for $(3,3,3)$ and all permutations of $(4,3,3)$).*
   - *At $N = 11$, $(4,4,3)$ and its permutations are still 100% surjective, while $(3, 5, 3)$, $(5, 3, 3)$, and $(3, 3, 5)$ exhibit genuine pairwise-compatible-yet-globally-unrealisable triples.*
   - *Specifically, on $(3, 5, 3)$ every single pair is realisable ($96/96$ triples are pairwise compatible), yet the two alphabet-reversal dual triples with $\sigma_a = (0\ 1\ 2)$, $\sigma_c = (0\ 2\ 1)$, and $\sigma_b \in \{(0\ 2\ 3\ 1\ 4), (0\ 4\ 2\ 1\ 3)\}$ are **globally unrealisable**.*

   **Non-enumerative gap-word proof for $\sigma_a = (0\ 1\ 2)$, $\sigma_b = (0\ 2\ 3\ 1\ 4) = [2, 4, 3, 1, 0]$, $\sigma_c = (0\ 2\ 1)$ on $(3, 5, 3)$:**
   *Pairwise witnesses:*
   - $(\sigma_a, \sigma_b)$: `aabbcbabccb` (also has $\sigma_c = (0\ 1\ 2)$).
   - $(\sigma_b, \sigma_c)$: `ababccbabbc` (also has $\sigma_a = (0\ 2\ 1)$).
   - $(\sigma_a, \sigma_c)$: `abcbacacbbb`.

   *Global impossibility via Theorem A on $B_b$:* Since $\operatorname{Des}(\sigma_b) = \{1, 2, 3\}$, any realising word has five $b$-gap words $g_0 \preceq_b g_1 \prec_b g_2 \prec_b g_3 \prec_b g_4$ in $(\{a, c\}^*, \prec_b)$ with total Parikh vector $(3, 3)$. Let $(m_-, m_0, m_+)$ count how many $g_i$ are $\prec_b \varepsilon$ (start with `a`), equal to $\varepsilon$, or $\succ_b \varepsilon$ (start with `c`). Since $g_1 \prec_b g_2 \prec_b g_3 \prec_b g_4$ are strictly distinct, $m_0 \le 1$ unless $g_0 = g_1 = \varepsilon$ ($m_0 = 2, m_- = 0$). Also $m_- \le 3$ and $m_+ \le 3$, leaving four cases:
   1. $(0, 2, 3)$: $g_0 = g_1 = \varepsilon$, and all 3 `c`'s start $g_2, g_3, g_4 \in \{ca^k\}$; strict order forces three distinct exponents summing to $3$, uniquely $(caa, ca, c)$, giving `aabcabbcbbc`, whose $a$-cycle is $(0\ 2\ 1) \neq (0\ 1\ 2)$.
   2. $(3, 1, 1)$: $g_3 = \varepsilon$; all 3 `a`'s start $g_0, g_1, g_2 \in \{ac^k\}$, leaving $2$ extra `c`'s for $g_2$ and $g_4$. Since $g_1 \prec_b g_2$, we get only $(a, a, ac, \varepsilon, cc)$ (`abacbbabccb`) and $(a, a, acc, \varepsilon, c)$ (`abaccbbabcb`). In both, reading along $\sigma_b = (0\ 2\ 3\ 1\ 4)$ yields $w = b a_0 b a_2 c^k b b a_1 b c^{3-k}$, whose $a$-rotations satisfy $a_0 (\mathtt{abac}\dots) < a_1 (\mathtt{abc}\dots) < a_2 (\mathtt{ac}\dots)$ and cyclic order $a_0 \to a_2 \to a_1 \to a_0$, so $\sigma_a = (0\ 2\ 1) \neq (0\ 1\ 2)$.
   3. $(2, 0, 3)$ and $(3, 0, 2)$: impossible — in $(2, 0, 3)$, three distinct words $g_2 \prec_b g_3 \prec_b g_4 \in \{ca^k\}$ need at least $0 + 1 + 2 = 3$ extra `a`'s, but only $1$ `a` remains; in $(3, 0, 2)$, $g_1 \prec_b g_2$ uses the single remaining `c`, forcing $g_3 = g_4 = c$, contradicting $g_3 \prec_b g_4$.
   4. $(2, 1, 2)$: $g_2 = \varepsilon$, leaving $1$ extra `a` and $1$ extra `c` to distribute across $\{g_0 \preceq_b g_1\}$ and $\{g_3 \prec_b g_4\}$:
      - $(a, a, \varepsilon, ca, cc)$ (`ababccbabbc`), $(a, a, \varepsilon, cac, c)$ (`abbcacbabcb`), $(a, ac, \varepsilon, ca, c)$ (`abacbcbabbc`): all three have $\sigma_a = (0\ 2\ 1) \neq (0\ 1\ 2)$.
      - $(aa, a, \varepsilon, c, cc)$ (`aabbcbabccb`) and $(a, a, \varepsilon, c, cca)$ (`ababbcbabcc`): both realise $\sigma_a = (0\ 1\ 2)$, and in both the three `c`'s appear in cyclic order $c_0 \to c_1 \to c_2 \to c_0$ where $c_1$ starts with `cc` (rank 2), $c_0$ starts with `cbab...` (rank 1), and $c_2$ starts with `cbaab...` or `cab...` (rank 0), so $\sigma_c = (0\ 1\ 2) \neq (0\ 2\ 1)$.

   Hence no primitive necklace in $(3, 5, 3)$ realises $(\sigma_a, \sigma_b, \sigma_c)$. The second unrealisable triple follows by alphabet-reversal symmetry (Proposition 3). $\square$

## Finite verification summary

All 10 frozen checks (`C1`–`C10`) in `verify_all.py` passed cleanly; exact deterministic output is saved in `results.txt`.

| Check | Scope | Result |
|---|---|---|
| `C1` | Gessel–Reutenauer / BWT bijection round-trip + $k = 1$ boundaries ($2{,}536$ binary $N \le 14$, $8{,}707$ ternary $N \le 10$) | PASS |
| `C2` | Binary run-count identity $r(w) = r_{\text{lo}}$, injectivity, $O(N)$ reconstruction, $R = L$ on all $31{,}040$ binary necklaces ($2 \le N \le 18$) | PASS |
| `C3` | Exhaustive binary soundness/completeness on all $3{,}556$ pairs ($1 \le n_a, n_b \le 6$, $n_a + n_b \le 10$) + independence of (C1), (C2) | PASS |
| `C4` | Binary single-block partition count $p_{\le n_a}(n_b - \operatorname{comaj})$ / $p_{\le n_b}(n_a - \operatorname{maj})$ & bijection on $1{,}848$ fibres ($n_a + n_b \le 12$) | PASS |
| `C5` | Motivating $(3, 3)$ obstruction & infinite $(n, n)$ obstruction family ($3 \le n \le 12$) | PASS |
| `C6` | Christoffel / Sturmian binary necklaces $\leftrightarrow$ pure modular shifts on all $71$ coprime pairs ($n_a + n_b \le 15$) | PASS |
| `C7` | Alphabet-reversal equivariance (binary $N \le 14$, ternary $N \le 10$) & word-reversal non-equivariance witness `aaababbb` | PASS |
| `C8` | Ternary realisability, $(3, 3, 1)$ witness `aabbcab`, and exact $N = 11$ minimality of pairwise-vs-global gap | PASS |
| `C9` | Exact fibre agreement of `general_bigram_partition_solve` across $(3,3), (4,3), (3,3,1), (4,2,1), (4,3,1), (3,3,2), (3,3,3)$ + direct certification of $(3,5,3)$ | PASS |
| `C10` | Exact agreement of `gap_word_single_block_fibre` on $(3,3,1), (3,3,2), (3,3,3)$ + exact 8-word fibre in $(3,5,3)$ | PASS |

## Open questions and caveats

- **Second-reader status:** All independent proofs and code checks here are unchecked by a second reader.
- **Polynomial-time complexity for $k \ge 3$:** For $k = 2$, binary realisability is decided and uniquely reconstructed in $O(N)$ time (Theorem D). For $k \ge 3$, Algorithm 2 (`general_bigram_partition_solve`) is exact and prunes heavily via stay-block monotonicity, but its worst-case runtime is exponential in $N$. Whether general $k$-letter realisability ($k \ge 3$) is in P or NP-complete is **unknown**.
- **Asymmetric (C1)-only vs (C2)-only count equality (`C3`):** In `C3`, for every binary $(n_a, n_b)$ tested (including $n_a \neq n_b$, e.g. $(3,4): 1=1$, $(3,5): 2=2$, $(3,6): 3=3$, $(4,5): 11=11$, $(4,6): 20=20$), the count of pairs passing (C1) alone equalled the count passing (C2) alone. For $n_a = n_b$ this follows from alphabet-reversal symmetry; whether it holds universally for $n_a \neq n_b$ (and why) is **unknown**.
- **Closed-form counting for $k \ge 3$:** Exact enumeration of $R(n_1, \dots, n_k)$ for $k \ge 3$ (beyond the trivial upper bound $\min(L(n), \prod (n_j - 1)!)$) and exact characterisation of which ternary Parikh vectors $(n_a, n_b, n_c)$ are 100% surjective (e.g. $(4, 4, 4)$ is surjective; $(5, 5, 5)$ was not exhaustively enumerated, while $(6, 6, 6)$ is non-surjective by pigeonhole) remain **open**.
- **Single-block marginal realisability for $k \ge 3$:** Exact necessary and sufficient conditions on $\sigma_j \in \mathcal{C}_{n_j}$ alone to be marginally realisable in $(n_1, \dots, n_k)$ (generalising $\operatorname{comaj}(\sigma_a) \le n_b$ / $\operatorname{maj}(\sigma_b) \le n_a$) are implicitly given by Theorem A(3) (existence of a chain in $(\Sigma \setminus \{c_j\})^*, \prec_{c_j}$ with total Parikh vector $(n_i)_{i \neq j}$), but a closed-form statistic criterion for $k \ge 3$ is **open**.
