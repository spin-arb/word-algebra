# Multi-letter gluing, pairwise compatibility, and block refinement of local first-return cyclic orders

**Investigation:** `transformations-and-realisations--multi-letter-cyclic-order-gluing`  
**Programme:** `transformations-and-realisations`  
**Mechanism:** `bwt:multi-letter-local-cyclic-gluing`  
**Claimed library paths:**
- `library/laws/multi-letter-local-cyclic-compatibility.md`
- `library/constructions/local-cyclic-block-refinement.md`

---

## 1. Frozen setup, question, hypotheses, and budget

### Bounded question

Let $A = \{a_1 < a_2 < \dots < a_k\}$ be a totally ordered alphabet ($k \ge 1$) and $\mathbf{n} = (n_1, \dots, n_k) \in \mathbb{Z}_{>0}^k$ a Parikh vector of total length $n = \sum_{r=1}^k n_r$. Partition $[n] = \{0, \dots, n-1\}$ into consecutive first-letter blocks $B_1, \dots, B_k$ of sizes $n_1, \dots, n_k$ ($B_r = [s_r, s_r + n_r - 1]$). Let $\operatorname{GR}(\mathbf{n})$ be the set of single $n$-cycles $\sigma \in S_n$ that are strictly increasing on each block $B_r$ (equivalently, $\operatorname{Des}(\sigma) \subseteq \{s_2 - 1, \dots, s_k - 1\}$). By the Gessel–Reutenauer bijection (equivalently, the BWT forward shift / FL-mapping), $\operatorname{GR}(\mathbf{n})$ is in bijection with primitive necklaces $\mathcal{N}_{\text{prim}}(\mathbf{n})$ of Parikh vector $\mathbf{n}$.

For each $r \in \{1, \dots, k\}$, the **local first-return cycle** $\rho_r(\sigma) \in C_{n_r}$ is the standardisation to $[n_r]$ of the first-return map $\sigma|_{B_r}: B_r \to B_r$. Let $\Phi_{\mathbf{n}}: \operatorname{GR}(\mathbf{n}) \to \prod_{r=1}^k C_{n_r}$ be the profile map $\sigma \mapsto (\rho_1(\sigma), \dots, \rho_k(\sigma))$.

For $k \ge 3$ ordered letters, we ask:
1. **Induced two-block monotonicity (ITBM):** Given $\sigma \in \operatorname{GR}(\mathbf{n})$ and a subset $S \subset A$ of size $2$, when is the induced first-return map $\sigma|_{B_S}$ strictly increasing on each of its two blocks? Does monotonicity fail for every alphabet position of the omitted letter(s)?
2. **Pairwise binary realisability (PBR) vs global realisability:**
   - Does PBR ($\Phi_{(n_r, n_s)}^{-1}(\rho_r, \rho_s) \neq \emptyset$ for every $r < s$) imply global realisability ($\Phi_{\mathbf{n}}^{-1}(\boldsymbol{\rho}) \neq \emptyset$)? If not, what is the smallest Borromean / global-only obstruction and its structural certificate?
   - Conversely, does global realisability imply PBR? If not, can a binary-unrealisable pair — in particular the motivating $(3,3)$ obstruction $(\rho_a, \rho_b) = ((0\ 2\ 1), (0\ 1\ 2))$ — be **catalysed** into global realisability by adjoining a third letter $c$, and how does catalysis depend on the alphabet position of $c$ ($c < a < b$, $a < c < b$, $a < b < c$) and its multiplicity $n_c$?
3. **Structural impossibility certificates:** Beyond enumeration, what structural invariants (descent-budget / comaj–maj inequalities, block-transition / run-length constraints) certify unrealisability for both the binary $(3,3)$ obstruction and multi-letter obstructions?
4. **Block coarsening / refinement transport:** Under an order-preserving surjection $\pi: A \twoheadrightarrow A'$ merging contiguous blocks, how do $\operatorname{GR}(\mathbf{n})$ and local profiles transport between $\mathbf{n}$ and the coarsened Parikh vector $\mathbf{N}$?
5. **Exact reference algorithms:** Construct a direct assembly/fibre-enumeration algorithm for $\Phi_{\mathbf{n}}^{-1}(\boldsymbol{\rho})$ and verify it against exhaustive necklace enumeration.

### Classical precedents (checked before claiming novelty)

- **Gessel & Reutenauer (1993)**, *"Counting permutations with given cycle structure and descent set"*, J. Combin. Theory Ser. A 64(2), 189–215 (bibliographic metadata located via search; full PDF not vendored): establishes the fundamental bijection between multisets of primitive necklaces of Parikh vector $\mathbf{n}$ and permutations $\sigma \in S_n$ with $\operatorname{Des}(\sigma) \subseteq \{s_2 - 1, \dots, s_k - 1\}$ (and cycle type matching necklace lengths).
- **Burrows & Wheeler (1994)** and **Mantaci, Restivo, Rosone & Sciortino (2007)**, *"An extension of the Burrows–Wheeler Transform"*, Theor. Comput. Sci. 387(3), 298–312 (and the 2025 Manzini Festschrift survey, OASIcs Vol. 131): standard permutation (LF-mapping) and inverse standard permutation (FL-mapping $\Psi = \sigma$) as a union of partial order-preserving bijections on first-letter blocks; characterisation of BWT images by cycle count.
- **Interval Exchange Transformations and Rauzy induction** (e.g., first-return maps of piecewise order-preserving bijections on partitioned intervals; see Dolce & Perrin / extended branching Rauzy induction literature): the discrete first-return map $\sigma|_S$ is the finite analogue of inducing an IET on a union of subintervals.
- **Lothaire trilogy** (`sources/registry.tsv`): `cow` Ch. 5 (Lyndon words) & Ch. 10 (Rearrangements); `acow` Ch. 2 (Sturmian/Christoffel words, whose BWT is perfectly clustering) & Ch. 11 (Statistics on permutations and words: descents, major index, cycles); `appcw` Ch. 2 & Ch. 9.
- **Provenance of the specific motivating question:** `lmmx/mibz2` (`docs/journal/2026-12-05-algebra-of-computational-structures/parallel-research-directions-decision.md`), as pure constructive combinatorics on words.

No novelty is claimed for the Gessel–Reutenauer / BWT bijection or standard descent/major-index statistics; the contribution targets the multi-letter gluing, pairwise-vs-global separation (Borromean obstructions and third-letter catalysis), induced two-block monotonicity laws, block-refinement transport, structural certificates, and exact reference algorithms.

### Frozen hypotheses (stated prior to experiments)

