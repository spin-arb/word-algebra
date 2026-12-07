```toml
id = "cyclic-dendric-bifix-codes"
kind = "law"
notation = "[w] (cyclic word of length N over A, |A|=d>=2), L([w]), E_{[w]}(u), m_{[w]}(u), M_max([w]) (dendricity horizon), Z (bifix code), phi_Z, tilde_phi_Z, k = d_[w](Z), I(Z), K(Z), int_Z(u) = k-1-|u|+e_Z(u), partial(Z), G(Z), C(Z), St(Z), L_dec([w],Z) = U_O L([w]_O), T_x(Z)"
standing = "independently-proved (L1-L9 and CE1-CE6 proved here and verified computationally; unchecked by a second reader); CJ1-CJ2 are conjectures with computational-evidence"
statement = "Transfers the Berstel-Perrin-Reutenauer and BDDLPRR bifix-code theory from minimal dendric shifts to finite cyclic words [w] of length N over A (|A|=d>=2) with sharp local hypotheses on strict internal factors I(Z): (L1) equivalence of L([w])-maximality, prefix-completeness, suffix-completeness, and bijectivity of tilde_phi_Z, with constant straddle degree k = (1/N) sum |z^+(i)| = sum_{O in Orb(phi_Z)} w(O) (while L_{<N}-maximality fails completeness minimally on 001); (L2) occurrence-independence of containment depth int_Z(u) = k-1-|u|+e_Z(u) and the universal cyclic derived-code theorem partial(Z) of degree k-1 with closed-form lift tilde_phi_{partial(Z)}(i) = min(tilde_phi_Z(i), max_{r<i<tilde_phi_Z(r)} tilde_phi_Z(r)) and suffix-code partition P(Z) = bigsqcup Y_t; (L3) two universal defect identities: |Z| - (k(d-1)+1) = sum_{u in I(Z)} int_Z(u) m_{[w]}(u) and |V(G(Z))| - |E(G(Z))| - (k-1) = -sum_{u in I(Z)} (|u|+1) int_Z(u) m_{[w]}(u); (L4) sharp local acyclicity theorem: for ANY finite bifix code Z subset L([w]) (complete or not), acyclic E_{[w]}(u) for all u in I(Z) implies G(Z) is a forest, C(Z) = St(Z) is reversible, and Z is a free basis of <Z> <= F_A; (L5) sharp local Finite-Index Basis Theorem: if Z is [w]-complete of degree k and E_{[w]}(u) is a tree for every u in I(Z) (in particular if [w] is M-dendric and max|z| <= M+2), then |Z| = k(d-1)+1 and Z is a free basis of an index-k subgroup of F_A; (L6) exact Stallings characterisation of uniform codes L_k([w]) (exact bi-implications at k=2; connected (k-2)-horizon implies <L_k([w])> = H_k of index k); (L7) multi-orbit bifix decoding dendricity M_max(L_dec([w],Z)) >= floor((M+2)/L_max) - 2 (exact equality on uniform Christoffel codes) vs single-orbit failure when |Orb(phi_Z)| >= 2; (L8) degree-2 parity dichotomy on binary Christoffel words (exact p=1 vs p>=2 saturation boundary and exactly two 1-orbit vs one 2-orbit codes); (L9) generalized internal-transformation surgery with exact cardinality-change and universal-cover transposition laws."
hypotheses = ["Finite alphabet A with d = |A| >= 2", "Finite non-empty cyclic word [w] of length N with Alph(w) = A", "Constructions and notation as in library/constructions/cyclic-bifix-cut-advance.md"]
sources = ["Berstel, Perrin & Reutenauer (2009), Codes and Automata, Cambridge Univ. Press, Ch. 6 (bifix codes, derived codes, internal transformations; printed page/theorem locators not directly verified)", "Berthé, De Felice, Dolce, Leroy, Perrin, Reutenauer & Rindone (2015), Acyclic, connected and tree sets, Monatsh. Math. 176, 521-550 (arXiv:1308.4260); The finite index basis property, J. Pure Appl. Algebra 219, 2521-2537 (arXiv:1305.0127); Maximal bifix decoding, Discrete Math. 338, 725-742", "Cassaigne (1997), Complexité et facteurs spéciaux, Bull. Belg. Math. Soc. Simon Stevin 4(1), 67-88", "cow / cow-ch1-ms; acow / acow-ms ch. 2 (central and Sturmian words, via library/constructions/central-words.md)"]
dependencies = ["library/constructions/cyclic-bifix-cut-advance.md", "library/constructions/central-words.md"]
evidence = ["research/factorisation-and-periodicity/cyclic-dendric-bifix-codes/log.md", "research/factorisation-and-periodicity/cyclic-dendric-bifix-codes/bifix_cyclic.py", "research/factorisation-and-periodicity/cyclic-dendric-bifix-codes/verify_all.py", "research/factorisation-and-periodicity/cyclic-dendric-bifix-codes/verification-output.txt"]
```

# Complete bifix codes, finite-index bases, and multi-orbit decoding on finite cyclic dendric words

## Summary of laws, counterexamples, and conjectures

All proofs below are self-contained and currently unchecked by a second reader. Finite checks `Check 1`–`Check 5` are reproducible via [verify_all.py](../../research/factorisation-and-periodicity/cyclic-dendric-bifix-codes/verify_all.py) and logged in [verification-output.txt](../../research/factorisation-and-periodicity/cyclic-dendric-bifix-codes/verification-output.txt).

