```toml
id = "construction.derivation-branching-poset"
kind = "construction"
notation = "[w] primitive cyclic word of length n over A (|A| = d >= 2); Occ_w(u), Cut_w(C), R_w(C), D_C(w), tau_C; RS^+(w), BS^+(w), bar(u); q, p, S_u(p); G_S(F), G^+_S(F), G_S^{left}(v); hat{D}_u(w) = (p_u, D_u(w), s_u, tau_u)"
standing = "independently-proved (all five constructions, exactness, forward/inverse bijections, and termination proved here; unchecked by a second reader)"
statement = "Five exact constructions for compatible-cut return derivation on finite cyclic and linear words: (C1) bispecial closure bar(u) and three-level factor-cut equivalence classifier (exact occurrence / contiguous-context / cyclic shift); (C2) compatible-cut poset and prefix-cone branching factoriser decomposing any prefix coarsening u <=_pref v into v = tau_u(q) p with cone S_u(p) subseteq B_u; (C3) bipartite left-expansion tree G_S(F) and subset-return topology / Stallings-folding rank-and-basis oracle; (C4) right-contraction predictor for c(E_{D_S(w)}(eps)) and b_1(E_{D_S(w)}(eps)) via G_S^{left}(v); and (C5) invertible boundary-annotated linear derivation hat{D}_u(w) with associative composition and linear-vs-cyclic seam-split reconstruction."
hypotheses = [
  "Finite alphabet A with |A| = d >= 2",
  "For C1-C4: primitive finite cyclic word [w] of length n >= 2 with alph(w) = A (C3-C4 also hold for any factorial extendable language F with A subseteq F and finite U_T = F cap (A\\S)^*)",
  "For C5: any finite linear word w in A^+ and nonempty factor u occurring at least once in w"
]
sources = [
  "acow / acow-ms ch. 2 (Sturmian and central words via library/constructions/central-words.md; printed locators unknown)",
  "F. Durand (1998), Discrete Math. 179, 89-101 (derived sequences and return-word composition on infinite recurrent words; printed theorem numbers not directly verified from local files)",
  "J. R. Stallings (1983), Invent. Math. 71, 551-565 (Stallings folding for free-group subgroup rank and basis membership; printed theorem numbers not directly verified)"
]
dependencies = ["library/laws/compatible-cut-derivation-composition.md", "library/constructions/central-words.md"]
evidence = [
  "research/word-structures/compatible-cut-derivation-composition/log.md",
  "research/word-structures/compatible-cut-derivation-composition/compatible_cuts.py",
  "research/word-structures/compatible-cut-derivation-composition/verify_all.py",
  "research/word-structures/compatible-cut-derivation-composition/results.txt"
]
```

# Compatible-Cut Derivation, Branching Posets, and Boundary-Annotated Linear Derivation

This construction record provides the explicit definitions, data structures, forward/inverse maps, and exact reference algorithms underlying the theorems in [compatible-cut-derivation-composition.md](../laws/compatible-cut-derivation-composition.md). All algorithms are implemented in `research/word-structures/compatible-cut-derivation-composition/compatible_cuts.py`.

## Preliminaries: Cut Derivation on Finite Cyclic Words

Let $A$ be a finite alphabet of cardinality $d \ge 2$, and let $[w]$ be a primitive cyclic word of length $n \ge 2$ with $\operatorname{alph}(w) = A$. Its cyclic factor set is $F_{\mathrm{cyc}}(w) = F(w^\omega)$, and for any nonempty factor $u \in F_{\mathrm{cyc}}^+(w)$, its cyclic occurrence set is
$$\operatorname{Occ}_w(u) = \{i \in \mathbb{Z}/n\mathbb{Z} : w^\omega[i : i + |u|] = u\}, \qquad c_w(u) = |\operatorname{Occ}_w(u)| \ge 1.$$

**General cut derivation.** For any nonempty cut set $C = \{i_0 < i_1 < \dots < i_{c-1}\} \subseteq \mathbb{Z}/n\mathbb{Z}$, cutting $w^\omega$ at the cyclic positions $C$ produces $c$ nonempty blocks $b_j = w^\omega[i_j : i_{j+1}]$ (indices mod $c$, taking length $n$ when $c = 1$). Let $R_w(C) = \{b_0, \dots, b_{c-1}\}$ be the set of distinct blocks, indexed canonically by an alphabet $B_C$ via the injective **cut-return morphism** $\tau_C : B_C^* \to A^*$. The **cut-derived cyclic word** $\mathcal{D}_C(w) \in B_C^c$ is the cyclic word $y_0 y_1 \cdots y_{c-1}$ with $\tau_C(y_j) = b_j$, satisfying exact reconstruction $\tau_C(\mathcal{D}_C(w)) = [w]$ as cyclic words.