- **H1 (Failure of ITBM across all omitted-letter positions):** Induced two-block first-return maps $\sigma|_{\{x,y\}}$ need not be block-increasing, regardless of whether the omitted letter is smallest, middle, or largest in $A$.
- **H2 (Third-letter catalysis of `((0 2 1), (0 1 2))` on $(3,3)$):** Adjoining a third letter $c$ can render the binary-forbidden pair $((0\ 2\ 1), (0\ 1\ 2))$ globally realisable, with exact behaviour depending on the alphabet position of $c$ ($c < a < b$, $a < c < b$, $a < b < c$) and $n_c$.
- **H3 (Borromean / global-only obstructions):** PBR does not imply global realisability for $k \ge 3$; there exist triples $(\rho_a, \rho_b, \rho_c)$ whose three binary pairs are all realisable while the triple has empty global fibre.
- **H4 (Structural descent-budget / comaj–maj certificates):** For binary words, local return cycles correspond to Gessel–Reutenauer standard permutations of run-length necklaces, giving exact $\operatorname{comaj}(\rho_a)$ / $\operatorname{maj}(\rho_b)$ lower bounds and fibre formulas; for $k \ge 3$, generalised descent-set / return-word constraints certify both binary and multi-letter obstructions without brute force.
- **H5 (Block coarsening / refinement transport):** Contiguous block merging induces an exact embedding $\operatorname{GR}(\mathbf{N}) \hookrightarrow \operatorname{GR}(\mathbf{n})$ under which refined local cycles are first-return restrictions of coarsened local cycles, contrasting sharply with letter-erasing or letter-merging word morphisms.

### Finite effort budget and decision rules

- **Exhaustive binary domain:** all $(n_a, n_b)$ with $n_a, n_b \ge 1$ and $n_a + n_b \le 12$ (plus targeted checks up to $n = 14$).
- **Exhaustive ternary domain:** all $(n_a, n_b, n_c)$ with $n_a, n_b, n_c \ge 1$ and $n_a + n_b + n_c \le 9$, plus full catalysis sweeps for $(3,3,n_c)$ and permutations thereof for $n_c \in \{1, 2, 3\}$ and targeted $(3,3,3)$ ($n = 9$) and $(4,3,3)$ / $(3,3,2,2)$ checks.
- **Quaternary checks:** targeted Parikh vectors with $k = 4$, $n \le 9$ (including $(2,2,2,2)$ and $(3,3,1,1)$) to test 3-wise vs 4-wise compatibility.
- **Proof obligation:** Every general law stated as `independently-proved` must have a complete, self-contained mathematical proof; any pattern seen only in finite domains is strictly marked `computational-evidence` or `conjecture`. Forward and inverse constructions, empty/boundary cases ($k = 1$, $n_r = 1$, $n_r = 2$), and solver cross-validation against exhaustive enumeration must all pass with zero discrepancies.

---

## 2. Append-only investigation log

### Proof P1: Return-Word Descent-Code Theorem

**Statement.** Fix any alphabet $A = \{a_1 < \dots < a_k\}$, Parikh vector $\mathbf{n} = (n_1, \dots, n_k)$, and letter $r \in A$. For any primitive circular word $w$ of Parikh vector $\mathbf{n}$, cut $w$ at the $n_r$ occurrences of $r$ to write $w \sim r u_0 r u_1 \cdots r u_{n_r - 1}$ with $u_t \in (A \setminus \{r\})^*$. Define the total order $\prec_r$ on $(A \setminus \{r\})^*$ by
$$u \prec_r v \iff u r <_{\mathrm{lex}} v r.$$
Then the lexicographic order on the $n_r$ rotations of $w$ beginning with $r$ coincides with the lexicographic order on the $n_r$ cyclic rotations of the word $U_r(w) = (u_0, u_1, \dots, u_{n_r - 1})$ over the totally ordered alphabet $((A \setminus \{r\})^*, \prec_r)$. Consequently, $\rho_r \in C_{n_r}$ is the local first-return cycle of $w$ on $B_r$ if and only if the words assigned to the $n_r$ sorted ranks $0 < 1 < \dots < n_r - 1$ satisfy
$$u(0) \preceq_r u(1) \preceq_r \dots \preceq_r u(n_r - 1), \quad\text{with strict inequality } u(i) \prec_r u(i+1) \text{ whenever } i \in \operatorname{Des}(\rho_r).$$

**Proof.** Because $r \notin \operatorname{alph}(u)$ for all $u \in (A \setminus \{r\})^*$, the set $(A \setminus \{r\})^* r$ is a prefix code: no distinct elements $u r, v r$ can be proper prefixes of one another. Therefore, for any two $r$-rotations $r u_{i_0} r u_{i_1} \cdots$ and $r u_{j_0} r u_{j_1} \cdots$, removing the common leading $r$ reduces their lexicographic comparison to the first index $t \ge 0$ where $u_{i_t} \neq u_{j_t}$, at which point $u_{i_t} r <_{\mathrm{lex}} u_{j_t} r \iff u_{i_t} \prec_r u_{j_t}$. Since $w$ is primitive, $U_r(w)$ is primitive over $((A \setminus \{r\})^*, \prec_r)$, and the forward shift on $r$-rotations is the Gessel–Reutenauer standard cycle $\rho_r$ of $U_r(w)$. By the Gessel–Reutenauer descent characterisation (monotonicity of the shift on equal-first-symbol blocks), $u(i) \preceq_r u(i+1)$ for all $0 \le i < n_r - 1$, with $u(i) = u(i+1)$ forcing $\rho_r(i) < \rho_r(i+1)$; equivalently, $i \in \operatorname{Des}(\rho_r) \implies u(i) \prec_r u(i+1)$. $\square$

**Order shape by alphabet position:**
- Bottom ($r = a_1$): $\prec_r$ is standard lexicographic order on $(A \setminus \{r\})^*$ ($\varepsilon$ minimal).
- Top ($r = a_k$): $\prec_r$ is prefix-reversed lexicographic order ($\varepsilon$ maximal).
- Middle ($a_1 < r < a_k$): all words starting with letters $< r$ precede $\varepsilon$, which precedes all words starting with letters $> r$.

---

### Proof P2: Master Cyclic-Descent Transition Isomorphism and Bound