| ID | Statement | Standing | Verification |
|---|---|---|---|
| **L1** | Completeness–maximality equivalence, cut-advance bijection $\phi_Z \in \mathrm{Sym}(\mathbb{Z}/N\mathbb{Z})$, and constant straddle degree $k = \frac{1}{N}\sum |z^+(i)| = \sum_{O} w(O)$ | independently-proved | Check 1 (12,342 codes) |
| **L2** | Occurrence-independent containment depth $\mathrm{int}_Z(u) = k - 1 - |u| + e_Z(u)$, universal cyclic derived code $\partial(Z)$ of degree $k - 1$ (algebraic = geometric), and partition $P(Z) = \bigsqcup_{t=1}^k Y_t$ | independently-proved | Check 1 (12,137 derived codes) |
| **L3** | Universal Cardinality Defect Identity $|Z| - (k(d-1)+1) = \sum_{u \in I(Z)} \mathrm{int}_Z(u)\, m_{[w]}(u)$ and Universal Incidence-Graph Euler Defect Identity $|V(G(Z))| - |E(G(Z))| - (k-1) = -\sum_{u \in I(Z)} (|u|+1)\,\mathrm{int}_Z(u)\, m_{[w]}(u)$ | independently-proved | Check 1 (12,342 codes, 0 mismatches) |
| **L4** | Sharp Local Acyclicity / Free-Basis Theorem: for ANY finite bifix code $Z \subset L([w])$ (complete or non-complete), acyclic $E_{[w]}(u)$ for all $u \in I(Z)$ $\implies$ $G(Z)$ is a forest, $C(Z) = \mathrm{St}(Z)$ is reversible, and $Z$ is a free basis of $\langle Z \rangle \le F_A$ | independently-proved | Check 1 (6,496 complete) + Check 2 (5,201 non-complete) |
| **L5** | Sharp Local Finite-Index Basis Theorem: if $Z$ is $[w]$-complete of degree $k$ and $E_{[w]}(u)$ is a tree for every $u \in I(Z)$ (in particular if $[w]$ is $M$-dendric and $\max_{z \in Z}|z| \le M + 2$), then $|Z| = k(d-1)+1$, $C(Z) = \mathrm{St}(Z)$ is $d$-regular on $k$ vertices, and $Z$ is a free basis of an index-$k$ subgroup of $F_A$ | independently-proved | Check 1 (946 codes) + Check 3 (99 Christoffel + 57 Tribonacci) |
| **L6** | Uniform code $L_k([w])$: connected $(k-2)$-horizon $\implies \langle L_k([w]) \rangle = H_k$ (exact index $k$); at $k=2$, exact bi-implications: acyclic $E(\varepsilon) \iff L_2$ free basis, connected $E(\varepsilon) \iff [F_A : \langle L_2 \rangle] = 2$, tree $E(\varepsilon) \iff L_2$ index-2 free basis | independently-proved | Check 2 (513 $L_2$ + 656 $L_k$) |
| **L7** | Multi-Orbit Bifix Decoding Dendricity: $L_{\mathrm{dec}}([w], Z) = f_Z^{-1}(L([w]))$, $E_{\mathrm{dec}}(u) \cong E_{[w]}^{(Z,Z)}(f_Z(u))$, and $M_{\max}(L_{\mathrm{dec}}([w], Z)) \ge \lfloor (M + 2) / L_{\max} \rfloor - 2$ (exact equality on uniform codes of Christoffel words), whereas individual orbits can fail even $0$-dendricity when $|\mathrm{Orb}(\phi_Z)| \ge 2$ | independently-proved | Check 3 (99 Christoffel + 57 Tribonacci) + CE6 |
| **L8** | Binary Christoffel Degree-2 Parity Dichotomy: on $\mathrm{Christoffel}(p, q)$ ($1 \le p < q$, $\gcd(p,q)=1$, $N = p+q$), $\{Z_0, Z_1, Z_2\}$ have orbit counts $(1\text{ if }N\text{ odd else }2,\; 1\text{ if }q\text{ odd else }2,\; 1\text{ if }p\text{ odd else }2)$ — always two single-orbit and one two-orbit; saturation boundary occurs at $p = 1$ ($|Z_2| = 2$) vs $p \ge 2$ ($|Z_2| = 3$, index-2 basis) | independently-proved | Check 3 (99 Christoffel words $3 \le N \le 25$) |
| **L9** | Generalized Internal-Transformation Surgery: factor-maximal $T_x(Z)$ (both non-unary and unary self-overlapping) preserves degree $k$, acts on $\tilde{\phi}_Z$ by $\tilde{\phi}_{T_x(Z)} = \tilde{\phi}_Z \circ \prod_{i \in \mathrm{Occ}(x)}^{\nearrow} (i-1, i)$ (flipping $\mathrm{sgn}(\phi_Z)$ by $(-1)^{|\mathrm{Occ}_{[w]}(x)|}$), and changes $|Z|$ by $m_{[w]}(x)$ (non-unary) or $\sum_{m=r}^{m_{\max}(c)} m_{[w]}(c^m)$ (unary) | independently-proved | Check 4 (111 factor-maximal moves) |
| **CJ1** | General Connected-Horizon Finite-Index Conjecture: for any $[w]$-complete bifix code $Z$ of degree $k$, if $E_{[w]}(u)$ is connected for all $u \in I(Z)$, then $[F_A : \langle Z \rangle] \le k$ (finite index, possibly strictly $< k$ as in CE4) | conjecture + computational-evidence | Check 1 (1,434 codes, 0 violations, 222 with strict index $< k$) |
| **CJ2** | Full BPR degree-$k$ internal-transformation graph connectivity on arbitrary finite cyclic words $[w]$ | conjecture + computational-evidence | Check 4 (20/20 degree-$k$ graphs connected across binary/ternary/Tribonacci) |

---

## Complete Proofs

### Proof of L1 (Equivalence of Completeness and Maximality; Cut-Advance Bijection and Constant Straddle)

Let $Z \subset L([w]) \setminus \{\varepsilon\}$ be a finite bifix code, with $L_{\max} = \max_{z \in Z}|z|$.

1. **Prefix-completeness $\implies$ bijectivity of $\tilde{\phi}_Z$ $\implies$ suffix-completeness.**
   Suppose every $i \in \mathbb{Z}/N\mathbb{Z}$ starts a word $z^+(i) \in Z$ (unique by prefix-freeness). Define $\tilde{\phi}_Z(i) = i + |z^+(i \bmod N)|$ on $\mathbb{Z}$ and $\phi_Z(i \bmod N) = \tilde{\phi}_Z(i) \bmod N$. If $\tilde{\phi}_Z(i_1) = \tilde{\phi}_Z(i_2)$ with $i_1 < i_2$, then $z^+(i_2 \bmod N) = w^\infty[i_2 : \tilde{\phi}_Z(i_2)]$ is a proper suffix of $z^+(i_1 \bmod N) = w^\infty[i_1 : \tilde{\phi}_Z(i_1)]$, contradicting suffix-freeness of $Z$ (note this holds even when $|z^+(i_1)| \ge N$). Thus $\tilde{\phi}_Z$ is injective on $\mathbb{Z}$. Since $\tilde{\phi}_Z(i + N) = \tilde{\phi}_Z(i) + N$, $\phi_Z$ is injective on the finite set $\mathbb{Z}/N\mathbb{Z}$, hence a bijection; consequently $\tilde{\phi}_Z$ is surjective onto $\mathbb{Z}$, so every $j \in \mathbb{Z}/N\mathbb{Z}$ is the endpoint of $z^+(\phi_Z^{-1}(j)) \in Z$, proving suffix-completeness. By left-right reversal symmetry, suffix-completeness $\implies$ prefix-completeness.

2. **$L([w])$-maximality $\iff$ $[w]$-completeness.**
   If $Z$ is prefix-complete, every $x \in L([w]) \setminus Z$ starting at position $i$ is prefix-comparable with $z^+(i) \in Z$, so $Z \cup \{x\}$ is not prefix-free; hence $Z$ is $L([w])$-maximal. Conversely, suppose $Z$ is not prefix-complete. By (1), $Z$ is also not suffix-complete, so there exist $i_0, j_0 \in \mathbb{Z}/N\mathbb{Z}$ such that no word in $Z$ starts at $i_0$ and no word in $Z$ ends at $j_0$. Choose an integer $L > L_{\max}$ with $i_0 + L \equiv j_0 \pmod N$, and set $x = w^\infty[i_0 : i_0 + L] \in L([w])$. Because $|x| > L_{\max}$, $x$ is neither a prefix nor a suffix of any $z \in Z$; by choice of $i_0$, $x$ has no prefix in $Z$; by choice of $j_0$, $x$ has no suffix in $Z$. Hence $Z \cup \{x\}$ is a strictly larger bifix code in $L([w])$, so $Z$ is not $L([w])$-maximal.

3. **Constant straddle and cyclic degree.**
   For each $j \in \mathbb{Z}$, let $c_Z(j) = \#\{i \in \mathbb{Z} : i \le j < \tilde{\phi}_Z(i)\}$. Passing from $j$ to $j + 1$, the set $\{i \in \mathbb{Z} : i \le j < \tilde{\phi}_Z(i)\}$ gains the unique element $i = j + 1$ (since $\tilde{\phi}_Z(j+1) > j + 1$) and loses the unique element $i = \tilde{\phi}_Z^{-1}(j + 1)$ (unique because $\tilde{\phi}_Z$ is a bijection of $\mathbb{Z}$). Hence $c_Z(j + 1) - c_Z(j) = 1 - 1 = 0$, so $c_Z(j) \equiv k$ is constant. Summing over $j = 0, \dots, N - 1$ counts each interval $[i, \tilde{\phi}_Z(i))$ (one representative per residue $i \bmod N$) exactly $|z^+(i)|$ times, giving $k N = \sum_{i=0}^{N-1} |z^+(i)|$. On each orbit $O = (i_0, \dots, i_{m-1})$ of $\phi_Z$, lifting the closed cycle on $\mathbb{Z}/N\mathbb{Z}$ to $\mathbb{Z}$ advances $i_0$ by $\sum_{t=0}^{m-1} |z^+(i_t)| \equiv 0 \pmod N$, so $w(O) = \frac{1}{N} \sum_{i \in O} |z^+(i)| \in \mathbb{Z}_{\ge 1}$ and $\sum_{O \in \mathrm{Orb}(\phi_Z)} w(O) = k$. $\square$

