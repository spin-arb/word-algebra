```toml
id = "return-derivation-branching-bwt"
kind = "law"
notation = "A = {a_0 < ... < a_{d-1}} finite ordered alphabet; M = {[T_1],...,[T_c]} finite multiset of primitive cyclic words; R_M(w) cyclic return words to w; B_w ordered return alphabet (r_1 <_w r_2 iff r_1 w <_{lex} r_2 w); eta_w : B_w^* -> A^* return-spelling morphism; D_w(M) derived multiset over B_w; eBWT(M) extended Burrows-Wheeler transform; r(L) number of maximal equal-letter runs in L; b_fb(M) number of eBWT run boundaries at first-letter block boundaries; I_w(x') = {c in B_w : x' prefix of eta_w(c) w}; sigma_k k-bonacci morphism"
standing = "independently-proved"
statement = "For finite primitive cyclic words and multi-necklace eBWT systems: (L1) complete return words {rw : r in R_M(w)} always form a prefix code, inducing an exact omega-order isomorphism between rotations of D_w(M) and w-rotations of M, preserving primitivity/powers (D_w(U^m) = D_w(U)^m), and satisfying strict composition functoriality D_v(D_w(M)) = D_{eta_w(v)w}(M); (L2) every right extension x starting with w factors uniquely as x = eta_w(v) x' (x' having no second w), cutting out the contiguous context union {v c : c in I_w(x') cap Ext^+_{D_w}(v)}, and reading eta_w to exact depth |x'| - |w| past w suffices to determine both U and the exact complete-return order <_x of D_x(M) via representative padding s v c^* (zero extra spelling bytes); (L3) backward-LF run-boundary injection proves universal run-count monotonicity r(eBWT(M)|_w) <= r(eBWT(D_w(M))) <= r(eBWT(M)) - b_fb(M) (for w != eps), the universal return-alphabet bound |R_M(w)| <= r(eBWT(M)), and universal closure of BWT-clustering under derivation (r(eBWT(D_w(M))) = |R_M(w)| whenever r(eBWT(M)) = |alph(M)|), while perfect clustering fails to survive non-palindromic derivation minimally at n=9 (d=3) and n=10 (d=4); (L4) sum-of-widths sum_{b in E^+(w)} |I_w(wb)| = |R_T(w)| separates Arnoux-Rauzy full d-right-special factors (width 1) from binary-splitting d-IET factors (width >= ceil(d/2) >= 2 for d>=3), and k-fold derivation on k-bonacci standard words proves the exact nested BWT identity BWT(sigma_k^n(0)) = (prod_{j=1}^{k-1} j^{a_j(n)}) BWT(sigma_k^{n-k}(0)) (prod_{j=k-2}^0 j^{b_j(n)}) and exact run-count formula r(BWT(sigma_k^n(0))) = 2(k-1)q + 1 + min(j, k-2) for k>=3, n=kq+j>=k (Theta(log |sigma_k^n(0)|) growth against constant return rank k)."
hypotheses = ["A finite totally ordered alphabet of size d >= 1", "M finite multiset of nonempty cyclic words (primitive unless explicitly stating power transport)", "w in L(M) cyclic factor (including w = eps, self-overlapping w, and |w| > |T|)", "k >= 2 and n >= 0 for k-bonacci standard words sigma_k^n(0)"]
sources = [
  "acow; acow-ms; ch. 2, sec. 2.2 (central and standard Sturmian words; printed-edition locators unknown)",
  "S. Mantaci, A. Restivo, and M. Sciortino, Burrows-Wheeler transform and Sturmian words, Inform. Process. Lett. 86 (2003), 241-246",
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino, An extension of the Burrows-Wheeler Transform, Theor. Comput. Sci. 387(3) (2007), 298-312",
  "L. Balkova, E. Pelantova, and W. Steiner, Sequences with constant number of return words, Monatsh. Math. 155 (2008), 251-263",
  "J. Simpson and S. J. Puglisi, Words with simple Burrows-Wheeler transforms, Electron. J. Combin. 15(1) (2008), #R83",
  "S. Ferenczi and L. Q. Zamboni, Clustering words and interval exchanges, J. Combin. Theory Ser. A 120(7) (2013), 1625-1635",
  "V. Berthe, C. De Felice, F. Dolce, J. Leroy, D. Perrin, C. Reutenauer, and G. Rindone, Acyclic, connected and tree sets, Monatsh. Math. 176 (2015), 521-550",
  "S. Ferenczi and L. Q. Zamboni, Clustering and Arnoux-Rauzy words, arXiv:2305.18986 (2023)",
  "F. Gheeraert, H. Goulet-Ouellet, J. Leroy, and P. Stas, Algebraic characterization of dendricity, Electron. J. Combin. 32(1) (2025), #P1.51",
  "S. Ferenczi and L. Q. Zamboni, Clustering, order conditions, and languages of interval exchanges, arXiv:2507.17370 (2025)",
  "F. Dolce and C. B. Hughes, Extended branching Rauzy induction, arXiv:2511.22588 (2025)"
]
dependencies = [
  "library/laws/ebwt-multi-necklace-first-return.md",
  "library/constructions/central-words.md",
  "library/constructions/derived-ebwt-branching-oracle.md"
]
evidence = [
  "research/transformations-and-realisations/return-derivation-branching-bwt/log.md",
  "research/transformations-and-realisations/return-derivation-branching-bwt/return_derivation.py",
  "research/transformations-and-realisations/return-derivation-branching-bwt/verify_all.py",
  "research/transformations-and-realisations/return-derivation-branching-bwt/verification-output.txt"
]
```

# Return-Word Derivation Functoriality, Context Branching, eBWT Run Monotonicity, and Dendric-vs-BWT Separation

## Setup and conventions

Let $(A, <)$ be a finite totally ordered alphabet of size $d \ge 1$. For a nonempty finite word $T \in A^n$ ($n \ge 1$) viewed cyclically as the necklace $[T]$, write $\mathrm{rot}(T, i) := T[i:]T[:i]$ for the rotation starting at position $i \in \{0, \dots, n-1\}$, and $\mathrm{rot}(T, i)^\omega \in A^{\mathbb{N}}$ for its infinite periodic extension.

- **Cyclic occurrences (all lengths):** A finite word $w \in A^*$ occurs cyclically in $T$ at position $i \in \{0, \dots, n-1\}$ if $w$ is a prefix of $\mathrm{rot}(T, i)^\omega$. This convention handles $w = \varepsilon$ (all $n$ positions), self-overlapping $w$, and $|w| \ge n$ uniformly. Let $O_T(w) = (i_0 < i_1 < \dots < i_{k-1})$ be the sorted occurrence positions of $w$ in $T$, and $\mathcal{L}(T^\omega) := \{w \in A^* : O_T(w) \neq \emptyset\}$.
- **Cyclic return words and derived word:** If $k = |O_T(w)| \ge 1$, the $j$-th cyclic return word ($0 \le j < k$) is the prefix of $\mathrm{rot}(T, i_j)^\omega$ of length $\ell_j := (i_{(j+1) \bmod k} - i_j) \bmod n$ when $k \ge 2$, or $\ell_0 := n$ when $k = 1$. Its **complete return word** is $r_j w$, which begins and ends with $w$ and has no internal occurrence of $w$ (equivalently, its occurrences of $w$ are precisely at positions $0$ and $|r_j|$).
- **Multi-necklace derivation and eBWT:** Let $\mathcal{M} = \{[T_1], \dots, [T_c]\}$ be a finite multiset of primitive cyclic words of total length $N = \sum_{a=1}^c |T_a|$. Its extended Burrows–Wheeler transform $\mathrm{eBWT}(\mathcal{M}) \in A^N$ (Mantaci–Restivo–Rosone–Sciortino 2007) sorts all $N$ rotations $(a, i)$ by the exact $\omega$-order $\mathrm{rot}(T_a, i)^\omega <_\omega \mathrm{rot}(T_b, j)^\omega$ (decided within the Fine–Wilf prefix length $|T_a| + |T_b| - \gcd(|T_a|, |T_b|)$; ties from duplicate necklaces broken stably by input index), records the first column $F$ and last column $L$, and defines the backward bijection $\mathrm{LF}_{\mathcal{M}} : [N] \to [N]$ mapping each row $r$ to the row of its single-step cyclic predecessor. For $w \in \mathcal{L}(\mathcal{M}) := \bigcup_{a=1}^c \mathcal{L}(T_a^\omega)$, let $\mathcal{R}_{\mathcal{M}}(w)$ be the union of cyclic return words to $w$ across all necklaces $T_a$ with $O_{T_a}(w) \neq \emptyset$. Order the abstract return alphabet $B_w$ bijectively with $\mathcal{R}_{\mathcal{M}}(w)$ via $\eta_w : B_w \xrightarrow{\sim} \mathcal{R}_{\mathcal{M}}(w)$ by the **complete-return lexicographic order**:
  $$a <_w b \iff \eta_w(a) w <_{\mathrm{lex}} \eta_w(b) w.$$
  Replacing each $w$-supporting necklace $[T_a]$ by its cyclic sequence of return symbols over $B_w$ yields the **derived multiset** $D_w(\mathcal{M})$ (necklaces not containing $w$ are forgotten).