**Statement.** Let $\sigma \in \operatorname{GR}(\mathbf{n})$ and let $a, b \in A$ (possibly $a = b$). Define the direct transition set $I = \{x \in B_a : \sigma(x) \in B_b\}$ of size $k_{ab} = |I|$. Then:
1. $I$ is a contiguous interval of $B_a$, and $\sigma|_I : I \to \sigma(I) \subseteq B_b$ is strictly increasing.
2. Under order-preserving standardisation to $[k_{ab}]$, the first-return restriction $\rho_a|_I$ equals the first-return restriction $\rho_b|_{\sigma(I)}$.
3. Consequently, for cyclic descent count $\operatorname{cdes}(\rho) = |\{i : i > \rho(i)\}|$ and cyclic ascent count $\operatorname{casc}(\rho) = |\{i : i < \rho(i)\}|$,
$$\operatorname{cdes}(\rho_a|_I) = \operatorname{cdes}(\rho_b|_{\sigma(I)}) \le \operatorname{cdes}(\rho_b), \qquad \operatorname{casc}(\rho_a|_I) = \operatorname{casc}(\rho_b|_{\sigma(I)}) \le \operatorname{casc}(\rho_b).$$

**Proof.** (1) $B_b$ is a contiguous interval of $[n]$ and $\sigma|_{B_a}$ is strictly increasing, so $I = (\sigma|_{B_a})^{-1}(B_b)$ is a contiguous interval of $B_a$ and $\sigma|_I$ is strictly increasing.
(2) Take any $x \in I$. Its first return under $\rho_a|_I$ is the first element $x' \in I$ encountered along the forward $\sigma$-orbit of $x$ after leaving $x$. Walking one step forward shifts the entire $\sigma$-orbit by one step, sending $x \mapsto \sigma(x) \in \sigma(I)$ and $x' \mapsto \sigma(x') \in \sigma(I)$ with no intermediate element of $\sigma(I)$ (since any intermediate $y \in \sigma(I)$ would have $\sigma^{-1}(y) \in I$ strictly between $x$ and $x'$). Thus $\sigma$ conjugates $\rho_a|_I$ to $\rho_b|_{\sigma(I)}$. Because $\sigma|_I$ is strictly increasing, it commutes with order-preserving standardisation to $[k_{ab}]$.
(3) Every cyclic descent $z > \rho_b|_{\sigma(I)}(z)$ forces at least one step $w > \rho_b(w)$ along the forward $\rho_b$-arc from $z$ to $\rho_b|_{\sigma(I)}(z)$; since these forward arcs partition the cycle $\rho_b$ edge-disjointly, $\operatorname{cdes}(\rho_b|_{\sigma(I)}) \le \operatorname{cdes}(\rho_b)$, and symmetrically for $\operatorname{casc}$. $\square$

---

### Proof P3: Anti-Monotone Binary Impossibility and Exact Catalysis Thresholds ($m - 2$ vs $2m - 5$)

For $m \ge 3$, let $\rho_m^{\mathrm{rev}} = (0, m-1, m-2, \dots, 1)$ (one-line $[m-1, 0, 1, \dots, m-2]$, $\operatorname{Des} = \{0\}$, $\operatorname{casc} = 1$) and $\rho_m^{\mathrm{fwd}} = (0, 1, 2, \dots, m-1)$ (one-line $[1, 2, \dots, m-1, 0]$, $\operatorname{Des} = \{m-2\}$, $\operatorname{cdes} = 1$). Let $k_{uv} = |\{x \in B_u : \sigma(x) \in B_v\}|$.

**Theorem P3a (Extremal catalyst lower bound and binary impossibility).** Let $A = \{a < b < c\}$ with Parikh vector $(m, m, n_c)$ ($m \ge 3$, $n_c \ge 0$, where $n_c = 0$ is the binary case $(m, m)$). If $\sigma \in \operatorname{GR}(m, m, n_c)$ realises $\rho_a = \rho_m^{\mathrm{rev}}$ and $\rho_b = \rho_m^{\mathrm{fwd}}$, then
$$k_{aa} + k_{ab} - k_{bc} \le 2, \qquad\text{hence}\qquad n_c = m - (k_{aa} + k_{ab} - k_{bc}) + k_{cc} \ge m - 2.$$
In particular, for $n_c = 0$, $(\rho_m^{\mathrm{rev}}, \rho_m^{\mathrm{fwd}})$ is never binary-realisable for any $m \ge 3$ (certifying the motivating $(3,3)$ obstruction without enumeration). By order-reversal duality $x \mapsto n - 1 - x$ (which swaps $a \leftrightarrow b$, sends top $c$ to bottom $c$, and maps $(\rho_m^{\mathrm{rev}}, \rho_m^{\mathrm{fwd}}) \mapsto (\rho_m^{\mathrm{rev}}, \rho_m^{\mathrm{fwd}})$), bottom catalysis $(n_c, m, m)$ also requires $n_c \ge m - 2$.

**Proof.** Write $B_a = [0, m-1]$, $B_b = [m, 2m-1]$, $B_c = [2m, 2m+n_c-1]$.
1. *Lemma ($k_{aa} \le 1$):* $S_{aa} = \{x \in B_a : \sigma(x) \in B_a\}$ is a prefix of $B_a$ on which $\sigma(x) = \rho_a(x)$. If $k_{aa} \ge 2$, then $\sigma(0) = m - 1 > 0 = \sigma(1)$, contradicting monotonicity on $B_a$. Thus $S_{aa} \subseteq \{0\}$ and $k_{aa} \le 1$.
2. *Descending-Bounce Lemma ($|Q| \le 1$):* Let $P = \{y \in B_b : \sigma(y) \in B_a\} = [m, m + k_{ba} - 1]$ and $Q = P \cap \sigma(B_a)$. Take any $y = \sigma(x) \in Q$ ($x \in B_a$). Then $\sigma(y) = \rho_a(x)$.
   - Case (i): $x = 0$. At most one such $y$ exists, and it forces $0 \notin S_{aa}$ ($k_{aa} = 0$).
   - Case (ii): $x \ge 1$. Then $\sigma(y) = x - 1 \in B_a$. By monotonicity on $B_a$, $\sigma(x - 1) < \sigma(x) = y < 2m$, so $\sigma(x - 1) \in B_a \cup B_b$.
     - If $\sigma(x - 1) \in B_a$, then $x - 1 \in S_{aa} \subseteq \{0\}$, forcing $x = 1$ and $k_{aa} = 1$ (at most one such $y$).
     - If $\sigma(x - 1) \in B_b$, then $y \to x - 1 \to \sigma(x - 1)$ is the first return of $y$ to $B_b$, so $m + \rho_b(y - m) = \sigma(x - 1) < y$, forcing $y = 2m - 1$ (the unique cyclic descent of $\rho_b$). Since $y \in P$, this forces $P = B_b$ ($k_{ba} = m$), hence $k_{aa} = k_{ca} = 0$. Moreover, Cases (i) and (ii-b) cannot both occur: if $y_1 = \sigma(0) < y_2 = \sigma(x_2) = 2m - 1$ were both in $P$, then $\sigma(y_1) = \rho_a(0) = m - 1 > x_2 - 1 = \sigma(y_2)$, contradicting monotonicity on $B_b$.
   Combining all cases yields $|Q| \le 1$.
