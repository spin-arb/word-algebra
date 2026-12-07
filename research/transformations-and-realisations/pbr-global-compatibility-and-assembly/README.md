# Higher-Order Compatibility, Constructive Overlap Assembly, and Exact Refutation of `Adj-bin ⊆ Glob`

## Investigation specification (frozen before substantive verification)

- **Programme / investigation:** `transformations-and-realisations--pbr-global-compatibility-and-assembly`
- **Mechanism:** `local-cycles:pbr-vs-adj-bin-global-realisability-and-assembly`
- **Question:** Does pairwise binary realisability ($\text{PBR} = \text{PW-bin}$) or adjacent binary realisability ($\text{Adj-bin}$) imply global realisability ($\text{Glob}$) of local first-return cyclic orders for $k \ge 3$, and what structural obstructions, exact splicing/assembly constructions, or transition-matrix characterisations govern the overlap regime $m_{c-1} + m_c > n_c$?
- **Draws on (exact pins on `origin/master`):**
  - `library/laws/local-cyclic-order-realisability.md@603093ba65b94efc6afcc662e0167718c28ad369` (L2–L5: gap-word bijection, binary marginal count `maj`/`comaj`, exact run-count identity $r_{\mathrm{lo}}$, exact binary (C1)–(C2) criterion)
  - `library/laws/multi-letter-local-cyclic-compatibility.md@603093ba65b94efc6afcc662e0167718c28ad369` (Law 1 Return-Word Descent-Code, Law 2 Master Cyclic-Descent Transition Isomorphism, Law 3 catalysis thresholds, PBR vs PMC vs All-ITBM)
  - `library/laws/multiletter-local-cycle-compatibility.md@603093ba65b94efc6afcc662e0167718c28ad369` (Lemma 0, Theorems 1–7, Conjecture 8 on $\text{PW-bin} \subseteq \text{Glob}$ and $\text{Adj-bin} \subseteq \text{Glob}$)
- **Finite effort budget & stop test:**
  - Seek structural proofs, exact constructive assemblies, or sharp counterexamples for both halves of Conjecture 8 ($\text{Adj-bin} \subseteq \text{Glob}$ and $\text{PW-bin} \subseteq \text{Glob}$).
  - Verify every analytic claim and construction deterministically in `verify_all.py` (target runtime $< 15\text{ s}$); check forward/inverse transport and boundary/delimiting cases; separate proved theorems from computational evidence and unresolved conjectures honestly.
- **Files in this investigation:**
  - `assembly.py`: exact reference implementations of all five constructions and family generators.
  - `verify_all.py` / `results.txt`: deterministic 10-part verification suite (`V1`–`V10`, 5.79 s, 0 failures).
  - `findings.tsv`: structured summary of laws, constructions, and obstructions.
- **Library records produced (declared paths):**
  - `library/laws/pbr-global-compatibility-and-obstructions.md`
  - `library/constructions/overlap-splice-and-compatibility-assembly.md`

---

## Complete Proofs (P1–P7)

Let $A = \{a_1 < \dots < a_k\}$ be a totally ordered alphabet, $\mathbf{n} = (n_1, \dots, n_k) \in \mathbb{Z}_{\ge 1}^k$, $N = \sum_c n_c$, $B_c = [s_c, s_c + n_c)$ with $s_c = \sum_{j < c} n_j$, and $\operatorname{GR}(\mathbf{n})$ the set of block-monotone single $N$-cycles. For a single $m$-cycle $\pi \in \mathrm{Cyc}(m)$, write $\operatorname{Des}(\pi) = \{i \in \{0, \dots, m-2\} : \pi(i) > \pi(i+1)\}$, $\operatorname{maj}(\pi) = \sum_{i \in \operatorname{Des}(\pi)} (i + 1)$, $\operatorname{comaj}(\pi) = \sum_{i \in \operatorname{Des}(\pi)} (m - 1 - i)$, $\operatorname{cdes}(\pi) = |\{i : \pi(i) < i\}|$, and $\operatorname{casc}(\pi) = |\{i : \pi(i) > i\}|$. For a binary-realisable pair $(\pi_a, \pi_b)$ on $(n_a, n_b)$ with unique run count $m_{ab}$ and block-monotone cycle $\Phi_{ab}$, write $E_a(m) \in S_m$ for the standardised exit map from $T_{\mathrm{in}}(m) = [n_a] \setminus \pi_a([0, n_a - m))$ through $S_{aa} = [0, n_a - m)$ to $S_{\mathrm{out}}(m) = [n_a - m, n_a)$, and $E_c(m) \in S_m$ for the standardised exit map from $T_{\mathrm{in}}(m) = [n_c] \setminus \pi_c([m, n_c))$ through $S_{cc} = [m, n_c)$ to $S_{\mathrm{out}}(m) = [0, m)$.

---

### Proof P1: `Adj-bin` Descent-Count Bound and Middle-Catalysis Separation

**Claim.**
1. For every $(\pi_a, \pi_b, \pi_c) \in \text{Adj-bin}(n_a, n_b, n_c)$ with $n_b \ge 2$,
   $$|\operatorname{Des}(\pi_b)| \le \left\lfloor \frac{n_a + n_c}{n_b} \right\rfloor.$$
   In particular: (i) if $n_b > n_a + n_c$, then $\text{Adj-bin}(n_a, n_b, n_c) = \emptyset$; (ii) if $n_a + n_c < 2 n_b$, then $|\operatorname{Des}(\pi_b)| = 1$ (every admissible middle cycle is unimodal); (iii) on $(n, n, n)$, $|\operatorname{Des}(\pi_b)| \le 2$, and $|\operatorname{Des}(\pi_b)| = 2$ forces $\operatorname{maj}(\pi_b) = \operatorname{comaj}(\pi_b) = n$, hence unique binary marginal fibres for $\pi_b$ in both $(n, n)$ pairs.