Three specialisations unify the theory:
1. **Single-factor cuts:** $C = \operatorname{Occ}_w(u)$, yielding $\mathcal{D}_u(w)$ and right return words $R_w(u)$. (Left return words $L_w(u) = \{u^{-1} r u : r \in R_w(u)\}$ are conjugate in $F_A$.)
2. **Subset-of-letters cuts:** $C = \operatorname{Occ}_w(S) = \{i \in \mathbb{Z}/n\mathbb{Z} : w[i] \in S\}$ for $\emptyset \neq S \subseteq A$, yielding $\mathcal{D}_S(w)$ and $R_w(S) \subseteq S T^*$ where $T = A \setminus S$.
3. **Compatible cut coarsening:** $C_2$ is a **compatible coarsening** of $C_1$ if $C_2 \subseteq C_1$ (equivalently, every $C_2$-block is a concatenation of consecutive $C_1$-blocks, giving a unique relative cut $\widetilde{C}_2 \subseteq \mathbb{Z}/|C_1|\mathbb{Z}$ on $\mathcal{D}_{C_1}(w)$ with $\mathcal{D}_{C_2}(w) = \mathcal{D}_{\widetilde{C}_2}(\mathcal{D}_{C_1}(w))$ and $\tau_{C_2} = \tau_{C_1} \circ \tau_{\widetilde{C}_2}$).

---

## C1. Three-Level Factor Equivalence & Bispecial Closure (`bispecial_closure`, `factor_equivalence_classes`)

Given a primitive cyclic word $[w]$ and a repeated nonempty factor $u \in F_{\mathrm{cyc}}^+(w)$ ($c_w(u) \ge 2$):

1. **Right-special closure (exact occurrence-set canonicaliser):** Repeatedly append the unique right extension $b$ while $|R_w(\mathrm{cur})| = 1$. Since $c_w(u) \ge 2$ and $w$ is primitive, this terminates strictly before length $n$ at the unique maximal right-special factor $u^+ \in \mathrm{RS}^+(w)$ with $\operatorname{Occ}_w(u^+) = \operatorname{Occ}_w(u)$.
2. **Bispecial closure $\overline{u} = p u s$ (contiguous-context canonicaliser):** Starting from $u^+$, repeatedly prepend the unique left extension $a$ while $|L_w(\mathrm{cur})| = 1$. Every prepending shifts the occurrence set rigidly by $-1 \pmod n$ without changing right extensions, so termination yields a unique bispecial factor $\overline{u} = p u s \in \mathrm{BS}^+(w)$ with $\operatorname{Occ}_w(\overline{u}) = \operatorname{Occ}_w(u) - |p| \pmod n$. Performing left extensions before right extensions yields the identical $\overline{u}$.
3. **Transport of derivations within a bispecial class:** For every $u \sim_{\mathrm{ctx}} \overline{u} = p u s$, the derived cyclic words are isomorphic ($\mathcal{D}_u(w) \cong \mathcal{D}_{\overline{u}}(w)$) and their return morphisms are strictly conjugate in $F_A$:
   $$\tau_{\overline{u}}(x) = p \cdot \tau_u(x) \cdot p^{-1} \qquad (\text{as reduced words in } F_A,\ \forall x \in B_u).$$
4. **Shift-orbit grouping & gapped bispecial detection:** Canonicalising each cut set $\operatorname{Occ}_w(b)$ ($b \in \mathrm{BS}^+(w)$) under $\mathbb{Z}/n\mathbb{Z}$-translation detects all **gapped shift-equivalent bispecial groups**—distinct bispecial factors sharing a shifted occurrence set without sharing a common superfactor context.

*Boundary case ($c_w(u) = 1$):* All uniquely occurring factors form a single terminal collapse class with $|R_w(u)| = 1$ and $\mathcal{D}_u(w) = [0]$, outside $\mathrm{RS}^+(w)$ and $\mathrm{BS}^+(w)$.

---

## C2. Compatible-Cut Poset & Prefix-Cone Branching Factoriser (`prefix_cone_decomposition`, `compatible_cut_poset`)

The **compatible-cut poset** of $[w]$ has vertex set $\mathrm{RS}^+(w)$ (exact occurrence-set classes of repeated nonempty factors), partially ordered by cut coarsening $\operatorname{Occ}_w(v) \subsetneq \operatorname{Occ}_w(u)$.