3. *Counting $B_b \setminus \sigma(S_{bb})$:* Let $S_{bb} = \{y \in B_b : \sigma(y) \in B_b\} = [m + k_{ba}, m + k_{ba} + k_{bb} - 1]$.
   - If $k_{ba} = m$: then $k_{aa} = k_{bb} = k_{bc} = 0$ and $\sigma(B_a) \cap B_b = Q$, so $k_{aa} + k_{ab} - k_{bc} = |Q| \le 1 < 2$.
   - If $k_{ba} < m$ and $2m - 1 \in S_{bb}$: since $\sigma(2m - 1) = m$ while $\sigma(y) = y + 1 > m$ for $y \in S_{bb} \setminus \{2m - 1\}$, monotonicity on $S_{bb}$ forces $k_{bb} = 1$, $S_{bb} = \{2m - 1\}$, $k_{bc} = 0$, $k_{ba} = m - 1$, and $\sigma(S_{bb}) = \{m\}$. Thus $B_b \setminus P = \{2m - 1\}$, giving $k_{ab} \le |Q| + 1 \le 2$. If $k_{aa} = 0$, $k_{aa} + k_{ab} - k_{bc} \le 2$. If $k_{aa} = 1$ and $y_1 \in Q$, then by Step 2 $y_1 = \sigma(1)$, so $\sigma(y_1) = \rho_a(1) = 0$; monotonicity on $P$ forces $y_1 = m$, contradicting $\sigma(2m - 1) = m$. Thus $k_{aa} = 1 \implies |Q| = 0 \implies k_{ab} \le 1 \implies k_{aa} + k_{ab} - k_{bc} \le 2$.
   - If $k_{ba} < m$ and $2m - 1 \notin S_{bb}$: then $k_{bc} \ge 1$ and $\sigma(S_{bb}) = [m + k_{ba} + 1, m + k_{ba} + k_{bb}]$ is disjoint from $P = [m, m + k_{ba} - 1]$. Hence $|B_b \setminus (P \cup \sigma(S_{bb}))| = m - k_{ba} - k_{bb} = k_{bc}$, so $k_{ab} \le |Q| + k_{bc} \le 1 + k_{bc}$, giving $k_{aa} + k_{ab} - k_{bc} \le 1 + (1 + k_{bc}) - k_{bc} = 2$.
4. Finally, $n_c = k_{ac} + k_{bc} + k_{cc} = (m - k_{aa} - k_{ab}) + k_{bc} + k_{cc} = m - (k_{aa} + k_{ab} - k_{bc}) + k_{cc} \ge m - 2$. $\square$

**Theorem P3b (Matching extremal upper bound).** For every $m \ge 3$, the primitive word
$$W_3 = a^2 c b a b^2, \qquad W_m = a^2 c b (ac)^{m-4} a b^{m-2} c a b \quad (m \ge 4)$$
over $a < b < c$ has Parikh vector $(m, m, m - 2)$ and realises $\rho_a = \rho_m^{\mathrm{rev}}$ and $\rho_b = \rho_m^{\mathrm{fwd}}$.

**Proof.** $W_m$ has a unique factor $a^2$, so it is primitive; its letter counts are $m$ $a$'s, $m$ $b$'s, and $m - 2$ $c$'s.
- For $m = 3$, the $a$-rotations satisfy $a a c \cdots < a b b \cdots < a c b \cdots$ (cyclic order $0 \to 2 \to 1 \to 0$) and the $b$-rotations satisfy $b a a \cdots < b a b \cdots < b b a \cdots$ (cyclic order $0 \to 1 \to 2 \to 0$).
- For $m \ge 4$, label the $a$-occurrences $a_0, a_1, \dots, a_{m-1}$ left-to-right in $W_m$. Comparing prefixes under $a < b < c$:
  $a_0$ ($aa\dots$) $<$ $a_{m-1}$ ($abaa\dots$) $<$ $a_{m-2}$ ($ab^{m-2}c\dots$, with $m - 2 \ge 2$) $<$ $a_{m-3}$ ($(ac)^1 ab^{m-2}\dots$) $<$ $\dots$ $<$ $a_2$ ($(ac)^{m-4} ab^{m-2}\dots$) $<$ $a_1$ ($acb\dots$).
  Reading cyclic order $a_0 \to a_1 \to \dots \to a_{m-1} \to a_0$ in ranks gives $0 \to m-1 \to m-2 \to \dots \to 1 \to 0 = \rho_m^{\mathrm{rev}}$.
- Label the $b$-occurrences $b_0$ (after $a^2 c$), $b_1, \dots, b_{m-2}$ (inside $b^{m-2}$), $b_{m-1}$ (final $b$). Comparing prefixes under $a < b < c$:
  $b_{m-1}$ ($baa\dots$) $<$ $b_0$ ($bab\dots$ for $m=4$ or $bac\dots$ for $m \ge 5$) $<$ $b_1$ ($b^{m-2}c\dots$) $<$ $b_2$ ($b^{m-3}c\dots$) $<$ $\dots$ $<$ $b_{m-2}$ ($bc\dots$), because $b < c$ makes longer $b$-prefixes before $c$ smaller.
  Reading cyclic order $b_{m-1} \to b_0 \to b_1 \to \dots \to b_{m-2} \to b_{m-1}$ in ranks gives $0 \to 1 \to 2 \to \dots \to m-1 \to 0 = \rho_m^{\mathrm{fwd}}$. $\square$

**Theorem P3c (Middle catalyst lower bound).** Let $A = \{a < x < b\}$ with Parikh vector $(m, n_x, m)$ ($m \ge 3$, $n_x \ge 0$). If $\sigma \in \operatorname{GR}(m, n_x, m)$ realises $\rho_a = \rho_m^{\mathrm{rev}}$ and $\rho_b = \rho_m^{\mathrm{fwd}}$, then
$$k_{aa} + k_{ab} + k_{ba} + k_{bb} \le 5, \qquad\text{hence}\qquad n_x = 2m - (k_{aa} + k_{ab} + k_{ba} + k_{bb}) + k_{xx} \ge 2m - 5.$$