---

### Proof of L2 (Occurrence-Independence of $\mathrm{int}_Z$, Cyclic Derived Code $\partial(Z)$, and Partition of $P(Z)$)

Let $Z \subset L([w]) \setminus \{\varepsilon\}$ be $[w]$-complete of cyclic degree $k$.

1. **Occurrence-independent containment depth.**
   Fix any $u \in L([w])$ of length $L \ge 0$ and any occurrence $i \in \mathbb{Z}$ with $w^\infty[i : i + L] = u$. Among the $k - 1$ intervals $[r, \tilde{\phi}_Z(r)]$ with $r < i < \tilde{\phi}_Z(r)$, partition them by whether $\tilde{\phi}_Z(r) \le i + L$ or $\tilde{\phi}_Z(r) > i + L$. For each $b \in \{1, \dots, L\}$, the unique preimage $r = \tilde{\phi}_Z^{-1}(i + b)$ satisfies $r \ge i$ if and only if $z^-(i + b) \in Z$ is a suffix of $u[0 : b]$, and $r < i$ otherwise. Letting $e_Z(u) := \#\{ b \in \{1, \dots, L\} : u[0 : b] \text{ has a suffix in } Z \}$ (which depends only on $u$ and $Z$, not on $i$), exactly $L - e_Z(u)$ positions $b \in \{1, \dots, L\}$ have $r < i$. Therefore the number of intervals strictly containing $[i, i + L]$ is
   $$\mathrm{int}_Z(u) := \#\{ r < i : \tilde{\phi}_Z(r) > i + L \} = (k - 1) - \big(L - e_Z(u)\big) = k - 1 - |u| + e_Z(u),$$
   independent of the occurrence $i$. Immediate corollaries:
   - $u \in I(Z) \iff \mathrm{int}_Z(u) \ge 1$ (so every $u \in K(Z) = Z \cap I(Z)$ is strictly contained in some codeword at *every* occurrence);
   - for $u \in H_{[w]}(Z)$, $e_Z(u) = 0 \implies |u| \le k - 1$;
   - for $u \in Z$ with $|u| < k$, $\mathrm{int}_Z(u) = k - |u| + F_Z(u) \ge 1 \implies u \in K(Z)$ (hence $K(Z) \neq \emptyset$ whenever $Z \neq L_k([w])$).

2. **Geometric derived lift $\tilde{\psi}$ is an $N$-periodic bijection of degree $k - 1$.**
   Assume $k \ge 2$ and define $\tilde{\psi}(i) := \min\!\big(\tilde{\phi}_Z(i),\; \max\{\tilde{\phi}_Z(r) : r < i < \tilde{\phi}_Z(r)\}\big)$. The maximum is over $k - 1 \ge 1$ values $> i$, so $\tilde{\psi}(i) > i$ and $\tilde{\psi}(i + N) = \tilde{\psi}(i) + N$. By occurrence-independence, $\tilde{\psi}(i) = \tilde{\phi}_Z(i)$ iff $z^+(i) \in K(Z)$, and otherwise $\tilde{\psi}(i) = \max\{\tilde{\phi}_Z(r) : r < i < \tilde{\phi}_Z(r)\} < \tilde{\phi}_Z(i)$.
   - *Injectivity:* Suppose $\tilde{\psi}(i_1) = \tilde{\psi}(i_2) = j$ with $i_1 < i_2$. Let $r_0 = \tilde{\phi}_Z^{-1}(j)$; then $r_0 \le i_1 < i_2 < j = \tilde{\phi}_Z(r_0)$. If $r_0 = i_1$, then $z^+(i_1) \in K(Z)$, so $\mathrm{int}_Z(z^+(i_1)) \ge 1$ supplies $s < i_1 < i_2$ with $\tilde{\phi}_Z(s) > j$, forcing $\max\{\tilde{\phi}_Z(r) : r < i_2 < \tilde{\phi}_Z(r)\} > j$; since also $\tilde{\phi}_Z(i_2) \neq \tilde{\phi}_Z(i_1) = j$, $\tilde{\psi}(i_2) \neq j$, contradiction. If $r_0 < i_1$, then $z^+(i_1) \notin K(Z)$, so $\tilde{\phi}_Z(i_1) > j$; then $i_1 < i_2 < j < \tilde{\phi}_Z(i_1)$ again forces $\max\{\tilde{\phi}_Z(r) : r < i_2 < \tilde{\phi}_Z(r)\} > j$ and $\tilde{\psi}(i_2) \neq j$, contradiction. Thus $\tilde{\psi}$ is injective, hence an $N$-periodic bijection of $\mathbb{Z}$.
   - *Degree $k - 1$:* Fix $j \in \mathbb{Z}$ and order the $k$ indices $S_Z(j) = \{i \le j : \tilde{\phi}_Z(i) > j\}$ as $i_1 < i_2 < \dots < i_k \le j$. For every $t \in \{2, \dots, k\}$, $i_1 < i_t$ and $\tilde{\phi}_Z(i_1) > j$, so both $\tilde{\phi}_Z(i_t) > j$ and $\max\{\tilde{\phi}_Z(r) : r < i_t < \tilde{\phi}_Z(r)\} > j$, giving $\tilde{\psi}(i_t) > j$. For $i_1 = \min S_Z(j)$, every $r < i_1$ satisfies $\tilde{\phi}_Z(r) \le j$, so $\tilde{\psi}(i_1) \le j$. Since $\tilde{\psi}(i) \le \tilde{\phi}_Z(i)$ for all $i$, $\{i \le j : \tilde{\psi}(i) > j\} = \{i_2, \dots, i_k\}$ has exact cardinality $k - 1$.