For every strict prefix coarsening $u <_{\mathrm{pref}} v$ in $F_{\mathrm{cyc}}^+(w)$:

1. **Last-$u$ parse:** Locate all complete occurrences $0 = \delta_0 < \delta_1 < \dots < \delta_m \le |v| - |u|$ of $u$ inside $v$. Each gap $v[\delta_t : \delta_{t+1}]$ ($0 \le t < m$) is a unique right return word $\tau_u(q_{t+1}) \in R_w(u)$, giving $q = q_1 \cdots q_m \in B_u^*$ and tail $p = v[\delta_m : |v|]$ (which begins with $u$ and contains no second complete occurrence of $u$).
2. **Prefix cone $S_u(p)$:** Form
   $$S_u(p) = \{b \in B_u : p \text{ is a prefix of } \tau_u(b) u\} \subseteq B_u.$$
   Because $p$ has no second complete occurrence of $u$ whereas $\tau_u(b) u$ does, $|p| < |\tau_u(b) u|$ automatically holds whenever $p$ prefixes an infinite return concatenation beginning with $\tau_u(b)$; hence the cut $\operatorname{Occ}_w(v)$ corresponds **bijectively** to $\operatorname{Occ}_{\mathcal{D}_u(w)}(q \cdot S_u(p))$.
