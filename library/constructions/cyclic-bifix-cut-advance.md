```toml
id = "cyclic-bifix-cut-advance"
kind = "construction"
notation = "[w] (cyclic word of length N over A, |A|=d>=2), L([w]) = L(w^inf), Z (bifix code in L([w])\\{eps}), z^+(i), z^-(i), tilde_phi_Z (N-periodic bijection on Z), phi_Z in Sym(Z/NZ), Orb(phi_Z), w(O) (orbit winding number), [w]_O (decoded orbit word), L_dec([w],Z) = U_O L([w]_O), partial(Z) (derived bifix code), I(Z) (strict internal factors), K(Z) = Z cap I(Z), int_Z(u) = k-1-|u|+e_Z(u), G(Z) (incidence graph), C(Z) (coset automaton), St(Z) (Stallings folded graph), T_x(Z) (internal transformation)"
standing = "independently-proved (all constructions, equivalences, and exact correctness arguments proved here; unchecked by a second reader); classical foundations in Berstel-Perrin-Reutenauer (2009) and Berthé-De Felice-Dolce-Leroy-Perrin-Reutenauer-Rindone (2015) cited bibliographically"
statement = "Constructs five interlocked exact operations on finite bifix codes Z in the cyclic factor language L([w]) of a finite cyclic word [w] of length N: (C1) the N-periodic cut-advance bijection tilde_phi_Z(i) = i + |z^+(i)|, its projection phi_Z in Sym(Z/NZ), constant-straddle degree k = d_[w](Z) = (1/N) sum |z^+(i)|, and multi-orbit decoder {[w]_O : O in Orb(phi_Z)}; (C2) the cyclic derived-code operator partial(Z) of degree k-1 given equivalently algebraically by max_{pref,suff}(K(Z) U (P(Z) cap S(Z))) and geometrically by tilde_phi_{partial(Z)}(i) = min(tilde_phi_Z(i), max{tilde_phi_Z(r) : r < i < tilde_phi_Z(r)}), together with the canonical partition P(Z) = bigsqcup_{t=1}^k Y_t into k [w]-complete suffix codes; (C3) the bipartite incidence graph G(Z) and quotient coset automaton C(Z) (which coincides with Stallings' folded graph St(Z) whenever every u in I(Z) has acyclic extension graph); (C4) generalized BPR internal-transformation surgery T_x(Z) (including the unary self-overlapping run-bridging case) with its exact universal-cover transposition action; and (C5) exact backtracking enumeration of all [w]-complete bifix codes up to length L and exact Stallings folding."
hypotheses = ["Finite alphabet A with d = |A| >= 2", "Finite non-empty cyclic word [w] of length N with Alph(w) = A (primitivity NOT required unless stated)", "Finite bifix code Z subset L([w]) \\ {eps} (prefix-free and suffix-free)"]
sources = ["Berstel, Perrin & Reutenauer (2009), Codes and Automata, Cambridge Univ. Press (Ch. 6: bifix codes, parse degree, derived codes, internal transformations; printed page/theorem locators not directly verified)", "Berthé, De Felice, Dolce, Leroy, Perrin, Reutenauer & Rindone (2015), Acyclic, connected and tree sets, Monatsh. Math. 176, 521-550 (arXiv:1308.4260); The finite index basis property, J. Pure Appl. Algebra 219, 2521-2537 (arXiv:1305.0127); Maximal bifix decoding, Discrete Math. 338, 725-742", "Stallings (1983), Topology of finite graphs, Invent. Math. 71, 551-565", "cow / cow-ch1-ms (codes and conjugacy); acow / acow-ms ch. 2 (Sturmian and central words, via library/constructions/central-words.md)"]
dependencies = ["library/laws/cyclic-dendric-bifix-codes.md", "library/constructions/central-words.md"]
evidence = ["research/factorisation-and-periodicity/cyclic-dendric-bifix-codes/log.md", "research/factorisation-and-periodicity/cyclic-dendric-bifix-codes/bifix_cyclic.py", "research/factorisation-and-periodicity/cyclic-dendric-bifix-codes/verify_all.py", "research/factorisation-and-periodicity/cyclic-dendric-bifix-codes/verification-output.txt"]
```

# Cut-advance permutations, cyclic derived bifix codes, coset automata, and internal-transformation surgery

## Notation and ambient conventions