2. For every $m \ge 3$, if $(\mathrm{rev}_m, \pi_b, \mathrm{fwd}_m) \in \text{Adj-bin}(m, n_b, m)$, then $n_b \ge 2m - 4 > 2m - 5$.

**Proof.**
1. For any $\pi_b \in \mathrm{Cyc}(n_b)$ ($n_b \ge 2$), each $d \in \operatorname{Des}(\pi_b)$ contributes $(d + 1) + (n_b - 1 - d) = n_b$ to $\operatorname{maj}(\pi_b) + \operatorname{comaj}(\pi_b)$, giving the exact identity
   $$\operatorname{maj}(\pi_b) + \operatorname{comaj}(\pi_b) = |\operatorname{Des}(\pi_b)| \cdot n_b.$$
   Since $(\pi_a, \pi_b) \in \operatorname{im}(\mathcal{L}_{(n_a, n_b)})$ and $(\pi_b, \pi_c) \in \operatorname{im}(\mathcal{L}_{(n_b, n_c)})$, binary single-block marginal realisability (L3 of PR #16) forces $\operatorname{maj}(\pi_b) \le n_a$ and $\operatorname{comaj}(\pi_b) \le n_c$. Summing yields $|\operatorname{Des}(\pi_b)| \cdot n_b \le n_a + n_c$, proving the bound. Since a single cycle of length $n_b \ge 2$ cannot be strictly increasing everywhere, $|\operatorname{Des}(\pi_b)| \ge 1$; thus $n_b > n_a + n_c$ forces $\text{Adj-bin} = \emptyset$, $n_a + n_c < 2 n_b$ forces $|\operatorname{Des}(\pi_b)| = 1$, and $n_a = n_b = n_c = n$ with $|\operatorname{Des}(\pi_b)| = 2$ forces equality $\operatorname{maj}(\pi_b) = n$ and $\operatorname{comaj}(\pi_b) = n$, where by L3 the marginal fibre counts are $p_{\le n}(0) = 1$.
2. In $\Phi_{ab}$ realising $(\mathrm{rev}_m, \pi_b)$ on $(m, n_b)$, Lemma 0 on $B_a$ gives $S_{aa} \subseteq \{0\}$, so $m_{ab} \ge m - 1$. Restricting $\mathrm{rev}_m$ to $S_{ab} = [m - m_{ab}, m)$ gives $\mathrm{rev}_{m_{ab}}$, which has $m_{ab} - 1 \ge m - 2$ cyclic descents. By Law 2 (PR #18), $\operatorname{cdes}(\pi_b) \ge \operatorname{cdes}(\mathrm{rev}_m|_{S_{ab}}) \ge m - 2$. Symmetrically, in $\Phi_{bc}$ realising $(\pi_b, \mathrm{fwd}_m)$, $m_{bc} \ge m - 1$ and $\mathrm{fwd}_m|_{S_{cb}} = \mathrm{fwd}_{m_{bc}}$ has $m_{bc} - 1 \ge m - 2$ cyclic ascents, so Law 2 gives $\operatorname{casc}(\pi_b) \ge m - 2$. Since $\pi_b$ is a single cycle of length $n_b \ge m - 1 \ge 2$, it has no fixed points, so $n_b = \operatorname{cdes}(\pi_b) + \operatorname{casc}(\pi_b) \ge 2m - 4 > 2m - 5$. $\square$

---

### Proof P2: Extreme-Rank Run Contraction Lemma

**Claim.** Let $\Phi \in \operatorname{GR}(n_1, \dots, n_k)$ ($k \ge 2$, $n_1 \ge 2$) realise $(\pi_1, \dots, \pi_k)$.
1. If $\Phi(0) = 1$ (equivalently $0 \in S_{1, 1}$ and $\pi_1(0) = 1$), let $x = \Phi^{-1}(0)$ and define $\Phi'$ on $[N - 1]$ by contracting $0$ ($x \mapsto 1$, all other $y \ge 1$ unchanged) and subtracting $1$ from every element. Then $\Phi' \in \operatorname{GR}(n_1 - 1, n_2, \dots, n_k)$, $\pi_r(\Phi') = \pi_r(\Phi)$ for all $r \ge 2$, and $\pi_1(\Phi') = \operatorname{std}(\pi_1|_{B_1 \setminus \{0\}})$.
2. Symmetrically, if $n_k \ge 2$ and $\Phi(N - 1) = N - 2$, contracting $N - 1$ yields $\Phi' \in \operatorname{GR}(n_1, \dots, n_{k-1}, n_k - 1)$ preserving $\pi_1, \dots, \pi_{k-1}$ identically and contracting $\pi_k$ to $\operatorname{std}(\pi_k|_{B_k \setminus \{n_k - 1\}})$.

**Proof.**
Since $\Phi$ is a single $N$-cycle and $N \ge 3$, contracting the single vertex $0$ (replacing $x \to 0 \to 1$ with $x \to 1$) yields a single $(N - 1)$-cycle on $\{1, \dots, N - 1\}$. Because $0$ is the unique global minimum of $[N]$, $x = \Phi^{-1}(0)$ is the smallest element of its block $B_c$ (note $x \neq 0$ since $\Phi(0) = 1$). On every block $B_r$ with $r \neq c$, $\Phi'$ agrees with $\Phi$ on $B_r \setminus \{0\}$ and hence remains strictly increasing. On $B_c$, if $x + 1 \in B_c$, then $\Phi(x + 1)$ cannot equal $0$ (already hit by $x$) and cannot equal $1$ (already hit by $0$, since $\Phi(0) = 1$); hence $\Phi(x + 1) \ge 2 > 1 = \Phi'(x)$, so $\Phi'$ remains strictly increasing on $B_c$ as well. Shifting indices by $-1$ puts $\Phi' \in \operatorname{GR}(n_1 - 1, n_2, \dots, n_k)$. Since $0 \in B_1$, deleting $0$ from the cycle removes no elements of $B_r$ ($r \ge 2$) and preserves their cyclic visit order and relative ranks identically, giving $\pi_r(\Phi') = \pi_r(\Phi)$ for $r \ge 2$, while on $B_1 \setminus \{0\}$ it induces the first-return cycle $\pi_1|_{B_1 \setminus \{0\}}$. Part (2) follows identically by alphabet-reversal conjugation $y \mapsto N - 1 - y$. $\square$

---

### Proof P3: Exact Refutation of `Adj-bin ⊆ Glob` ($N = 18$ Minimal) and Infinite 2-Parameter Family on $(5 + s, 6, 7 + t)$

**Claim.**
1. *(Exact minimality.)* For all ternary Parikh vectors with $N \le 17$ ($\min n_r \ge 1$), $\text{Adj-bin}(\mathbf{n}) \subseteq \text{Glob}(\mathbf{n})$ (verified exhaustively across 4,029 triples with $n_a \le n_c$ in `V1`). At $N = 18$, the unique failing Parikh vectors are $(5, 6, 7)$ and its alphabet-reversal dual $(7, 6, 5)$, each with exactly $2$ failing triples (both of overlap $d = 1$ and both lying in $\text{Adj-bin} \cap \text{PMC} \setminus \text{Glob}$).
2. *(Infinite 2-parameter family.)* For every integers $s, t \ge 0$, define on $(5 + s, 6, 7 + t)$:
   - $\pi_a^{(s)} = (1, 2, \dots, s,\; s+2, s+4, s+1, 0, s+3)$ (cycle $(0, 1, \dots, s, s+2, s+1, s+4, s+3)$),
   - $\pi_b = (1, 5, 3, 0, 2, 4)$ (cycle $(0, 1, 5, 4, 2, 3)$),
   - $\pi_c^{(t)} = (6+t,\; 2, 4, 5, 0, 1, 3,\; 6, 7, \dots, 5+t)$ (cycle $(0, 6+t, 5+t, \dots, 6, 3, 5, 1, 2, 4)$).
   Then for **all** $s, t \ge 0$:
   $$(\pi_a^{(s)}, \pi_b, \pi_c^{(t)}) \in \bigl(\text{Adj-bin}(5+s, 6, 7+t) \cap \text{PMC}(5+s, 6, 7+t)\bigr) \setminus \bigl(\text{Glob}(5+s, 6, 7+t) \cup \text{PW-bin}(5+s, 6, 7+t)\bigr).$$

**Proof of (2).**
- **Membership in `Adj-bin`:** Consider $w_{ab}^{(s)} = a^{2+s} b a^2 b^3 a b^2 \in \{a, b\}^{(5+s, 6)}$ (primitive by unique factor $b^3$).
  - Its $5 + s$ $a$-rotations in lexicographic order are: $a^{2+s}b \cdots < a^{1+s}b \cdots < \dots < a^2 b a^2 \cdots$ (ranks $0, \dots, s$, since $a^2 b a < a^2 b b$), then $a^2 b^3 \cdots$ (rank $s+1$), then $a b a^2 \cdots$ (rank $s+2$), then $a b^2 a \cdots$ (rank $s+3$), then $a b^3 \cdots$ (rank $s+4$). Reading them cyclically along $w_{ab}^{(s)}$ gives $0 \to 1 \to \dots \to s \to s+2 \to s+1 \to s+4 \to s+3 \to 0 = \pi_a^{(s)}$.
  - Its $6$ $b$-rotations in lexicographic order are: $b a^{2+s} b \cdots$ (rank $0$, since $b a^{2+s} b \cdots < b a^2 b^3 \cdots$ for all $s \ge 0$), $b a^2 b^3 \cdots$ (rank $1$), $b a b^2 \cdots$ (rank $2$), $b^2 a^{2+s} \cdots$ (rank $3$), $b^2 a b^2 \cdots$ (rank $4$), $b^3 a b^2 \cdots$ (rank $5$). Reading them cyclically gives $0 \to 1 \to 5 \to 4 \to 2 \to 3 \to 0 = \pi_b$.
  - Next consider $w_{bc}^{(t)} = b^3 c^{2+t} b c^2 b c b c^2 \in \{b, c\}^{(6, 7+t)}$ (primitive by unique factor $b^3$).
  - Its $6$ $b$-rotations in order are $b^3 c^{2+t} \cdots$ (rank $0$), $b^2 c^{2+t} \cdots$ (rank $1$), $b c b c^2 \cdots$ (rank $2$), $b c^2 b^3 \cdots$ (rank $3$), $b c^2 b c \cdots$ (rank $4$), $b c^{2+t} b c^2 \cdots$ (rank $5$, since $b c^{2+t} b c^2 > b c^2 b c$ for $t \ge 1$ and $b c^2 b c^2 > b c^2 b c b$ for $t = 0$). Cyclically: $0 \to 1 \to 5 \to 4 \to 2 \to 3 \to 0 = \pi_b$.
  - Its $7 + t$ $c$-rotations in order are: $c b^3 \cdots$ (rank $0$), $c b c b \cdots$ (rank $1$), $c b c^2 b^3 \cdots$ (rank $2$), $c b c^2 b c \cdots$ (rank $3$), $c^2 b^3 \cdots$ (rank $4$), $c^2 b c b \cdots$ (rank $5$), $c^2 b c^2 \cdots$ (rank $6$), followed by $c^3 b c^2 \cdots < \dots < c^{2+t} b c^2 \cdots$ (ranks $7, \dots, 6+t$). Reading them cyclically along $c^{2+t}$, $c^2$, $c$, $c^2$ gives $0 \to 6+t \to \dots \to 6 \to 3 \to 5 \to 1 \to 2 \to 4 \to 0 = \pi_c^{(t)}$.
  Thus $(\pi_a^{(s)}, \pi_b, \pi_c^{(t)}) \in \text{Adj-bin}(5+s, 6, 7+t)$ with $m_{ab} = 3, m_{bc} = 4$ (overlap $d = 1$) for all $s, t \ge 0$.
- **Membership in `PMC`:**
  - $W_{ab}^{(s, t)} = a^{2+s} b a^2 c^{7+t} b^3 a b^2$ inserts $c^{7+t}$ immediately before the unique maximal rotation $b^3 \cdots$ of $w_{ab}^{(s)}$. Since $b < c$, its $a$-rotations order as $a^{2+s}b \cdots < \dots < a^2 b a^2 \cdots < a^2 c^{7+t} \cdots < a b a^2 \cdots < a b^2 a \cdots < a c^{7+t} \cdots$ (giving cyclic order $\pi_a^{(s)}$), and its $b$-rotations order as $b a^{2+s} b \cdots < b a^2 c^{7+t} \cdots < b a b^2 \cdots < b^2 a^{2+s} \cdots < b^2 a b^2 \cdots < b^3 a b^2 \cdots$ (giving cyclic order $\pi_b$).
  - $W_{bc}^{(s, t)} = a^{5+s} b^3 c^{2+t} b c^2 b c b c^2$ inserts $a^{5+s}$ immediately before the unique minimal rotation $b^3 \cdots$ of $w_{bc}^{(t)}$: every $c$-rotation compares $c a^{5+s} < c b c b < c b c^2 a < c b c^2 b < c^2 a^{5+s} < c^2 b c b < c^2 b c^2 < \dots < c^{2+t} b c^2$, preserving $\pi_c^{(t)}$ identically, and $b$-rotations compare $b^3 c^{2+t} < b^2 c^{2+t} < b c b c^2 < b c^2 a^{5+s} < b c^2 b c < b c^{2+t} b c^2$, preserving $\pi_b$ identically.
  - $W_{ac}^{(s, t)} = a^{2+s} b c^2 b a^2 c^{2+t} b c^2 b a c b^2$ realises $(\pi_a^{(s)}, *, \pi_c^{(t)})$ (unique $a^{2+s} b c^2$, direct lexicographic check of the $5+s$ $a$-rotations $a^{2+s}b < \dots < a^2 b c^2 < a^2 c^{2+t} < a b c^2 < a c b^2 < a c^{2+t}$ giving $\pi_a^{(s)}$, and the $7+t$ $c$-rotations $c b^2 < c b a c < c b a^2 < c b c^2 < c^2 b a c < c^2 b a^2 < c^2 b c^2 < \dots < c^{2+t} b c^2$ giving $\pi_c^{(t)}$).
- **Non-membership in `PW-bin`:** For all $s, t \ge 0$, $\operatorname{Des}(\pi_a^{(s)}) = \{s+1, s+2\}$ gives $r_a = (5+s) - 1 - (s+1) = 3$, and $\operatorname{Des}(\pi_c^{(t)}) = \{0, 3\}$ gives $r_c = 1 + 3 = 4$, so $r_{\mathrm{lo}} = 4$. At $r = 4$, $S_{aa} = [0, s+1)$ maps $0 \to 1 \to \dots \to s \to s+2$, so $T_{ca} = \{0, s+1, s+3, s+4\}$ exits to $S_{ac} = \{s+1, s+2, s+3, s+4\}$ in order $(s+2, s+1, s+3, s+4)$, giving $\operatorname{std}(E_a(4)) = (1, 0, 2, 3)$. Meanwhile $\pi_c^{(t)}|_{[0, 4)} = (6+t, 2, 4, 5)$ has standardisation $(3, 0, 1, 2) \neq (1, 0, 2, 3)$, failing criterion (C2) of L5 (PR #16).
- **Global impossibility for all $s, t \ge 0$:** Suppose for contradiction that the set of counterexamples $\{(s, t) \in \mathbb{Z}_{\ge 0}^2 : (\pi_a^{(s)}, \pi_b, \pi_c^{(t)}) \in \text{Glob}(5+s, 6, 7+t)\}$ is non-empty, and choose a counterexample $(s, t)$ with minimal $s + t$, realised by $\Phi \in \operatorname{GR}(5+s, 6, 7+t)$.
  - *Constraint 1 ($s \ge 1 \implies M_{aa} = 0$, hence $s \le 6$):* If $s \ge 1$ and $M_{aa} \ge 1$, then $0 \in S_{aa}$ with $\Phi(0) = \pi_a^{(s)}(0) = 1$, so by Proof P2 (Extreme-Rank Run Contraction), contracting $0$ yields a global realisation at $(s - 1, t)$, contradicting minimality of $s + t$. Hence $s \ge 1 \implies M_{aa} = 0$, partitioning $B_a = S_{ab} \sqcup S_{ac} = [0, k) \sqcup [k, 5+s)$. Note $\operatorname{casc}(\pi_b) = 3$ and $\operatorname{casc}(\pi_c^{(t)}) = 4$ (constant for all $t \ge 0$). If $s \ge 7$: whenever $k \ge 5$, $\{0, 1, 2, 3, 4\} \subseteq [0, k)$ contains the increasing chain $0 \to 1 \to 2 \to 3 \to 4$, giving $\operatorname{casc}(\pi_a^{(s)}|_{[0, k)}) \ge 4 > 3 = \operatorname{casc}(\pi_b)$ (contradicting Law 2); whenever $k \le 4$, each of $k, k+1, \dots, s$ and $s+1$ maps in one step inside $[k, 5+s)$ to a strictly larger element ($i \mapsto i+1$ for $i < s$, $s \mapsto s+2$, $s+1 \mapsto s+4$), giving $\operatorname{casc}(\pi_a^{(s)}|_{[k, 5+s)}) \ge s - k + 2 \ge 7 - 4 + 2 = 5 > 4 = \operatorname{casc}(\pi_c^{(t)})$ (contradicting Law 2). Therefore $s \le 6$.
  - *Constraint 2 ($t \ge 1 \implies M_{cc} = 0$, hence $t \le 4$):* Symmetrically, if $t \ge 1$ and $M_{cc} \ge 1$, then $N - 1 \in S_{cc}$ with $\Phi(N - 1) = N - 2$ (as $\pi_c^{(t)}(6+t) = 5+t$), so Proof P2 yields a global realisation at $(s, t - 1)$, contradicting minimality. Hence $t \ge 1 \implies M_{cc} = 0$, partitioning $B_c = S_{ca} \sqcup S_{cb} = [0, \ell) \sqcup [\ell, 7+t)$. Note $\operatorname{cdes}(\pi_a^{(s)}) = 3$ (constant for all $s \ge 0$) and $\operatorname{cdes}(\pi_b) = 3$. If $t \ge 5$: whenever $\ell \ge 8$, each of $4, 5, 6, 7 \in [0, \ell)$ maps directly inside $[0, \ell)$ to a strictly smaller element ($4 \mapsto 0, 5 \mapsto 1, 6 \mapsto 3, 7 \mapsto 6$), giving $\operatorname{cdes}(\pi_c^{(t)}|_{[0, \ell)}) \ge 4 > 3 = \operatorname{cdes}(\pi_a^{(s)})$ (contradicting Law 2); whenever $\ell \le 7$, each of $8, 9, \dots, 6+t \in [\ell, 7+t)$ maps to $i - 1 \in [\ell, 7+t)$, giving $\operatorname{cdes}(\pi_c^{(t)}|_{[\ell, 7+t)}) \ge t - 1 \ge 4 > 3 = \operatorname{cdes}(\pi_b)$ (contradicting Law 2). Therefore $t \le 4$.
  - *Finite base-box closure:* The minimal counterexample $(s, t)$ must therefore lie in $\{0, \dots, 6\} \times \{0, \dots, 4\}$ with $M_{aa} = 0$ if $s \ge 1$ and $M_{cc} = 0$ if $t \ge 1$. All 35 constrained search problems are certified empty by exact BWT-$L$ backtracking (`V2`, 220,235 nodes total, 0.98 s). Contradiction. $\square$

---

### Proof P4: Run-Count Bound and Saturation Boundary Theorem for `PW-bin`

**Claim.** Let $(\pi_a, \pi_b, \pi_c) \in \text{PW-bin}(n_a, n_b, n_c)$ with binary run counts $m_{ab}, m_{bc}, m_{ac}$.
1. Always $m_{ac} \le \max(m_{ab}, m_{bc}) \le n_b$.
2. Whenever $m_{ac} = n_b$, $(\pi_a, \pi_b, \pi_c) \in \text{Glob}(n_a, n_b, n_c)$, realised constructively in $O(N)$ time by replacing every `ac` with `abc` in $w_{ac}$ (if $m_{ab} = n_b$) or every `ca` with `cba` in $w_{ac}$ (if $m_{bc} = n_b$).

**Proof.**
1. By L4 (PR #16), $m_{ab} = \max(1, r_L(\pi_a), r_R(\pi_b))$, $m_{bc} = \max(1, r_L(\pi_b), r_R(\pi_c))$, and $m_{ac} = \max(1, r_L(\pi_a), r_R(\pi_c))$. Therefore $m_{ac} \le \max(m_{ab}, m_{bc}) \le \max(\min(n_a, n_b), \min(n_b, n_c)) \le n_b$.
2. If $m_{ac} = n_b$, then $\max(m_{ab}, m_{bc}) = n_b$, so either $m_{ab} = n_b$ or $m_{bc} = n_b$.
   - If $m_{ab} = n_b$, then in $\Phi_{ab}$ we have $S_{bb}^{(ab)} = \emptyset$, so $T_{ab}^{(ab)} = B_b$ and $S_{ab}^{(ab)} = [n_a - n_b, n_a) = S_{ac}^{(ac)}$. By Law 2 on $\Phi_{ab}$, $\pi_b = \operatorname{std}(\pi_b|_{T_{ab}^{(ab)}}) = \operatorname{std}(\pi_a|_{S_{ac}^{(ac)}})$. Applying the uniform `c3`-lift $ac \mapsto abc$ to $w_{ac}$ (Proof P6 with $t = 0$, $r = (1, \dots, 1)$) produces a primitive ternary word $w$ preserving $\pi_a$ and $\pi_c$ whose $n_b$ occurrences of $b$ sit immediately after $S_{ac}^{(ac)}$ in strictly increasing order, hence $\pi_b(w) = \operatorname{std}(\pi_a|_{S_{ac}^{(ac)}}) = \pi_b$.
   - If $m_{bc} = n_b$, alphabet-reversal symmetry gives the uniform `c4`-lift $ca \mapsto cba$ on $w_{ac}$. $\square$

---

### Proof P5: Exit-Identity Bridge Splice Theorem (`c4` and `c3`)

**Claim.** Suppose $(\pi_a, \pi_b) \in \operatorname{im}(\mathcal{L}_{(n_a, n_b)})$ (run count $m_{ab}$, cycle $\Phi_{ab}$) and $(\pi_a, \pi_c) \in \operatorname{im}(\mathcal{L}_{(n_a, n_c)})$ (run count $m_{ac}$, cycle $\Phi_{ac}$) satisfy $m_{ac} \le m_{ab}$ and $E_c(m_{ac}) = \mathrm{id}_{m_{ac}}$ (no hypothesis on $(\pi_b, \pi_c)$). Then $(\pi_a, \pi_b, \pi_c) \in \text{Glob}(n_a, n_b, n_c)$ via an explicit block-monotone $N$-cycle $\Phi$ with $M_{bc} = M_{ca} = 0$ whose induced contraction $\Phi|_{B_a \cup B_b}$ equals $\Phi_{ab}$ identically. Dually, if $(\pi_b, \pi_c)$ and $(\pi_a, \pi_c)$ are binary-realisable with $m_{ac} \le m_{bc}$ and $E_a(m_{ac}) = \mathrm{id}_{m_{ac}}$, then $(\pi_a, \pi_b, \pi_c) \in \text{Glob}(n_a, n_b, n_c)$ with $M_{ba} = M_{ac} = 0$ and $\Phi|_{B_b \cup B_c} = \Phi_{bc}$.

**Proof.**
Write $S_{ac} := [n_a - m_{ac}, n_a) \subseteq S_{ab}^{(ab)} = [n_a - m_{ab}, n_a) \subseteq B_a$, $T_{ac}^{(ac)} = B_c \setminus \pi_c([m_{ac}, n_c)) \subseteq B_c$, and $T_{cb} := \Phi_{ab}(S_{ac}) \subseteq T_{ab}^{(ab)} \subseteq B_b$ (all of size $m_{ac}$). Define $\Phi : [N] \to [N]$ by:
- on $B_a$: $\Phi(x) = \Phi_{ab}(x)$ for $x \in [0, n_a - m_{ac})$, and $\Phi|_{S_{ac}} : S_{ac} \to T_{ac}^{(ac)}$ is the unique strictly increasing bijection;
- on $B_b$: $\Phi|_{B_b} = \Phi_{ab}|_{B_b}$;
- on $B_c$: $\Phi|_{[0, m_{ac})} : [0, m_{ac}) \to T_{cb}$ is the unique strictly increasing bijection, and $\Phi(z) = \pi_c(z)$ (shifted to $B_c$) for $z \in [m_{ac}, n_c)$.

Verify the four conditions:
1. *Bijectivity:* Images into $B_a$ are $T_{aa}^{(ab)} \sqcup T_{ba}^{(ab)} = B_a$; into $B_b$ are $T_{bb}^{(ab)} \sqcup \Phi_{ab}([n_a - m_{ab}, n_a - m_{ac})) \sqcup \Phi_{ab}(S_{ac}) = T_{bb}^{(ab)} \sqcup T_{ab}^{(ab)} = B_b$; into $B_c$ are $T_{cc}^{(ac)} \sqcup T_{ac}^{(ac)} = B_c$.
2. *Block-monotonicity:* On $B_a$, $[0, n_a - m_{ab}) \to B_a$, $[n_a - m_{ab}, n_a - m_{ac}) \to B_b$, and $S_{ac} \to B_c$ are each strictly increasing with $B_a < B_b < B_c$; on $B_b$, $\Phi$ equals $\Phi_{ab}$; on $B_c$, $[0, m_{ac}) \to B_b$ and $[m_{ac}, n_c) \to B_c$ are strictly increasing with $B_b < B_c$ (since $\pi_c$ is strictly increasing on $S_{cc}^{(ac)}$).
3. *Contraction of $B_c$ and single-cyclicity:* Each $x \in S_{ac}$ of rank $r \in [m_{ac}]$ maps to the $r$-th element of $T_{ac}^{(ac)}$, walks through $S_{cc}^{(ac)}$ under $\pi_c$ to exit $[0, m_{ac})$ at $E_c(m_{ac})(r) = r$ (since $E_c(m_{ac}) = \mathrm{id}_{m_{ac}}$), and then maps to the $r$-th element of $T_{cb} = \Phi_{ab}(S_{ac})$, which is $\Phi_{ab}(x)$ because $\Phi_{ab}$ is strictly increasing on $S_{ac}$. Hence the induced first-return map $\Phi|_{B_a \cup B_b}$ is literally $\Phi_{ab}$. Since $\Phi_{ab}$ is a single $(n_a + n_b)$-cycle and every $z \in B_c$ reaches $[0, m_{ac})$ under $\pi_c$ (as $\Phi_{ac}$ is a single cycle), $\Phi$ is a single $N$-cycle inducing $\pi_a$ on $B_a$ and $\pi_b$ on $B_b$.
4. *Induced cycle on $B_c$:* On $S_{cc}^{(ac)} = [m_{ac}, n_c)$, $\Phi$ equals $\pi_c$. For $z = r \in [0, m_{ac})$, $\Phi(r) = \Phi_{ab}(x_r)$ where $x_r = n_a - m_{ac} + r$ is the $r$-th element of $S_{ac}$. Following $\Phi|_{B_a \cup B_b} = \Phi_{ab}$ from $\Phi_{ab}(x_r)$ until the next visit to $S_{ac}$ lands on the first return of $x_r$ to $S_{ac}$ under $\Phi_{ab}$, i.e., under $\pi_a$; thus the induced map $[0, m_{ac}) \to T_{ac}^{(ac)}$ has standardisation $\operatorname{std}(\pi_a|_{S_{ac}})$. In $\Phi_{ac}$, the first return on $S_{ac}$ factors as $S_{ac} \xrightarrow{\mathrm{inc}} T_{ac}^{(ac)} \xrightarrow{E_c} [0, m_{ac}) \xrightarrow{\mathrm{inc}} T_{ca}^{(ac)} \xrightarrow{E_a} S_{ac}$, giving $\operatorname{std}(\pi_a|_{S_{ac}}) = E_a(m_{ac}) \circ E_c(m_{ac}) = E_a(m_{ac}) = \operatorname{std}(\pi_c|_{[0, m_{ac})} : [0, m_{ac}) \to T_{ac}^{(ac)})$ (using $E_c = \mathrm{id}$ and binary realisability of $(\pi_a, \pi_c)$). Hence $\Phi$ induces $\pi_c$ identically on $B_c$.

The dual `c3` statement follows by alphabet-reversal conjugation. $\square$

---

### Proof P6: Monotone Middle-Letter Insertion Lift (`c3`-Lift / `c4`-Lift) and All-Ones Contraction

**Claim.** Let $w_{ac} \in \mathcal{N}_{\mathrm{prim}}(n_a, n_c)$ realise $(\pi_a, \pi_c)$ with run count $m = m_{ac}$ and cycle $\Phi_{ac}$. For any $t \in \{0, \dots, n_c - m\}$ and any two weakly decreasing sequences of positive integers $r_0 \ge \dots \ge r_{m-1} \ge 1$ and $s_0 \ge \dots \ge s_{t-1} \ge 1$ with $\sum r_i + \sum s_j = n_b$, form $w \in \{a, b, c\}^{(n_a, n_b, n_c)}$ by inserting $b^{r_i}$ immediately after the $a$ of rank $n_a - m + i$ ($0 \le i < m$, i.e., inside `ac`) and $b^{s_j}$ immediately after the $c$ of rank $m + j$ ($0 \le j < t$, i.e., inside `cc`). Then:
1. $w$ is primitive, satisfies $w|_{\{a, c\}} = w_{ac}$ and $M_{ba} = M_{ac} = 0$, and preserves $\pi_a(w) = \pi_a$ and $\pi_c(w) = \pi_c$ identically.
2. Letting $Z_t := T_{ac}^{(ac)} \sqcup \pi_c([m, m+t)) = B_c \setminus \pi_c([m+t, n_c))$ and assigning run length $\ell(z) = r_i$ on the $i$-th element of $T_{ac}^{(ac)}$ and $\ell(\pi_c(m+j)) = s_j$, the $n_b$ $b$-rotations of $w$ are bijectively indexed by $\{(k, z) : z \in Z_t,\; 1 \le k \le \ell(z)\}$ sorted lexicographically by $(-k, z)$, and $\pi_b(w)$ sends $(k, z) \mapsto (k - 1, z)$ for $k \ge 2$ and $(1, z) \mapsto (\ell(\tilde{\pi}_c(z)), \tilde{\pi}_c(z))$ where $\tilde{\pi}_c = \pi_c|_{Z_t}$.
3. *(All-Ones Subinterval Contraction Corollary.)* When $m_{ac} \le n_b \le n_c$ and $\pi_b = \operatorname{std}(\pi_c|_{B_c \setminus \pi_c([n_b, n_c))})$, taking $t = n_b - m_{ac}$ and $r = (1, \dots, 1), s = (1, \dots, 1)$ gives an $O(N)$ global realisation of $(\pi_a, \pi_b, \pi_c)$ (and dually for `c4`-lift when $m_{ac} \le n_b \le n_a$).

**Proof.**
1. Compare any two rotations $R(u), R(v)$ of $w$ starting at two occurrences of the same letter ($a$ or $c$) whose rotations in $w_{ac}$ satisfy $R'(u) < R'(v)$ (i.e., $u < v$ in $B_a$ or in $B_c$). Trace both forward step by step along $\Phi_{ac}$, comparing their expanded words in $w$ between consecutive $\{a, c\}$-positions. At any step $(u_q, v_q)$ with $u_q < v_q$ in the same block:
   - In $B_a$: if $u_q \in S_{aa}$ and $v_q \in S_{ac}$, then $R(u_q)$ continues with $a$ while $R(v_q)$ continues with $b > a$, so $R(u_q) < R(v_q)$. If both lie in $S_{aa}$, both emit $a$ and advance to $\Phi_{ac}(u_q) < \Phi_{ac}(v_q)$ in $B_a$. If both lie in $S_{ac}$, then $u_q < v_q \implies r(u_q) \ge r(v_q)$; since $b < c$, $b^{r(u_q)} c < b^{r(v_q)} c$ strictly if $r(u_q) > r(v_q)$, and if $r(u_q) = r(v_q)$ both match through $b^r$ and advance to $\Phi_{ac}(u_q) < \Phi_{ac}(v_q)$ in $B_c$.
   - In $B_c$: the three intervals $S_{ca} < [m, m+t) < [m+t, n_c)$ continue with $a < b < c$ respectively, so elements from distinct subintervals are already strictly ordered. Within $S_{ca}$ or $[m+t, n_c)$, both emit the same next letter ($a$ or $c$) and advance to $\Phi_{ac}(u_q) < \Phi_{ac}(v_q)$ in the same block. Within $[m, m+t)$, $u_q < v_q \implies s(u_q) \ge s(v_q)$, so either $s(u_q) > s(v_q)$ gives $b^{s(u_q)} c < b^{s(v_q)} c$, or equality advances to $\Phi_{ac}(u_q) < \Phi_{ac}(v_q)$ in $B_c$.
   Because $w_{ac}$ is primitive, $R'(u) \neq R'(v)$, so the two traces must eventually separate (at either a block split or a strict inequality in $r$ or $s$), and at the first separation $R(u) < R(v)$ holds. Hence no two $\{a, c\}$-rotations of $w$ are equal (so $w$ is primitive, as every period would force repeated $a$-rotations), and the lexicographic orders of $a$-rotations and $c$-rotations are preserved identically, yielding $\pi_a(w) = \pi_a$ and $\pi_c(w) = \pi_c$. By construction, every `ac` receives $b^+$ and no `b` precedes `a`, so $M_{ba} = M_{ac} = 0$ and erasing $b$ recovers $w_{ac}$.
2. Every $b$ in $w$ belongs to a maximal $b$-run of length $\ell(z)$ immediately preceding a unique $z \in Z_t$, so its rotation has the form $b^k R(z)$ ($1 \le k \le \ell(z)$). Because $b < c$ and every $R(z)$ begins with $c$, $b^{k_1} R(z_1) < b^{k_2} R(z_2) \iff (-k_1, z_1) <_{\mathrm{lex}} (-k_2, z_2)$ (using part (1) that $R(z_1) < R(z_2) \iff z_1 < z_2$). Stepping along $w$ decrements $k$ within a run, and from $(1, z)$ steps into $R(z)$ and follows $w$ until the next $b$-run, which precedes $\tilde{\pi}_c(z) \in Z_t$ at $k = \ell(\tilde{\pi}_c(z))$.
3. Setting $t = n_b - m_{ac}$ and $\ell(z) \equiv 1$ identifies the $b$-rotations order-isomorphically with $Z_t = B_c \setminus \pi_c([n_b, n_c))$ with first-return map $\tilde{\pi}_c = \pi_c|_{Z_t}$. $\square$

---

### Proof P7: Universal Diagonal Prefix-Code Morphism ($k \ge 3$)

**Claim.** For every $k \ge 3$ and every $\pi \in \mathrm{Cyc}(n)$ such that $(\pi, \pi) \in \operatorname{im}(\mathcal{L}_{(n, n)})$ (equivalently $(\pi, \dots, \pi) \in \text{PW-bin}(n, \dots, n)$), the diagonal tuple $(\pi, \dots, \pi)$ lies in $\text{Glob}(n, \dots, n)$. Explicitly, letting $w_{ab} \in \mathcal{N}_{\mathrm{prim}}(n, n)$ realise $(\pi, \pi)$ and defining the morphism $\mu : \{a, b\}^* \to \{a_1, \dots, a_k\}^*$ by $\mu(a) = a_1$ and $\mu(b) = a_2 a_3 \cdots a_k$, the circular word $W = \mu(w_{ab})$ is primitive and realises $(\pi, \dots, \pi)$. For $k = 3$ and $n \ge 2$, the six prefix-code morphisms $(a \mapsto a, b \mapsto bc)$, $(a \mapsto a, b \mapsto cb)$, $(a \mapsto ab, b \mapsto c)$, $(a \mapsto ac, b \mapsto b)$, $(a \mapsto b, b \mapsto ca)$, $(a \mapsto ba, b \mapsto c)$ yield six distinct ternary realisations.

**Proof.**
Since $\mu(a) = a_1 < a_2 a_3 \cdots a_k = \mu(b)$ is a prefix code that is strictly order-preserving on $\{a, b\}^\omega$, comparing any two infinite periodic words $\mu(R_1)$ and $\mu(R_2)$ starting at $a_1$ or $a_2$ gives $\mu(R_1) < \mu(R_2) \iff R_1 < R_2$. Because $w_{ab}$ is primitive, all $a_1$-rotations (and all $a_2$-rotations) of $W$ are distinct, so $W$ is primitive and $\pi_1(W) = \pi_a(w_{ab}) = \pi$ and $\pi_2(W) = \pi_b(w_{ab}) = \pi$. For each $j \in \{3, \dots, k\}$, every occurrence of $a_j$ in $W$ occurs exclusively at offset $j - 2$ inside $\mu(b) = a_2 \cdots a_k$. Hence the $a_j$-rotations of $W$ are obtained from the $a_2$-rotations by stripping the common prefix $a_2 \cdots a_{j-1}$ of length $j - 2$, which preserves their lexicographic order identically; thus $\pi_j(W) = \pi_2(W) = \pi$ for every $j \in \{2, \dots, k\}$. For $k = 3$ and $n \ge 2$, the six morphisms have distinct block-transition supports (each pairs one letter exclusively with one of the other two in a fixed direction, placing $M_{ij} = n$ in six distinct off-diagonal positions), so their necklaces are pairwise non-conjugate. $\square$

---

## Summary of Verification Results (`verify_all.py` / `results.txt`)

- **V1:** Exhaustive check of all 4,029 ternary `Adj-bin` triples with $N \le 17$ ($\min \ge 1, n_a \le n_c$): 0 failures. At $N = 18$, `(5, 6, 7)` (and its reversal `(7, 6, 5)`) is the unique failing vector, with 2 triples (both `Adj-bin ∩ PMC \ Glob`, non-PBR, $d = 1$).
- **V2:** Infinite 2-parameter family on $(5+s, 6, 7+t)$ verified for $0 \le s, t \le 6$ (binary + PMC witnesses + (C2) non-PBR), Law 2 cutoffs verified ($s \ge 7, t \ge 5$), 35-case minimal base box certified empty (220,235 nodes, 0.98 s).
- **V3:** Unimodal ($|\operatorname{Des}(\pi_b)| = 1$) `Adj-bin ∩ PMC \ Glob` counterexample at `(8, 5, 8)` ($N = 21$, $d = 4$, 6,863 nodes).
- **V4:** `Adj-bin` descent-count bound verified on 937 middle cycles; middle-catalysis separation verified for $m = 3..8$.
- **V5:** Extreme-Rank Run Contraction verified on 536 min-rank and 536 max-rank ternary necklaces.
- **V6:** Exit-Identity Bridge Splice verified on 152 `c4` triples (95 non-PBR) and 165 `c3` triples (102 non-PBR), 100% exact contraction inverse.
- **V7:** Monotone `c3`-Lift / `c4`-Lift, erasure inverse, and closed-form $\pi_b$ formula verified on 125 lifts.
- **V8:** Universal diagonal morphisms verified across 117 $(n, k)$ instances ($n = 2..7, k = 3..5$) and 6 distinct ternary lifts per diagonal cycle.
- **V9:** Exhaustive ternary `PW-bin` check across all 8,040 triples with $N \le 21$ ($\min \ge 3, n_a \le n_c$): 0 failures; 99.7% (8,017/8,040) realised by $O(N)$ closed-form constructions (Chain Splice 2,962; overlap Saturation 1,372 + Exit-Identity Bridge 4,469 + All-Ones Contraction 4,669 = 5,055/5,078), and 23/23 remaining realised by Monotone `c3`/`c4` Lift.
- **V10:** 149 quaternary `PW-bin` overlap tuples up to `(6, 6, 6, 6)` and `(5, 6, 7, 6)` verified (0 failures); delimiting boundary of Monotone `c3`/`c4`-Lift verified at `(8, 10, 9)` and `(9, 12, 9)` (`c3 = c4 = c1 = tridiag = False`, `c2 = True`).
- Additional exploratory checks recorded during investigation (not needed to re-run in `verify_all.py`): 0 `PW-bin` failures across >4,000 targeted high-overlap ternary triples up to $N = 30$ including `(9, 10, 11)`, `(10, 8, 10)`, `(11, 6, 11)`, `(12, 6, 12)`; 100% 2-off-diagonal-zero sparse coverage across all 338 overlap triples in `(8, 10, 9)`, `(8, 11, 9)`, `(9, 11, 9)`, `(9, 12, 9)`.