3. **Three-way edge classification:**
   - `single-factor-direct`: $|S_u(p)| = 1$ (say $\{b\}$, giving single factor $v' = q b$) or $S_u(p) = B_u$ (giving $v' = q$, or trivial when $q = \varepsilon$). In both cases $\mathcal{D}_v(w) \cong \mathcal{D}_{v'}(\mathcal{D}_u(w))$ directly.
   - `cone-accidental`: $1 < |S_u(p)| < |B_u|$, yet $\operatorname{Occ}_{\mathcal{D}_u(w)}(q \cdot S_u(p))$ happens to equal a cyclic shift of $\operatorname{Occ}_{\mathcal{D}_u(w)}(v'')$ for some single factor $v''$ of $\mathcal{D}_u(w)$.
   - `cone-obstructed`: $1 < |S_u(p)| < |B_u|$ and **no** single cyclic factor of $\mathcal{D}_u(w)$ realises the cut $\operatorname{Occ}_{\mathcal{D}_u(w)}(q \cdot S_u(p))$ (even up to cyclic shift). When $q = \varepsilon$, the relative cut is literally the subset-cut derivation $\mathcal{D}_{S_u(p)}(\mathcal{D}_u(w))$, connecting directly to Construction C3.

---

## C3. Left-Expansion Graph $\mathcal{G}_S(F)$, Return Graph $G^+_S(F)$, and Stallings Basis Oracle (`subset_return_topology`, `stallings_fold`)

Given $[w]$ (or any factorial extendable language $F$ with finite $U_T = F \cap T^*$) and $\emptyset \neq S \subseteq A$, $T = A \setminus S$:

1. **Bipartite graphs:**
   - The **left-expansion graph** $\mathcal{G}_S(F)$ has left vertices $V = (S T^*) \cap F$, right vertices $A = S \sqcup T$, and edge $(v, a) \iff v a \in F$. It is built inductively from $\mathcal{E}_F(\varepsilon)$ by replacing each left vertex $u \in U_T \setminus \{\varepsilon\}$ (in increasing order of $|u|$) by $\mathcal{E}_F(u)$ glued along its right neighborhood $R_F(u)$.
   - The **subset-return right-extension graph** $G^+_S(F)$ is the induced subgraph of $\mathcal{G}_S(F)$ on $R_F(S) \sqcup S$, with edge $(r, s') \iff r s' \in F$. We compute $(c(G^+_S), b_1(G^+_S))$ and $\sum_{u \in U_T} m_F(u)$ directly.
2. **Stallings folding oracle (`stallings_fold`):** Constructs the basepointed bouquet of directed loops labelled by $R_w(S)$ and iteratively merges pairs of distinct outgoing or incoming edges with the same label at a common vertex until the graph $\Gamma$ is immersed (folded). From $\Gamma$ we read off exact free-group invariants of $H = \langle R_w(S) \rangle \le F_A$:
   - $\operatorname{rank}(H) = |E(\Gamma)| - |V(\Gamma)| + 1$;
   - $R_w(S)$ is a free generating set of $H$ iff $\operatorname{rank}(H) = |R_w(S)|$;
   - $H = F_A$ iff $|V(\Gamma)| = 1$ and $\Gamma$ is the full $d$-petal rose (finite index $[F_A : H] = |V(\Gamma)|$ whenever $\Gamma$ is a $d$-regular covering);
   - $R_w(S)$ is a **basis of $F_A$** iff $H = F_A$ and $|R_w(S)| = d$.

---

## C4. Contraction-Defect Analyzer for $\mathcal{E}_{\mathcal{D}_S(w)}(\varepsilon)$ (`derived_eps_topology_analysis`)

For each $v \in V = (S T^*) \cap F$, the **left-expanded extension graph** $\mathcal{G}_S^{\mathrm{left}}(v)$ has left vertices $\{r_1 \in R_F(S) : r_1 v \in F\}$, right vertices $R_F(v) = R_S(v) \sqcup R_T(v)$, and edge $(r_1, a) \iff r_1 v a \in F$.

When $\mathcal{E}_F(u)$ and $\mathcal{E}_F(u v)$ are trees for all $u \in U_T$ and $v \in V$ with $uv \in F$, each $\mathcal{G}_S^{\mathrm{left}}(v)$ is a tree, and $\mathcal{E}_{\mathcal{D}_S(F)}(\varepsilon)$ is built from $G^+_S(F)$ by iteratively replacing each right vertex $v$ with the quotient $\overline{\mathcal{G}}_S^{\mathrm{left}}(v)$ obtained by collapsing $Q = R_S(v)$ to one vertex $v_R$. The algorithm computes for every $v \in R_F(S)$ the induced subforest $T_Q(v) = \mathcal{G}_S^{\mathrm{left}}(v)[N(Q) \cup Q]$ and outputs the exact per-return-word contraction defect $c(T_Q(v)) - 1$, certifying both $c(\mathcal{E}_{\mathcal{D}_S}(\varepsilon)) = c(G^+_S)$ and $b_1(\mathcal{E}_{\mathcal{D}_S}(\varepsilon)) = \sum_{v \in R_F(S)} (c(T_Q(v)) - 1)$.

---

## C5. Boundary-Annotated Linear Derivation & Associative Composition (`linear_boundary_derivation`, `linear_reconstruct`)

For any finite linear word $w \in A^+$ and nonempty factor $u$ occurring $c \ge 1$ times at positions $0 \le i_0 < \dots < i_{c-1} \le |w| - |u|$:

- **Forward map:** $\widehat{\mathcal{D}}_u(w) = (p_u, \mathcal{D}_u(w), s_u, \tau_u)$, where $p_u = w[0 : i_0]$, $s_u = w[i_{c-1} : |w|]$, and $\mathcal{D}_u(w) \in B_u^{c-1}$ encodes the $c - 1$ internal return blocks $w[i_j : i_{j+1}]$ ($0 \le j < c - 1$) via the injective return morphism $\tau_u : B_u^* \to A^*$. (At $c = 1$: $\mathcal{D}_u(w) = \varepsilon$, $B_u = \emptyset$.)
- **Inverse map (`linear_reconstruct`):** $(p, z, s, \tau) \mapsto p \cdot \tau(z) \cdot s$. Exact two-sided inverse on the admissible image where $p u$ has $u$ only as a suffix, $s$ has $u$ only as a prefix, and each $\tau(b) u$ ($b \in \operatorname{alph}(z)$) is a $u$-return word.
- **Associative composition:** Given a nonempty factor $v'$ occurring in $\mathcal{D}_u(w)$ and $v = \tau_u(v') u$, applying $\widehat{\mathcal{D}}_{v'}$ to $\mathcal{D}_u(w)$ composes via
  $$p_v = p_u \cdot \tau_u(p_{v'}), \qquad \mathcal{D}_v(w) \cong \mathcal{D}_{v'}(\mathcal{D}_u(w)), \qquad s_v = \tau_u(s_{v'}) \cdot s_u, \qquad \tau_v = \tau_u \circ \tau_{v'}.$$
- **Seam-split reconstruction of cyclic returns:** For primitive $w$, cutting the seam word $s_u p_u$ at all occurrences of $u$ inside $(s_u p_u) u$ recovers the exact cyclic return set $R^{\mathrm{cyc}}_w(u) = R^{\mathrm{lin}}_w(u) \cup R_{\mathrm{seam}}(u)$ (reducing to $R^{\mathrm{lin}}_w(u) \cup \{s_u p_u\}$ whenever $u$ does not cross the cyclic seam $|w| \to 0$).