Let $A$ be a finite alphabet of cardinality $d = |A| \ge 2$, and let $[w]$ be a finite cyclic word represented by $w = w_0 w_1 \cdots w_{N-1} \in A^N$ with $\mathrm{Alph}(w) = A$. Its bi-infinite periodic lift is $w^\infty : \mathbb{Z} \to A$, $w^\infty(i) = w_{i \bmod N}$, and its cyclic factor language is $L([w]) = \{ w^\infty[i : i + n] : i \in \mathbb{Z},\, n \ge 0 \}$ (note that $L([w])$ includes factors of length $\ge N$, whereas $L_{< N}([w])$ denotes factors of length strictly below $N$).

For any $u \in L([w])$, define the left extensions $L_{[w]}(u) = \{a \in A : au \in L([w])\}$, right extensions $R_{[w]}(u) = \{b \in A : ub \in L([w])\}$, bilateral extensions $B_{[w]}(u) = \{(a, b) \in A^2 : aub \in L([w])\}$, bipartite extension graph $E_{[w]}(u)$ on $L_{[w]}(u) \sqcup R_{[w]}(u)$ with edge set $B_{[w]}(u)$, right-branching weight $r(u) = |R_{[w]}(u)| - 1$, and Cassaigne multiplicity $m_{[w]}(u) = |B_{[w]}(u)| - |L_{[w]}(u)| - |R_{[w]}(u)| + 1$.

For a finite bifix code $Z \subset L([w]) \setminus \{\varepsilon\}$ (both prefix-free and suffix-free), let:
- $P(Z)$ be the set of proper prefixes of $Z$ (including $\varepsilon$);
- $S(Z)$ be the set of proper suffixes of $Z$ (including $\varepsilon$);
- $I(Z) = \{ u \in A^* : \exists x, y \in A^+,\, x u y \in Z \}$ be the set of strict internal factors of $Z$ (note $\varepsilon \in I(Z)$ whenever $\max_{z \in Z}|z| \ge 2$);
- $K(Z) = Z \cap I(Z)$ be the strict internal kernel of $Z$;
- $H_{[w]}(Z) = L([w]) \setminus (L([w]) Z L([w]))$ be the set of $Z$-factor-free words in $L([w])$.

---

## C1. Cut-advance bijection $\tilde{\phi}_Z$, cyclic degree $k$, and multi-orbit bifix decoding

**Domain.** A finite $[w]$-complete bifix code $Z \subset L([w]) \setminus \{\varepsilon\}$ (by Law L1 in [cyclic-dendric-bifix-codes.md](../laws/cyclic-dendric-bifix-codes.md), prefix-completeness on $[w]$, suffix-completeness on $[w]$, and $L([w])$-maximality are equivalent).

**Forward construction.**
1. For each position $i \in \mathbb{Z}/N\mathbb{Z}$, let $z^+(i) \in Z$ be the unique codeword occurring as a prefix of the right ray $w^\infty[i : \infty)$, and $z^-(i) \in Z$ the unique codeword occurring as a suffix of $w^\infty(-\infty : i]$.
2. Define the **$N$-periodic cut-advance lift** $\tilde{\phi}_Z : \mathbb{Z} \to \mathbb{Z}$ and its projection $\phi_Z \in \mathrm{Sym}(\mathbb{Z}/N\mathbb{Z})$ by
   $$\tilde{\phi}_Z(i) = i + |z^+(i \bmod N)|, \qquad \phi_Z(i \bmod N) = \tilde{\phi}_Z(i) \bmod N.$$
   Injectivity of $\tilde{\phi}_Z$ follows immediately from suffix-freeness of $Z$ (even when $\max_{z \in Z}|z| \ge N$): if $i_1 < i_2$ had $\tilde{\phi}_Z(i_1) = \tilde{\phi}_Z(i_2)$, then $z^+(i_2)$ would be a proper suffix of $z^+(i_1)$. Since $\tilde{\phi}_Z(i + N) = \tilde{\phi}_Z(i) + N$, $\phi_Z$ is injective on finite $\mathbb{Z}/N\mathbb{Z}$, hence a bijection, and $\tilde{\phi}_Z$ is a bijection of $\mathbb{Z}$.
3. The **cyclic parse degree** is the exact integer
   $$k = d_{[w]}(Z) = \frac{1}{N} \sum_{i=0}^{N-1} |z^+(i)| = c_Z(j) := \#\{ i \in \mathbb{Z} : i \le j < \tilde{\phi}_Z(i) \} \quad (\text{constant in } j \in \mathbb{Z}).$$