**Proof.** Write $B_a = [0, m-1]$, $B_x = [m, M-1]$, $B_b = [M, M+m-1]$ where $M = m + n_x$.
1. By monotonicity on $B_a$ (bottom block) and $B_b$ (top block): $S_{aa} \subseteq \{0\}$ ($k_{aa} \le 1$) and by order-reversal duality $S_{bb} \subseteq \{M + m - 1\}$ ($k_{bb} \le 1$).
2. By Theorem P2 applied to $I = \{u \in B_a : \sigma(u) \in B_b\}$ (contiguous of size $k_{ab}$): on any contiguous interval $I \subseteq [m]$ of size $t$, $\rho_m^{\mathrm{rev}}|_I$ has $t - 1$ cyclic descents, so $k_{ab} - 1 = \operatorname{cdes}(\rho_m^{\mathrm{rev}}|_I) \le \operatorname{cdes}(\rho_m^{\mathrm{fwd}}) = 1$, giving $k_{ab} \le 2$. Symmetrically, on $P = \{v \in B_b : \sigma(v) \in B_a\}$ (size $k_{ba}$), $k_{ba} - 1 = \operatorname{casc}(\rho_m^{\mathrm{fwd}}|_P) \le \operatorname{casc}(\rho_m^{\mathrm{rev}}) = 1$, giving $k_{ba} \le 2$.
3. This gives $k_{aa} + k_{ab} + k_{ba} + k_{bb} \le 6$; it remains to refute the unique equality case $k_{aa} = k_{bb} = 1$, $k_{ab} = k_{ba} = 2$. In that case:
   - $\sigma(0) = m - 1$ and $\sigma(M + m - 1) = M$.
   - $R = \{m - 2, m - 1\}$ maps to $y_1 = \sigma(m - 2) < y_2 = \sigma(m - 1)$ in $B_b$; since $M = \sigma(M + m - 1)$, $M < y_1 < y_2 \le M + m - 1$.
   - $P = \{M, M + 1\}$ maps to $u_1 = \sigma(M) < u_2 = \sigma(M + 1)$ in $B_a$; since $m - 1 = \sigma(0)$, $u_1 < u_2 \le m - 2$.
   - Follow the forward $\sigma$-path from $m - 1 \in B_a$ to $y_1 = \sigma(m - 2) \in B_b$. Since $\rho_a(m - 1) = m - 2$, no element of $B_a$ appears strictly between $m - 1$ and $m - 2$, and $\sigma(m - 2) = y_1$ is one step, so the *only* element of $B_a$ visited strictly between $m - 1$ and $y_1$ is $m - 2$.
   - On the other hand, the $B_b$-elements visited from $y_2 = \sigma(m - 1)$ to $y_1$ follow $\rho_b = (0, 1, \dots, m - 1)$: because $M < y_1 < y_2 \le M + m - 1$, this path wraps around through $M + m - 1 \to M$, and immediately visits $\sigma(M) = u_1 \in B_a$ strictly before reaching $y_1$.
   - Hence $u_1 = m - 2$, contradicting $u_1 < u_2 \le m - 2$.
4. Thus $k_{aa} + k_{ab} + k_{ba} + k_{bb} \le 5$, and $n_x = k_{ax} + k_{bx} + k_{xx} = (m - k_{aa} - k_{ab}) + (m - k_{bb} - k_{ba}) + k_{xx} \ge 2m - 5$. $\square$

**Theorem P3d (Matching middle upper bound).** For every $m \ge 3$, the primitive word
$$U_m = a^2 (bx)^{m-3} b^2 a b x (ax)^{m-3}$$
over $a < x < b$ has Parikh vector $(m, 2m - 5, m)$ and realises $\rho_a = \rho_m^{\mathrm{rev}}$ and $\rho_b = \rho_m^{\mathrm{fwd}}$.

**Proof.** Unique factor $a^2$ ensures primitivity; counts are $m$ $a$'s, $2m - 5$ $x$'s, $m$ $b$'s.
- Label the $a$-occurrences left-to-right as $a_0, a_1$ (in $a^2$), $a_2$ (in $abx$), $a_3, \dots, a_{m-1}$ (in $(ax)^{m-3}$). Under $a < x < b$:
  $a_0$ ($aa\dots$) $<$ $a_{m-1}$ ($(ax)^1 aa\dots$) $<$ $a_{m-2}$ ($(ax)^2 aa\dots$) $<$ $\dots$ $<$ $a_3$ ($(ax)^{m-3} aa\dots$) $<$ $a_2$ ($abxa\dots$) $<$ $a_1$ ($abb\dots$ if $m=3$, else $abxb\dots$).
  Cyclic order $a_0 \to a_1 \to a_2 \to a_3 \to \dots \to a_{m-1} \to a_0$ in ranks is $0 \to m-1 \to m-2 \to \dots \to 1 \to 0 = \rho_m^{\mathrm{rev}}$.
- Label the $b$-occurrences left-to-right as $b_0, \dots, b_{m-4}$ (in $(bx)^{m-3}$), $b_{m-3}, b_{m-2}$ (in $b^2$), $b_{m-1}$ (in $abx$). Under $a < x < b$:
  $b_{m-2}$ ($ba\dots$) $<$ $b_{m-1}$ ($bxa\dots$) $<$ $b_0$ ($(bx)^{m-3} bb\dots$) $<$ $b_1$ ($(bx)^{m-4} bb\dots$) $<$ $\dots$ $<$ $b_{m-4}$ ($(bx)^1 bb\dots$) $<$ $b_{m-3}$ ($bba\dots$), because $x < b$ makes more $(bx)$ prefixes before $bb$ smaller.
  Cyclic order $b_{m-2} \to b_{m-1} \to b_0 \to \dots \to b_{m-4} \to b_{m-3} \to b_{m-2}$ in ranks is $0 \to 1 \to \dots \to m-1 \to 0 = \rho_m^{\mathrm{fwd}}$. $\square$

---

### Proof P4: Structural Proof of the Minimal Ternary PMC-Borromean Obstruction on $(3, 5, 3)$

**Theorem.** For $A = \{a < b < c\}$ and $\mathbf{n} = (3, 5, 3)$, the profile
$$\boldsymbol{\rho} = \big((0\ 1\ 2),\; (0\ 2\ 3\ 1\ 4),\; (0\ 2\ 1)\big)$$
and its order-reversal dual $\big((0\ 1\ 2),\; (0\ 4\ 2\ 1\ 3),\; (0\ 2\ 1)\big)$ are **pairwise marginally compatible** (every two of the three local cycles occur together in $\operatorname{GR}(3, 5, 3)$) yet **not globally realisable**. Exhaustive enumeration confirms $n = 11$ is the exact minimum length of any ternary PMC-Borromean obstruction.