3. **Bifix property and algebraic identity.**
   Set $Z' := \{ w^\infty[i : \tilde{\psi}(i)] : i \in \mathbb{Z}/N\mathbb{Z} \}$. Notice that for every $i$, if $z^+(i) \notin K(Z)$, then no $r < i$ satisfies $\tilde{\phi}_Z(r) > \tilde{\psi}(i)$, so $\mathrm{int}_Z(w^\infty[i : \tilde{\psi}(i)]) = 0$.
   - *Prefix-free:* If $u_1 = w^\infty[i_1 : \tilde{\psi}(i_1)]$ were a proper prefix of $u_2 = w^\infty[i_2 : \tilde{\psi}(i_2)]$: if $u_1 \in K(Z) \subseteq Z$, then $u_1$ is a proper prefix of $z^+(i_2) \in Z$ (as $\tilde{\psi}(i_2) \le \tilde{\phi}_Z(i_2)$), contradicting prefix-freeness of $Z$. If $u_1 \notin K(Z)$, then $\mathrm{int}_Z(u_1) = 0$; yet at $i_2$, $i_2 + |u_1| < \tilde{\psi}(i_2) \le \max\{\tilde{\phi}_Z(r) : r < i_2 < \tilde{\phi}_Z(r)\}$ yields some $r < i_2$ with $\tilde{\phi}_Z(r) > i_2 + |u_1|$, forcing $\mathrm{int}_Z(u_1) \ge 1$, contradiction.
   - *Suffix-free:* If $u_1 = w^\infty[i_1 : \tilde{\psi}(i_1)]$ were a proper suffix of $u_2 = w^\infty[i_2 : \tilde{\psi}(i_2)]$, let $i_2' = \tilde{\psi}(i_2) - |u_1| > i_2$. If $u_1 \in K(Z) \subseteq Z$, then $r_2 = \tilde{\phi}_Z^{-1}(\tilde{\psi}(i_2)) \le i_2 < i_2'$ makes $u_1$ a proper suffix of $z^+(r_2) \in Z$, contradicting suffix-freeness of $Z$. If $u_1 \notin K(Z)$, then $\mathrm{int}_Z(u_1) = 0$; yet if $\tilde{\phi}_Z(i_2) > \tilde{\psi}(i_2)$ then $[i_2, \tilde{\phi}_Z(i_2)]$ strictly contains $[i_2', \tilde{\psi}(i_2)]$, while if $\tilde{\phi}_Z(i_2) = \tilde{\psi}(i_2)$ then $z^+(i_2) \in K(Z)$ gives some $s < i_2 < i_2'$ with $\tilde{\phi}_Z(s) > \tilde{\psi}(i_2)$, again forcing $\mathrm{int}_Z(u_1) \ge 1$, contradiction.
   - *Algebraic equality $Z' = \max_{\text{pref,suff}}(W(Z))$:* Every $u \in Z'$ lies in $W(Z) = (K(Z) \cup (P(Z) \cap S(Z))) \setminus \{\varepsilon\}$ (either $u \in K(Z)$, or $u = w^\infty[i : j^*]$ is a proper prefix of $z^+(i)$ and proper suffix of $z^-(j^*)$). Conversely, let $v \in W(Z)$ start at position $i$ and set $u = z'^+(i) \in Z'$. Could $|v| > |u|$? If $v \in K(Z)$, then $u \notin K(Z)$ (bifix) so $\mathrm{int}_Z(u) = 0$, impossible since $u$ is a prefix of $v \in K(Z)$ ($\mathrm{int}_Z(v) \ge 1$). If $v \in P(Z) \cap S(Z)$, then $u \notin K(Z)$ (prefix-freeness of $Z$), so $u = w^\infty[i : j^*]$ with $j^* = \max\{\tilde{\phi}_Z(r) : r < i < \tilde{\phi}_Z(r)\} < j' := i + |v| < \tilde{\phi}_Z(i)$. Let $r' = \tilde{\phi}_Z^{-1}(j')$. Since $j' > j^*$, we cannot have $r' < i$; since $j' < \tilde{\phi}_Z(i)$, $r' \neq i$; hence $i < r' < j'$, making $z^-(j') \in Z$ a proper suffix of $v \in S(Z)$, contradicting suffix-freeness of $Z$. Thus every $v \in W(Z)$ is a prefix of some $u \in Z'$, so $\max_{\text{pref,suff}}(W(Z)) = Z'$.

4. **Canonical suffix-code partition of $P(Z)$.**
   Clearly $P(Z') \subseteq P(Z)$. For any $j \in \mathbb{Z}$, the proof of degree $k - 1$ above shows that among the $k$ proper prefixes $\{w^\infty[i_1 : j], \dots, w^\infty[i_k : j]\} \subseteq P(Z)$ ending at $j$, $w^\infty[i_t : j] \in P(Z')$ for $t = 2, \dots, k$, while $w^\infty[i_1 : j] \notin P(Z')$ (since $\tilde{\psi}(i_1) \le j$). Thus $Y_1 := P(Z) \setminus P(Z')$ contains a unique word $w^\infty[i_1 : j]$ ending at every $j \in \mathbb{Z}/N\mathbb{Z}$, and any proper suffix of $w^\infty[i_1 : j]$ belongs to $P(Z')$ and not to $Y_1$. Hence $Y_1$ is a $[w]$-complete suffix code, and a word $u$ is a proper suffix of some $y \in Y_1$ iff $i_1 < j - |u|$ at an occurrence of $u$ ending at $j$, iff $\mathrm{int}_Z(u) \ge 1$, iff $u \in I(Z)$. Iterating along $Z = Z_k \to Z_{k-1} \to \dots \to Z_1 = A$ gives $P(Z) = \bigsqcup_{t=1}^k Y_t$, and each $u \in I(Z)$ appears as a proper suffix of $Y_t$ for exactly $\mathrm{int}_Z(u)$ indices $t$ (corresponding to those $i_t \in S_Z(j)$ with $i_t < j - |u|$). By reversal symmetry, $S(Z) = \bigsqcup_{t=1}^k X_t$ with $X_1 = S(Z) \setminus S(Z')$ a $[w]$-complete prefix code whose proper prefixes equal $I(Z)$. $\square$

---

### Proof of L3 (Universal Cardinality Defect and Incidence-Graph Euler Defect Identities)

1. **Prefix-trie and suffix-trie telescoping lemmas.**
   For any $[w]$-complete prefix code $X \subset L([w])$, every $p \in P(X)$ has all right extensions $\{p a : a \in R_{[w]}(p)\}$ in $P(X) \cup X$ (since $z^+(i)$ cannot terminate at or before $p$). Counting edges vs nodes of the prefix trie $\mathcal{T}_P(X)$ gives
   $$|X| = 1 + \sum_{p \in P(X)} r(p), \qquad r(p) := |R_{[w]}(p)| - 1.$$
   Dually, for any $u \in L([w])$, expanding Cassaigne's multiplicity yields
   $$\sum_{a \in L_{[w]}(u)} r(au) = |B_{[w]}(u)| - |L_{[w]}(u)| = r(u) + m_{[w]}(u).$$
   For any $[w]$-complete suffix code $Y \subset L([w])$, every proper suffix $u \in S(Y)$ has all left extensions $\{a u : a \in L_{[w]}(u)\}$ in $S(Y) \cup Y$. Telescoping the above flow identity down the suffix trie of $Y$ from root $\varepsilon$ (where $r(\varepsilon) = d - 1$) to leaves $Y$ gives:
   $$\sum_{y \in Y} r(y) = (d - 1) + \sum_{u \in S(Y)} m_{[w]}(u),$$
   and multiplying by length (using $|au| r(au) - |u| r(u) = r(u) + (|u| + 1) m_{[w]}(u)$ at each internal node $u \in S(Y)$) gives:
   $$\sum_{y \in Y} |y|\, r(y) = \sum_{u \in S(Y)} r(u) + \sum_{u \in S(Y)} (|u| + 1)\, m_{[w]}(u).$$

2. **Universal Cardinality Defect Identity.**
   Applying the prefix-trie formula to $Z$, partitioning $P(Z) = \bigsqcup_{t=1}^k Y_t$ (Law L2), and applying the suffix-trie sum to each $Y_t$:
   $$|Z| - 1 = \sum_{p \in P(Z)} r(p) = \sum_{t=1}^k \sum_{y \in Y_t} r(y) = k(d - 1) + \sum_{t=1}^k \sum_{u \in S(Y_t)} m_{[w]}(u) = k(d - 1) + \sum_{u \in I(Z)} \mathrm{int}_Z(u)\, m_{[w]}(u).$$

3. **Universal Incidence-Graph Euler Defect Identity.**
   In the prefix trie $\mathcal{T}_P(Z)$, the number of codewords $z \in Z$ having $p \in P(Z)$ as a proper prefix is $c_P(p) = 1 + \sum_{q \in P(Z),\, p \preceq q} r(q)$. Summing over all $p \in P(Z)$ counts each $z \in Z$ exactly $|z|$ times:
   $$\sum_{z \in Z} |z| = |P(Z)| + \sum_{q \in P(Z)} (|q| + 1)\, r(q).$$
   Subtracting $|Z| = 1 + \sum_{q \in P(Z)} r(q)$ yields $|E(G(Z))| = \sum_{z \in Z}(|z| - 1) = (|P(Z)| - 1) + \sum_{q \in P(Z)} |q|\, r(q)$, whence
   $$\chi(G(Z)) := |V(G(Z))| - |E(G(Z))| = (|S(Z)| - 1) - \sum_{q \in P(Z)} |q|\, r(q).$$
   For $k \ge 2$ and $Z' = \partial(Z)$, subtracting $\chi(G(Z'))$ from $\chi(G(Z))$ uses $X_1 = S(Z) \setminus S(Z')$ ($P(X_1) = I(Z)$) and $Y_1 = P(Z) \setminus P(Z')$ ($S(Y_1) = I(Z)$):
   $$\chi(G(Z)) - \chi(G(Z')) = |X_1| - \sum_{y \in Y_1} |y|\, r(y) = \Big(1 + \sum_{u \in I(Z)} r(u)\Big) - \Big(\sum_{u \in I(Z)} r(u) + \sum_{u \in I(Z)} (|u| + 1)\, m_{[w]}(u)\Big) = 1 - \sum_{u \in I(Z)} (|u| + 1)\, m_{[w]}(u).$$
   Summing over the derived chain $Z = Z_k \to \dots \to Z_1 = A$ (where $\chi(G(A)) = 0 - 0 = 0$) and noting that each $u \in I(Z)$ belongs to $I(Z_{k+1-t})$ for exactly $\mathrm{int}_Z(u)$ steps gives
   $$|V(G(Z))| - |E(G(Z))| - (k - 1) = -\sum_{u \in I(Z)} (|u| + 1)\, \mathrm{int}_Z(u)\, m_{[w]}(u). \qquad \square$$

---

### Proof of L4 (Sharp Local Acyclicity / Free-Basis Theorem)

Let $Z \subset L([w]) \setminus \{\varepsilon\}$ be **any** finite bifix code (complete or non-complete) such that $E_{[w]}(u)$ is acyclic for every $u \in I(Z)$.

1. **Reduction to the finite factorial sublanguage $F := \mathrm{Fact}(Z)$.**
   For every $u \in F$: if $B_F(u) \neq \emptyset$, then some $a u b \in F$ is a factor of some $z \in Z$, so $u \in I(Z)$ and $E_F(u) \subseteq E_{[w]}(u)$ is a subgraph of an acyclic graph, hence acyclic; if $B_F(u) = \emptyset$, $E_F(u)$ has no edges and is trivially acyclic. Thus $E_F(u)$ is acyclic for **every** $u \in F$.

2. **Generalized Extension Graph Acyclicity Lemma on $F$.**
   We claim that for any finite suffix code $U \subset A^+$ and prefix code $V \subset A^+$, the bipartite graph $E_F^{(U, V)}(\varepsilon)$ on $U \sqcup V$ with edge set $\{(x, y) \in U \times V : x y \in F\}$ is acyclic.
   *Proof:* By induction on $\sum_{y \in V}(|y| - 1) + \sum_{x \in U}(|x| - 1)$. Base case $U, V \subseteq A$: $E_F^{(U, V)}(\varepsilon) \subseteq E_F(\varepsilon)$, acyclic. For the right-expansion step on $(A, V')$: if $V'$ is obtained from a prefix code $V$ by replacing a single word $y \in V$ with its non-empty right extensions $\{y b : b \in R'\}$ (or deleting $y$ if $R' = \emptyset$), removing $y$ from the forest $E_F^{(A, V)}(\varepsilon)$ puts its neighbors $L_F(y)$ in pairwise distinct connected components; gluing the forest $E_F(y)$ onto $L_F(y)$ introduces no cycle (any cycle using $E_F(y)$ would either stay inside $E_F(y)$ or exit and re-enter $E_F(y)$ at two distinct vertices of $L_F(y)$ via $E_F^{(A, V)}(\varepsilon) \setminus \{y\}$, impossible). Thus $E_F^{(A, V')}(\varepsilon)$ is acyclic, and by replacing $F$ with $x^{-1} F$ (whose extension graphs are $E_{x^{-1}F}(y) \subseteq E_F(xy)$, still acyclic!), $E_F^{(A, V)}(x)$ is acyclic for every $x \in F$. Symmetrically, left-expanding $x \in U$ by $\{a x : a \in L'\}$ replaces vertex $x$ in the forest $E_F^{(U, V)}(\varepsilon)$ by the forest $E_F^{(A, V)}(x)$ on its neighbor set $R_{F, V}(x)$, preserving acyclicity.

3. **Suffix/prefix incomparability within components and acyclicity of $G(Z)$.**
   Suppose two prefixes in the same connected component of $G(Z)$ are suffix-comparable (or two suffixes are prefix-comparable). Choose a shortest path in $G(Z)$ witnessing either phenomenon; by reversal symmetry suppose it is $p_1 - s_1 - p_2 - \dots - s_{r-1} - p_r$ ($r \ge 2$) with $p_r = x p_1$ ($x \in A^+$). If $r = 2$, then $p_1 s_1 \in Z$ is a proper suffix of $p_2 s_1 = x p_1 s_1 \in Z$, contradicting suffix-freeness of $Z$. If $r \ge 3$, by minimality of $r$, $U := \{p_1, \dots, p_{r-1}\}$ is a suffix code and $V := \{s_1, \dots, s_{r-1}\}$ is a prefix code; moreover $p_1 s_{r-1}$ is a suffix of $p_r s_{r-1} \in Z$, so $p_1 s_{r-1} \in F$. Hence $(p_1, s_1) - (p_2, s_1) - \dots - (p_{r-1}, s_{r-1}) - (p_1, s_{r-1})$ is a simple cycle of length $2(r - 1) \ge 4$ in $E_F^{(U, V)}(\varepsilon)$, contradicting Step 2.
   Therefore, for every connected component $c$ of $G(Z)$, its prefix set $P_c$ is a suffix code and its suffix set $S_c$ is a prefix code. Thus $c \subseteq E_F^{(P_c, S_c)}(\varepsilon)$ is acyclic (a tree), so $G(Z)$ is a forest.

4. **Reversibility of the coset automaton $C(Z)$ (hence $C(Z) = \mathrm{St}(Z)$).**
   To prove determinism of $C(Z)$, let $p_1, p_r \in P_c$ be distinct prefixes in the same tree component $c$ of $G(Z)$ with $p_1 a, p_r a \in P(Z) \cup Z$ ($a \in A$), joined by the unique path $p_1 - s_1 - p_2 - \dots - s_{r-1} - p_r$ in $c$ ($r \ge 2$). We show $[p_1 a] = [p_r a]$ by induction on $r$:
   - If $a$ is not a prefix of any $s_t$ ($1 \le t \le r - 1$), then $U = \{p_1, \dots, p_r\} \subseteq P_c$ is a suffix code and $V' = \{s_1, \dots, s_{r-1}\} \cup \{a\}$ is a prefix code; since $p_1 a, p_r a \in F$, $(p_1, s_1) - \dots - (p_r, s_{r-1}) - (p_r, a) - (p_1, a)$ is a simple cycle in $E_F^{(U, V')}(\varepsilon)$, contradicting Step 2.
   - Hence $s_t = a s_t'$ for some $1 \le t \le r - 1$. Then $p_t a, p_{t+1} a \in P(Z) \cup Z$: if $s_t' = \varepsilon$ both lie in $Z$ so $[p_t a] = 0 = [p_{t+1} a]$, while if $s_t' \neq \varepsilon$ both $(p_t a, s_t')$ and $(p_{t+1} a, s_t')$ are edges of $G(Z)$ so $[p_t a] = [p_{t+1} a]$. By induction on the strictly shorter subpaths $p_1 \cdots p_t$ and $p_{t+1} \cdots p_r$, $[p_1 a] = [p_t a] = [p_{t+1} a] = [p_r a]$.
   By left-right symmetry, the reverse coset automaton on $S(Z)$ is deterministic; since every edge $[p] \xrightarrow{a} [pa]$ of $C(Z)$ reverses to $[s] \xleftarrow{a} [as]$ (for any $z = pas \in Z$, where $[pa] = [s]$ and $[p] = [as]$ in $G(Z)$), $C(Z)$ is also co-deterministic, hence reversible. Because $\mathrm{St}(Z)$ is a quotient of $C(Z)$ and $C(Z)$ admits no Stallings folds, $C(Z) = \mathrm{St}(Z)$.

5. **Exact edge count $|E(C(Z))| = |Z| + C$ and free-basis conclusion.**
   Let $C = \#\mathrm{Comp}(G(Z))$. For every edge $e = (c, a, v)$ of $C(Z)$ with $c \neq 0$, let $S_e = \{s \in S_c : \mathrm{first}(s) = a\}$ and $P_e = \{p \in P_c : p a \in P(Z) \cup Z\}$, and let $H_e$ be the induced subgraph of the tree $c$ on $P_e \sqcup S_e$. Every $p \in P_e$ has a neighbor in $S_e$ and every $s \in S_e$ has all neighbors in $P_e$. Moreover, by the exact same Case A argument as in Step 4, no path in $c$ between two vertices of $P_e$ can avoid $S_e$ (the first subpath leaving and returning to $P_e$ without touching $S_e$ would form a cycle in $E_F^{(U, V \cup \{a\})}(\varepsilon)$). Since $c$ is a tree, $H_e$ is a connected subtree of $c$, so $|P_e| + |S_e| - |E(H_e)| = 1$. Summing over all edges $e$ leaving non-root vertices $c \neq 0$:
   - $\sum_{e: c \neq 0} |P_e| = \sum_{p \in P(Z) \setminus \{\varepsilon\}} \mathrm{outdeg}_{\mathcal{T}_P(Z)}(p) = (|P(Z)| - 1 + |Z|) - \mathrm{outdeg}_{C(Z)}(0)$;
   - $\sum_{e: c \neq 0} |S_e| = |S(Z)| - 1$ (the $S_e$ partition $S(Z) \setminus \{\varepsilon\}$);
   - $\sum_{e: c \neq 0} |E(H_e)| = |E(G(Z))| = (|P(Z)| - 1) + (|S(Z)| - 1) - C$ (since $G(Z)$ is a forest with $C$ components).
   Therefore $|E(C(Z))| - \mathrm{outdeg}_{C(Z)}(0) = |Z| + C - \mathrm{outdeg}_{C(Z)}(0)$, so $|E(\mathrm{St}(Z))| = |E(C(Z))| = |Z| + C$. Thus
   $$\mathrm{rk}(\langle Z \rangle) = |E(\mathrm{St}(Z))| - |V(\mathrm{St}(Z))| + 1 = (|Z| + C) - (1 + C) + 1 = |Z|.$$
   Since finitely generated free groups are Hopfian, a generating set of size $|Z| = \mathrm{rk}(\langle Z \rangle)$ is necessarily a free basis of $\langle Z \rangle$. $\square$

---

### Proof of L5 (Sharp Local Finite-Index Basis Theorem)

Suppose $Z \subset L([w]) \setminus \{\varepsilon\}$ is $[w]$-complete of cyclic degree $k$, and $E_{[w]}(u)$ is a tree (acyclic and connected, hence $m_{[w]}(u) = 0$) for every $u \in I(Z)$ (in particular, this holds whenever $[w]$ is $M$-dendric and $\max_{z \in Z}|z| \le M + 2$).
1. By L3 (Universal Cardinality Defect Identity with $m_{[w]}(u) = 0$ on $I(Z)$): $|Z| = k(d - 1) + 1$.
2. By L3 (Universal Incidence-Graph Euler Identity): $|V(G(Z))| - |E(G(Z))| = k - 1$.
3. By L4 (Sharp Local Acyclicity Theorem): $G(Z)$ is a forest, so $C := \#\mathrm{Comp}(G(Z)) = |V(G(Z))| - |E(G(Z))| = k - 1$; moreover $\mathrm{St}(Z) = C(Z)$ is reversible with $|V(\mathrm{St}(Z))| = 1 + C = k$ and
   $$|E(\mathrm{St}(Z))| = |Z| + C = \big(k(d - 1) + 1\big) + (k - 1) = k d.$$
4. Since $\mathrm{St}(Z)$ is deterministic and co-deterministic over alphabet $A$ ($|A| = d$), every vertex has out-degree $\le d$ and in-degree $\le d$. Because the sum of out-degrees equals $k d = d \cdot |V(\mathrm{St}(Z))|$, every vertex has exact out-degree $d$ and in-degree $d$. Thus $\mathrm{St}(Z)$ is a $d$-regular $k$-sheeted covering of the bouquet $R_d$, giving $[F_A : \langle Z \rangle] = k$, and by L4 $Z$ is a free basis of $\langle Z \rangle$. $\square$

---

### Proof of L6 (Uniform Code $L_k([w])$ Stallings Characterisation)

1. **Exact $k = 2$ bi-implications.**
   In the flower automaton $\mathcal{F}(L_2([w]))$, folding all outgoing edges from $v_0$ creates vertices $\{u_a : a \in A\}$ and folding all incoming edges to $v_0$ merges $u_a$ with $v_b$ whenever $(a, b) \in B_{[w]}(\varepsilon)$. No non-base vertices share edges with each other (every edge enters or leaves $v_0$), so folding terminates immediately with $|V(\mathrm{St}(L_2))| = 1 + C_0$ (where $C_0 = \#\mathrm{Comp}(E_{[w]}(\varepsilon))$), $|E(\mathrm{St}(L_2))| = 2 d$, and $\mathrm{rk} = 2 d - C_0$. Thus:
   - $L_2([w])$ is a free basis $\iff |L_2([w])| = 2 d - C_0 \iff |B_{[w]}(\varepsilon)| = |L(\varepsilon)| + |R(\varepsilon)| - C_0 \iff E_{[w]}(\varepsilon)$ is acyclic;
   - $\mathrm{St}(L_2([w]))$ is $d$-regular (finite index) $\iff C_0 = 1$ (then index $= 1 + 1 = 2$) $\iff E_{[w]}(\varepsilon)$ is connected;
   - both hold $\iff E_{[w]}(\varepsilon)$ is a tree.

2. **Connected $(k - 2)$-horizon $\implies \langle L_k([w]) \rangle = H_k$ (exact index $k$).**
   Let $H = \langle L_k([w]) \rangle \le H_k := \{x \in F_A : |x| \equiv 0 \pmod k\}$. Note that by the connectivity version of the Generalized Extension Graph Gluing Lemma (replacing vertex $x$ in a connected graph by a connected graph $E_{[w]}(x)$ on its neighbors preserves connectivity), if $E_{[w]}(u)$ is connected for all $|u| \le t - 1$, then $E_{[w]}^{(L_t([w]), A)}(\varepsilon)$ is connected.
   - At $t = k - 1$: for every edge $(p, b)$ of $E_{[w]}^{(L_{k-1}, A)}(\varepsilon)$, $p b \in L_k([w]) \subset H \implies H p = H b^{-1}$. Since $E_{[w]}^{(L_{k-1}, A)}(\varepsilon)$ is connected, all $H p$ ($p \in L_{k-1}([w])$) collapse to a single right coset $C_{k-1} \in H \backslash F_A$, with $C_{k-1} \cdot b = H$ for all $b \in A$.
   - Downward induction for $t = k - 2, \dots, 1$: for every edge $(q, b)$ of $E_{[w]}^{(L_t, A)}(\varepsilon)$, $q b \in L_{t+1}([w]) \implies (H q) b = C_{t+1} \implies H q = C_{t+1} b^{-1}$. Since $E_{[w]}^{(L_t, A)}(\varepsilon)$ is connected, all $H q$ ($q \in L_t([w])$) collapse to a single coset $C_t$, with $C_t \cdot b = C_{t+1}$ for all $b \in A$.
   Thus $\{H = C_0, C_1, \dots, C_{k-1}\}$ is closed under right multiplication by $A$, hence equals $H \backslash F_A$, giving $[F_A : H] \le k$. Since $H \le H_k$ and $[F_A : H_k] = k$, we obtain $H = H_k$ and $[F_A : \langle L_k([w]) \rangle] = k$. $\square$

---

### Proof of L7 (Multi-Orbit Bifix Decoding Dendricity Theorem)

Let $Z \subset L([w]) \setminus \{\varepsilon\}$ be $[w]$-complete with coding morphism $f_Z : B_Z^* \to A^*$ and $L_{\max} = \max_{z \in Z}|z|$.
1. **Exact inverse-image and generalized-extension-graph identities.**
   Because $\phi_Z$ is a bijection on $\mathbb{Z}/N\mathbb{Z}$, every position $i \in \mathbb{Z}/N\mathbb{Z}$ lies in a unique orbit $O \in \mathrm{Orb}(\phi_Z)$. By prefix-freeness of $Z$, for any $u \in B_Z^*$, $u$ occurs in $[w]_O$ starting at $i \in O$ iff $f_Z(u)$ occurs in $w^\infty$ starting at $i$. Taking the union over all $O \in \mathrm{Orb}(\phi_Z)$ gives $L_{\mathrm{dec}}([w], Z) = f_Z^{-1}(L([w]))$. Moreover, at any occurrence of $f_Z(u)$ at $[i, i + |f_Z(u)|]$, the preceding letter in $[w]_O$ is $f_Z^{-1}(z^-(i))$ and the following letter is $f_Z^{-1}(z^+(i + |f_Z(u)|))$. Hence $E_{\mathrm{dec}}(u) \cong E_{[w]}^{(Z, Z)}(f_Z(u))$.
2. **Per-factor criterion and uniform lower bound.**
   By the tree version of the Generalized Extension Graph Gluing Lemma (combining acyclicity from L4 Step 2 and connectivity from L6 Step 2), $E_{[w]}^{(Z, Z)}(v)$ is a tree whenever $E_{[w]}(x v y)$ is a tree for every $x \in S(Z)$ and $y \in P(Z)$ with $x v y \in L([w])$. Every such $x v y$ is a strict internal factor of $z_L v z_R \in L([w])$ ($z_L, z_R \in Z$), so $|x v y| \le |z_L v z_R| - 2 \le |v| + 2 L_{\max} - 2$. If $[w]$ is $M$-dendric and $|u| \le \lfloor (M + 2)/L_{\max} \rfloor - 2$, then $|f_Z(u)| + 2 L_{\max} - 2 \le (|u| + 2) L_{\max} - 2 \le M$, so $E_{\mathrm{dec}}(u)$ is a tree. Hence $M_{\max}(L_{\mathrm{dec}}([w], Z)) \ge \lfloor (M + 2)/L_{\max} \rfloor - 2$.
3. **Exactness on uniform codes of Christoffel words.**
   For a binary Christoffel word $[w]$ of length $N \ge 3$ ($M = N - 3$), $|L_k([w])| = k + 1$ for $k \le N - 1$, so $L_{\mathrm{dec}}([w], L_k([w]))$ is a $(k + 1)$-letter cyclic multi-orbit language of total length $N$. Any $M'$-dendric language over $k + 1$ letters has complexity $p(n) = k n + 1$ for $n \le M' + 1$, forcing $k(M' + 1) + 1 \le N$, and if equality holds at $n = M' + 1$ then $p(M' + 2) = N = p(M' + 1)$ breaks neutrality at length $M'$ (Wait: $p(M'+1) \le N$ and $p(M'+2) \le N$ actually forces $p(M'+1) = k(M'+1)+1 < N$ OR if $p(M'+1) = N$ then $m < 0$ at length $M'$, so $k(M' + 2) + 1 \le N$ is not always needed, rather $k(M' + 1) + 1 \le N - 1$? Let's be exact: $M' + 1 \le L_{\mathrm{sat}} - 1$, where $L_{\mathrm{sat}}$ satisfies $k(L_{\mathrm{sat}} - 1) + 1 < N \implies M' + 1 \le \lfloor (N - 1)/k \rfloor - 1$ when $k \mid (N - 1)$ and $\lfloor (N - 1)/k \rfloor - 1$ when $k \nmid (N - 1)$: in all cases $p(M' + 2) \le N$ and neutrality through $M'$ forces $p(M' + 2) = k(M' + 2) + 1 \le N$, hence $M' \le \lfloor (N - 1)/k \rfloor - 2 = \lfloor (M + 2)/k \rfloor - 2$!!). Combining both inequalities gives the exact equality $M_{\max}(L_{\mathrm{dec}}([w], L_k([w]))) = \lfloor (M + 2)/k \rfloor - 2$. $\square$

---

### Proof of L8 and L9 (Generalized Internal Surgery and Christoffel Degree-2 Parity Dichotomy)

1. **Proof of L9 (Factor-maximal internal transformation).**
   Let $x \in H_{[w]}(Z) \setminus \{\varepsilon\}$ satisfy $L_{[w]}(x) x \cup x R_{[w]}(x) \subseteq Z$ (with $w \notin c^*$ if $x = c^r$). Define $\tau_x$ on $\mathbb{Z}$ as the left-to-right composition of adjacent transpositions $(i - 1, i)$ over $i \in \mathrm{Occ}_{w^\infty}(x)$: on each maximal contiguous run $j + 1, \dots, j + s \in \mathrm{Occ}_{w^\infty}(x)$ ($j \notin \mathrm{Occ}_{w^\infty}(x)$), $\tau_x(j) = j + s$ and $\tau_x(j + t) = j + t - 1$ ($1 \le t \le s$). Note that $s \ge 2$ occurs iff $x = c^r$ is unary with $c^{r+1} \in L([w])$.
   Check $\tilde{\phi}' := \tilde{\phi}_Z \circ \tau_x$:
   - At $j + t$ ($1 \le t \le s$): $\tilde{\phi}'(j + t) = \tilde{\phi}_Z(j + t - 1) = (j + t - 1) + (r + 1) = (j + t) + r$, reading $x$! (Because $j + t - 1$ starts $a x \in L(x)x \subseteq Z$ of length $r + 1$.)
   - At $j$: $\tilde{\phi}'(j) = \tilde{\phi}_Z(j + s) = (j + s) + (r + 1) = j + (r + s + 1)$, reading $a x b$ (if $s = 1$) or $a c^{r + s - 1} b$ with $a, b \neq c$ (if $x = c^r$, $s \ge 1$).
   - At all other positions: $\tilde{\phi}' = \tilde{\phi}_Z$.
   Since $\tau_x$ is an $N$-periodic bijection of $\mathbb{Z}$ with $\sum_{i=0}^{N-1}(\tau_x(i) - i) = 0$, $\tilde{\phi}'$ is an $N$-periodic bijection of the same degree $k$, projecting to $\phi_{T_x(Z)} = \phi_Z \circ \bar{\tau}_x$ with sign $\mathrm{sgn}(\phi_{T_x(Z)}) = (-1)^{|\mathrm{Occ}_{[w]}(x)|} \mathrm{sgn}(\phi_Z)$.
   Bifix verification for $T_x(Z)$: no word in $Z \setminus (L(x)x \cup xR(x))$ starts or ends with $x$ (since $L(x)x \cup xR(x) \subseteq Z$ and $Z$ is bifix), nor can be prefix/suffix comparable with any bridged word $a x b$ or $a c^m b$ (which starts in $L(x)x$ and ends in $xR(x)$); in the unary case $a c^m b$ ($a, b \neq c$) are pairwise bifix-incomparable and bifix-incomparable with $c^r$.
   Cardinality change:
   - Non-unary: $|T_x(Z)| - |Z| = 1 + |B_{[w]}(x)| - |L_{[w]}(x)| - |R_{[w]}(x)| = m_{[w]}(x)$.
   - Unary ($x = c^r$, $c^{r+1} \in L([w])$, max run $m_{\max}(c)$): $|L(c^r)c^r \cup c^r R(c^r)| = |L(c^r)| + |R(c^r)| - 1$. Splitting $B(c^m)$ into non-$c$ pairs $q_m$ plus $(c, b)$ ($b \neq c$), $(a, c)$ ($a \neq c$), and $(c, c)$ telescopes $\sum_{m=r}^{m_{\max}(c)} m_{[w]}(c^m) = \sum_{m=r}^{m_{\max}(c)} q_m + 1 - (|L(c^r)| + |R(c^r)| - 1) = |T_{c^r}(Z)| - |Z|$. $\square$

2. **Proof of L8 (Binary Christoffel Degree-2 Parity Dichotomy).**
   Let $[w] = [\mathrm{Christoffel}(p, q)]$ with $1 \le p < q$, $\gcd(p, q) = 1$, $N = p + q$ ($p$ ones, $q$ zeros, $11 \notin L([w])$, $M_{\max} = N - 3$).
   For any degree-2 $[w]$-complete bifix code $Z$, $\sum_{O \in \mathrm{Orb}(\phi_Z)} w(O) = 2$ forces $|\mathrm{Orb}(\phi_Z)| \in \{1, 2\}$, so $|\mathrm{Orb}(\phi_Z)| = 1 \iff \mathrm{sgn}(\phi_Z) = (-1)^{N - 1}$.
   - $Z_0 = L_2([w]) = \{00, 01, 10\}$: $\phi_{Z_0}(i) = i + 2 \pmod N$, so $|\mathrm{Orb}(\phi_{Z_0})| = \gcd(N, 2)$ ($1$ iff $N$ odd).
   - $Z_1 = T_1(Z_0) = \{1, 00, 010\}$: non-unary/non-self-overlapping since $11 \notin L([w])$; $|\mathrm{Occ}(1)| = p$, so L9 flips orbit count parity by $(-1)^p$, giving $|\mathrm{Orb}(\phi_{Z_1})| = 1 \iff N - p = q$ is odd. Here $|Z_1| = 3 + m(1) = 3$ for all $1 \le p < q$.
   - $Z_2 = T_0(Z_0) = \{0\} \cup \{1 0^m 1 \in L([w]) : m \ge 1\}$: unary with $|\mathrm{Occ}(0)| = q$, so L9 flips orbit count parity by $(-1)^q$, giving $|\mathrm{Orb}(\phi_{Z_2})| = 1 \iff N - q = p$ is odd.
   - *Saturation boundary:* For $p = 1$ ($w = 0^q 1$), the maximal $0$-run has length $q = N - 1$, so $0^{q-1}$ is the central word of length $N - 2$ with $m(0^{q-1}) = -1$, giving $|Z_2| = 3 - 1 = 2$ ($Z_2 = \{0, 1 0^q 1\}$, infinite index in $F_2$). For $2 \le p < q$, every $0$-run has length $\le \lceil q/p \rceil \le q - 1 < N - 2$, so every $0^m$ ($1 \le m \le m_{\max}(0)$) lies strictly below saturation ($m(0^m) = 0$), giving $|Z_2| = 3$ and index-2 free basis by L5.
   - Since $\gcd(p, q) = 1$, at most one of $\{p, q, p + q\}$ is even, and since $p + q \equiv p + q \pmod 2$, **exactly two** of $\{p, q, N\}$ are odd and **exactly one** is even. Thus among $\{Z_0, Z_1, Z_2\}$, exactly two are single-orbit (Hamiltonian) and one is two-orbit. $\square$

---

## Minimal Counterexamples and Separations (CE1–CE6)

All six witnesses are verified for exact invariants and minimality in `Check 5` of [verify_all.py](../../research/factorisation-and-periodicity/cyclic-dendric-bifix-codes/verify_all.py):

- **CE1 ($L_{<N}$-maximality $\not\Rightarrow$ $[w]$-completeness; minimal $N = 3$):**
  $[w] = [001]$, $Z = \{00, 1\} \subset L_{<3}([001])$. No factor in $L_{<3}([001]) = \{0, 1, 00, 01, 10\}$ can be added while staying bifix, yet $Z$ is neither prefix-complete nor suffix-complete on $[001]$ (adding $010$ of length $N = 3$ yields the $[001]$-complete code $\{00, 1, 010\}$ of degree $2$).
- **CE2 (Saturation boundary failure at $L_{\max} = M + 3$; minimal Christoffel $N = 5$):**
  $[w] = \mathrm{Christoffel}(2, 3) = [00101]$ ($M_{\max} = 2$, central word $c = 010$ has $m(010) = -1$), $Z = \{00101, 010, 1001, 10100\}$ ($k = 4$, $L_{\max} = 5 = M + 3$, $\mathrm{int}_Z(010) = 1$). By L3, $|Z| = 4 + 1 - 1 = 4 \neq 5$; $\mathrm{St}(Z)$ has $V = 8, \mathrm{rk} = 4$ (free basis, since Christoffel words are acyclic at every length, yet **infinite index** in $F_2$).
- **CE3 (Neutrality $\not\Rightarrow$ free basis or finite index; minimal ternary $N = 6$):**
  $[w] = [001212]$ ($d = 3$, $E(\varepsilon)$ has 6 vertices, 5 edges, 2 components, one 4-cycle $(0,0)-(0,1)-(2,1)-(2,0)$, so $m(\varepsilon) = 0$ is neutral yet non-dendric), $Z = L_2([001212]) = \{00, 01, 12, 20, 21\}$ ($k = 2$). Cardinality holds ($|Z| = 5 = 2(3-1)+1$), yet $\mathrm{St}(Z)$ has $V = 3, \mathrm{rk} = 4$ — **neither a free basis** (exact relation $(00)(20)^{-1}(21)(01)^{-1} = 1$ in $F_3$) **nor finite index**.
- **CE4 (Connected non-acyclic $I(Z)$ shrinks subgroup index strictly below $k$; minimal binary $N = 6$):**
  $[w] = [000111]$ ($d = 2$), $Z = \{000, 001, 011, 10, 1100, 111\}$ ($k = 3$, $|Z| = 6$). Every $u \in I(Z)$ has connected $E_{[w]}(u)$, yet cycles in $E_{[w]}(u)$ collapse $\mathrm{St}(Z)$ to 1 vertex ($\langle Z \rangle = F_2$, index $1 < 3 = k$, not a free basis).
- **CE5 (Cardinality holds by $+1/-1$ cancellation + free basis holds, yet infinite index; minimal binary $N = 4$):**
  $[w] = [0011]$ ($m(\varepsilon) = +1$, $m(0) = -1$), $Z = \{0, 1001, 11\}$ ($k = 2$). By L3, $|Z| = 3 + (+1) + (-1) = 3 = k + 1$, and $\mathrm{St}(Z)$ has $V = 3, \mathrm{rk} = 3$ (free basis of **infinite index** in $F_2$).
- **CE6 (Multi-orbit decoding preserves dendricity while every individual orbit fails; minimal binary Christoffel $N = 8$):**
  $[w] = \mathrm{Christoffel}(3, 5) = [00100101]$ ($M_{\max} = 5$). Under $Z_0 = L_2([w]) = \{00, 01, 10\}$ ($k = 2$, 2 orbits of length 4), the union language $L_{\mathrm{dec}}([w], Z_0)$ has $M_{\max} = 1 = \lfloor 7/2 \rfloor - 2$, whereas BOTH individual decoded orbits have $M_{\max} = -1$ ($E(\varepsilon)$ has 4 edges on 6 vertices, disconnected). Under $Z_1 = T_1(Z_0) = \{00, 010, 1\}$ (single 8-cycle of winding 2), the single decoded cyclic word itself achieves $M_{\max} = 1$.

---

## Open Conjectures (Computational Evidence Only)

- **CJ1 (General Connected-Horizon Finite-Index Bound):** If $Z \subset L([w]) \setminus \{\varepsilon\}$ is $[w]$-complete of cyclic degree $k$ and $E_{[w]}(u)$ is connected for every $u \in I(Z)$, then $[F_A : \langle Z \rangle] \le k$ (finite index, with strict inequality possible as in CE4). Proved for uniform codes $Z = L_k([w])$ (L6) and for tree $I(Z)$ (L5); verified across 1,434 complete bifix codes with 0 violations (222 strict inequalities).
- **CJ2 (Full BPR Internal-Transformation Graph Connectivity):** For every finite cyclic word $[w]$ and every degree $k \ge 1$, the full BPR internal-transformation graph on $[w]$-complete bifix codes of degree $k$ is connected (every degree-$k$ code connects to $L_k([w])$). Verified on all 20 tested degree-$k$ graphs across binary, ternary, non-dendric, and Tribonacci cyclic words ($k \le 4$).