4. Decompose $\phi_Z$ into disjoint cycles (orbits) $O = (i_0, i_1, \dots, i_{m-1}) \in \mathrm{Orb}(\phi_Z)$. Fix a bijection $f_Z : B_Z \xrightarrow{\sim} Z$ (coding morphism $f_Z : B_Z^* \to A^*$). Each orbit $O$ carries:
   - a **winding number** $w(O) = \frac{1}{N} \sum_{t=0}^{m-1} |z^+(i_t)| \in \mathbb{Z}_{\ge 1}$, with $\sum_{O \in \mathrm{Orb}(\phi_Z)} w(O) = k$;
   - a **decoded cyclic word** $[w]_O = [f_Z^{-1}(z^+(i_0)) \cdots f_Z^{-1}(z^+(i_{m-1}))]$ of length $|O|$ over $B_Z$, satisfying $f_Z([w]_O) = [w]^{w(O)}$ as cyclic words;
   - the **multi-orbit decoded union language** $L_{\mathrm{dec}}([w], Z) = \bigcup_{O \in \mathrm{Orb}(\phi_Z)} L([w]_O)$.

**Inverse / reconstruction on the image.** Applying the coding morphism $f_Z$ to any single orbit $[w]_O$ recovers $[w]^{w(O)}$, and taking its primitive root recovers the primitive root of $[w]$ (together with $N = \sum_{O} |O|$ recovering the exact power $r = N / N_{\mathrm{prim}}$). Moreover, because every position $i \in \mathbb{Z}/N\mathbb{Z}$ belongs to a unique orbit $O \in \mathrm{Orb}(\phi_Z)$, the union language satisfies the exact inverse-image identity $L_{\mathrm{dec}}([w], Z) = f_Z^{-1}(L([w]))$ (Law L7).

**Boundary cases.**
- $k = 1$: forces $|z^+(i)| = 1$ for all $i$, so $Z = A$, $\phi_A(i) = i + 1 \pmod N$, 1 orbit of winding $1$, $[w]_O = [w]$.
- Uniform code $Z = L_k([w])$: $\phi_{L_k}(i) = i + k \pmod N$, with $\gcd(N, k)$ orbits each of length $N / \gcd(N, k)$ and winding $k / \gcd(N, k)$.
- Non-primitive power $[v^r]$: $\phi_Z$ lifts identically from $[v]$, multiplying every orbit length or orbit count while keeping $d_{[v^r]}(Z) = d_{[v]}(Z)$ and $L_{\mathrm{dec}}([v^r], Z) = L_{\mathrm{dec}}([v], Z)$.
- Codewords of length $\ge N$: handled seamlessly on the universal cover $\mathbb{Z}$ without wraparound ambiguity.

**Reference implementation:** `analyze_bifix_on_cyclic_word` in [bifix_cyclic.py](../../research/factorisation-and-periodicity/cyclic-dendric-bifix-codes/bifix_cyclic.py); complexity $O(N \cdot \max_{z \in Z}|z|)$ time.

---

## C2. Cyclic derived bifix code $\partial(Z)$ and canonical suffix-code partition of $P(Z)$

**Domain.** Any $[w]$-complete bifix code $Z \subset L([w]) \setminus \{\varepsilon\}$ of cyclic degree $k \ge 2$.

**Two equivalent constructions (proved identical in Law L2):**
1. **Algebraic construction (`derived_bifix_code_algebraic`):** Set $W(Z) := \big(K(Z) \cup (P(Z) \cap S(Z))\big) \setminus \{\varepsilon\}$ and retain all elements maximal under both prefix and suffix orders:
   $$\partial(Z) := \{ u \in W(Z) : \nexists v \in W(Z) \setminus \{u\} \text{ with } u \text{ a prefix or suffix of } v \}.$$
2. **Geometric universal-cover construction (`derived_bifix_code_geometric`):** For each $i \in \mathbb{Z}$, set
   $$\tilde{\phi}_{\partial(Z)}(i) := \min\!\Big(\tilde{\phi}_Z(i),\; \max\{\tilde{\phi}_Z(r) : r < i < \tilde{\phi}_Z(r)\}\Big),$$
   and read $\partial(Z) = \{ w^\infty[i : \tilde{\phi}_{\partial(Z)}(i)] : i \in \mathbb{Z}/N\mathbb{Z} \}$.