- **Run counts and clustering:** For $L \in A^N$ ($N \ge 1$), let $r(L) := 1 + |\{i \in [0, N-2] : L[i] \neq L[i+1]\}|$ be the number of maximal equal-letter runs in $L$, and let
  $$b_{\mathrm{fb}}(\mathcal{M}) := |\{i \in [0, N-2] : F[i] \neq F[i+1] \text{ and } L[i] \neq L[i+1]\}|$$
  count the run boundaries of $L$ coinciding with first-letter block boundaries. A multiset $\mathcal{M}$ is **clustering** if $r(\mathrm{eBWT}(\mathcal{M})) = |\mathrm{alph}(\mathcal{M})|$ (each occurring letter forms a single contiguous run in $L$), and **perfectly clustering** if $L$ is monotonically decreasing in $(A, <)$ (so $L = a_{d-1}^{n_{d-1}} \cdots a_0^{n_0}$ when all letters occur).

---

## Summary of laws and standing

| Law | Statement | Standing | Proof / Evidence |
|---|---|---|---|
| **L1** | Complete-return prefix code, strict $\omega$-order isomorphism $D_w(\mathcal{M}) \hookrightarrow \mathcal{M}$, primitivity/power transport $D_w(U^m) = D_w(U)^m$, and strict composition $D_v(D_w(\mathcal{M})) = D_{\eta_w(v)w}(\mathcal{M})$ | independently-proved | Proofs below; verified exhaustively on 25,304 single pairs (binary $n \le 10$, ternary $n \le 6$, $|w| \le n+2$), 10,763 single composition triples (binary $n \le 8$), and 2,500 multi-necklace systems (`verify_all.py`). |
| **L2** | Right-extension unique decomposition $x = \eta_w(v)x'$, contiguous context-union formula $\{vc : c \in I_w(x') \cap \mathrm{Ext}^+_{D_w}(v)\}$, and **Zero-Extra-Depth Order Theorem** ($\eta_w(s_1)x < \eta_w(s_2)x \iff s_1 v c^* < s_2 v c^*$) | independently-proved | Proofs below; verified on 6,000 random single/multi-necklace cases (607 where plain lex on $s$ fails) and 3,000 strictly truncated oracle checks (`verify_all.py`). |
| **L3** | Universal eBWT run-count monotonicity $r(\mathrm{eBWT}(\mathcal{M})|_w) \le r(\mathrm{eBWT}(D_w(\mathcal{M}))) \le r(\mathrm{eBWT}(\mathcal{M})) - b_{\mathrm{fb}}(\mathcal{M})$ ($w \neq \varepsilon$), universal return-alphabet bound $|\mathcal{R}_{\mathcal{M}}(w)| \le r(\mathrm{eBWT}(\mathcal{M}))$, universal clustering closure under derivation, and minimal perfect-clustering failure witnesses ($d=3, n=9$; $d=4, n=10$) | independently-proved | Proofs below; verified exhaustively on 132,936 binary ($n \le 12$) and ternary ($n \le 8$) pairs, all 1,042 ternary clustering words ($n \le 16$, 54,562 derivations), all 3,154 quaternary clustering words ($n \le 12$, 266,268 derivations), and 3,000 multi-necklace systems (`verify_all.py`). |
| **L4** | Sum-of-widths identity $\sum_{b \in E^+(w)} |I_w(wb)| = |\mathcal{R}_T(w)|$, Arnoux–Rauzy vs binary-splitting IET branching-width dichotomy, exact $k$-bonacci nested BWT identity with closed-form run lengths $a_j(n), b_j(n)$, and closed-form run count $r(\mathrm{BWT}(\sigma_k^n(0))) = 2(k-1)q + 1 + \min(j, k-2)$ ($k \ge 3, n = kq+j \ge k$) | independently-proved | Proofs below; verified on 15,861 exhaustive pairs and all $k$-bonacci words $k \in \{2,\dots,6\}$ up to length 5,768 (`verify_all.py`). |

---

## L1. Complete-return prefix code, eBWT order isomorphism, primitivity transport, and composition functoriality

**Theorem L1.** Let $\mathcal{M} = \{[T_1], \dots, [T_c]\}$ be a finite multiset of nonempty cyclic words over $(A, <)$ and let $w \in \mathcal{L}(\mathcal{M})$.
1. *(Complete-return prefix code.)* The set $\mathcal{C}_{\mathcal{M}}(w) := \{r w : r \in \mathcal{R}_{\mathcal{M}}(w)\} \subseteq A^+$ is a prefix code (no distinct element is a prefix of another).
2. *(Strict $\omega$-order isomorphism.)* Extending $\eta_w : B_w^* \to A^*$ to infinite words, for any two cyclic rotations $\rho_1, \rho_2$ of necklaces in $D_w(\mathcal{M})$:
   $$\rho_1^\omega <_\omega \rho_2^\omega \iff \eta_w(\rho_1)^\omega <_\omega \eta_w(\rho_2)^\omega, \qquad \rho_1^\omega = \rho_2^\omega \iff \eta_w(\rho_1)^\omega = \eta_w(\rho_2)^\omega.$$
   Consequently, $\eta_w$ maps the eBWT row order of $D_w(\mathcal{M})$ order-isomorphically onto the $w$-row block $W \subseteq [N]$ of $\mathrm{eBWT}(\mathcal{M})$, and transports the induced backward first-return map $\mathrm{LF}_{\mathcal{M}}|_W$ identically to $\mathrm{LF}_{D_w(\mathcal{M})}$.
3. *(Primitivity and power transport.)* For any nonempty cyclic word $T = U^m$ with $U$ primitive and $m \ge 1$, and any $w \in \mathcal{L}(U^\omega)$ (including $|w| > |U|$), $D_w(U)$ is primitive and $D_w(U^m) = D_w(U)^m$ with the same spelling morphism $\eta_w$. In particular, $T$ is primitive if and only if $D_w(T)$ is primitive.
4. *(Strict composition functoriality.)* For any $v \in \mathcal{L}(D_w(\mathcal{M}))$, setting $u := \eta_w(v) w \in \mathcal{L}(\mathcal{M})$, we have exact equality of ordered derived multisets and spelling morphisms:
   $$D_v(D_w(\mathcal{M})) = D_{\eta_w(v) w}(\mathcal{M}), \qquad \eta_{\eta_w(v)w} = \eta_w \circ \eta_v.$$

