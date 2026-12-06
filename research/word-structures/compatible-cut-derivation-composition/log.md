# Investigation Log: Compatible-Cut Derivation, Composition, and Branching on Finite Words

- **Claim ID:** `word-structures--compatible-cut-derivation-composition`
- **Programme:** `word-structures`
- **Mechanism:** `dendric:compatible-cut-derivation-and-branching`
- **Base commit:** `df39ac1a877cd2e870253b4a07203eedd16c7003`
- **Draws on:** `library/constructions/central-words.md@df39ac1a877cd2e870253b4a07203eedd16c7003`
- **Owned library targets:**
  - `library/laws/compatible-cut-derivation-composition.md`
  - `library/constructions/derivation-branching-poset.md`

## 1. Frozen Investigation Contract (Before Substantive Computation)

### Bounded Question
For finite cyclic words $[w]$ and finite linear words $w$ over a finite alphabet $A$ ($|A| = d \ge 2$), establish the exact algebra of compatible-cut (subset and prefix-code) return derivation, iterated derivation composition, and branching posets:

1. **Factor-cut equivalences and bispecial canonicalisation (H1):**
   Distinguish exact occurrence-set equality ($\mathrm{Occ}_w(u) = \mathrm{Occ}_w(v)$), contiguous-context equivalence ($u \sim_{\mathrm{ctx}} v$, transitive closure of unique left/right extension), and shift-occurrence equivalence ($\mathrm{Occ}_w(v) = \mathrm{Occ}_w(u) + t \pmod n$). Prove the exact bijections with right-special factors $\mathrm{RS}^+(w)$ and bispecial factors $\mathrm{BS}^+(w)$, and determine when distinct bispecial factors can be shift-equivalent (gapped shift-equivalent bispecial pairs), including whether such pairs can occur in binary words or pre-saturation/acyclic dendric cyclic words.