**Canonical suffix-code and prefix-code partitions.** Iterating $\partial$ produces the descending chain $Z = Z_k \to Z_{k-1} \to \dots \to Z_1 = A$ with nested proper prefixes $P(Z_k) \supseteq P(Z_{k-1}) \supseteq \dots \supseteq P(Z_1) = \{\varepsilon\}$ and strict internal factors $I(Z_k) \supseteq I(Z_{k-1}) \supseteq \dots \supseteq I(Z_1) = \emptyset$. Setting $P(Z_0) := \emptyset$, the differences
$$Y_t := P(Z_{k+1-t}) \setminus P(Z_{k-t}) \qquad (1 \le t \le k)$$
form an exact disjoint partition $P(Z) = \bigsqcup_{t=1}^k Y_t$ into $k$ $[w]$-complete suffix codes, where the proper suffixes of $Y_1$ coincide with $I(Z)$. Symmetrically, $S(Z) = \bigsqcup_{t=1}^k X_t$ partitions $S(Z)$ into $k$ $[w]$-complete prefix codes with proper prefixes of $X_1$ equal to $I(Z)$.

**Complexity.** The geometric formula computes $\partial(Z)$ in $O(N \cdot \max_{z \in Z}|z|)$ time without enumerating $P(Z) \cap S(Z)$.

---

## C3. Bipartite incidence graph $G(Z)$ and quotient coset automaton $C(Z)$

**Domain.** Any finite bifix code $Z \subset A^+$ (completeness not required).