**Proof.**
1. Suppose $r_1, r_2 \in \mathcal{R}_{\mathcal{M}}(w)$ with $r_1 \neq r_2$ and $r_1 w$ a prefix of $r_2 w$. Then $|r_1| < |r_2|$, so $r_1 w$ occurs as a proper prefix of $r_2 w$ of length $|r_1| + |w| < |r_2| + |w|$. Hence $w$ occurs inside $r_2 w$ at position $|r_1| \in (0, |r_2|)$, contradicting that $r_2$ is a first-return word to $w$ (whether $w = \varepsilon$, where $|r_1| = |r_2| = 1$ makes $|r_1| < |r_2|$ impossible, or $w \neq \varepsilon$, where an occurrence of $w$ in $\mathrm{rot}(T_a, i_j)^\omega$ strictly between $i_j$ and $i_j + |r_2|$ contradicts the minimality of $|r_2|$).
2. Let $\rho_1^\omega = c_0 c_1 c_2 \cdots$ and $\rho_2^\omega = d_0 d_1 d_2 \cdots$ over $B_w$. If $\rho_1^\omega = \rho_2^\omega$, trivially $\eta_w(\rho_1)^\omega = \eta_w(\rho_2)^\omega$. Otherwise let $t \ge 0$ be the first index with $c_t \neq d_t$, and assume $c_t <_w d_t$. After cancelling the common prefix $\eta_w(c_0 \cdots c_{t-1})$, we compare $\eta_w(c_t) \eta_w(c_{t+1} \cdots)$ against $\eta_w(d_t) \eta_w(d_{t+1} \cdots)$. Every return word $\eta_w(e)$ starts with $w$ (as a prefix of $\eta_w(e) w$, or when $|w| > |\eta_w(e)|$, $w$ is still a prefix of $\eta_w(c_{t+1} c_{t+2} \cdots)$ because position $t+1$ corresponds to an occurrence of $w$ in the periodic extension of its necklace!). Hence $\eta_w(c_t) w$ is a prefix of $\eta_w(c_t c_{t+1} \cdots)$ and $\eta_w(d_t) w$ is a prefix of $\eta_w(d_t d_{t+1} \cdots)$. By (1), neither $\eta_w(c_t) w$ nor $\eta_w(d_t) w$ is a prefix of the other, so they differ at a letter strictly before $\min(|\eta_w(c_t) w|, |\eta_w(d_t) w|)$. Since $c_t <_w d_t$ means $\eta_w(c_t) w <_{\mathrm{lex}} \eta_w(d_t) w$, this forces $\eta_w(\rho_1)^\omega <_\omega \eta_w(\rho_2)^\omega$. The converse follows by trichotomy.
3. If $U$ is primitive and $D_w(U) = V^q$ ($q \ge 1$), then applying $\eta_w$ cyclically yields $[U] = [\eta_w(D_w(U))] = [\eta_w(V)^q]$, forcing $q = 1$; thus $D_w(U)$ is primitive. For $T = U^m$ ($|U| = n_0$), $\mathrm{rot}(U^m, i)^\omega = \mathrm{rot}(U, i \bmod n_0)^\omega$ for every $i \in [0, m n_0)$, so $O_{U^m}(w) = \{i + t n_0 : i \in O_U(w), \, 0 \le t < m\}$. Consecutive gaps in $O_{U^m}(w)$ repeat those of $O_U(w)$ $m$ times with identical return words, giving $\eta_w$ unchanged and $D_w(U^m) = D_w(U)^m$.
4. First, we claim that for any $w$-supporting necklace $[T_a]$ with $O_{T_a}(w) = (i_0 < \dots < i_{k-1})$, position $j \in [0, k)$ is a cyclic occurrence of $v$ in $D_w(T_a)$ if and only if position $i_j$ is a cyclic occurrence of $u = \eta_w(v) w$ in $T_a$ (and since $u$ starts with $w$, every occurrence of $u$ in any $T_a$ must be one of the $i_j$).
   - ($\Rightarrow$) If $v$ is a prefix of $\mathrm{rot}(D_w(T_a), j)^\omega = v z$, then $\eta_w(z)$ starts with $w$ (as $z$ starts at an occurrence of $w$ in $T_a$), so $\eta_w(v) w$ is a prefix of $\eta_w(\mathrm{rot}(D_w(T_a), j)^\omega) = \mathrm{rot}(T_a, i_j)^\omega$.
   - ($\Leftarrow$) Suppose $\eta_w(v) w$ is a prefix of $\mathrm{rot}(T_a, i_j)^\omega = \eta_w(c_0 c_1 \cdots)$ where $c_0 c_1 \cdots = \mathrm{rot}(D_w(T_a), j)^\omega$, and write $v = v_0 \cdots v_{q-1}$ (if $q = 0$, $v = \varepsilon$ occurs trivially at every $j$). Induct on $r = 0, \dots, q-1$: after cancelling $\eta_w(v_0 \cdots v_{r-1})$, $\eta_w(v_r \cdots v_{q-1}) w$ is a prefix of $\eta_w(c_r c_{r+1} \cdots)$. Both begin with $\eta_w(v_r) w$ and $\eta_w(c_r) w$ respectively; by (1), these cannot be proper prefixes of each other, forcing $\eta_w(v_r) w = \eta_w(c_r) w$ and thus $c_r = v_r$.
   Thus $O_{T_a}(u) = \{i_j : j \in O_{D_w(T_a)}(v)\}$, so the active necklaces match, and each return word $s \in \mathcal{R}_{D_w(\mathcal{M})}(v)$ spells the exact return word $\eta_w(s) \in \mathcal{R}_{\mathcal{M}}(u)$ (yielding $\eta_u = \eta_w \circ \eta_v$). Finally, for $s_1 \neq s_2$ in $\mathcal{R}_{D_w(\mathcal{M})}(v)$, their complete return words $s_1 v$ and $s_2 v$ are incomparable by (1) applied to $D_w(\mathcal{M})$; at their first differing index $t$, both entries are followed by $w$ in $\eta_w(s_i) u = \eta_w(s_i v) w$, so by (1) on $\mathcal{M}$, $s_1 v <_{B_w} s_2 v \iff \eta_w(s_1) u <_{\mathrm{lex}} \eta_w(s_2) u$. Hence the return-alphabet orders coincide identically. $\square$

*Boundary cases:* $w = \varepsilon$ gives $\mathcal{C}_{\mathcal{M}}(\varepsilon) = \mathrm{alph}(\mathcal{M})$ (a length-1 prefix code), $D_\varepsilon(\mathcal{M}) = \mathcal{M}$ up to order-preserving renaming, and $\eta_\varepsilon = \mathrm{id}$. For $|w| > |T|$ with $T$ primitive, $|O_T(w)| \le 1$, so $D_w(T)$ is a single-letter necklace of length $1$ (primitive), and $D_w(T^m) = a^m = D_w(T)^m$.

---

## L2. Right-extension branching decomposition and Zero-Extra-Depth Order Theorem

Let $w \in \mathcal{L}(\mathcal{M})$ and let $x \in \mathcal{L}(\mathcal{M})$ be any proper right extension of $w$ (so $w$ is a proper prefix of $x$).

**Theorem L2.**
1. *(Unique branching decomposition.)* Splitting $x$ at all occurrences of $w$ inside $x$ yields a unique factorisation
   $$x = \eta_w(v) x'$$
   with $v \in B_w^*$ and $x' \in A^*$ starting with $w$ and containing no other occurrence of $w$ (when $w = \varepsilon$, $v = x$ and $x' = \varepsilon$).