2. **Durand composition vs. prefix-cone branching obstruction (H2):**
   Prove the exact finite-cyclic Durand composition law $\mathcal{D}_{v'}(\mathcal{D}_u(w)) \cong \mathcal{D}_{\tau_u(v')u}(w)$ (including wrap-around when $|\tau_u(v')u| > |w|$). For any prefix coarsening $u \le_{\mathrm{pref}} v$, establish the exact prefix-cone decomposition $v = \tau_u(q) p$ with $S_u(p) = \{b \in B_u : p \le_{\mathrm{pref}} \tau_u(b) u\}$, prove that single-factor factorisation always holds when $|R_w(u)| \le 2$ (hence on all binary Christoffel/Sturmian cyclic words), and determine minimal counterexamples where $1 < |S_u(p)| < |R_w(u)|$ produces a genuine compatible-cut coarsening that does not factor through any single-factor derivation of $\mathcal{D}_u(w)$.
3. **Subset-cut (compatible-cut) Return Theorem and topological rank-defect law (H3):**
   For any nonempty subset $S \subseteq A$ ($T = A \setminus S$, $U_T = F_{\mathrm{cyc}}(w) \cap T^*$), derive and prove the exact cardinality identity for $|R_w(S)|$ in terms of $\sum_{u \in U_T} m(u)$ and the bipartite right-extension graph $G^+_S(w)$ between $R_w(S)$ and $S$, and determine exact necessary and sufficient conditions (and minimal counterexamples) for $R_w(S)$ to be a basis of the free group $F_A$ (via Stallings folding and extension-tree topology), connecting this directly to prefix-cone cuts $S_u(p)$ in H2.
4. **Linear (non-cyclic) boundary-annotated derivation and associativity (H4):**
   Define the boundary-annotated linear derivation $\widehat{\mathcal{D}}_u(w) = (p_u, \mathcal{D}_u(w), s_u, \tau_u)$, prove exact invertibility and associative Durand composition on linear words, and characterise the exact wrap-around alphabet gap between linear and cyclic return sets.
5. **Exact constructive algorithms (H5):**
   Implement exact reference algorithms (bispecial canonicalisation, compatible-cut poset & prefix-cone factoriser, subset-return + Stallings-folding rank/basis oracle, linear boundary-annotated derivation & composition) and verify every law and boundary case exhaustively.

### Source Pins & Classical Precedents
- `acow` / `acow-ms` Ch. 2 (Sturmian and central words; via `library/constructions/central-words.md@df39ac1a877cd2e870253b4a07203eedd16c7003`). Printed-edition locators unknown unless verified.
- Classical external precedents (cited with explicit provenance; printed theorem numbers not directly verified from local files unless checked):
  - F. Durand (1998), *A characterization of substitutive sequences using return words*, Discrete Math. 179, 89–101 (derived sequences, composition $\mathcal{D}_v(\mathcal{D}_u(x)) \cong \mathcal{D}_{\tau_u(v)u}(x)$ on infinite recurrent words).
  - J. Cassaigne (1997), *Complexité et facteurs spéciaux*, Bull. Belg. Math. Soc. Simon Stevin 4, 67–88 (bilateral multiplicity $m(u)$ and $\Delta^2 p(m) = \sum_{|u|=m} m(u)$).
  - L. Balková, E. Pelantová, W. Steiner (2008), *Sequences with constant number of return words*, Monatsh. Math. 155, 251–263 (single-factor return-word count via bispecial multiplicities).
  - V. Berthé, C. De Felice, F. Dolce, J. Leroy, D. Perrin, C. Reutenauer, G. Rindone (2015), *Acyclic, connected and tree sets* / *Return words in dendric shifts* / *Bifix codes and Sturmian words* (tree/dendric sets, Return Theorem: return sets are bases of $F_A$, closure under derivation, maximal bifix codes in tree sets).
  - J. R. Stallings (1983), *Topology of finite graphs*, Invent. Math. 71, 551–565 (Stallings folding for exact subgroup rank and free-group basis membership).

### Frozen Verification Rules & Effort Budget
- **Distinction of standing:** Every general theorem requires a complete, self-contained mathematical proof (`independently-proved`, unchecked by a second reader). Finite computations provide `computational-evidence` and exact minimal counterexamples/witnesses; finite checks never substitute for proofs.
- **Boundary cases required:** $|w| = 2$, $d = 2, 3, 4$; overlapping factors $u$ ($|r| < |u|$); unique-occurrence factors ($c_w(u) = 1$); wrap-around long factors $|\tau_u(v') u| > |w|$; $S = \{a\}$ ($|S|=1$) and $S = A$ ($|S|=d$); linear words with $c_w(u) = 1$ and $c_w(u) = 2$.
- **Finite computation budget:**
  - Exhaustive primitive binary necklaces: $2 \le n \le 12$ (all necklaces with $|A|=2$), plus all Christoffel necklaces $2 \le n \le 25$.
  - Exhaustive primitive ternary necklaces: $3 \le n \le 9$ (all necklaces with $|A|=3$), plus targeted ternary dendric / episturmian (Tribonacci, Arnoux–Rauzy) and non-episturmian dendric (3-IET / Chacon-like / tree-extension) cyclic words up to $n \le 40$, plus quaternary ($d=4$) Quadbonacci/dendric checks.
  - Exhaustive linear words: binary $2 \le n \le 10$ and ternary $3 \le n \le 7$.
- **Refutation rule:** Any counterexample to a conjecture freezes that conjecture as refuted and forces a precise reformulation with the minimal counterexample preserved.

---

## 2. Exploration Refinements & Honored Refutations

During the investigation, three natural naive conjectures were refuted and sharpened into exact theorems:

1. **Refutation of naive shift-equivalence = bispecial classes:** An initial expectation was that shift-occurrence equivalence $\operatorname{Occ}_w(v) = \operatorname{Occ}_w(u) + t \pmod n$ bijects with $\mathrm{BS}^+(w)$. Refuted immediately by `aabb` ($n = 4$: bispecials $\mathtt{a}, \mathtt{b}$ shifted by $+2$) and even under tree $\mathcal{E}_w(\varepsilon)$ by ternary `aabbc` ($n = 5$) and binary `aaaabaababaab` ($n = 13$, exact minimum; $0$ for $n \le 12$). Separating exact occurrence equality ($\leftrightarrow \mathrm{RS}^+(w)$), contiguous-context equivalence ($\leftrightarrow \mathrm{BS}^+(w)$), and cyclic shift equivalence resolved **L1** completely.
2. **Refutation of naive linear wrap-around identity $R^{\mathrm{cyc}}_w(u) = R^{\mathrm{lin}}_w(u) \cup \{s_u p_u\}$:** Exhaustive testing on linear words caught $922$ (and $1{,}916$ in `C6`) seam-overlap cases (e.g. $w = \mathtt{aaba}, u = \mathtt{aa}$) where $u$ has an occurrence crossing the cyclic seam $|w| \to 0$. Cutting $s_u p_u$ at all occurrences of $u$ inside $(s_u p_u) u$ gives the exact seam-split law **L7(c)**.
3. **Refutation of dendricity closure under subset derivation when $R_X(S)$ is a basis of $F_d$:** Even when $G^+_S(X)$ is a tree (so $|R_X(S)| = d$ and $R_X(S)$ is a basis of $F_d$), contracting $Q = R_S(v)$ in the tree $\mathcal{G}_S^{\mathrm{left}}(v)$ creates $c(T_Q(v)) - 1$ independent cycles in $\mathcal{E}_{\mathcal{D}_S(X)}(\varepsilon)$, witnessed minimally at $n = 8$ (`aaababac`, $S = \{\mathtt{a}, \mathtt{c}\}$), deeply at $n = 23$ (`aacabacababacababacabac`, 6-dendric periodic 3-IET), and in infinite regular 3-IET minimal dendric shifts (`ietC`). This led to the exact Betti and component formula **L6(b)**.

---

## 3. Complete Proofs (`P1`–`P7`)

*(All proofs below are self-contained and independently proved here; currently unchecked by a second reader.)*

### P1. Proof of Law L1 (Factor-Cut Equivalences and Bispecial Canonicalisation)
Let $[w]$ be a primitive cyclic word of length $n \ge 2$ over $A$ ($|A| = d \ge 2$).
- **(a) Exact occurrence-set equality $\leftrightarrow \mathrm{RS}^+(w)$.**
  Suppose $u \in F_{\mathrm{cyc}}^+(w)$ has $c_w(u) \ge 2$. Since $[w]$ is primitive, all $n$ cyclic rotations of $w$ are distinct, so no factor of length $n$ occurs more than once. Hence repeated right-extension along unique right extensions ($|R_w(\mathrm{cur})| = 1$) must terminate at some $u^+ \in \mathrm{RS}^+(w)$ with $|u^+| < n$ and $\operatorname{Occ}_w(u^+) = \operatorname{Occ}_w(u)$. Uniqueness: if $x, y \in \mathrm{RS}^+(w)$ satisfy $\operatorname{Occ}_w(x) = \operatorname{Occ}_w(y)$ with $|x| < |y|$, then at every occurrence of $x$, the letter immediately following $x$ is forced to be $y[|x|]$, contradicting $|R_w(x)| \ge 2$. Thus $\operatorname{Occ}_w(u) = \operatorname{Occ}_w(v)$ iff $u^+ = v^+$, establishing the exact bijection with $\mathrm{RS}^+(w)$.
- **(b) Contiguous-context equivalence $\leftrightarrow \mathrm{BS}^+(w)$.**
  Starting from $u^+ \in \mathrm{RS}^+(w)$, repeatedly prepend the unique left extension while $|L_w(\mathrm{cur})| = 1$. Each step shifts $\operatorname{Occ}_w(\mathrm{cur})$ rigidly by $-1 \pmod n$ and therefore preserves $R_w(\mathrm{cur})$ identically (the letter immediately following position $i + |\mathrm{cur}|$ is unchanged). Again by primitivity and $c_w(u) \ge 2$, termination occurs before length $n$ at a bispecial factor $\overline{u} = p u s \in \mathrm{BS}^+(w)$ with $\operatorname{Occ}_w(\overline{u}) = \operatorname{Occ}_w(u) - |p| \pmod n$. Note that prepending unique left extensions first and appending unique right extensions second preserves $L_w$ at every right step and yields the same maximal common context of the occurrence set, hence the same $\overline{u}$.
  If $b_1, b_2 \in \mathrm{BS}^+(w)$ are linked by a single step ($b_2 = b_1 x$ with $|R_w(b_1)| = 1$, or $b_2 = x b_1$ with $|L_w(b_1)| = 1$), this contradicts bispecialness of $b_1$. Because every repeated factor reduces canonically by unique-extension steps to its unique maximal common superfactor $\overline{u} \in \mathrm{BS}^+(w)$, two repeated factors lie in the same $\sim_{\mathrm{ctx}}$-class iff they have the same bispecial closure $\overline{u}$.
  For the return-morphism conjugacy: let $\operatorname{Occ}_w(u) = \{i_0 < \dots < i_{c-1}\}$, so $\operatorname{Occ}_w(\overline{u}) = \{i_0 - |p|, \dots, i_{c-1} - |p|\} \pmod n$. At every $j$, $w^\omega[i_j - |p| : i_j] = p$, so the $j$-th return block of $\overline{u}$ is $w^\omega[i_j - |p| : i_{j+1} - |p|] = p \cdot w^\omega[i_j : i_{j+1}] \cdot p^{-1}$ in $F_A$ (the suffix $p$ cancels against the prefix $p$ of the next occurrence). Distinct blocks of $u$ map bijectively to distinct blocks of $\overline{u}$, giving $\mathcal{D}_{\overline{u}}(w) \cong \mathcal{D}_u(w)$ and $\tau_{\overline{u}}(x) = p \tau_u(x) p^{-1}$ in $F_A$.
- **(c) Gapped shift-equivalence.** Exhibited directly by the verified witnesses `aabb` ($n = 4$), `aabbc` ($n = 5$, tree $\mathcal{E}(\varepsilon)$), and `aaaabaababaab` ($n = 13$, binary tree $\mathcal{E}(\varepsilon)$, $\operatorname{Occ}(\mathtt{abaa}) = \operatorname{Occ}(\mathtt{aaba}) + 6 \pmod{13}$); exact minimality follows from exhaustive verification `C1`. $\blacksquare$

### P2. Proof of Law L2 (Cyclic Durand Composition and Prefix-Cone Decomposition)
- **(a) Universal finite-cyclic Durand composition.**
  Let $u \in F_{\mathrm{cyc}}^+(w)$ with $\operatorname{Occ}_w(u) = \{i_0 < \dots < i_{c-1}\}$ and derived cyclic word $z = \mathcal{D}_u(w) \in B_u^c$ with injective return morphism $\tau_u : B_u^* \to A^*$. Let $v' = y_1 \cdots y_m \in F_{\mathrm{cyc}}^+(z)$ ($m \ge 1$) and set $v = \tau_u(v') u$.
  - *Forward:* If $v'$ occurs at index $j \in \mathbb{Z}/c\mathbb{Z}$ in $z^\omega$, then starting at $i_j$ in $w^\omega$ we read $\tau_u(y_1) \cdots \tau_u(y_m) = \tau_u(v')$, landing at $i_{j+m \bmod c}$, where $u$ begins. Hence $w^\omega[i_j : i_j + |v|] = \tau_u(v') u = v$, so $i_j \in \operatorname{Occ}_w(v)$.
  - *Reverse:* Suppose $v = \tau_u(v') u$ occurs at position $p \in \mathbb{Z}/n\mathbb{Z}$ in $w^\omega$. Because $v'$ occurs in $z^\omega$ (say at index $j_0$), the word $v = \tau_u(v') u$ equals $w^\omega[i_{j_0} : i_{j_0 + m} + |u|]$; its prefix of length $|u|$ is therefore $u$ (even when $|\tau_u(y_1)| < |u|$!). Thus $p$ is an occurrence of $u$ in $w^\omega$, say $p = i_j$. Moreover, reading the exact list of all complete occurrences of $u$ inside the string $v$ recovers the unique sequence of return blocks $\tau_u(y_1), \dots, \tau_u(y_m)$ (since no return block $\tau_u(y_t) u$ has an internal occurrence of $u$), and because $\tau_u$ is injective on $B_u$, this uniquely forces $z^\omega[j : j + m] = y_1 \cdots y_m = v'$.
  Hence $j \mapsto i_j$ is an exact order-preserving bijection $\operatorname{Occ}_z(v') \xrightarrow{\sim} \operatorname{Occ}_w(\tau_u(v') u)$ (valid for all $m \ge 1$, including $|v| > n$). Every cyclic return block between consecutive occurrences $i_{j_r}, i_{j_{r+1}}$ of $v$ in $w^\omega$ is $\tau_u(z^\omega[j_r : j_{r+1}])$, giving $\mathcal{D}_{v'}(\mathcal{D}_u(w)) \cong \mathcal{D}_{\tau_u(v') u}(w)$ and $\tau_{\tau_u(v') u} = \tau_u \circ \tau_{v'}$.
- **(b) Prefix-cone decomposition.**
  Let $u \le_{\mathrm{pref}} v$ in $F_{\mathrm{cyc}}^+(w)$, and let $0 = \delta_0 < \delta_1 < \dots < \delta_m \le |v| - |u|$ be all complete occurrences of $u$ inside $v$. For each $0 \le t < m$, $v[\delta_t : \delta_{t+1}]$ is a right return word $\tau_u(q_{t+1})$ ($q_{t+1} \in B_u$), giving $q = q_1 \cdots q_m \in B_u^*$ and $p = v[\delta_m : |v|]$. Note $u \le_{\mathrm{pref}} p$ and $p$ contains no second complete occurrence of $u$.
  For any $j \in \mathbb{Z}/c\mathbb{Z}$, $w^\omega[i_j : \infty] = \tau_u(z^\omega[j]) \tau_u(z^\omega[j+1]) \cdots$. Because $v = \tau_u(q) p$ has complete $u$-occurrences at $\delta_0, \dots, \delta_m$, $i_j \in \operatorname{Occ}_w(v)$ implies $z^\omega[j : j+m] = q$ and $p \le_{\mathrm{pref}} \tau_u(b) \tau_u(z^\omega[j+m+1]) \cdots$ where $b = z^\omega[j+m]$. Since $\tau_u(b) u$ begins with $u$ and has a second complete occurrence of $u$ at offset $|\tau_u(b)| \ge 1$, whereas $p$ has no second complete occurrence of $u$, we necessarily have $|p| < |\tau_u(b) u|$. Therefore $p \le_{\mathrm{pref}} \tau_u(b) \tau_u(z^\omega[j+m+1]) \cdots$ holds **iff** $p \le_{\mathrm{pref}} \tau_u(b) u$, i.e., **iff** $b \in S_u(p)$. Conversely, $z^\omega[j : j+m] = q$ and $z^\omega[j+m] \in S_u(p)$ immediately imply $w^\omega[i_j : i_j + |v|] = \tau_u(q) p = v$. Thus $j \mapsto i_j$ bijects $\operatorname{Occ}_z(q \cdot S_u(p))$ with $\operatorname{Occ}_w(v)$.
- **(c) Collapse for $|R_w(u)| \le 2$ and Arnoux–Rauzy shifts.**
  If $|B_u| = |R_w(u)| \le 2$, then every nonempty subset $S_u(p) \subseteq B_u$ has size $1$ (giving $v' = qb$) or $|B_u|$ (giving $v' = q$, or trivial when $q = \varepsilon$). In particular, binary Christoffel words have $|R_w(u)| \le 2$ for every $u$.
  In a $d$-letter language where every right-special factor has right-degree $d$ and $|R(u)| = d$ (such as Arnoux–Rauzy shifts), consider the prefix trie of the $d$ distinct words $\{\tau_u(b) u : b \in B_u\}$. All $d$ words share the prefix $u$ and extend uniquely until the shortest right-special prefix $p_0 \ge_{\mathrm{pref}} u$. Because $p_0$ has right-degree $d$, all $d$ distinct letters occur after $p_0$; as there are only $d$ words in the trie, each of the $d$ branches immediately contains a singleton $\{b\}$. Hence for every prefix $p$ of any $\tau_u(b) u$, either $p \le_{\mathrm{pref}} p_0$ (so $|S_u(p)| = d$) or $p >_{\mathrm{pref}} p_0$ (so $|S_u(p)| = 1$); $1 < |S_u(p)| < d$ never occurs.
- **(d) Obstruction witnesses.** Verified directly in `C3` for `aababb` ($n = 6$), `aababc` ($n = 6$), and the 7-dendric 3-interval rotation word `abcabcabcbcabcabcab` ($n = 19$). $\blacksquare$

### P3. Proof of Law L3 (Universal Subset-Cut Topological Cardinality Identity)
Let $F$ be a factorial, bi-extendable language over $A$ ($|A| = d \ge 1$) with $A \subseteq F$, let $\emptyset \neq S \subseteq A$, $T = A \setminus S$, and assume $U_T = F \cap T^*$ is finite. Put $V = (S T^*) \cap F$ and $W = (T^* S) \cap F$.
For each $u \in U_T$, partition $L_F(u) = L_S(u) \sqcup L_T(u)$, $R_F(u) = R_S(u) \sqcup R_T(u)$, and $E(\mathcal{E}_F(u)) = E_{SS}(u) \sqcup E_{ST}(u) \sqcup E_{TS}(u) \sqcup E_{TT}(u)$ with sizes $e_{SS}(u), e_{ST}(u), e_{TS}(u), e_{TT}(u)$. Summing over all $u \in U_T$:
1. $\sum_{u \in U_T} |L_S(u)| = |\{(s, u) \in S \times U_T : s u \in F\}| = |V|$; symmetrically $\sum_{u \in U_T} |R_S(u)| = |W|$.
2. $\sum_{u \in U_T} |L_T(u)| = |\{(t, u) \in T \times U_T : t u \in U_T\}| = |U_T| - 1$ (every nonempty $v \in U_T$ factors uniquely as $t u$); symmetrically $\sum_{u \in U_T} |R_T(u)| = |U_T| - 1$.
3. $\sum_{u \in U_T} e_{ST}(u) = |\{(s, u, t) \in S \times U_T \times T : s u t \in F\}| = |V| - |S|$ (all elements of $V$ of length $\ge 2$, since $S \subseteq A \subseteq F$); symmetrically $\sum_{u \in U_T} e_{TS}(u) = |W| - |S|$.
4. $\sum_{u \in U_T} e_{TT}(u) = |\{(t_1, u, t_2) \in T \times U_T \times T : t_1 u t_2 \in U_T\}| = |U_T| - 1 - |T|$ (all elements of $U_T$ of length $\ge 2$, since $\{\varepsilon\} \cup T \subseteq U_T$; also exact when $T = \emptyset$ since $U_\emptyset = \{\varepsilon\}$ gives $1 - 1 - 0 = 0$).

Summing $m_F(u) = e(u) - |L_F(u)| - |R_F(u)| + 1$ over $u \in U_T$ cancels $|V|$, $|W|$, and $|U_T|$ identically:
$$\sum_{u \in U_T} m_F(u) = \sum_{u \in U_T} e_{SS}(u) + (|V| - |S|) + (|W| - |S|) + (|U_T| - 1 - |T|) - |V| - (|U_T| - 1) - |W| - (|U_T| - 1) + |U_T|$$
$$= \sum_{u \in U_T} e_{SS}(u) - 2|S| - |T| + 1 = \sum_{u \in U_T} e_{SS}(u) - d - |S| + 1.$$
Rearranging gives $|E(G^+_S(F))| = \sum_{u \in U_T} e_{SS}(u) = d + |S| - 1 + \sum_{u \in U_T} m_F(u)$, because edges $(s u, s')$ of $G^+_S(F)$ biject with triples $(s, u, s') \in S \times U_T \times S$ with $s u s' \in F$.
Since $F$ is bi-extendable and $S \subseteq A \subseteq F$, every $s' \in S$ occurs after some $r \in R_F(S)$ and every $r \in R_F(S)$ precedes some $s' \in S$, so $|V(G^+_S(F))| = |R_F(S)| + |S|$. By Euler's formula $|E| - |V| = b_1 - c$:
$$b_1(G^+_S(F)) - c(G^+_S(F)) = \Bigl(d + |S| - 1 + \sum_{u \in U_T} m_F(u)\Bigr) - \bigl(|R_F(S)| + |S|\bigr) = d - 1 - |R_F(S)| + \sum_{u \in U_T} m_F(u),$$
yielding $|R_F(S)| = d + \sum_{u \in U_T} m_F(u) + (c(G^+_S(F)) - 1) - b_1(G^+_S(F))$. $\blacksquare$

### P4. Proof of Law L4 (The $U_T$-Expansion Gluing Theorem and Forest Law)
**Graph-Replacement Lemma:** Let $G$ be a bipartite graph on $X \sqcup Y$, let $v \in X$ have neighborhood $N_G(v) = B \subseteq Y$, and let $K$ be a bipartite graph on $X' \sqcup B$ with $X' \cap X = \emptyset$. Form $G'$ by deleting $v$ (and its $|B|$ incident edges) and gluing $K$ along $B$.
1. If $G$ and $K$ are both **acyclic**, then $G'$ is **acyclic**: any simple cycle in $G'$ cannot lie entirely in $G \setminus \{v\}$ or in $K$, so it must enter $K$ at some $b_1 \in B$ and leave at some distinct $b_2 \in B$, traversing a path in $G \setminus \{v\}$ from $b_2$ back to $b_1$; adjoining the path $b_1 - v - b_2$ would yield a cycle in $G$, contradiction.
2. If $G$ and $K$ are both **connected**, then $G'$ is **connected**: deleting $v$ breaks $G$ into components each meeting $B = N_G(v)$, and gluing connected $K$ along $B$ reconnects all of them.
3. Consequently, if $G$ and $K$ are both **trees**, then $G'$ is a **tree**.

Now list the finite set $U_T \setminus \{\varepsilon\} = \{u_1, u_2, \dots, u_M\}$ in nondecreasing order of length. Define $\mathcal{G}_0 = \mathcal{E}_F(\varepsilon)$ on $A_L \sqcup A_R$. At step $k$ ($1 \le k \le M$), $u_k$ appears as a left vertex of $\mathcal{G}_{k-1}$ (inductively: if $|u_k| = 1$ it lies in $T_L \subseteq A_L$; if $u_k = t u_j$ with $|u_j| = |u_k| - 1$, $u_k$ was introduced as a left vertex when $u_j$ was expanded), and its right neighborhood in $\mathcal{G}_{k-1}$ is precisely $R_F(u_k) = \{a \in A : u_k a \in F\}$. Replace the left vertex $u_k$ by $\mathcal{E}_F(u_k)$ (whose left vertices are $\{x u_k : x \in L_F(u_k)\}$ and right vertices are $R_F(u_k)$) to obtain $\mathcal{G}_k$.
After all $M$ steps, every $u \in U_T \setminus \{\varepsilon\}$ has been expanded, leaving left-vertex set $V = (S T^*) \cap F$, right-vertex set $A$, and edge $(v, a) \iff v a \in F$: that is, $\mathcal{G}_M = \mathcal{G}_S(F)$.
By repeated application of the Graph-Replacement Lemma, $\mathcal{G}_S(F)$ is acyclic (resp. connected; a tree) whenever every $\mathcal{E}_F(u)$ ($u \in U_T$) is acyclic (resp. connected; a tree). Because $G^+_S(F)$ is the induced subgraph of $\mathcal{G}_S(F)$ on $R_F(S) \sqcup S$, acyclicity of $\mathcal{G}_S(F)$ implies $G^+_S(F)$ is a forest ($b_1(G^+_S(F)) = 0$). $\blacksquare$

### P5. Proof of Law L5 (Subset-Cut Return Theorem)
- **(a) Full free-group generation ($U_T$-connected $\implies \langle R_F(S) \rangle = F_A$).**
  Let $H = \langle R_F(S) \rangle \le F_A$, and consider the set $H \backslash F_A$ of right cosets of $H$ in $F_A$. Since $U_T$ is finite, set $L_{\max} = \max_{u \in U_T} |u|$. We prove by backward induction on $|u|$ (from $L_{\max}$ down to $0$) that for every $u \in U_T$, there exists a single right coset $C(u) \in H \backslash F_A$ satisfying:
  - **(I1)** $\forall s \in L_S(u),\ H s u = C(u)$;
  - **(I2)** $\forall t \in L_T(u),\ C(t u) = C(u)$;
  - **(I3)** $\forall s' \in R_S(u),\ H = C(u)$;
  - **(I4)** $\forall t' \in R_T(u),\ C(u t') (t')^{-1} = C(u)$.

  Fix $u \in U_T$ and assume (I1)–(I4) hold for all $w' \in U_T$ with $|w'| > |u|$ (vacuous at $|u| = L_{\max}$, where $L_T(u) = R_T(u) = \emptyset$). Define $\Phi_u : L_F(u) \sqcup R_F(u) \to H \backslash F_A$ by
  $$\Phi_u(x_L) = \begin{cases} H x u & x \in L_S(u), \\ C(x u) & x \in L_T(u), \end{cases} \qquad \Phi_u(y_R) = \begin{cases} H & y \in R_S(u), \\ C(u y) y^{-1} & y \in R_T(u). \end{cases}$$
  We check $\Phi_u(x_L) = \Phi_u(y_R)$ across every edge $(x, y) \in E(\mathcal{E}_F(u))$ (so $x u y \in F$):
  1. $x \in S, y \in S$: $x u \in R_F(S) \subseteq H$, so $\Phi_u(x_L) = H x u = H = \Phi_u(y_R)$.
  2. $x \in S, y \in T$: $x \in L_S(u y)$ with $|u y| = |u| + 1$, so by (I1) on $u y$, $H x u y = C(u y) \implies \Phi_u(x_L) = H x u = C(u y) y^{-1} = \Phi_u(y_R)$.
  3. $x \in T, y \in S$: $y \in R_S(x u)$ with $|x u| = |u| + 1$, so by (I3) on $x u$, $\Phi_u(x_L) = C(x u) = H = \Phi_u(y_R)$.
  4. $x \in T, y \in T$: $x u y \in U_T$ has length $|u| + 2$; by (I4) on $x u$ (with $y \in R_T(x u)$) and (I2) on $u y$ (with $x \in L_T(u y)$), $\Phi_u(x_L) = C(x u) = C(x u y) y^{-1} = C(u y) y^{-1} = \Phi_u(y_R)$.

  Because $F$ is bi-extendable, $\mathcal{E}_F(u)$ is nonempty; because $\mathcal{E}_F(u)$ is connected and $\Phi_u$ is constant across every edge, $\Phi_u$ takes a single constant value $C(u) \in H \backslash F_A$ on all of $L_F(u) \sqcup R_F(u)$, establishing (I1)–(I4) for $u$.
  Now evaluate at $u = \varepsilon$: since $S \subseteq A \subseteq F$ and $F$ is bi-extendable, $L_S(\varepsilon) = R_S(\varepsilon) = S \neq \emptyset$ and $R_T(\varepsilon) = T$.
  - By (I3) at $\varepsilon$: $C(\varepsilon) = H$.
  - By forward induction on $|u|$ via (I2): for any $u = t_1 \cdots t_m \in U_T$, $t_1 \in L_T(t_2 \cdots t_m)$ implies $C(t_1 \cdots t_m) = C(t_2 \cdots t_m) = \dots = C(\varepsilon) = H$.
  - By (I1) at $\varepsilon$: for every $s \in S$, $H s = C(\varepsilon) = H \implies s \in H$.
  - By (I4) at $\varepsilon$: for every $t \in T$, $H = C(\varepsilon) = C(t) t^{-1} = H t^{-1} \implies t \in H$.
  Hence $A = S \cup T \subseteq H$, so $H = \langle R_F(S) \rangle = F_A$.
- **(b) Basis dichotomy ($U_T$-dendric).**
  If $\mathcal{E}_F(u)$ is a tree for every $u \in U_T$, then $m_F(u) = 0$ for all $u \in U_T$, $b_1(G^+_S(F)) = 0$ by **L4**, and $\langle R_F(S) \rangle = F_A$ by **(a)**. Substituting into **L3** gives $|R_F(S)| = d + c(G^+_S(F)) - 1 \ge d$. Because $F_A$ is a free group of rank $d$ (which is Hopfian: any generating set of size $d$ is a free basis), $R_F(S)$ is a basis of $F_A$ iff $|R_F(S)| = d$ iff $c(G^+_S(F)) = 1$ (i.e. $G^+_S(F)$ is a tree). When $c(G^+_S(F)) > 1$, the Stallings folding has rank $d$ from $|R_F(S)| = d + c(G^+_S(F)) - 1$ generators, so the redundancy (nullity) is exactly $c(G^+_S(F)) - 1$. $\blacksquare$

### P6. Proof of Law L6 (Exact Topology of $\mathcal{E}_{\mathcal{D}_S(F)}(\varepsilon)$ and Contraction-Cycle Obstruction)
- **(a) Universal component lower bound.**
  Define $\pi : V(\mathcal{E}_{\mathcal{D}_S(F)}(\varepsilon)) \to V(G^+_S(F))$ on $R_F(S)_L \sqcup R_F(S)_R \to R_F(S)_L \sqcup S_R$ by $\pi((r_1)_L) = (r_1)_L$ and $\pi((r_2)_R) = \operatorname{first}(r_2)_R \in S_R$. Every edge $(r_1, r_2)$ of $\mathcal{E}_{\mathcal{D}_S(F)}(\varepsilon)$ witnesses $r_1 r_2 \in F$ (followed by $S$), hence $r_1 \cdot \operatorname{first}(r_2) \in F$, which is the edge $(r_1, \operatorname{first}(r_2))$ of $G^+_S(F)$. Since $\pi$ is surjective on vertices (every $s' \in S$ begins at least one $r_2 \in R_F(S)$) and maps edges to edges, $c(\mathcal{E}_{\mathcal{D}_S(F)}(\varepsilon)) \ge c(G^+_S(F))$.
- **(b) Exact component and first-Betti formula under $(U_T, V)$-dendricity.**
  Assume $\mathcal{E}_F(u)$ is a tree for all $u \in U_T$ and $\mathcal{E}_F(u v)$ is a tree for all $u \in U_T, v \in V = (S T^*) \cap F$ with $u v \in F$.
  First, for any fixed $v \in V$, apply the exact left-expansion construction of **P4** starting from the tree $\mathcal{E}_F(v)$ (replacing each left vertex $u \in U_T \setminus \{\varepsilon\}$ with $u v \in F$ by the tree $\mathcal{E}_F(u v)$ in nondecreasing order of $|u|$). Since $v$ begins with a letter of $S$, every finished left vertex $r_1 \in (S T^*) \cap F$ with $r_1 v \in F$ belongs to $R_F(S)$. By the Graph-Replacement Lemma, the resulting bipartite graph $\mathcal{G}_S^{\mathrm{left}}(v)$ on $\{r_1 \in R_F(S) : r_1 v \in F\} \sqcup R_F(v)$ is a **tree**.

  Now build $\mathcal{E}_{\mathcal{D}_S(F)}(\varepsilon)$ from $\mathcal{H}_0 := G^+_S(F)$ (which has $c(\mathcal{H}_0) = c(G^+_S)$ and $b_1(\mathcal{H}_0) = 0$ by **L4**) by processing every $v \in V$ in nondecreasing order of length:
  - When processing right vertex $v$ of the current bipartite graph $\mathcal{H}$, its left neighborhood in $\mathcal{H}$ is $L_{\mathcal{H}}(v) = \{r_1 \in R_F(S) : r_1 v \in F\}$, which is the left vertex set of the tree $T_v := \mathcal{G}_S^{\mathrm{left}}(v)$.
  - Partition $R_F(v) = Q \sqcup R_T(v)$ where $Q = R_S(v)$. If $R_T(v) = \emptyset$, then $v \in R_F(S)$ is maximal and needs no expansion (note $T_v[N(Q) \cup Q] = T_v$ has $c = 1$, contributing $c - 1 = 0$). Otherwise ($R_T(v) \neq \emptyset$), replace right vertex $v$ in $\mathcal{H}$ by the connected quotient graph $K_v := \overline{\mathcal{G}}_S^{\mathrm{left}}(v)$ obtained from $T_v$ by collapsing $Q$ (if nonempty) into a single fresh right vertex $v_R$ (and keeping each $t \in R_T(v)$ as a fresh right vertex $(vt)_R$).
  - **Betti number of $K_v$:** If $Q = \emptyset$, $K_v = T_v$ is a tree ($b_1(K_v) = 0$). If $Q \neq \emptyset$, let $e_Q$ be the number of edges of $T_v$ incident to $Q$ and $k_Q = |N_{T_v}(Q)|$. Collapsing $Q$ to one vertex $v_R$ removes $|Q| - 1$ vertices and merges $e_Q - k_Q$ parallel edges while preserving connectivity ($c(K_v) = 1$). Since $|E(T_v)| - |V(T_v)| + 1 = 0$,
    $$b_1(K_v) = \bigl(|E(T_v)| - (e_Q - k_Q)\bigr) - \bigl(|V(T_v)| - (|Q| - 1)\bigr) + 1 = |Q| + k_Q - e_Q - 1.$$
    Because the induced subgraph $T_Q(v) := T_v[N_{T_v}(Q) \cup Q]$ is a forest (subgraph of the tree $T_v$) with $|Q| + k_Q$ vertices and $e_Q$ edges, $c(T_Q(v)) = |Q| + k_Q - e_Q$, hence $b_1(K_v) = c(T_Q(v)) - 1$.
  - **Additivity under vertex replacement:** Replacing right vertex $v$ (with neighborhood $L_{\mathcal{H}}(v)$) by any connected bipartite graph $K_v$ on $L_{\mathcal{H}}(v) \sqcup R_{K_v}$ (with fresh right vertices $R_{K_v}$) preserves $c(\mathcal{H}') = c(\mathcal{H})$ and updates Euler characteristic by
    $$b_1(\mathcal{H}') = \bigl(|E(\mathcal{H})| - |L_{\mathcal{H}}(v)| + |E(K_v)|\bigr) - \bigl(|V(\mathcal{H})| - 1 + |R_{K_v}|\bigr) + c(\mathcal{H}) = b_1(\mathcal{H}) + b_1(K_v).$$
  After all $v \in V$ are processed, the final graph is identically $\mathcal{E}_{\mathcal{D}_S(F)}(\varepsilon)$ (left vertices $R_F(S)$, right vertices $R_F(S)$, edge $(r_1, r_2) \iff \exists s'' \in S,\ r_1 r_2 s'' \in F$), giving $c(\mathcal{E}_{\mathcal{D}_S(F)}(\varepsilon)) = c(G^+_S(F))$ and $b_1(\mathcal{E}_{\mathcal{D}_S(F)}(\varepsilon)) = \sum_{v \in R_F(S)} (c(T_{R_S(v)}(v)) - 1)$.
- **(c) Cycle-creation witnesses.** Verified directly in `C5` (`aaababac` at $n = 8$, `aacabacababacababacabac` at $n = 23$ with 6-dendricity, and infinite 3-IET `ietC`). $\blacksquare$

### P7. Proof of Law L7 (Linear Boundary-Annotated Derivation, Associativity, and Seam-Split Law)
- **(a) Exact bijection:** Let $w \in A^+$ and $u \in F^+(w)$ with linear occurrences $0 \le i_0 < \dots < i_{c-1} \le |w| - |u|$ ($c \ge 1$). Then $p_u = w[0 : i_0]$, $s_u = w[i_{c-1} : |w|]$, and $\tau_u(\mathcal{D}_u(w)) = w[i_0 : i_{c-1}]$, so $p_u \cdot \tau_u(\mathcal{D}_u(w)) \cdot s_u = w$. Conversely, given any admissible tuple $(p, z, s, \tau)$ (where $p u$ has $u$ only as a suffix, $s$ has $u$ only as a prefix, each $\tau(b) u$ has $u$ only as prefix and suffix, and $\tau$ is injective on $\operatorname{alph}(z)$), the exact occurrences of $u$ in $w' = p \tau(z) s$ are precisely the boundary points between $p$, the blocks $\tau(z_j)$, and $s$; hence $\widehat{\mathcal{D}}_u(w')$ recovers $(p, z, s, \tau)$ uniquely up to alphabet relabelling.
- **(b) Associative composition:** Let $v' \in F^+(\mathcal{D}_u(w))$ occur at indices $0 \le j_0 < \dots < j_{r-1} \le c - 1 - |v'|$ in $\mathcal{D}_u(w)$, and set $v = \tau_u(v') u$. Just as in **P2(a)**, $v$ starts with $u$ and ends with $u$, and its internal complete occurrences of $u$ uniquely parse $\tau_u(v')$ via injective $\tau_u$. Therefore an index $k \in [0, |w| - |v|]$ belongs to $\operatorname{Occ}^{\mathrm{lin}}_w(v)$ **iff** $k = i_j$ for some $j \in \operatorname{Occ}^{\mathrm{lin}}_{\mathcal{D}_u(w)}(v')$. In particular, the first occurrence of $v$ is $i_{j_0}$ (giving $p_v = w[0 : i_{j_0}] = p_u \cdot \tau_u(p_{v'})$), the last occurrence is $i_{j_{r-1}}$ (giving $s_v = w[i_{j_{r-1}} : |w|] = \tau_u(s_{v'}) \cdot s_u$), and the internal blocks are $\tau_u$ applied to the internal $v'$-return blocks of $\mathcal{D}_u(w)$, yielding $\mathcal{D}_v(w) \cong \mathcal{D}_{v'}(\mathcal{D}_u(w))$ and $\tau_v = \tau_u \circ \tau_{v'}$.
- **(c) Linear-vs-cyclic seam-split law:** For primitive $w$, the cyclic occurrences of $u$ are $\operatorname{Occ}^{\mathrm{cyc}}_w(u) = \operatorname{Occ}^{\mathrm{lin}}_w(u) \sqcup W_{\mathrm{seam}}$, where $W_{\mathrm{seam}} \subseteq (|w| - |u|, |w|)$ are the wrap-around occurrences crossing $|w| \to 0$. All consecutive cyclic gaps between adjacent elements of $\operatorname{Occ}^{\mathrm{lin}}_w(u)$ (other than $i_{c-1} \to i_0 + n$) match $R^{\mathrm{lin}}_w(u)$ identically. The remaining cyclic arc from $i_{c-1}$ to $i_0 + n$ spells the seam word $s_u p_u$, and its internal cyclic occurrences of $u$ are precisely the occurrences of $u$ inside $(s_u p_u) u$ (with endpoints $0$ and $|s_u p_u|$ corresponding to $i_{c-1}$ and $i_0 + n$). Cutting $s_u p_u$ at those points yields the exact seam return blocks $R_{\mathrm{seam}}(u)$, so $R^{\mathrm{cyc}}_w(u) = R^{\mathrm{lin}}_w(u) \cup R_{\mathrm{seam}}(u)$. When $W_{\mathrm{seam}} = \emptyset$ (always true for $|u| = 1$), $R_{\mathrm{seam}}(u) = \{s_u p_u\}$. $\blacksquare$

---

## 4. Exhaustive Computational Verification Summary (`verify_all.py` / `results.txt`)

All checks `C1`–`C7` passed in `21.15s` with zero failures:
- **C1 (L1):** $745$ binary necklaces ($n \le 12$) + $3{,}124$ ternary necklaces ($n \le 9$) + all $n = 13$ $\mathcal{E}(\varepsilon)$-tree binary necklaces. Confirmed exact minimality of `aabb` ($n = 4$), `aaaabaababaab` ($n = 13$, binary tree $\mathcal{E}(\varepsilon)$), and `aabbc` ($n = 5$, ternary tree $\mathcal{E}(\varepsilon)$).
- **C2 (L2a):** $32{,}960$ $(w, u, v')$ triples ($4{,}957$ overlapping $u$; $23{,}511$ wrap-around $|\tau_u(v') u| > |w|$).
- **C3 (L2b–d):** $199$ Christoffel words ($n \le 25$, $10{,}724$ prefix edges: $0$ obstructions); Arnoux–Rauzy $T_3$–$T_5$ and $Q_4$–$Q_5$ ($45$ RS-prefix edges: $0$ obstructions); minimal obstructed pairs binary $n = 6$ (`aababb`), ternary $n = 6$ (`aababc`), and 7-dendric $n = 19$ 3-interval rotation (`abcabcabcbcabcabcab`: $5$ length-1 obstructions, all remaining $F_3$-bases).
- **C4 (L3–L5):** $3{,}879$ words, $24{,}197$ $(w, S)$ pairs ($100\%$ exact match on L3; $6{,}854/6{,}854$ on L4; $9{,}541/9{,}541$ on L5a; $3{,}937/3{,}937$ on L5b with $3{,}762$ bases and $175$ disconnected non-bases, minimal witness $n = 7$ `aababcb` at $S = \{\mathtt{b}, \mathtt{c}\}$).
- **C5 (L6):** $18{,}852$ $(w, S)$ pairs ($100\%$ on L6a; $976/976$ on L6b; $39$ cycle witnesses minimal at $n = 8$ `aaababac` and 6-dendric $n = 23$ `aacabacababacababacabac`; $27$ disconnected witnesses minimal at $n = 9$ `abababcbc`).
- **C6 (L7):** $20{,}774$ linear $(w, u)$ pairs ($12{,}510$ $c = 1$ boundary cases; $1{,}916$ nontrivial seam splits) and $17{,}187$ associative composition triples ($100\%$).
- **C7 (Conservation & Saturation):** $1{,}518$ necklaces + $138$ Christoffel words ($100\%$).