**Construction (`incidence_graph_and_coset_automaton`).**
1. **Incidence graph $G(Z)$:** Bipartite graph with vertex set $(P(Z) \setminus \{\varepsilon\}) \sqcup (S(Z) \setminus \{\varepsilon\})$ and one edge $(p, s)$ for each non-trivial split $p s \in Z$ ($p, s \in A^+$). Thus $|V(G(Z))| = |P(Z)| + |S(Z)| - 2$ and $|E(G(Z))| = \sum_{z \in Z}(|z| - 1)$.
2. **Coset equivalence $\gamma_Z$:** On $P(Z)$, set $[\varepsilon] := \{\varepsilon\}$ and identify $p_1 \equiv_{\gamma_Z} p_2$ whenever $p_1, p_2 \in P(Z) \setminus \{\varepsilon\}$ lie in the same connected component of $G(Z)$. Every edge $(p, s)$ satisfies $H p s = H \implies H p = H s^{-1}$ in $F_A$ (for $H = \langle Z \rangle$), so $p_1 \equiv_{\gamma_Z} p_2 \implies H p_1 = H p_2$.
3. **Coset automaton $C(Z)$:** Directed $A$-labeled graph on vertex set $\{0 = [\varepsilon]\} \cup \mathrm{Comp}(G(Z))$ (size $1 + \#\mathrm{Comp}(G(Z))$), obtained by quotienting the prefix trie $\mathcal{T}_P(Z)$: for each $p \in P(Z)$ and $a \in A$ with $pa \in P(Z) \cup Z$, add edge $[p] \xrightarrow{a} [pa]$ if $pa \in P(Z)$ and $[p] \xrightarrow{a} 0$ if $pa \in Z$.

**Relation to Stallings folding.** Every identification in $\gamma_Z$ is forced by Stallings folding of the flower automaton $\mathcal{F}(Z)$, so $\mathrm{St}(Z)$ is always a quotient of $C(Z)$. Whenever $C(Z)$ is reversible (deterministic and co-deterministic) — in particular whenever every $u \in I(Z)$ has an acyclic extension graph $E_{[w]}(u)$ (Law L4) — no further folds are possible and $C(Z) = \mathrm{St}(Z)$ identically.

---

## C4. Generalized internal-transformation surgery $T_x(Z)$

**Domain.** A $[w]$-complete bifix code $Z \subset L([w]) \setminus \{\varepsilon\}$ of cyclic degree $k$ and a non-empty $Z$-factor-free word $x \in H_{[w]}(Z) \setminus \{\varepsilon\}$ with $w^\infty$ not covered by overlapping $x$-chains (in particular $w \notin c^*$ when $x = c^r$).

**Two layers of construction:**
1. **Factor-maximal expansion (`factor_maximal_internal_expand`),** when $L_{[w]}(x)x \cup xR_{[w]}(x) \subseteq Z$:
   - *Non-unary or non-self-overlapping case* ($x \neq c^r$ or $c^{r+1} \notin L([w])$):
     $$T_x(Z) = \big(Z \setminus (L_{[w]}(x)x \cup xR_{[w]}(x))\big) \cup \{x\} \cup \{axb : (a, b) \in B_{[w]}(x)\}.$$
   - *Unary self-overlapping case* ($x = c^r$ with $c^{r+1} \in L([w])$ and $w \notin c^*$):
     $$T_x(Z) = \big(Z \setminus (L_{[w]}(x)x \cup xR_{[w]}(x))\big) \cup \{c^r\} \cup \{a c^m b \in L([w]) : a, b \in A \setminus \{c\},\, m \ge r\}.$$
   In both cases, the universal-cover cut-advance lift transforms by the exact left-to-right adjacent-transposition product
   $$\tilde{\phi}_{T_x(Z)} = \tilde{\phi}_Z \circ \prod_{i \in \mathrm{Occ}_{w^\infty}(x)}^{\nearrow} (i - 1,\; i),$$
   preserving the cyclic degree $k$, flipping the permutation parity by $(-1)^{|\mathrm{Occ}_{[w]}(x)|}$, and shifting cardinality by $m_{[w]}(x)$ (non-unary) or $\sum_{m=r}^{m_{\max}(c)} m_{[w]}(c^m)$ (unary) (Law L9).
2. **Full BPR cut-bridging expansion (`full_bpr_internal_expand`),** for arbitrary $x \in H_{[w]}(Z) \setminus \{\varepsilon\}$:
   - At every occurrence $i \in \mathrm{Occ}_{[w]}(x)$, set the new length to $|x|$ (placing $x$ in $T_x(Z)$).
   - At every $j \notin \mathrm{Occ}_{[w]}(x)$, start at $e = j + |z^+(j)|$, and while $(e - |x|) \bmod N \in \mathrm{Occ}_{[w]}(x)$, follow the overlapping chain $e \leftarrow (e - |x|) + |z^+((e - |x|) \bmod N)|$, setting the new length at $j$ to $e - j$.
   When the chain terminates at every $j$, the resulting codeword set $T_x(Z)$ is a $[w]$-complete bifix code of the same cyclic degree $k$ with strictly larger quadratic potential $\sum_{i=0}^{N-1} |z^+(i)|^2$.

---

## C5. Exact enumeration of $[w]$-complete bifix codes and Stallings folding

- **Exact enumerator (`enumerate_complete_bifix_codes`):** Assigns codeword lengths $\ell_i \in \{1, \dots, L\}$ sequentially across $i \in \{0, \dots, N-1\}$ with three exact invariants enforced at every branch: (i) prefix- and suffix-freeness of the chosen codeword set, (ii) prefix-forced propagation (all occurrences of a chosen word $z$ simultaneously receive length $|z|$), and (iii) endpoint bijectivity ($(i + \ell_i) \bmod N$ pairwise distinct) plus degree-sum pruning $\sum \ell_i \le k_{\max} N$. Finds every $[w]$-complete bifix code in $L_{\le L}([w])$ of degree $\le k_{\max}$ without duplicates or heuristics.
- **Exact Stallings folding (`stallings_fold`):** Builds the flower automaton $\mathcal{F}(Z)$ over $A$, iteratively folds conflicting outgoing and incoming edges of equal label via union-find (preserving base vertex $0$), and returns $(|V|, |E|, \mathrm{rk} = |E| - |V| + 1, \text{is\_free\_basis} \iff |Z| = \mathrm{rk}, \text{is\_finite\_index} \iff \text{all } v \text{ have } \mathrm{outdeg} = \mathrm{indeg} = d, \text{index} = |V| \text{ or } \infty)$.

**Worked example.** On the Fibonacci Christoffel word $[w] = [00100101]$ ($N = 8, d = 2, M_{\max} = 5$):
- Uniform degree-2 code $Z_0 = L_2([w]) = \{00, 01, 10\}$: $\phi_{Z_0}(i) = i + 2 \pmod 8$, 2 orbits $(0,2,4,6)$ and $(1,3,5,7)$ of winding $[1, 1]$; $\mathrm{St}(Z_0)$ has 2 vertices (even-length index-2 subgroup of $F_2$).
- Expanding at $x = 1$ ($|\mathrm{Occ}(1)| = 3$, odd) gives $Z_1 = \{00, 010, 1\}$: $\phi_{Z_1} = \phi_{Z_0} \circ (1,2)(4,5)(6,7)$ is a single 8-cycle of winding $[2]$ decoding $[w]^2$ into the single 3-letter cyclic word $[0, 2, 1, 2, 1, 0, 2, 1]$ (dendricity horizon $M_{\mathrm{dec}} = 1$); $\mathrm{St}(Z_1)$ has 2 vertices (even-$0$-count index-2 subgroup of $F_2$).
- Expanding at unary $x = 0$ ($|\mathrm{Occ}(0)| = 5$, odd) bridges $0$-runs into $Z_2 = \{0, 1001, 101\}$: single 8-cycle of winding $[2]$, $|Z_2| = 3$, free basis of the even-$1$-count index-2 subgroup of $F_2$.