2. *(Exact contiguous context union.)* Define the **branching interval**
   $$I_w(x') := \{c \in B_w : x' \text{ is a prefix of } \eta_w(c) w\}.$$
   Then $I_w(x')$ is a nonempty contiguous interval $[c_{\min}, c_{\max}]$ in $(B_w, <_w)$. For every $w$-supporting necklace $[T_a]$ with $O_{T_a}(w) = (i_0 < \dots < i_{k-1})$, position $i_j$ is an occurrence of $x$ in $T_a$ if and only if:
   - *(aligned case $x' = w$):* $v$ is a prefix of $\mathrm{rot}(D_w(T_a), j)^\omega$ (a single context $v$, since $I_w(w) = B_w$);
   - *(interior-cut case $x' \neq w$):* $v c$ is a prefix of $\mathrm{rot}(D_w(T_a), j)^\omega$ for some $c \in I_w(x')$, and every $c \in I_w(x')$ has $|x'| < |\eta_w(c) w|$ ($x'$ is a strict prefix).
   Hence the $x$-rows $U$ inside $\mathrm{eBWT}(D_w(\mathcal{M}))$ are the exact contiguous union of derived contexts $\{v c : c \in I_w(x') \cap \mathrm{Ext}^+_{D_w(\mathcal{M})}(v)\}$ (or the single context $v$ when $x' = w$).
3. *(Zero-Extra-Depth Order Theorem.)* Let $\mathcal{R}_{D_w(\mathcal{M})}(U) \subseteq B_w^+$ be the set of cyclic return words to $U$ in $D_w(\mathcal{M})$ (so $\eta_w$ maps $\mathcal{R}_{D_w(\mathcal{M})}(U)$ bijectively onto $\mathcal{R}_{\mathcal{M}}(x)$).
   - If $x' = w$, then $\{s v : s \in \mathcal{R}_{D_w(\mathcal{M})}(U)\}$ is a prefix code in $B_w^*$ and $\eta_w(s_1) x <_{\mathrm{lex}} \eta_w(s_2) x \iff s_1 v <_{B_w} s_2 v$.
   - If $x' \neq w$, then for **every** representative $c^* \in I_w(x')$, the padded set $\{s v c^* : s \in \mathcal{R}_{D_w(\mathcal{M})}(U)\}$ is a prefix code in $B_w^*$, and for all $s_1, s_2 \in \mathcal{R}_{D_w(\mathcal{M})}(U)$,
     $$\eta_w(s_1) x <_{\mathrm{lex}} \eta_w(s_2) x \iff s_1 v c^* <_{B_w} s_2 v c^*.$$
   In particular, reading $\eta_w(c) w$ to exact depth $|x'|$ (i.e. $|x'| - |w|$ letters past $w$) determines **both** the exact row block $U$ and the exact complete-return alphabet order $<_x$ of $D_x(\mathcal{M})$, with zero further bytes of $\eta_w$ needed.

**Proof.**
1. For $w = \varepsilon$, every letter is a return word, giving $v = x$ and $x' = \varepsilon$ uniquely. For $w \neq \varepsilon$, let $0 = p_0 < p_1 < \dots < p_q$ be all indices $p \le |x| - |w|$ with $x[p : p+|w|] = w$. Each segment $x[p_r : p_{r+1}]$ ($0 \le r < q$) occurs in $\mathcal{M}$ between consecutive occurrences of $w$ and is therefore a unique return word $\eta_w(v_r)$ ($v_r \in B_w$). Setting $v := v_0 \cdots v_{q-1}$ and $x' := x[p_q :]$ gives $x = \eta_w(v) x'$ with $x'$ starting with $w$ and having no occurrence of $w$ after index $0$. Uniqueness follows from the uniqueness of $p_0, \dots, p_q$.
2. Because $B_w$ is sorted lexicographically by $\eta_w(c) w$, the set of symbols $c \in B_w$ whose string $\eta_w(c) w$ starts with the fixed prefix $x'$ is a contiguous interval $[c_{\min}, c_{\max}] \subseteq B_w$. For any occurrence of $x$ at $i_j$, $\mathrm{rot}(T_a, i_j)^\omega = \eta_w(c_0 c_1 \cdots)$ starts with $\eta_w(v) x'$. Since $x'$ starts with $w$, $\eta_w(v) w$ is a prefix of $\mathrm{rot}(T_a, i_j)^\omega$, so by the proof of L1(4), $c_0 \cdots c_{q-1} = v$. Cancelling $\eta_w(v)$ shows $x'$ is a prefix of $\eta_w(c_q c_{q+1} \cdots)$, which starts with $\eta_w(c_q) w$. If $x' \neq w$, we must have $|x'| < |\eta_w(c_q) w|$: otherwise $\eta_w(c_q) w$ would be a prefix of $x'$, placing a second occurrence of $w$ in $x'$ at index $|\eta_w(c_q)| > 0$, a contradiction. Hence $x'$ is a strict prefix of $\eta_w(c_q) w$, i.e. $c_q \in I_w(x')$. Conversely, if $c_0 \cdots c_{q-1} = v$ and $c_q \in I_w(x')$, then $\eta_w(v) \eta_w(c_q) w$ starts with $\eta_w(v) x' = x$, so $i_j$ is an occurrence of $x$. Because $x \in \mathcal{L}(\mathcal{M})$, at least one such $c_q$ exists, so $I_w(x') \neq \emptyset$.
3. The case $x' = w$ is L1(4). Assume $x' \neq w$ and fix any $c^* \in I_w(x')$.
   - *Prefix-code property:* Suppose $s_1 \neq s_2$ in $\mathcal{R}_{D_w(\mathcal{M})}(U)$ have $s_1 v c^*$ a prefix of $s_2 v c^*$. Then $|s_1| < |s_2|$, so $|s_1| + |v| \le |s_2| + |v| - 1$. Consider an actual cyclic occurrence of $s_2$ in some $D_w(T_a)$ starting at $j_0 \in U$. Since $j_0 + |s_2| \pmod{|D_w(T_a)|} \in U$, the periodic extension $\mathrm{rot}(D_w(T_a), j_0)^\omega$ begins with $s_2 v$ (agreeing with $s_2 v c^*$ on all indices $0, \dots, |s_2| + |v| - 1$). Because all indices $|s_1|, \dots, |s_1| + |v|$ are strictly less than $|s_2| + |v|$, the word $\mathrm{rot}(D_w(T_a), j_0 + |s_1|)^\omega$ begins with $v c^*$. Since $c^* \in I_w(x')$, part (2) implies $j_0 + |s_1| \pmod{|D_w(T_a)|} \in U$, contradicting that $s_2$ is a first return to $U$ ($0 < |s_1| < |s_2|$).
   - *Order equivalence:* Let $t \le \min(|s_1| + |v|, |s_2| + |v|)$ be the first index where $s_1 v c^*$ and $s_2 v c^*$ differ.
     - If $t < \min(|s_1| + |v|, |s_2| + |v|)$, then $a := (s_1 v)[t]$ and $b := (s_2 v)[t]$ are distinct letters of $B_w$ both followed by $w$ inside $\eta_w(s_i) x = \eta_w(s_i v) x'$. By L1(1), $\eta_w(a) w$ and $\eta_w(b) w$ differ before their ends in the same order as $a <_w b$, deciding $\eta_w(s_1) x$ vs $\eta_w(s_2) x$.
     - If $t = |s_1| + |v| < |s_2| + |v|$ (symmetric if $|s_2| < |s_1|$), then $s_1 v$ is a proper prefix of $s_2 v$, $(s_1 v c^*)[t] = c^* \in I_w(x')$, and $c := (s_2 v)[t] \in B_w$. As above, since $t = |s_1| + |v| \le |s_2| + |v| - 1$, in an occurrence of $s_2$ at $j_0 \in U$ the symbols at $[|s_1|, |s_1| + |v|]$ are actually $v c$. Because $j_0 + |s_1| \notin U$, part (2) forces $c \notin I_w(x')$. Cancelling $\eta_w(s_1 v)$ from $\eta_w(s_1 v) x'$ and $\eta_w(s_2 v) x'$ compares $x'$ against a word starting with $\eta_w(c) w$. Neither $x'$ nor $\eta_w(c) w$ can be a prefix of the other ($x'$ is not a prefix of $\eta_w(c) w$ since $c \notin I_w(x')$; $\eta_w(c) w$ is not a prefix of $x'$ since $\eta_w(c) w$ contains two occurrences of $w$ while $x'$ has only one). Thus $x'$ and $\eta_w(c) w$ differ strictly before $\min(|x'|, |\eta_w(c) w|)$. Because $x'$ is a prefix of $\eta_w(c^*) w$, this mismatch compares $\eta_w(c^*) w$ and $\eta_w(c) w$ identically: $x' <_{\mathrm{lex}} \eta_w(c) w \iff \eta_w(c^*) w <_{\mathrm{lex}} \eta_w(c) w \iff c^* <_w c$. $\square$

*Contrast with naive derived order:* Plain lexicographic order on $s \in \mathcal{R}_{D_w(\mathcal{M})}(U)$ frequently fails when $U$ is a union of contexts (607 of 6,000 test cases in `verify_all.py`) because $\mathcal{R}_{D_w(\mathcal{M})}(U)$ need not be a prefix code in $B_w^*$; padding by $v c^*$ restores the prefix-code property and exact order without reading any additional bytes of $\eta_w$.

---

## L3. Universal eBWT run-count monotonicity, return-alphabet bound, and clustering closure

**Theorem L3.** Let $\mathcal{M}$ be any finite multiset of primitive cyclic words over $(A, <)$ and let $w \in \mathcal{L}(\mathcal{M})$.
1. *(Universal eBWT run-count monotonicity and first-letter-boundary deficit.)* Let $\mathrm{eBWT}(\mathcal{M})|_w$ be the contiguous $w$-block of $L = \mathrm{eBWT}(\mathcal{M})$. Then:
   $$r(\mathrm{eBWT}(\mathcal{M})|_w) \;\le\; r(\mathrm{eBWT}(D_w(\mathcal{M}))) \;\le\; r(\mathrm{eBWT}(\mathcal{M})).$$
   Moreover, if $w \neq \varepsilon$, then
   $$r(\mathrm{eBWT}(D_w(\mathcal{M}))) \;\le\; r(\mathrm{eBWT}(\mathcal{M})) - b_{\mathrm{fb}}(\mathcal{M}),$$
   where $b_{\mathrm{fb}}(\mathcal{M})$ is the number of run boundaries of $L$ coinciding with first-letter block boundaries ($F[x] \neq F[x+1]$ and $L[x] \neq L[x+1]$).
2. *(Universal return-alphabet bound.)* For every $w \in \mathcal{L}(\mathcal{M})$,
   $$|\mathcal{R}_{\mathcal{M}}(w)| \;\le\; r(\mathrm{eBWT}(D_w(\mathcal{M}))) \;\le\; r(\mathrm{eBWT}(\mathcal{M}))$$
   (and $\le r(\mathrm{eBWT}(\mathcal{M})) - b_{\mathrm{fb}}(\mathcal{M})$ when $w \neq \varepsilon$).
3. *(Universal closure of BWT-clustering under derivation.)* If $\mathcal{M}$ is clustering ($r(\mathrm{eBWT}(\mathcal{M})) = |\mathrm{alph}(\mathcal{M})|$), then for **every** $w \in \mathcal{L}(\mathcal{M})$, the derived multiset $D_w(\mathcal{M})$ over $(B_w, <_w)$ is again clustering:
   $$r(\mathrm{eBWT}(D_w(\mathcal{M}))) = |\mathcal{R}_{\mathcal{M}}(w)| \le |\mathrm{alph}(\mathcal{M})|.$$
   In particular, for $d = 2$, every derived word $D_w(T)$ of a Christoffel word $T$ is again a Christoffel word (or a length-$1$ unary word when $k_w = 1$).
4. *(Obstruction to perfect-clustering closure for $d \ge 3$.)* Unlike general clustering, **perfect clustering** ($L$ monotonically decreasing) is NOT preserved by arbitrary factor derivation for $d \ge 3$. Over $d = 3$, the minimal length at which a perfectly clustering primitive word $T$ admits a non-perfectly-clustering derived word $D_w(T)$ is $n = 9$, attained by exactly $4$ pairs $(T, w)$ (two dual words and their two non-palindromic factors of length $2$):
   - $T = 010110102$ ($L_T = 2^1 1^4 0^4$), $w = 10$ (or $w = 01$) $\implies D_{10}(T) = 102$, $L_D = 120$ (clustering for permutation $(1,2,0)$, not monotonically decreasing);
   - $T = 021211212$ ($L_T = 2^4 1^4 0^1$), $w = 12$ (or $w = 21$) $\implies D_{12}(T) = 120$, $L_D = 201$.
   Over $d = 4$, the minimal length is $n = 10$.

**Proof.**
Let $N$ be the total length of $\mathcal{M}$, $L = \mathrm{eBWT}(\mathcal{M})$, $\mathrm{LF} = \mathrm{LF}_{\mathcal{M}} : [N] \to [N]$, and $W = [lo_w, hi_w] \subseteq [N]$ the contiguous $w$-block. By L1(2), the $k_w$ rows of $\mathrm{eBWT}(D_w(\mathcal{M}))$ correspond order-isomorphically to $W$, with the entry at row $i \in W$ being the return word $r(i)$ preceding row $i$: writing $t(i) := \min\{t \ge 1 : \mathrm{LF}^t(i) \in W\}$, we have $r(i) = L[\mathrm{LF}^{t(i)-1}(i)] \cdots L[\mathrm{LF}(i)] L[i]$.

1. *Lower bound:* The last-letter projection $\lambda : B_w \to A$, $\lambda(c) := \eta_w(c)[-1]$, maps the letter $r(i)$ of $\mathrm{eBWT}(D_w(\mathcal{M}))$ to $L[i] = (\mathrm{eBWT}(\mathcal{M})|_w)[i - lo_w]$. Applying any letter-to-letter map can only merge adjacent runs, never split them; hence $r(\mathrm{eBWT}(\mathcal{M})|_w) \le r(\mathrm{eBWT}(D_w(\mathcal{M})))$.

   *Upper bound (Backward-LF Run-Boundary Injection):* Note first the **adjacent-LF property**: if $x, x+1 \in [N]$ satisfy $L[x] = L[x+1] = a$, then $\mathrm{LF}(x+1) = \mathrm{LF}(x) + 1$ (since $\mathrm{LF}$ maps the $a$-positions of $L$ in strictly increasing order onto the contiguous first-letter block $B_a$, and no $a$-position lies strictly between $x$ and $x+1$; for duplicate necklaces, stable tie-breaking preserves adjacency).

   Now take any run boundary $i \in [lo_w, hi_w - 1]$ of $\mathrm{eBWT}(D_w(\mathcal{M}))$, so $r(i) \neq r(i+1)$. Set $x_s := \mathrm{LF}^s(i)$, $y_s := \mathrm{LF}^s(i+1)$, and $T_{\min} := \min(t(i), t(i+1)) \ge 1$.
   - *Existence of a mismatch before $T_{\min}$:* Suppose for contradiction that $L[x_s] = L[y_s]$ for all $0 \le s \le T_{\min} - 1$. Induction using the adjacent-LF property gives $y_s = x_s + 1$ for all $0 \le s \le T_{\min}$. Letting $u := L[x_{T_{\min}-1}] \cdots L[x_0]$ (length $T_{\min}$), the infinite periodic rotations at $x_{T_{\min}}$ and $y_{T_{\min}}$ equal $u \cdot (\text{rotation at } i)$ and $u \cdot (\text{rotation at } i+1)$ respectively. Since $i, i+1 \in W$, both rotations at $x_{T_{\min}}$ and $y_{T_{\min}}$ begin with $u w$, which has length $T_{\min} + |w| > |w|$. By definition of $T_{\min}$, at least one of $x_{T_{\min}}, y_{T_{\min}}$ belongs to $W$ and hence begins with $w$; therefore the prefix of $u w$ of length $|w|$ is $w$, so **both** $x_{T_{\min}}$ and $y_{T_{\min}}$ begin with $w$ and lie in $W$. Thus $t(i) = T_{\min} = t(i+1)$ and $r(i) = u = r(i+1)$, a contradiction.
   - *Injectivity:* Let $s^*(i) := \min\{s \ge 0 : L[x_s] \neq L[y_s]\} \in [0, T_{\min} - 1]$. Then $y_{s^*(i)} = x_{s^*(i)} + 1$, so $\Psi(i) := x_{s^*(i)} = \mathrm{LF}^{s^*(i)}(i)$ is a run boundary of $L$. If $\Psi(i) = \Psi(i')$ with $s = s^*(i) \le s^*(i') = s'$, then bijectivity of $\mathrm{LF}$ gives $i = \mathrm{LF}^{s' - s}(i')$. Since $0 \le s' - s \le s' < t(i')$ and $i \in W$, minimality of $t(i')$ forces $s' - s = 0$, hence $i = i'$.
   Thus $\Psi$ injects the $r(\mathrm{eBWT}(D_w(\mathcal{M}))) - 1$ run boundaries of $\mathrm{eBWT}(D_w(\mathcal{M}))$ into the $r(L) - 1$ run boundaries of $L$, giving $r(\mathrm{eBWT}(D_w(\mathcal{M}))) \le r(L)$.
   - *First-letter-boundary deficit ($w \neq \varepsilon$):* For any $i$ with $\Psi(i) = x$, if $s^*(i) = 0$ then $x, x+1 \in W$ both begin with $w[0]$, so $F[x] = F[x+1]$; if $s^*(i) \ge 1$ then $(x, x+1) = (\mathrm{LF}(z), \mathrm{LF}(z+1))$ with $L[z] = L[z+1]$, so again $F[x] = L[z] = L[z+1] = F[x+1]$. Thus $\mathrm{Im}(\Psi)$ is disjoint from the $b_{\mathrm{fb}}(\mathcal{M})$ run boundaries where $F[x] \neq F[x+1]$, yielding $r(\mathrm{eBWT}(D_w(\mathcal{M}))) - 1 \le (r(L) - 1) - b_{\mathrm{fb}}(\mathcal{M})$.
2. Every symbol of $B_w$ appears in $\mathrm{eBWT}(D_w(\mathcal{M}))$, so $|\mathcal{R}_{\mathcal{M}}(w)| = |B_w| \le r(\mathrm{eBWT}(D_w(\mathcal{M})))$; combine with (1).
3. Suppose $\mathcal{M}$ is clustering: every letter $a \in \mathrm{alph}(\mathcal{M})$ forms a single contiguous run in $L$. Suppose for contradiction that $D_w(\mathcal{M})$ is not clustering. Then some return word $u \in B_w$ appears in two non-adjacent runs of $\mathrm{eBWT}(D_w(\mathcal{M}))$, i.e. there exist rows $i < j < k$ in $W$ with $r(i) = r(k) = u$ and $r(j) = v \neq u$. Let $t_u := |u|$ and $t_v := |v|$. We claim by induction on $s \in [0, \min(t_u, t_v)]$ that
   $$\mathrm{LF}^s(i) < \mathrm{LF}^s(j) < \mathrm{LF}^s(k)$$
   and $L[\mathrm{LF}^m(i)] = L[\mathrm{LF}^m(j)] = L[\mathrm{LF}^m(k)]$ for all $0 \le m < s$. The base $s = 0$ is $i < j < k$. Given $x := \mathrm{LF}^s(i) < y := \mathrm{LF}^s(j) < z := \mathrm{LF}^s(k)$ with $s < \min(t_u, t_v)$, we have $L[x] = L[z] = u[t_u - 1 - s]$ because $r(i) = r(k) = u$. Because $L$ is clustering, every row in $[x, z]$ has the same letter $u[t_u - 1 - s]$ in $L$; in particular $L[y] = u[t_u - 1 - s]$, and $\mathrm{LF}$ maps $[x, z]$ order-preservingly (by a pure translation) onto $[\mathrm{LF}(x), \mathrm{LF}(z)]$, maintaining $\mathrm{LF}(x) < \mathrm{LF}(y) < \mathrm{LF}(z)$.

   At $s = \min(t_u, t_v)$, all three rows $\mathrm{LF}^s(i) < \mathrm{LF}^s(j) < \mathrm{LF}^s(k)$ have the same prefix $p w$ of length $s + |w| > |w|$ (where $p = u[t_u - s :]$).
   - If $t_u \le t_v$ ($s = t_u$), then $\mathrm{LF}^{t_u}(i), \mathrm{LF}^{t_u}(k) \in W$; because $W$ is a contiguous interval, $\mathrm{LF}^{t_u}(j) \in W$, forcing $t_v = t_u$ and $v = p = u$, contradiction.
   - If $t_v < t_u$ ($s = t_v$), then $\mathrm{LF}^{t_v}(j) \in W$ begins with $w$; since $|p w| > |w|$, the length-$|w|$ prefix of $p w$ is $w$, so $\mathrm{LF}^{t_v}(i) \in W$, contradicting $t_v < t_u = t(i)$.

   Hence $D_w(\mathcal{M})$ is clustering. For $d = 2$ and a primitive Christoffel word $T$, $D_w(T)$ is primitive (L1(3)) and clustering over $|B_w| \le 2$ letters; the only clustering BWT of a primitive binary word is $1^q 0^p$ (since $0^p 1^q$ has $p+q$ fixed points), so by Mantaci–Restivo–Sciortino (2003) $D_w(T)$ is again Christoffel (or unary of length $1$).
4. Verified directly for the witnesses above (e.g. $T = 010110102$ has $L_T = 211110000$, and for $w = 10$ the return words are $\eta(0) = 10, \eta(1) = 101, \eta(2) = 1020$ with $T = 10|101|1020$ cyclically, giving $D_{10}(T) = 012 \sim 102$ and $\mathrm{BWT}(102) = 120$); minimality of $n = 9$ ($d = 3$) and $n = 10$ ($d = 4$) is established by exhaustive enumeration of all clustering words of smaller lengths in `verify_all.py` (computational evidence). This finite-word obstruction mirrors Ferenczi–Zamboni (2025, arXiv:2507.17370) for infinite symmetric IETs, where preservation of the symmetric order requires palindromicity of the shortest bispecial extension. $\square$

---

## L4. Dendric branching-width dichotomy and exact $k$-bonacci nested BWT identity

### Part A: Sum-of-widths identity and Arnoux–Rauzy vs IET branching dichotomy

**Proposition L4a.** Let $T$ be a nonempty cyclic word over $A$ and let $w \in \mathcal{L}(T^\omega) \setminus \{\varepsilon\}$, with right-extension set $E^+_T(w) := \{b \in A : wb \in \mathcal{L}(T^\omega)\}$. For each $b \in E^+_T(w)$, let $I_w(wb) := \{c \in B_w : wb \text{ is a prefix of } \eta_w(c) w\}$. Then:
1. *(Sum-of-widths identity.)* The sets $\{I_w(wb) : b \in E^+_T(w)\}$ partition $B_w$, so
   $$\sum_{b \in E^+_T(w)} |I_w(wb)| = |\mathcal{R}_T(w)|.$$
   *(Boundary note: when $w = b^m$ and $\eta_w(c) = b$, we have $\eta_w(c) w = b^{m+1} = wb$, an exact prefix match rather than a strict prefix; the non-strict definition of $I_w(wb)$ covers both cases uniformly.)*
2. *(Arnoux–Rauzy vs binary-splitting IET dichotomy.)* Whenever $|\mathcal{R}_T(w)| = d$ (as for every pre-saturation factor of a $d$-letter dendric cyclic word):
   - Every single-letter right extension $wb$ ($b \in E^+_T(w)$) has branching width $|I_w(wb)| = 1$ (a single derived letter in $D_w(T)$) **if and only if** $|E^+_T(w)| = d$ (full $d$-right-special, the Arnoux–Rauzy bispecial regime).
   - If $|E^+_T(w)| = 2$ (ordinary binary splitting, as at every right-special factor of a regular $d$-IET for $d \ge 3$), then $\max_{b \in E^+_T(w)} |I_w(wb)| \ge \lceil d / 2 \rceil \ge 2$ (multi-context branching is forced).

**Proof.**
1. For every $c \in B_w$, $|\eta_w(c)| \ge 1$, so $|\eta_w(c) w| \ge |w| + 1$ and $\eta_w(c) w$ begins with $w b_c$ for a unique letter $b_c \in A$; since $\eta_w(c) w \in \mathcal{L}(T^\omega)$, we have $b_c \in E^+_T(w)$, and conversely every $b \in E^+_T(w)$ occurs immediately after some $w$-occurrence and thus equals $b_c$ for at least one $c \in B_w$. Hence $\{I_w(wb) : b \in E^+_T(w)\}$ is a partition of $B_w$ into $|E^+_T(w)|$ nonempty parts.
2. Immediate from $\sum_{b \in E^+_T(w)} |I_w(wb)| = d$ with each summand $\ge 1$: all summands equal $1$ iff there are $d$ summands; if there are $2$ summands summing to $d$, their maximum is at least $\lceil d/2 \rceil$. $\square$

### Part B: Exact $k$-bonacci nested BWT identity and closed-form run count

For $k \ge 2$, let $\sigma_k : \{0, \dots, k-1\}^* \to \{0, \dots, k-1\}^*$ be the $k$-bonacci morphism
$$\sigma_k(c) := 0(c+1) \quad (0 \le c \le k-2), \qquad \sigma_k(k-1) := 0,$$
and let $t_n := \sigma_k^n(0)$ for $n \ge 0$ (so $k = 2$ gives Fibonacci words, $k = 3$ Tribonacci, $k = 4$ Quadribonacci). Define the $k$-bonacci length sequence $T_m^{(k)} := |t_m|$ ($T_m^{(k)} = 2^m$ for $0 \le m \le k-1$, $T_m^{(k)} = \sum_{i=1}^k T_{m-i}^{(k)}$ for $m \ge k$) and the zero-count sequence $C_r^{(k)} := |t_r|_0$ ($C_r^{(k)} = 0$ for $r < 0$, $C_0^{(k)} = 1$, $C_r^{(k)} = T_{r-1}^{(k)}$ for $r \ge 1$). Note that $|t_m|_c = C_{m-c}^{(k)}$ for all $m \ge 0$ and $0 \le c \le k-1$ (since $\sigma_k$ creates each letter $c \ge 1$ exclusively from $c-1$, and creates $0$ once per letter of $t_{m-1}$). Let $w_k := t_{k-1} t_{k-2} \cdots t_1 t_0$ (a palindrome of length $2^k - 1$).

**Theorem L4b.** For every $k \ge 2$ and every $n \ge 0$:
1. *(Base cases $0 \le n \le k - 1$, perfectly clustering.)*
   $$\mathrm{BWT}(t_0) = 0^1, \qquad \mathrm{BWT}(t_n) = n^1 (n-1)^1 (n-2)^2 \cdots 1^{2^{n-2}} 0^{2^{n-1}} \quad (1 \le n \le k-1),$$
   with $r(\mathrm{BWT}(t_n)) = n + 1$.
2. *(Exact $k$-step nested BWT shell for $n \ge k$.)* The $w_k$-block of $\mathrm{BWT}(t_n)$ equals $\mathrm{BWT}(t_{n-k})$ letter-for-letter, and
   $$\mathrm{BWT}(t_n) \;=\; \left(\prod_{j=1}^{k-1} j^{\,a_j(n)}\right) \cdot \mathrm{BWT}(t_{n-k}) \cdot \left(\prod_{j=k-2}^{0} j^{\,b_j(n)}\right),$$
   where all $2(k-1)$ shell exponents are strictly positive and given explicitly by
   $$a_j(n) = \sum_{c=k-j}^{k-1} C_{n-j-c}^{(k)} \ge 1 \quad (1 \le j \le k-1), \qquad b_j(n) = \sum_{c=1}^{k-1-j} C_{n-j-c}^{(k)} \ge 1 \quad (0 \le j \le k-2).$$
3. *(Exact closed-form BWT run count.)*
   - For $k = 2$ (Fibonacci): $r(\mathrm{BWT}(t_0)) = 1$ and $r(\mathrm{BWT}(t_n)) = 2$ for all $n \ge 1$.
   - For $k \ge 3$: writing $n = k q + j$ with $q = \lfloor n / k \rfloor \ge 0$ and $0 \le j \le k - 1$,
     $$r(\mathrm{BWT}(t_n)) = \begin{cases} n + 1 & \text{if } q = 0 \; (0 \le n \le k - 1), \\ 2(k-1) q + 1 + \min(j, k - 2) & \text{if } q \ge 1 \; (n \ge k). \end{cases}$$
   In particular, for every $k \ge 3$, $r(\mathrm{BWT}(t_n)) = \frac{2(k-1)}{k \log_2 \alpha_k} \log_2 |t_n| + O(1) = \Theta(\log |t_n|)$ (where $\alpha_k \in (1, 2)$ is the unique real root $> 1$ of $x^k = x^{k-1} + \dots + 1$), while the return-word alphabet size $|\mathcal{R}_{t_n}(w_m)|$ remains constant $= k$ at every pre-saturation palindromic prefix $w_m$ with branching width $1$.

**Proof.**
First, for any $m \ge 1$, every occurrence of $0$ in $t_m = \sigma_k(t_{m-1})$ starts a block $\sigma_k(c)$ ($c \in \{0, \dots, k-1\}$), and no letter $c \ge 1$ ever occurs except as the second letter of $\sigma_k(c-1) = 0 c$. Hence:
- Every non-$0$ position in $t_m$ is immediately preceded by $0$ (contributing $L = 0$ in $\mathrm{BWT}(t_m)$).
- The cyclic return words to $0$ in $t_m$ are precisely $\{\sigma_k(c) : c \in \mathrm{alph}(t_{m-1})\}$, where $\sigma_k(k-1) = 0$ and $\sigma_k(c) = 0(c+1)$ ($0 \le c \le k-2$).
- Let $\prec_j$ ($j \in \{0, \dots, k\}$) be the $j$-th cyclic shift of the standard order $0 < 1 < \dots < k-1$:
  $$(k - j) \prec_j (k - j + 1) \prec_j \dots \prec_j (k - 1) \prec_j 0 \prec_j 1 \prec_j \dots \prec_j (k - 1 - j)$$
  (with $\prec_0 = \prec_k$ being the standard order). Comparing complete return words $\sigma_k(c) \cdot 0$ under $\prec_j$ compares their second letters $(c + 1) \bmod k$ under $\prec_j$; therefore $c_1 \prec_{j+1} c_2 \iff (c_1 + 1) \bmod k \prec_j (c_2 + 1) \bmod k$, so the induced return-alphabet order on $D_0(t_m, \prec_j)$ is precisely the restriction of $\prec_{j+1}$ to $\mathrm{alph}(t_{m-1})$!
- Moreover, the last letter of $\sigma_k(c)$ is $(c + 1) \bmod k$, so composing the last-letter map $j$ times sends $c \in \mathrm{alph}(t_{n-j})$ to $(c + j) \bmod k \in \mathrm{alph}(t_n)$.

1. *Base cases ($0 \le n \le k - 1$):* $\mathrm{BWT}(t_0) = 0^1$ is immediate. For $1 \le n \le k - 1$, $\mathrm{alph}(t_{n-1}) = \{0, \dots, n-1\}$ does not contain $k-1$. Thus all non-$0$ rows of $t_n$ sit after the $0$-block and carry $L = 0$, forming the suffix $0^{|t_n| - |t_n|_0} = 0^{2^{n-1}}$. Inside the $0$-block, $\prec_1$ restricts to the unchanged standard order $0 < 1 < \dots < n-1$ on $\mathrm{alph}(t_{n-1})$, while the last-letter map shifts each letter $c \mapsto c + 1$. By L1(2) and induction on $n$, $\mathrm{BWT}(t_n) = \mathrm{shift}_{+1}(\mathrm{BWT}(t_{n-1})) \cdot 0^{2^{n-1}} = n^1 (n-1)^1 \cdots 1^{2^{n-2}} 0^{2^{n-1}}$.
2. *Nested shell ($n \ge k$):* Iteratively peel the non-$0$ rows of $(t_{n-j}, \prec_j)$ for $j = 0, 1, \dots, k - 1$ (since $n - j \ge k - j \ge 1$, every non-$0$ letter of $t_{n-j}$ is preceded by $0$, whose image under the $j$-fold last-letter map $c \mapsto (c + j) \bmod k$ is the single letter $j$!).
   - At step $j = 0$: all non-$0$ letters $\{1, \dots, k-1\}$ lie after $0$ in $\prec_0$, peeling $0^{b_0(n)}$ on the right with $b_0(n) = \sum_{c=1}^{k-1} |t_n|_c = \sum_{c=1}^{k-1} C_{n-c}^{(k)}$.
   - At step $1 \le j \le k - 2$: the non-$0$ letters $\{k-j, \dots, k-1\}$ lie before $0$ in $\prec_j$ and peel $j^{a_j(n)}$ on the left, while $\{1, \dots, k-1-j\}$ lie after $0$ in $\prec_j$ and peel $j^{b_j(n)}$ on the right, with $a_j(n) = \sum_{c=k-j}^{k-1} C_{n-j-c}^{(k)}$ and $b_j(n) = \sum_{c=1}^{k-1-j} C_{n-j-c}^{(k)}$.
   - At step $j = k - 1$: all non-$0$ letters $\{1, \dots, k-1\}$ lie before $0$ in $\prec_{k-1}$, peeling $(k-1)^{a_{k-1}(n)}$ on the left.
   - Positivity: for $1 \le j \le k-1$, the $c = k-j$ summand of $a_j(n)$ is $C_{n-k}^{(k)} \ge 1$; for $0 \le j \le k-2$, the $c = 1$ summand of $b_j(n)$ is $C_{n-j-1}^{(k)} \ge C_1^{(k)} = 1$.
   - After step $j = k - 1$, by L1(4) the remaining center block is the $u$-block of $\mathrm{BWT}(t_n)$ for $u = \sigma_k^{k-1}(0) \cdots \sigma_k(0) 0 = w_k$, representing $D_{w_k}(t_n) = (t_{n-k}, \prec_k)$ with last-letter map $c \mapsto (c + k) \bmod k = c$. Because $\prec_k = \prec_0$ and the last-letter map is the identity, L1(2) identifies this center block letter-for-letter with $\mathrm{BWT}(t_{n-k})$.
3. *Closed-form run count:* The prefix $\prod_{j=1}^{k-1} j^{a_j(n)}$ has $k-1$ runs ending in $k-1$, and the suffix $\prod_{j=k-2}^0 j^{b_j(n)}$ has $k-1$ runs starting with $k-2$.
   - For $k = 2$: $\mathrm{BWT}(t_n) = 1^{a_1(n)} \cdot \mathrm{BWT}(t_{n-2}) \cdot 0^{b_0(n)}$. For $n = 2$, $\mathrm{BWT}(t_0) = 0^1$ merges right giving $r = 2$; for $n \ge 3$, $\mathrm{BWT}(t_{n-2})$ starts with $1$ (merges left) and ends with $0$ (merges right), so $r(\mathrm{BWT}(t_n)) = r(\mathrm{BWT}(t_{n-2})) = 2$.
   - For $k \ge 3$: the left shell ends in $k-1 \ge 2$ and the right shell starts with $k-2 \ge 1$. By (1) and (2), $\mathrm{BWT}(t_m)$ ALWAYS ends with $0 \neq k-2$ for all $m \ge 0$, so the right boundary NEVER merges! At the left boundary, $\mathrm{BWT}(t_m)$ starts with $m$ for $0 \le m \le k-1$ and with $1$ for all $m \ge k$. Thus the left boundary merges (subtracting $1$ run) **if and only if** $n - k = k - 1$, i.e. $n = 2k - 1$!
     - For $q = 1$, $0 \le j \le k - 2$ ($k \le n \le 2k - 2$): $0$ merges, so $r(t_n) = (k-1) + (j+1) + (k-1) = 2(k-1) + 1 + j$.
     - For $q = 1$, $j = k - 1$ ($n = 2k - 1$): $1$ left merge, so $r(t_{2k-1}) = (k-1) + k + (k-1) - 1 = 2(k-1) + 1 + (k-2)$.
     - For $q \ge 2$ ($n \ge 2k$): $0$ merges, so $r(t_n) = r(t_{n-k}) + 2(k-1)$, yielding $2(k-1)q + 1 + \min(j, k-2)$ by induction on $q$. $\square$

---

## Computational evidence and open threads

All proofs above are independently written here and have not yet been independently second-reader checked. Finite verification (`verify_all.py`, recorded verbatim in `verification-output.txt`) passes with zero failures across:
- **L1:** 25,304 exhaustive single-necklace `(T, w)` pairs (binary $n \le 10$, ternary $n \le 6$, $|w| \le n+2$), 10,763 exhaustive composition triples (binary $n \le 8$), and 2,500 random multi-necklace eBWT systems (500 with duplicate necklaces).
- **L2:** 6,000 random single/multi-necklace right-extension cases (675 multi-context unions; 607 where plain lex on $s$ fails; 0 failures of representative-padded order $s v c^*$) and 3,000 strictly truncated prefix-oracle checks (`zero_extra_depth_branch`).
- **L3:** 132,936 exhaustive binary ($n \le 12$) and ternary ($n \le 8$) pairs; all 1,042 ternary clustering words ($n \le 16$, 54,562 derivations) and all 3,154 quaternary clustering words ($n \le 12$, 266,268 derivations); 3,000 multi-necklace eBWT systems.
- **L4:** 15,861 exhaustive sum-of-widths pairs; exact materialised BWT word, shell exponents $a_j, b_j$, and closed-form run count for all $k$-bonacci standard words $k \in \{2, 3, 4, 5, 6\}$ (69 words up to length 5,768), plus $O(n)$ RLE generation of Tribonacci $t_{100}$ ($|t_{100}| \approx 3.32 \times 10^{26}$, $r = 134$).

**Open threads:**
1. Exact characterisation of when $r(\mathrm{BWT}(D_w(T))) = r(\mathrm{BWT}(T)) - b_{\mathrm{fb}}(T)$ is tight vs strictly slack for general non-clustering words.
2. Extension of the nested BWT shell method (L4b) to arbitrary directive sequences of Arnoux–Rauzy / episturmian standard words (determining when the cyclic alphabet permutation returns to $\prec_0$ and predicting the exact run-count increment per return cycle).
3. Necessary and sufficient finite-word condition (analogous to Ferenczi–Zamboni 2025's palindromic bispecial criterion for infinite symmetric IETs) for a factor $w$ of a finite perfectly clustering word $T$ to preserve perfect clustering under $D_w(T)$.