**Proof of unrealisability of $\boldsymbol{\rho}$ (via Proof P1).** For $\rho_b = (0\ 2\ 3\ 1\ 4) = [2, 4, 3, 1, 0]$, $\operatorname{Des}(\rho_b) = \{1, 2, 3\}$. By Proof P1, the sorted $b$-return words $u(0), \dots, u(4) \in \{a, c\}^*$ satisfy
$$u(0) \preceq_b u(1) \prec_b u(2) \prec_b u(3) \prec_b u(4),$$
with total counts $3$ $a$'s and $3$ $c$'s, where words starting with $a$ precede $\varepsilon$, which precedes words starting with $c$.
- *No $\varepsilon$:* At least $4$ words must start with one of $a$ or $c$ (impossible since $n_a = n_c = 3$), OR $3$ start with $a$ ($u(0) \preceq_b u(1) \prec_b u(2)$) and $2$ start with $c$ ($u(3) \prec_b u(4)$), using all $3$ $a$'s and $2$ $c$'s, leaving only $1$ spare $c$, which cannot simultaneously break both strict inequalities $u(1) \prec_b u(2)$ and $u(3) \prec_b u(4)$ (impossible), OR $2$ start with $a$ and $3$ start with $c$ ($u(2) \prec_b u(3) \prec_b u(4)$ uses all $3$ $c$'s, hence must differ by trailing $a$'s: $ca^p \prec_b ca^q \prec_b ca^r$ requires $p+q+r \ge 3$ more $a$'s, total $\ge 5 > 3$, impossible).
- *$u(0) = \varepsilon, u(1) \neq \varepsilon$:* Then $u(1) \prec_b u(2) \prec_b u(3) \prec_b u(4)$ all start with $c$, requiring $\ge 4$ $c$'s (impossible).
- *$u(1) = \varepsilon$:* Then $u(2) \prec_b u(3) \prec_b u(4)$ all start with $c$, using all $3$ $c$'s, so they must be $ca^2 \prec_b ca \prec_b c$, using all $3$ $a$'s; hence $u(0) = \varepsilon$ as well. Along $(0\ 2\ 3\ 1\ 4)$, the word is $b b c a^2 b c a b b c$, whose $c$-rotations satisfy $caa\dots < cab\dots < cb\dots$, giving cyclic order $0 \to 1 \to 2 \to 0 = (0\ 1\ 2) \neq (0\ 2\ 1) = \rho_c$.
- *$u(2) = \varepsilon$:* Then $u(0) \preceq_b u(1)$ start with $a$ ($\ge 2$ $a$'s) and $u(3) \prec_b u(4)$ start with $c$ ($\ge 2$ $c$'s), leaving at most $1$ spare $a$ and $1$ spare $c$. Under $\prec_b$, $ca \prec_b c \prec_b c^2$:
  - If $u(3) = ca$ (consumes the spare $a$), then $u(0) = a$, $u(1) \in \{a, ac\}$, $u(4) \in \{c, c^2\}$. Along $(0\ 2\ 3\ 1\ 4)$, the word is $b u(0) b b c a b u(1) b u(4)$, whose three $a$-rotations start with $abbc\dots$ ($a_1$), $aba\dots$ ($a_2$), and $ab(c\text{ or }b)\dots$ / $ac\dots$ ($a_3$), strictly ordered $a_2 < a_1 < a_3$; cyclic order $a_1 \to a_2 \to a_3 \to a_1$ gives $\rho_a = (0\ 2\ 1) \neq (0\ 1\ 2)$.
  - Otherwise $u(3) = c, u(4) = c^2$ (consumes the spare $c$), so $u(0), u(1) \in \{a, a^2\}$ with $u(0) \preceq_b u(1)$, forcing $u(0) = a^2 \prec_b u(1) = a$. Along $(0\ 2\ 3\ 1\ 4)$, the word is $b a^2 b b c b a b c^2$, whose three $c$-rotations start $cbaa\dots$ ($c_3$) $< cbab\dots$ ($c_1$) $< cc\dots$ ($c_2$); cyclic order $c_1 \to c_2 \to c_3 \to c_1$ gives $\rho_c = (0\ 1\ 2) \neq (0\ 2\ 1)$.
- *$u(3) = \varepsilon$:* Then $u(0) \preceq_b u(1) \prec_b u(2)$ all start with $a$ (uses all $3$ $a$'s), forcing $u(0) = u(1) = a$, $u(2) = a c^t$, $u(4) = c^{3-t}$ ($t \in \{1, 2\}$). Along $(0\ 2\ 3\ 1\ 4)$, the word is $b a b a c^t b b a b c^{3-t}$, whose three $a$-rotations start $aba\dots$ ($a_1$) $< abc\dots$ ($a_3$) $< ac\dots$ ($a_2$), giving $\rho_a = (0\ 2\ 1) \neq (0\ 1\ 2)$.
- *$u(4) = \varepsilon$:* Impossible since $u(0) \preceq_b u(1) \prec_b u(2) \prec_b u(3)$ would require $\ge 4$ words starting with $a$.

Every case either fails counts or forces $\rho_a = (0\ 2\ 1)$ or $\rho_c = (0\ 1\ 2)$. Meanwhile, $b a^2 b b c b a b c^2$ witnesses $((0\ 1\ 2), (0\ 2\ 3\ 1\ 4), (0\ 1\ 2))$, $b a b a c b b a b c^2$ witnesses $((0\ 2\ 1), (0\ 2\ 3\ 1\ 4), (0\ 2\ 1))$, and $a^3 b^5 c^3$ witnesses $((0\ 1\ 2), (0\ 1\ 2\ 3\ 4), (0\ 2\ 1))$, establishing pairwise marginal compatibility. Order-reversal duality immediately yields the second obstruction $((0\ 1\ 2), (0\ 4\ 2\ 1\ 3), (0\ 2\ 1))$. $\square$

---

### Proof P5: Induced Two-Block Monotonicity (ITBM) Laws and Canonical Cut Insertion

**Theorem P5a (Canonical order-preserving cut insertion).** Let $\sigma \in \operatorname{GR}(\mathbf{n})$ ($n = \sum_{r=1}^k n_r$) and let $j \in \{0, \dots, k\}$ be any alphabet cut with cumulative block offset $s = \sum_{r=1}^j n_r \in [0, n]$. Let $\iota_s: [n] \hookrightarrow [n+1] \setminus \{s\}$ shift indices $\ge s$ up by $1$. Choose $t = s$ (valid if $j < k$) or $t = s - 1$ (valid if $j > 0$), set $x = \sigma^{-1}(t)$, and define $\hat{\sigma}$ on $[n+1]$ by subdividing $x \to t$ through $s$:
$$\hat{\sigma}(\iota_s(y)) = \iota_s(\sigma(y)) \;\;(y \neq x), \qquad \hat{\sigma}(\iota_s(x)) = s, \qquad \hat{\sigma}(s) = \iota_s(t).$$
Then $\hat{\sigma} \in \operatorname{GR}(n_1, \dots, n_j, 1, n_{j+1}, \dots, n_k)$, its induced first-return map on the original blocks is identically $\sigma$ (so ITBM holds on $A$ and every local cycle $\rho_r$ is unchanged), and on the Lyndon word level this inserts the new letter immediately before the rotation of rank $t$.

**Proof.** $\hat{\sigma}$ is a single $(n+1)$-cycle because it subdivides one edge of the $n$-cycle $\sigma$. On blocks not containing $x$, $\hat{\sigma}$ agrees with $\iota_s \circ \sigma$ (strictly increasing); on the singleton block $\{s\}$, monotonicity is vacuous. On the block $B_r \ni x$, only the image of $x$ changes from $\iota_s(t)$ to $s$. If $t = s$: any $x - 1 \in B_r$ satisfies $\sigma(x - 1) < s \implies \iota_s(\sigma(x - 1)) < s$, and any $x + 1 \in B_r$ satisfies $\sigma(x + 1) > s \implies \iota_s(\sigma(x + 1)) = \sigma(x + 1) + 1 > s$. If $t = s - 1$: any $x - 1 \in B_r$ satisfies $\sigma(x - 1) < s - 1 \implies \iota_s(\sigma(x - 1)) < s$, and any $x + 1 \in B_r$ satisfies $\sigma(x + 1) \ge s \implies \iota_s(\sigma(x + 1)) = \sigma(x + 1) + 1 > s$. In both cases $\hat{\sigma}$ is strictly increasing on $B_r$, and contracting $s$ recovers $\sigma$ identically. $\square$

**Theorem P5b (Exact singleton-omission ITBM criterion).** Conversely, for $\hat{\sigma} \in \operatorname{GR}(\mathbf{n})$ with a singleton block $B_c = \{s\}$, let $x = \hat{\sigma}^{-1}(s)$ and $y = \hat{\sigma}(s)$. The induced first-return map $\hat{\sigma}|_{A \setminus \{c\}}$ is block-increasing if and only if
$$(x - 1 \in B_{\operatorname{blk}(x)} \implies \hat{\sigma}(x - 1) < y) \quad\text{and}\quad (x + 1 \in B_{\operatorname{blk}(x)} \implies y < \hat{\sigma}(x + 1)).$$

**Proof.** Removing $s$ changes only the image of $x$ from $s$ to $y$ (up to order-preserving relabelling of $[n] \setminus \{s\}$). Because $\hat{\sigma}$ is already strictly increasing on every block of $A \setminus \{c\}$, monotonicity is preserved iff $y$ remains strictly between the images of $x$'s immediate neighbours inside $B_{\operatorname{blk}(x)}$. $\square$

**Theorem P5c (Guaranteed middle-omission ITBM for $(2, m, 1)$ and $(1, m, 2)$).** For every $m \ge 1$ and every $\sigma \in \operatorname{GR}(2, m, 1)$ (or dually $\operatorname{GR}(1, m, 2)$) over $a < b < c$, the induced first-return map $\sigma|_{\{a, c\}}$ is always block-increasing.

**Proof.** In a primitive word $w$ of content $(2, m, 1)$, the two $a$-rotations have the form $a b^r a u$ and $a u a b^r$, where $u \in \{b, c\}^*$ contains the unique $c$, say $u = b^s c v$ ($r, s \ge 0$). Comparing $a b^r a \dots$ against $a b^s c \dots$ under $a < b < c$: if $r < s$ they first differ at $a < b$; if $r = s$ at $a < c$; if $r > s$ at $b < c$. In all cases, $a b^r a u <_{\mathrm{lex}} a u a b^r$. Thus the smaller $a$-rotation (rank $0$) reaches the larger $a$-rotation (rank $1$) before hitting $c$, giving $\sigma|_{\{a, c\}} = (0\ 1\ 2)$ (strictly increasing on $B_a = \{0, 1\}$ and trivially on $B_c = \{2\}$). Order-reversal duality yields $(1, m, 2)$. $\square$

---

### Proof P6: Rank-Splitting Block Refinement Transport ($R_{\pi, \mathbf{n}}$)

**Theorem.** Let $\pi: A \twoheadrightarrow A'$ be an order-preserving surjection merging contiguous letter intervals $A = I_1 \sqcup \dots \sqcup I_m$, mapping Parikh vector $\mathbf{n}$ to coarsened $\mathbf{N}$ ($N_j = \sum_{r \in I_j} n_r$).
1. **Canonical permutation inclusion:** $\operatorname{GR}(\mathbf{N}) \subseteq \operatorname{GR}(\mathbf{n})$ consists precisely of those $\sigma \in \operatorname{GR}(\mathbf{n})$ having no descent at any internal boundary between blocks within the same $I_j$.
2. **Word-level bijection with $\pi_*$:** Define $R_{\pi, \mathbf{n}}: \mathcal{N}_{\mathrm{prim}}(\mathbf{N}) \to \mathcal{N}_{\mathrm{prim}}(\mathbf{n})$ by sorting the $n$ rotations of $w' \in \mathcal{N}_{\mathrm{prim}}(\mathbf{N})$ lexicographically and relabelling the occurrences of each coarse letter $j$ in rotation-rank order consecutively as $n_{r_1}$ copies of $r_1$, ..., $n_{r_t}$ copies of $r_t$ ($I_j = \{r_1 < \dots < r_t\}$). Then:
   - $R_{\pi, \mathbf{n}}(w')$ is primitive with Parikh vector $\mathbf{n}$ and has the **identical** Gessel–Reutenauer cycle $\sigma \in \operatorname{GR}(\mathbf{N}) \subseteq \operatorname{GR}(\mathbf{n})$.
   - $\pi_*(R_{\pi, \mathbf{n}}(w')) = w'$ (right-inverse to the letter-merging morphism $\pi_*$); on the image of $\operatorname{GR}(\mathbf{N})$, $\pi_*$ and $R_{\pi, \mathbf{n}}$ are mutually inverse bijections.
   - **Local-profile transport:** For every $r \in I_j$, $\rho_r(R_{\pi, \mathbf{n}}(w')) = \rho'_j(w')|_{B_r}$ (the first-return restriction of the coarsened local cycle $\rho'_j$ to the subinterval $B_r \subseteq B'_j$).

**Proof.** Let $\sigma \in \operatorname{GR}(\mathbf{N})$ correspond to $w'$. Since $\operatorname{Des}(\sigma) \subseteq \text{boundaries}(\mathbf{N}) \subseteq \text{boundaries}(\mathbf{n})$, $\sigma$ is also in $\operatorname{GR}(\mathbf{n})$. Reconstructing the Lyndon word of $(\mathbf{n}, \sigma)$ assigns to the $t$-th position along the cycle $0, \sigma(0), \dots$ the refined block containing $\sigma^t(0)$, which is precisely the refined letter assigned to rotation rank $\sigma^t(0)$ by $R_{\pi, \mathbf{n}}(w')$. Because $\pi$ maps every refined block in $I_j$ to $j$, $\pi_*$ recovers the coarse block of $\sigma^t(0)$, i.e. $w'$. Finally, the first return of $\sigma$ to $B_r \subseteq B'_j$ equals the first return of $\sigma|_{B'_j}$ to $B_r$ because every return to $B_r$ passes through $B'_j$. $\square$

**Delimiting counterexamples (outside $\operatorname{GR}(\mathbf{N})$):**
- $w = a c b c \in \mathcal{N}_{\mathrm{prim}}(1, 1, 2)$ has $\sigma(w) \notin \operatorname{GR}(2, 2)$; merging $\{a, b\} \mapsto X$ yields $\pi_*(w) = (Xc)^2$, losing primitivity.
- $w = a^2 c b a b^2 = W_3 \in \mathcal{N}_{\mathrm{prim}}(3, 3, 1)$ has $\sigma(w) \notin \operatorname{GR}(6, 1)$; merging $\{a, b\} \mapsto X$ yields the primitive word $X^2 c X^4$, whose $\sigma$ changes and whose coarsened cycle $\rho_X = (0\ 1\ 2\ 3\ 4\ 5)$ restricts on $B_a$ to $(0\ 1\ 2) \neq (0\ 2\ 1) = \rho_a(w)$.

---

### Proof P7: Correctness of Direct Assembly Solver (`solve_profile_direct`)

The solver assigns $L[p] = \operatorname{blk}(\sigma^{-1}(p))$ for $p = 0, \dots, n-1$, maintaining the next unused rank `next_local[r]` in each block $B_r$. This enforces strict block monotonicity by construction (since images of $B_r$ are assigned in strictly increasing order of $p$) and visits every block-increasing bijection $\sigma$ exactly once if unpruned. Pruning checks two sound invariants upon adding edge $u \to p$:
1. If following assigned edges from $p$ returns to $u$ in $s < n$ steps, $\sigma$ has a cycle of length $s < n$, so no completion can be a single $n$-cycle (sound prune). If $s = n$, the full $n$-cycle is checked directly against all prescribed $\rho_r$.
2. Otherwise, any first-return path for block $B_r$ completed by adding $u \to p$ necessarily begins at the nearest $B_r$-element walking backward from $u$ and ends at the nearest $B_r$-element walking forward from $p$; mismatch with $\rho_r$ cannot be repaired by any extension (sound prune).
Thus the solver returns the exact fibre $\Phi_{\mathbf{n}}^{-1}(\boldsymbol{\rho})$, cross-validated with 0 discrepancies across all 142 profiles in 15 Parikh vectors (`results.txt`).

---

### Summary of Hypothesis Verdicts and Finite Evidence

| Hypothesis | Verdict | Standing & Evidence |
|---|---|---|
| **H1 (ITBM fails for all omitted positions; exact laws)** | **Confirmed + sharpened** | `independently-proved`: fails for bottom/middle/top; exact singleton iff criterion (P5b, verified 90 cycles); guaranteed middle-omission ITBM for $(2, m, 1)$ and $(1, m, 2)$ (P5c, verified 238 cycles); canonical cut insertion always preserves ITBM (P5a, verified 328 cases). |
| **H2 (Third-letter catalysis by position)** | **Confirmed + exact thresholds proved** | `independently-proved`: for anti-monotone family $(\rho_m^{\mathrm{rev}}, \rho_m^{\mathrm{fwd}})$ on $(m, m)$, extremal threshold $n_c^{\min} = m - 2$ (P3a–P3b) and middle threshold $n_x^{\min} = 2m - 5$ (P3c–P3d), verified $m=3..25$; full $n_c = 1, 2$ catalysis tables recorded in `results.txt`. |
| **H3 (Pairwise vs global compatibility)** | **Refined into 3-way separation** | `independently-proved`: PMC $\not\Rightarrow$ Global, exact minimum ternary length $n = 11$ on $(3, 5, 3)$ (P4, 2 dual obstructions) and $(5,3,3)/(3,3,5)$ (6 each); PBR $\not\Rightarrow$ All-ITBM already at $n = 9$ on $(3,3,3)$; Global $\not\Rightarrow$ PBR via catalysis at $n = 5$ on $(1,1,3)$. **Open conjecture:** Binary PBR $\implies$ Global (`computational-evidence`: 0 counterexamples across 149 PBR tuples up to $(6,6,6)$ and $(4,4,4,4)$). |
| **H4 (Structural certificates)** | **Confirmed** | `independently-proved`: Return-Word Descent-Code (P1), Master Cyclic-Descent Transition Isomorphism (P2, verified 4996 transitions), Descending-Bounce / Cyclic-Wrap proofs of binary impossibility & catalysis thresholds (P3), and $(3,5,3)$ Borromean proof (P4). |
| **H5 (Block coarsening / refinement transport)** | **Confirmed** | `independently-proved`: Rank-splitting $R_{\pi, \mathbf{n}}$ and $\pi_*$ form exact mutually inverse bijections on $\operatorname{GR}(\mathbf{N})$ with $\rho_r = \rho'_j|_{B_r}$ (P6, verified 100 necklaces), with explicit delimiting counterexamples outside $\operatorname{GR}(\mathbf{N})$. |

### Open Questions / Unresolved Gaps

1. **Conjecture (Binary PBR $\implies$ Global Realisability):** Does $(\rho_r, \rho_s) \in \operatorname{Im}(\Phi_{(n_r, n_s)})$ for all $1 \le r < s \le k$ always imply $(\rho_1, \dots, \rho_k) \in \operatorname{Im}(\Phi_{\mathbf{n}})$? Verified with 0 failures across all tested ternary ($n \le 9$ plus up to $(6,6,6)$, $(7,3,7)$) and quaternary (up to $(4,4,4,4)$) vectors, but unproven in general.
2. **Minimum length of a $k = 4$ 3-wise-marginal Borromean obstruction:** None occurred on $(3,3,3,3)$, $(4,3,3,3)$, $(3,4,3,3)$, $(5,3,3,1)$, $(5,3,1,3)$ (all globally surjective). Expected first occurrence is at larger block sizes (e.g. $(5,3,3,3)$ or $(3,5,3,3)$).
3. **General catalysis threshold formula for arbitrary binary-forbidden pairs** beyond the anti-monotone family $(\rho_m^{\mathrm{rev}}, \rho_m^{\mathrm{fwd}})$ (for instance, the second resisting pair of $(4, 2, 4)$, $((0\ 3\ 1\ 2), (0\ 2\ 1\ 3))$).

