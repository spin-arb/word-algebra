+++
id = "law.episturmian-critical-cuts-and-copy-obstructions"
kind = "law"
notation = "A finite alphabet, k = |alph(r)|; r primitive of length n >= 2, W = r^Z, Crit(W) subset of Z/nZ the critical residues (central local period rho(W, i) = n); left/right episturmian morphisms mu_x(x) = x, mu_x(y) = xy and tau_x(x) = x, tau_x(y) = yx (y != x); sigma_delta(z) = mu_{x_1} o ... o mu_{x_m}(z) for directive word delta = x_1 ... x_m and letter seed z; s(i) the start position in mu_x(v) of the block mu_x(v[i]); Thue-Morse morphism mu(0) = 01, mu(1) = 10, t = lim mu^m(0), T the left shift; s-factorisation (overlapping copies) and forced phrases as in law.copy-and-factor-complexity; maximal run (l, r, p) with least period p and (r - l)/p >= 2."
standing = "independently-proved (Theorem 1, Reflection Pairing Lemma, Corollaries 1A and 1B, Fact TM1, Scaling Lemma, Theorem 2, Proposition 3, Proposition 4, arguments below; independently second-read 2026-12-10, with the Construction 3 seed correction documented below); computational-evidence (checks K1-K5 in research/factorisation-and-periodicity/episturmian-critical-copy-obstructions/check.out, 0 failures, 3/3 mutants caught). Novelty is not claimed for classical facts (Thue-Morse overlap-freeness, Thue's ternary square-free word, and the Crochemore factorisation of the unshifted Thue-Morse word); no literature search was made for the mu_x critical-cut lifting law or Thue-Morse shift desynchronisation."
statement = "Theorem 1 (mu_x critical-cut lifting law): for every primitive word v of length >= 2 and every letter x, mu_x(v) is primitive and Crit(mu_x(v)^Z) = {s(i) : i in Crit(v^Z), v[i-1] != x} disjoint-union {s(i)+1 : i in Crit(v^Z), v[i] != x}; hence |Crit(mu_x(v)^Z)| = |Crit(v^Z)| + #{i in Crit(v^Z) : x not in {v[i-1], v[i]}}. Corollary 1A (settling Observation O5 of synthesis-98ca0d): every standard episturmian word sigma_delta(z) over k >= 2 distinct letters satisfies |Crit(sigma_delta(z)^Z)| >= 2^{k-1}, attained for every k >= 2 by the length-2^{k-1} ruler word; for k = 2 this recovers |Crit| = 2, and for every k >= 3 we have 2^{k-1} > k. Corollary 1B: the directed straddling-bigram multiset of Crit(sigma_delta(z)^Z) is computed in O(|delta|*k) integer additions without materialising sigma_delta(z); on the m-th Tribonacci standard word T_m, |Crit(T_m^Z)| = 2 F_{m+1} with bigrams (0|1, 1|0, 0|2, 2|0) occurring (F_m, F_m, F_{m-1}, F_{m-1}) times, so both sparsity and single-bigram phase uniqueness fail exponentially. Theorem 2 (Thue-Morse permanent shift desynchronisation): the s-factorisation of t has phrase ends {5*2^m, 13*2^{m-1}} (m >= 1) from position 10 onward, whereas for every shift k >= 1 the s-factorisation of T^k t synchronises by 3*2^M (M >= 2 least with 2^{M-1} >= k - 1) onto {3*2^m, 2^{m+2}}, which has odd parts {1, 3} disjoint from {5, 13}; hence no shift T^k t (k >= 1) ever synchronises with t, refuting any generalisation of #159's shift-synchronisation theorem to overlap-free binary words. Construction 3 and Proposition 4 give an exact maximal-run anchor construction that locates a long earlier copy across permanently disjoint s-phrase parses (worked on t[0..32)#t[1..32) and pre-sync Tribonacci), together with four exact off-family obstructions: smallest non-Christoffel binary bigram collision at n = 6 (001011, 001101), k >= 3 episturmian exponential critical-cut explosion, Thue-Morse permanent s-phrase desynchronisation, and total zero-run collapse on Thue's ternary square-free word."
hypotheses = ["Theorem 1: v primitive with |v| >= 2 over any finite alphabet A, x in A (base |v| = 1, x != v gives Crit((xv)^Z) = {0, 1})", "Corollaries 1A-1B: standard episturmian word sigma_delta(z) with k = |alph(sigma_delta(z))| >= 2 (hence delta contains at least one letter != z)", "Theorem 2: binary Thue-Morse word t = lim mu^m(0) under mu(0) = 01, mu(1) = 10, s-factorisation with overlapping copies", "Proposition 3 (run-boundary anchor recovery): the shared factor u contains a maximal run R strictly inside u (or a right-broken run whose right break lies inside u); on square-free words, no such run exists (Proposition 4)"]
sources = [
  "Synthesis #158: library/derivations/2026-12-08-explore--synthesis-98ca0d.md (T1-T3, C4, and open Observation O5 on standard episturmian critical residues)",
  "Law #159 / #154: library/laws/sturmian-copy-factorisations.md (Theorems 1-3, 8, 10 on Fibonacci shift s-phrase synchronisation)",
  "Law #149: library/laws/binary-interior-tight-critical-gaps.md (Lemma L: at least one critical residue per letter of a primitive root)",
  "Law: library/laws/episturmian-bwt-run-count.md (standard episturmian directive convention sigma_delta(z) = mu_{x_1} o ... o mu_{x_m}(z))",
  "Law: library/laws/copy-and-factor-complexity.md (s-factorisation, forced phrases, periodicity charge T5)",
  "Investigation evidence: research/factorisation-and-periodicity/episturmian-critical-copy-obstructions/ (LOG.md, check.py, check.out, findings.tsv)"
]
dependencies = ["library/derivations/2026-12-08-explore--synthesis-98ca0d.md", "library/laws/sturmian-copy-factorisations.md", "library/laws/binary-interior-tight-critical-gaps.md", "library/laws/episturmian-bwt-run-count.md", "library/laws/copy-and-factor-complexity.md"]
evidence = ["research/factorisation-and-periodicity/episturmian-critical-copy-obstructions/LOG.md", "research/factorisation-and-periodicity/episturmian-critical-copy-obstructions/check.py", "research/factorisation-and-periodicity/episturmian-critical-copy-obstructions/check.out", "research/factorisation-and-periodicity/episturmian-critical-copy-obstructions/findings.tsv"]
+++

# Episturmian critical cuts, Thue-Morse shift desynchronisation, and off-family copy-location obstructions

Two recent results show how rigid binary words support copy alignment across misaligned parses:

- [Synthesis 98ca0d](../derivations/2026-12-08-explore--synthesis-98ca0d.md) (#158) proved that a binary Christoffel periodic word has exactly two critical residues, straddling opposite bigrams `1|0` and `0|1`, and observed without proof (**O5**) that standard episturmian roots over 3 or 4 letters never attain the bound of one critical residue per letter.
- [sturmian-copy-factorisations](sturmian-copy-factorisations.md) (#154, #159) proved that every shift $T^k f$ of the Fibonacci word synchronises onto $f$'s exact s-phrase boundaries $B(m) = F_m - 2$ after a finite transient ending at $F_{M+1} - 2 - k$.

This record establishes exact laws governing what survives and what breaks off those two binary families:

1. **Universal $\mu_x$ critical-cut lifting (Theorem 1)** determines the exact set of critical cuts of $\mu_x(v)^{\mathbb{Z}}$ from those of $v^{\mathbb{Z}}$ for *every* primitive word $v$. It settles #158 O5 with the sharp exponential lower bound $|\mathrm{Crit}(\sigma_\delta(z)^{\mathbb{Z}})| \ge 2^{k-1}$ (**Corollary 1A**), yields an $O(|\delta| k)$ closed-form counter for critical-cut bigrams, and proves that Tribonacci standard words have $2 F_{m+1}$ critical residues (**Corollary 1B**), causing exponential same-bigram phase collisions.
2. **Thue-Morse permanent shift desynchronisation (Theorem 2)** proves that the s-factorisation of $\mathbf{t}$ has asymptotic boundaries $\{5 \cdot 2^m, 13 \cdot 2^{m-1}\}$, whereas *every* shift $T^k \mathbf{t}$ ($k \ge 1$) synchronises onto the permanently disjoint chain $\{3 \cdot 2^m, 2^{m+2}\}$. Thus #159's shift-synchronisation property fails already at $k = 1$ on the simplest binary overlap-free word.
3. **Maximal-run anchor recovery and four-regime failure classification (Construction 3, Proposition 4)** give an exact run-boundary copy-location construction with small worked examples on Thue-Morse and pre-synchronisation Tribonacci where whole s-phrase matching fails, and classify all four off-family failure boundaries down to total collapse on Thue's ternary square-free word.

All proofs below are self-contained. "Checked" refers to `check.py` / `check.out` (0 failures across K1-K5, 3/3 mutants caught); finite checks are computational evidence only and do not substitute for proof.

---

## 1. Universal lifting of critical cuts under $\mu_x$ (independently-proved; checked K1-K2)

Let $A$ be a finite alphabet. For $x \in A$, define the left and right episturmian morphisms $\mu_x, \tau_x : A^* \to A^*$ by
$$\mu_x(x) = x, \quad \mu_x(y) = x y \;\; (y \neq x); \qquad \tau_x(x) = x, \quad \tau_x(y) = y x \;\; (y \neq x).$$
For every $u \in A^*$, an immediate induction on $|u|$ gives the **intertwining identity**

$$\mu_x(u)\, x = x\, \tau_x(u).$$

Both $\mu_x$ and $\tau_x$ are injective on $A^*$: in any word $Y \in \mu_x(A^*)$ each letter $y \neq x$ pairs uniquely with the $x$ immediately preceding it, and every remaining $x$ is a 1-letter block; symmetrically, in $\tau_x(A^*)$ each $y \neq x$ pairs uniquely with the $x$ immediately following it.

**Lemma 1 (Primitivity preservation).** *If $v \in A^+$ is primitive and $|v| \ge 2$, then $w = \mu_x(v)$ is primitive.*

*Proof.* Since $v$ is primitive and $|v| \ge 2$, $v$ contains a letter $y \neq x$, so $|w| \ge 2$. Suppose $w = u^e$ with $e \ge 2$ and $u \in A^+$. Because $\mu_x(a)$ begins with $x$ for every $a \in A$, $w$ begins with $x$, hence $u$ begins with $x$. Consequently, at every boundary between consecutive copies of $u$ in $u^e$, the next copy begins with $x$, so the last letter of $u$ cannot be the leading $x$ of a 2-letter $\mu_x$-block $x y$ ($y \neq x$). Every $y \neq x$ in $u$ is preceded by $x$ inside $u$, so $u \in \mu_x(A^+)$, say $u = \mu_x(u')$. By injectivity of $\mu_x$, $v = (u')^e$, contradicting primitivity of $v$. ∎

Now let $v$ be primitive of length $m \ge 2$, $V = v^{\mathbb{Z}}$, $w = \mu_x(v)$ of length $n = 2m - |v|_x$, and $W = w^{\mathbb{Z}}$. Define block start positions $s : \mathbb{Z} \to \mathbb{Z}$ by $s(0) = 0$ and $s(j+1) - s(j) = |\mu_x(V[j])| \in \{1, 2\}$, so $s(j + m) = s(j) + n$. Each position $j$ of $V$ yields a **block-boundary cut** $s(j)$ in $W$ (straddling $V[j-1] \mid x$) and, when $V[j] \neq x$, an **internal cut** $s(j) + 1$ (straddling $x \mid V[j]$). By the intertwining identity, the $\tau_x$-blocks of $V$ tile $W$ shifted by $+1$: for every $j \in \mathbb{Z}$, the $\tau_x$-block of $V[j]$ is $W[s(j)+1, s(j+1)+1)$.

**Theorem 1 ($\mu_x$ critical-cut lifting law).** *For every primitive word $v \in A^+$ with $|v| \ge 2$ and every $x \in A$, the critical residues of $W = \mu_x(v)^{\mathbb{Z}}$ (modulo $n = |\mu_x(v)|$) are exactly*

$$\mathrm{Crit}(W) \;=\; \{\, s(i) \bmod n : i \in \mathrm{Crit}(V),\; V[i-1] \neq x \,\} \;\sqcup\; \{\, (s(i) + 1) \bmod n : i \in \mathrm{Crit}(V),\; V[i] \neq x \,\}.$$

*In particular, since $V[i-1] \neq V[i]$ at every $i \in \mathrm{Crit}(V)$ (otherwise $\rho(V, i) = 1 < m$), each critical cut $i$ of $V$ lifts to one critical cut of $W$ if $x \in \{V[i-1], V[i]\}$ and splits into two critical cuts of $W$ if $x \notin \{V[i-1], V[i]\}$, giving*

$$|\mathrm{Crit}(\mu_x(v)^{\mathbb{Z}})| \;=\; |\mathrm{Crit}(v^{\mathbb{Z}})| + \#\{\, i \in \mathrm{Crit}(v^{\mathbb{Z}}) : x \notin \{V[i-1], V[i]\} \,\}.$$

*Proof.* Every cut of $W$ is either $s(i)$ or (when $V[i] \neq x$) $s(i) + 1$ for a unique $i \in \mathbb{Z}/m\mathbb{Z}$.

1. *Non-critical cuts of $V$ never lift to critical cuts of $W$.* First, if $V[i-1] = x$, then $W[s(i)-1] = x = W[s(i)]$, so $\rho(W, s(i)) = 1 < n$ and $s(i)$ is non-critical. Second, if $i \notin \mathrm{Crit}(V)$, then $V$ has a square $U U$ centred at cut $i$ of half-length $1 \le p < m$. Then $\mu_x(U) \mu_x(U)$ is a square centred at $s(i)$ in $W$ of half-length $P = |\mu_x(U)|$. Since $1 \le p < m$, we have $1 \le P < |\mu_x(v)| = n$ (if $P \ge n$ then $p \ge m$ since $V$ is $m$-periodic). Thus $s(i)$ is non-critical. Moreover, because every $\mu_x$-block starts with $x$, we have $W[s(i) + P] = x$ and $\mu_x(U)$ starts with $x$; by the intertwining identity, $\mu_x(U)\mu_x(U) x = x\,\tau_x(U)\tau_x(U)$, so $\tau_x(U)\tau_x(U)$ is a square of the same half-length $P < n$ centred at $s(i) + 1$. Thus $s(i) + 1$ is also non-critical.

2. *Critical cuts of $V$ lift as stated.* Suppose $s(i)$ with $V[i-1] \neq x$ is non-critical in $W$, carrying a square $Y Y$ of half-length $1 \le P < n$. Then $Y$ begins with $W[s(i)] = x$ and ends with $W[s(i) - 1] = V[i-1] \neq x$. In $W = \mu_x(V)$, every occurrence of $x$ is the start of a $\mu_x$-block (no 2-letter block ends in $x$) and every occurrence of a letter $\neq x$ is the end of a 2-letter $\mu_x$-block. Hence both the left occurrence $W[s(i)-P, s(i))$ and the right occurrence $W[s(i), s(i)+P)$ of $Y$ start and end on $\mu_x$-block boundaries, so $Y = \mu_x(U_L) = \mu_x(U_R)$ where $U_L$ ends at cut $i$ and $U_R$ begins at cut $i$ in $V$. Injectivity of $\mu_x$ gives $U_L = U_R$, yielding a square in $V$ centred at $i$ of half-length $p = |U_L|$. Since $1 \le P < n$, we must have $1 \le p < m$ (if $p \ge m$ then $U_L$ contains a full period $v$, forcing $P = |\mu_x(U_L)| \ge |\mu_x(v)| = n$). Thus $i \notin \mathrm{Crit}(V)$.

   Symmetrically, suppose $s(i) + 1$ with $V[i] \neq x$ is non-critical in $W$, carrying a square $Z Z$ of half-length $1 \le P < n$. Then $Z$ begins with $W[s(i)+1] = V[i] \neq x$ and ends with $W[s(i)] = x$. Under the shifted $\tau_x$-tiling of $W$, cut $s(i) + 1$ is a $\tau_x$-block boundary, every letter $\neq x$ is the start of a 2-letter $\tau_x$-block $y x$, and every $x$ is the end of a $\tau_x$-block (`x` or `y x`). Hence both occurrences of $Z$ start and end on $\tau_x$-block boundaries, giving $Z = \tau_x(U_L) = \tau_x(U_R)$ with $U_L$ ending at $i$ and $U_R$ beginning at $i$ in $V$. Injectivity of $\tau_x$ gives $U_L = U_R$ with $1 \le |U_L| < m$, so $i \notin \mathrm{Crit}(V)$.

3. *Disjointness.* Every cut $s(i)$ has right letter $W[s(i)] = x$, whereas every cut $s(i) + 1$ (with $V[i] \neq x$) has right letter $W[s(i) + 1] = V[i] \neq x$, so the two sets are disjoint. ∎

**Remark (Reflection Pairing Lemma).** Independently of Theorem 1, if *any* primitive periodic word $W = r^{\mathbb{Z}}$ ($|r| = n \ge 2$) is reversal-invariant ($W[c - 1 - j] = W[j]$ for all $j$, i.e. $r$ is conjugate to $r^R$), then the induced involution on cuts $\hat{\tau}(i) \equiv c - i \pmod n$ preserves $\rho(W, \cdot)$ and has no critical fixed points: if $2i \equiv c \pmod n$, then $W[i] = W[c - 1 - i] = W[i - 1]$, so $\rho(W, i) = 1 < n$. Hence $|\mathrm{Crit}(W)|$ is always **even**. If in addition $W$ has a separating letter $x$, Lemma L of [binary-interior-tight-critical-gaps](binary-interior-tight-critical-gaps.md) gives a critical cut $i_y$ starting with each $y \neq x$ (straddling $x \mid y$), whose reflection $\hat{\tau}(i_y)$ straddles $y \mid x$, forcing $|\mathrm{Crit}(W)| \ge 2(k-1)$. For standard episturmian words, Theorem 1 yields an exponentially stronger bound for $k \ge 4$:

**Corollary 1A (Exact sharp lower bound $2^{k-1}$; proves #158 Observation O5).** *Every standard episturmian word $w = \sigma_\delta(z)$ over $k = |\mathrm{alph}(w)| \ge 2$ distinct letters is primitive and satisfies*
$$|\mathrm{Crit}(w^{\mathbb{Z}})| \ge 2^{k-1}.$$
*Equality holds for every $k \ge 2$ at the length-$2^{k-1}$ ruler word $\sigma_{x_1 \cdots x_{k-1}}(z)$ with $x_1, \dots, x_{k-1}, z$ pairwise distinct (where all $2^{k-1}$ cuts are critical). In particular:*
- *For $k = 2$ (Christoffel words), every $\mu_x$ step has $x \in \{V[i-1], V[i]\}$ at all critical cuts, so $|\mathrm{Crit}(w^{\mathbb{Z}})| = 2$ identically (recovering the count of #158 T1).*
- *For every $k \ge 3$, $|\mathrm{Crit}(w^{\mathbb{Z}})| \ge 2^{k-1} > k$, proving Observation O5 of #158 for all alphabets $k \ge 3$.*

*Proof.* Strip any trailing block of $z$'s from $\delta$ (since $\mu_z(z) = z$). Since $k \ge 2$, a last letter $x_0 \neq z$ remains, producing $w_1 = \mu_{x_0}(z) = x_0 z$, which is primitive of length $2$ with $\mathrm{Crit}(w_1^{\mathbb{Z}}) = \{0, 1\}$, size $2 = 2^{2-1}$. Apply the remaining letters of $\delta$ from right to left via Theorem 1:
- Whenever a letter $x$ already in $\mathrm{alph}(v)$ is applied, $|\mathrm{Crit}(\mu_x(v)^{\mathbb{Z}})| \ge |\mathrm{Crit}(v^{\mathbb{Z}})|$.
- Whenever a fresh letter $x \notin \mathrm{alph}(v)$ is applied, $x \notin \{V[i-1], V[i]\}$ for *every* $i \in \mathrm{Crit}(v^{\mathbb{Z}})$, so $|\mathrm{Crit}(\mu_x(v)^{\mathbb{Z}})| = 2 |\mathrm{Crit}(v^{\mathbb{Z}})|$.

Since $k - 2$ fresh letters are introduced after $w_1$, $|\mathrm{Crit}(w^{\mathbb{Z}})| \ge 2 \cdot 2^{k-2} = 2^{k-1}$. For distinct $x_1, \dots, x_{k-1}, z$, induction gives length $2^{k-1}$ and $2^{k-1}$ critical cuts. ∎

*Separation from $2(k-1)$ at $k = 4$.* The non-episturmian primitive word $r = 010203 = \mu_0(123)$ (not reversal-invariant) has separating letter $0$ and $|\mathrm{Crit}(r^{\mathbb{Z}})| = 6 = 2(4-1) < 8 = 2^{4-1}$ (`check.out` K2). Thus the jump from $2(k-1)$ to $2^{k-1}$ is specifically a consequence of iterated episturmian lifting.

**Corollary 1B ($O(|\delta| k)$ bigram counter and Tribonacci $2 F_{m+1}$ explosion).** *By Theorem 1, tracking the multiset $M$ of directed straddling bigrams $(a, b)$ across critical cuts of $v^{\mathbb{Z}}$ updates under $\mu_x$ by*

$$(a, b) \;\longmapsto\; [a \neq x]\cdot (a, x) \;+\; [b \neq x]\cdot (x, b).$$

*Starting from $M_1 = \{(z, x_0): 1, (x_0, z): 1\}$, this update rule computes the exact directed straddling-bigram multiset and total count $|\mathrm{Crit}(\sigma_\delta(z)^{\mathbb{Z}})|$ in $O(|\delta| k)$ integer additions without materialising $\sigma_\delta(z)$ (each intermediate multiset is supported on at most $2(k-1)$ bigrams incident to the current separating letter).*

*Application to Tribonacci.* Let $T_m = \sigma_{012012\dots(m\text{ letters})}(m \bmod 3)$ ($m \ge 2$) be the $m$-th Tribonacci standard word (so $T_2 = 0102$, $T_3 = 0102010$, $|T_m| = 4, 7, 13, 24, 44, 81, 149, 274, 504, \dots$, growing as $\tau^m$ with $\tau \approx 1.8393$). Write $c_1, c_2$ for the multiplicities of the critical bigrams $(x, u)$ and $(x, y)$ where $x$ is the current separating letter, $u$ the previous separating letter, and $y$ the third letter (by reversal symmetry, $(u, x)$ has multiplicity $c_1$ and $(y, x)$ has multiplicity $c_2$). At the next cyclic step $\mu_y$: $(x, y)$ and $(y, x)$ each map to $(y, x)$ and $(x, y)$ (count $c_2$), while $(x, u)$ and $(u, x)$ each split into one bigram involving $\{y, x\}$ and one involving $\{y, u\}$ (count $c_1$ each). Thus $(c_1, c_2) \mapsto (c_1 + c_2, c_1)$. Starting from $(c_1, c_2) = (1, 1) = (F_2, F_1)$ at $T_2 = 0102$, induction gives $(c_1, c_2) = (F_m, F_{m-1})$ for all $m \ge 2$, so

$$|\mathrm{Crit}(T_m^{\mathbb{Z}})| = 2(F_m + F_{m-1}) = 2 F_{m+1} \sim \frac{2}{\sqrt{5}} \phi^{m+1} \asymp |T_m|^{\log \phi / \log \tau} \approx |T_m|^{0.790},$$

with `0|1` and `1|0` each occurring $F_m$ times and `0|2` and `2|0` each occurring $F_{m-1}$ times per period. ∎

**Check (K1, K2 in `check.out`, 0 failures):** Theorem 1 verified on all 1,874 `(primitive Lyndon class, x)` pairs for binary ($2 \le m \le 10$, $x \in \{0,1,2\}$), ternary ($2 \le m \le 6$, $x \in \{0,1,2,3\}$), and quaternary ($2 \le m \le 4$, $x \in \{0,1,2,3,4\}$). The bigram update rule and Corollary 1A verified on 5,133 standard episturmian words ($k = 2, 3, 4$, $|w| \le 800$), with minima `{2: 2, 3: 4, 4: 8, 5: 16}`; reflection parity verified on all 261 reversal-invariant binary classes ($n \le 12$); Tribonacci exact counts verified for $m = 2 \dots 10$.

---

## 2. Permanent shift desynchronisation of Thue-Morse (independently-proved; checked K3)

On the Fibonacci word $f$, [sturmian-copy-factorisations](sturmian-copy-factorisations.md) Theorems 8 and 10 prove that every shift $T^k f$ synchronises onto $f$'s exact s-phrase boundaries $B(m) = F_m - 2$. We prove that this phenomenon fails permanently on the binary Thue-Morse word $\mathbf{t} = \lim_{m \to \infty} \mu^m(0)$ ($\mu(0) = 01$, $\mu(1) = 10$, $t_m = \mu^m(0)$ of length $2^m$, $\bar{w}$ bitwise complement): **already at $k = 1$, $T^k \mathbf{t}$ and $\mathbf{t}$ live on disjoint infinite s-phrase chains forever.**

**Fact TM1 (Even-block synchronisation / unique parity for length $\ge 5$).** *$\mathbf{t}$ contains none of $000, 111, 01010, 10101$, and every factor of $\mathbf{t}$ of length $\ge 5$ has all its occurrences at positions of the same parity.*

*Proof.* Every even-aligned block $\mathbf{t}[2j, 2j+2) = \mu(\mathbf{t}[j]) \in \{01, 10\}$ contains both letters, so no $a a a$ ($a \in \{0, 1\}$) can occur (any 3 consecutive positions cover an even-aligned 2-block), and every occurrence of $00$ or $11$ starts at an odd position. Suppose $a \bar{a} a \bar{a} a$ occurs at position $p$. If $p = 2j$, then $\mathbf{t}[2j, 2j+4) = \mu(a)\mu(a)$ and $\mathbf{t}[2j+4] = a$ forces $\mathbf{t}[j, j+3) = a a a$, impossible. If $p = 2j+1$, then $\mathbf{t}[2j+1] = a$ is the second letter of $\mu(\bar{a})$ and $\mathbf{t}[2j+2, 2j+6) = \mu(\bar{a})\mu(\bar{a})$, forcing $\mathbf{t}[j, j+3) = \bar{a}\bar{a}\bar{a}$, impossible. Thus every length-5 factor of $\mathbf{t}$ contains $00$ or $11$, whose start position is odd; hence all occurrences of any factor of length $\ge 5$ share the same parity. ∎

**Lemma 2 (Overlap-freeness of $\mathbf{t}$; self-contained).** *$\mathbf{t}$ contains no overlap $a u a u a$ ($a \in \{0, 1\}$, $u \in \{0, 1\}^*$).*

*Proof.* Suppose $a u a u a$ is an overlap in $\mathbf{t}$ of minimal half-period $L = |a u| \ge 1$. Fact TM1 excludes $L = 1$ ($aaa$) and $L = 2$ ($a\bar{a}a\bar{a}a$). If $L \ge 3$ is odd, then $a u a$ (length $L+1 \ge 4$) occurs at opposite parities $p$ and $p + L$: for $L \ge 4$ this contradicts Fact TM1, and for $L = 3$ a length-4 factor occurring at both parities cannot contain $00$ or $11$, leaving only $0101$ and $1010$, neither of which starts and ends with the same letter $a$. Hence $L = 2L'$ is even ($L' \ge 2$). If the overlap starts at $2j$, then $\mathbf{t}[2j, 2j+4L') = \mu(v)\mu(v)$ with $|v| = L'$ and $\mathbf{t}[2j+4L'] = a = \mathbf{t}[2j]$ forces $\mathbf{t}[j+2L'] = \mathbf{t}[j]$, giving the shorter overlap $v v v[0]$ of half-period $L'$. If it starts at $2j+1$, then $\mathbf{t}[2j+1] = \mathbf{t}[2j+2L'+1] = \mathbf{t}[2j+4L'+1] = a$ forces $\mathbf{t}[2j] = \mathbf{t}[2j+2L'] = \mathbf{t}[2j+4L'] = \bar{a}$, so $\mathbf{t}[2j, 2j+4L'+2) = \mu(w)\mu(w)\mu(\bar{a})$ with $w$ starting with $\bar{a}$, giving the shorter overlap $w w \bar{a}$ of half-period $L'$. Contradiction. ∎

By [copy-and-factor-complexity](copy-and-factor-complexity.md) T5 and Lemma 2, neither $\mathbf{t}$ nor any shift $T^k \mathbf{t}$ has any forced s-phrase.

**Lemma 3 (Scaling Lemma for Thue-Morse s-phrases).** *Write phrase intervals of $T^k \mathbf{t}$ in the coordinates of $\mathbf{t}$. Let $k \in \{0, 1\}$. If $[x, y)$ is an s-phrase of $T^k \mathbf{t}$ with length $L = y - x \ge 3$, then $[2x, 2y)$ is the s-phrase of $T^k \mathbf{t}$ at $2x$.*

*Proof.* Let $s \in [k, x)$ be an earlier occurrence of $\mathbf{t}[x, y)$. Then $\mathbf{t}[2x, 2y) = \mu(\mathbf{t}[x, y))$ occurs at $2s \in [2k, 2x) \subseteq [k, 2x)$, so the s-phrase of $T^k \mathbf{t}$ at $2x$ extends at least to $2y$. Suppose for contradiction that $\mathbf{t}[2x, 2y + 1)$ (length $2L + 1 \ge 7 \ge 5$) occurs at some $S \in [k, 2x)$. By Fact TM1, since $2x$ is even, $S$ must be even: $S = 2s$. When $k = 0$, $S \ge 0$ gives $s \ge 0$; when $k = 1$, $S \ge 1$ and $S$ even forces $S \ge 2$, hence $s \ge 1$. Thus $s \in [k, x)$ in both cases. By injectivity of $\mu$, $\mathbf{t}[2s, 2s + 2L) = \mathbf{t}[2x, 2y)$ implies $\mathbf{t}[s, s + L) = \mathbf{t}[x, y)$. Moreover, because $\mu(c)$ begins with $c$, $\mathbf{t}[2s + 2L] = \mathbf{t}[s + L]$ and $\mathbf{t}[2y] = \mathbf{t}[y]$, so $\mathbf{t}[s, s + L + 1) = \mathbf{t}[x, y + 1)$, contradicting that $[x, y)$ is the s-phrase of $T^k \mathbf{t}$ at $x$. ∎

**Theorem 2 (Exact s-factorisation of $\mathbf{t}$ and permanent shift desynchronisation of $T^k \mathbf{t}$).** *In the coordinates of $\mathbf{t}$:*
1. *($k = 0$) After the prefix phrases $[0,1), [1,2), [2,3), [3,5), [5,6), [6,10)$, the s-phrases of $\mathbf{t}$ are exactly $[5 \cdot 2^m, 13 \cdot 2^{m-1})$ and $[13 \cdot 2^{m-1}, 5 \cdot 2^{m+1})$ for all $m \ge 1$ (earliest sources $3 \cdot 2^{m-1}$ and $2^{m-1}$). Every boundary past $6$ has odd part in $\{5, 13\}$.*
2. *($k = 1$) After the prefix phrases $[1,2), [2,3), [3,4), [4,6), [6,8)$, the s-phrases of $T^1 \mathbf{t}$ are exactly $[2^{m+1}, 3 \cdot 2^m)$ and $[3 \cdot 2^m, 2^{m+2})$ for all $m \ge 2$ (earliest sources $2^m$ and $3 \cdot 2^{m-1}$). Every boundary past $4$ has odd part in $\{1, 3\}$.*
3. *($k \ge 1$ general) For every $k \ge 1$, let $M \ge 2$ be the least integer with $2^{M-1} \ge k - 1$ (equivalently $k \le 2^{M-1} + 1$). Then $T^k \mathbf{t}$ has a phrase ending at $3 \cdot 2^M$, and every subsequent phrase of $T^k \mathbf{t}$ is $[3 \cdot 2^n, 2^{n+2})$ or $[2^{n+2}, 3 \cdot 2^{n+1})$ ($n \ge M$). Consequently, for every $k \ge 1$, the s-phrase boundaries of $T^k \mathbf{t}$ past $3 \cdot 2^M$ are completely disjoint from those of $\mathbf{t}$ (odd parts $\{1, 3\} \cap \{5, 13\} = \emptyset$).*

*Proof.*
- *Parts 1 and 2.* Direct verification on the finite prefix $\mathbf{t}[0, 21) = 011010011001011010010$ yields for $\mathbf{t}$ the prefix ends $1, 2, 3, 5, 6, 10$ followed by the two phrases $[10, 13)$ (length $3 \ge 3$, source $3$) and $[13, 20)$ (length $7 \ge 3$, source $1$), and for $T^1 \mathbf{t}$ the prefix ends $2, 3, 4, 6, 8$ followed by $[8, 12)$ (length $4 \ge 3$, source $4$) and $[12, 16)$ (length $4 \ge 3$, source $6$). Notice also $[6, 8)$ is an s-phrase of $T^1 \mathbf{t}$ (source $3$). Repeated application of Lemma 3 doubles both pairs of phrases indefinitely, establishing Parts 1 and 2 for all $m \ge 1$ and $m \ge 2$ respectively. (The sources scale by $2$ at each step; for Part 2 at $m=2$, $[8,12)$ copies from $4$ and $[12,16)$ copies from $6$, giving sources $2^m$ and $3 \cdot 2^{m-1}$.)
- *Part 3.* Fix $k \ge 1$ and $M \ge 2$ with $k \le 2^{M-1} + 1$. Because $k \ge 1$, the admissible copy sources $[k, X)$ of $T^k \mathbf{t}$ are a subset of those of $T^1 \mathbf{t}$. By Part 2 (plus $[6, 8)$ for $M = 2$), for every $n \ge 2$, $[3 \cdot 2^{n-1}, 2^{n+1})$ and $[2^{n+1}, 3 \cdot 2^n)$ are s-phrases of $T^1 \mathbf{t}$, so neither $\mathbf{t}[3 \cdot 2^{n-1}, 2^{n+1}]$ nor $\mathbf{t}[2^{n+1}, 3 \cdot 2^n]$ occurs starting in $[1, 3 \cdot 2^{n-1})$ resp. $[1, 2^{n+1})$. By the suffix-cap argument (if a phrase starting at $X \le a$ crossed $b$, its suffix $[a, b]$ would occur before $a$):
  - (*Cap 1*) Every phrase of $T^k \mathbf{t}$ starting at $X \le 3 \cdot 2^{M-1}$ ends at or before $2^{M+1}$.
  - (*Cap 2*) Every phrase of $T^k \mathbf{t}$ starting at $X \le 2^{M+1}$ ends at or before $3 \cdot 2^M$.

  Now let $[Y, E)$ be the unique s-phrase of $T^k \mathbf{t}$ with $Y \le 2^{M+1} < E$ (note $k \le 2^{M-1} + 1 < 2^{M+1}$). By Cap 1, $Y > 3 \cdot 2^{M-1}$, so $Y \ge 3 \cdot 2^{M-1} + 1$. Since $k \le 2^{M-1} + 1$, we have
  $$Y - 2^M \ge 3 \cdot 2^{M-1} + 1 - 2^M = 2^{M-1} + 1 \ge k.$$
  Because $\mathbf{t}[0, 2^{M+2}) = t_M \bar{t}_M \bar{t}_M t_M$, the factor $\mathbf{t}[2^M, 3 \cdot 2^M) = \bar{t}_M \bar{t}_M$ has period $2^M$. Hence $\mathbf{t}[Y, 3 \cdot 2^M)$ occurs at $Y - 2^M \in [k, Y)$, forcing $E \ge 3 \cdot 2^M$. Since $Y \le 2^{M+1}$, Cap 2 forces $E \le 3 \cdot 2^M$. Therefore $E = 3 \cdot 2^M$.

  Finally, from $3 \cdot 2^M$ onward, induction on $n \ge M$ locks $T^k \mathbf{t}$ onto the Part 2 chain: at $3 \cdot 2^n$, the copy from $3 \cdot 2^{n-1} \ge 3 \cdot 2^{M-1} > 2^{M-1} + 1 \ge k$ reaches $2^{n+2}$ and cannot cross it (since it cannot cross in $T^1 \mathbf{t}$); at $2^{n+2}$, the copy from $2^{n+1} > k$ reaches $3 \cdot 2^{n+1}$ and cannot cross it. ∎

*Mechanism of the bifurcation.* The single excluded position $0$ separates the two attractors: in $\mathbf{t}$, the phrase $[3 \cdot 2^m, 2^{m+2}) = t_m$ is followed by $1$, and $t_m \cdot 1$ occurs before $3 \cdot 2^m$ *only* at position $0$ (at $3 \cdot 2^{m-1}$ it is followed by $0$). Deleting position $0$ turns $2^{m+2}$ into an impenetrable cap for every $k \ge 1$, creating a second, permanently disjoint attractor $\{3 \cdot 2^m, 2^{m+2}\}$.

**Check (K3 in `check.out`, 0 failures):** SAM cross-checked against quadratic brute force; Fact TM1 verified on length 10,000; Parts 1 and 2 verified identically up to $N = 65\,536$ (26 exact chain ends each, 0 forced phrases); Part 3 verified for all $1 \le k \le 500$ on $N = 16\,384$ (every shift hits $3 \cdot 2^M$ and stays permanently disjoint from $\mathbf{t}$).

---

## 3. Run-boundary copy location across differing phrase boundaries and small worked examples (independently-proved; checked K4)

Suppose a word $X$ contains two occurrences $p_1 < p_2$ of a long repeated factor $u = X[p_1, p_1 + L) = X[p_2, p_2 + L)$ (shift $\Delta = p_2 - p_1$), parsed under differing phrase/grammar boundaries so whole-token matching fails.

**Construction 3 (Exact maximal-run anchor locator).** From $X$, extract its maximal runs $R = (\ell, r, p)$ (least period $p$, $(r - \ell)/p \ge 2$, left break $X[\ell - 1] \neq X[\ell - 1 + p]$ when $\ell > 0$, right break $X[r] \neq X[r - p]$ when $r < |X|$). Index each earlier maximal run by:
- its **exact-run key** $(p, X[\ell, \ell + p))$ (period and root) for strictly interior runs, and
- its **right-break key** $(p, X[r - p, r), X[r])$ for left-clipped runs whose left boundary extends outside $u$ while the right break stays inside $u$.

Given a maximal run $(\ell_2, r_2, p)$ in the later region, each matching earlier run $(\ell_1, r_1, p)$ proposes candidate shift $\Delta = \ell_2 - \ell_1$ (for exact-run key) or $\Delta = r_2 - r_1$ (for right-break key). For a left-boundary candidate, use seed $s=\ell_2$; for a right-boundary candidate, use seed $s=r_2-1$. Check that $s-\Delta$ is in range and $X[s-\Delta]=X[s]$, then extend maximally left and right at this fixed shift. Keep both the shift and its seed: a right-break match guarantees matching letters in the final period, but the later run's left endpoint can lie outside the shared copy. Every emitted pair is an exact match; Proposition 3 states when the candidate set contains the desired copy.

**Proposition 3 (Invariance and exact recovery).** *If the shared factor $u$ contains a maximal run $R$ of $u$ either (i) strictly in its interior ($p_t < \ell_t$ and $r_t < p_t + L$ for $t = 1, 2$), or (ii) with an interior right break ($r_t < p_t + L$ and $r_t - \max(\ell_t, p_t) \ge 2p$ for $t = 1, 2$), then Construction 3 produces the exact shift $\Delta = p_2 - p_1$ among its candidate shifts and recovers the entire maximal copy containing $u$, independently of any phrase or grammar boundaries on $X$.*

*Proof.* In case (i), both breaks of $R$ lie inside $u$, so the maximal run in $X$ covering $[p_t + a, p_t + b)$ cannot extend past either break: $\ell_t = p_t + a$, $r_t = p_t + b$, $X[\ell_1, \ell_1 + p) = X[\ell_2, \ell_2 + p)$, and $\ell_2 - \ell_1 = r_2 - r_1 = p_2 - p_1 = \Delta$. In case (ii), the right break lies inside $u$ and at least two full periods of $R$ lie in $u$, so the maximal run in $X$ has period $p$, exact right boundary $r_t = p_t + b$, identical final period $X[r_t - p, r_t)$, and identical break letter $X[r_t]$; hence the right-break key matches and yields $r_2 - r_1 = \Delta$. In case (ii), the seed $r_2-1$ and its translate $r_1-1$ lie inside the shared factor and match. The shared two-period segment has least period $p$: any smaller period, by Fine–Wilf, would make its length-$p$ cyclic root a power, contrary to least period $p$ of the run. Thus extending the segment to its ambient maximal run preserves $p$. Two-sided extension from the selected matching seed recovers the maximal common factor at shift $\Delta$, which contains $u$. ∎


### Input contract and independent second reading (2026-12-10)

Construction 3 is a candidate-discovery procedure when given the materialised text $X$, a complete list of its maximal runs with **least** periods (which can be computed from $X$), equality access, and exact two-sided extension. It does not require the desired copy starts, length, shift, critical cut, or period as input. Enumerate both key types for every run and every earlier matching run; test every candidate. The interior-run/right-break condition is a completeness hypothesis on the desired copy, not an oracle supplied to the algorithm. Keys need not be unique, and false shifts are filtered by character comparisons; no output-sensitive or compressed-input complexity bound is proved here. A suffix/prefix LCE index is optional acceleration, not a theorem assumption.

The executable reference `recover_copy_from_run_anchors(X, sep_pos)` additionally takes a **known separator position** and searches only between the two blocks, clipping extension at their endpoints. It enumerates runs itself; it does not take the desired shift or period. Its input contract is narrower than the unrestricted mathematical construction: both occurrences and the runs used must lie in their respective blocks. In the examples the separator is the unique letter `#`. An implementation for arbitrary same-text or overlapping copies must enumerate all ordered run pairs and use text-wide extension; the supplied helper makes no such performance or implementation claim.

Theorem 1, in contrast, transports **already computed critical residues** of a primitive root through a specified morphism. Corollary 1B takes the **known directive word and seed letter** and computes critical-bigram multiplicities. Neither result alone locates a repeated factor in an arbitrary text. Their role here is to prove limitations of using a single critical bigram as a phase identifier.

**Small boundary counterexample and repair.** Let $X=\texttt{aab\#aaab}$, separator $3$. The earlier run is $(0,2,1)$ and the later run $(4,7,1)$; both right-break keys are $(1,\texttt{a},\texttt{b})$. They propose shift $7-2=5$. The old left-end seed $4$ maps to $-1$ and rejects this candidate, returning only the length-$2$ match at shift $4$. The corrected seed is $7-1=6$, matching position $1$. Extending left once and right through the break gives $X[0,3)=X[5,8)=\texttt{aab}$, recovering length $3$ without being supplied those starts. This supersedes the original implementation's universal right-break recovery verdict; the general proposition is valid with the stated corrected seed.

**Worked lifting calculation.** Take $v=\texttt{012}$ and $x=\texttt{0}$. Every one of $v$'s three cuts is critical. The block starts are $(0,1,3)$ in $\mu_0(v)=\texttt{00102}$. The boundary lifts are $0,3$ and the internal lifts $2,4$, so the critical set is $\{0,2,3,4\}$. The cut between `1` and `2` splits; the other two do not. For a standard episturmian example, $\mu_0\mu_1(2)=\texttt{0102}$ has all four cuts critical, attaining $2^{3-1}$.

### Worked Example A: Thue-Morse $X = \mathbf{t}[0..32)\,\#\,\mathbf{t}[1..32)$ (beats both whole-token matching and #159 synchronisation)

Take $N = 32$, $\mathbf{t}[0..32) = \texttt{01101001100101101001011001101001}$, and $X = \mathbf{t}[0..32)\,\#\,\mathbf{t}[1..32)$ of length $64$. The shared copy $u = \mathbf{t}[1..32)$ has length $31$ ($p_1 = 1$, $p_2 = 33$, $\Delta = 32$).

- **Block 1 s-phrases ($\mathbf{t}[0..32)$):** `0 | 1 | 1 | 01 | 0 | 0110 | 010 | 1101001 | 011001 | 101001` (ends `1, 2, 3, 5, 6, 10, 13, 20, 26, 32`).
- **Block 2 s-phrases ($\mathbf{t}[1..32)$, in $\mathbf{t}$-coords):** `1 | 1 | 0 | 10 | 01 | 1001 | 0110 | 10010110 | 01101001` (ends `2, 3, 4, 6, 8, 12, 16, 24, 32`).
- **Whole-token matching fails:** Above position $6$, zero genuine phrase boundaries align (exclude the artificial terminal cut at $32$ in these finite parses; Theorem 2 concerns the infinite parses). Matching whole tokens of length $\ge 2$ at the true alignment finds **0** matches. The longest identical whole-phrase string anywhere across the two blocks is `0110` (length 4), sitting at $[6, 10)$ in Block 1 and $[12, 16)$ in Block 2—a **false** shift ($\Delta_{\text{wrong}} = 38 \neq 32$) that extends only to length 6, missing the length-31 copy $u$.
- **Construction 3 recovers $u$ with zero ambiguity:** Both blocks share the exact three maximal runs of period $p \ge 4$:
  - `(4, 12, p=4, root=1001)` vs `(36, 44, p=4, root=1001)`,
  - `(8, 24, p=8, root=10010110)` vs `(40, 56, p=8, root=10010110)`,
  - `(20, 28, p=4, root=0110)` vs `(52, 60, p=4, root=0110)`.
  Each `(p, root)` key is **unique** in Block 1, yields exact shift $\Delta = 40 - 8 = 32$, and two-sided extension recovers the full length-31 copy $u$ (and for $N = 64$, the full length-63 copy; `check.out` K4a).

### Worked Example B: Pre-synchronisation Tribonacci $X = \mathbf{tri}[0..50)\,\#\,\mathbf{tri}[4..50)$

On the Tribonacci word $\mathbf{tri}$ ($0 \mapsto 01, 1 \mapsto 02, 2 \mapsto 0$), the shift $T^4 \mathbf{tri}$ does not synchronise with $\mathbf{tri}$'s s-phrases until position $51$ (observed). On $X = \mathbf{tri}[0..50)\,\#\,\mathbf{tri}[4..50)$ (shared copy length $46$), the two blocks have **0 aligned s-phrases** and max whole-token match length $7$. Meanwhile, by Corollary 1B, critical-cut straddling bigrams on Tribonacci periodic roots already collide at $T_3 = 0102010$ (`0|1` at cuts 1 and 5; `1|0` at cuts 2 and 6). Construction 3 still locates $\Delta = 47$ via internal maximal runs and recovers the full length-46 copy (`check.out` K4c).

---

## 4. What fails off the Christoffel and Sturmian families: four exact obstructions (independently-proved; checked K4)

**Proposition 4 (Four off-family failure boundaries).**

1. **Non-Christoffel binary periodic roots (critical-cut phase collision at $n \ge 6$).** #158's unique-phase-per-bigram property (one `1|0` and one `0|1` critical cut per period) fails off Christoffel roots starting at minimum period **$n = 6$**: the two primitive Lyndon classes `001011` and `001101` (not balanced, not reversal-invariant) each have **3** critical residues `[0, 2, 4]`, with `0|1` resp. `1|0` occurring **twice per period** (at residues `2, 4` resp. `0, 4`). Thus local period + straddling bigram no longer pins the phase $\bmod n$. (Exhaustive check `K4b` confirms no binary primitive root with $n \le 5$ has a same-bigram critical collision.)

2. **$k \ge 3$ standard episturmian periodic roots (exponential critical-cut explosion).** By Corollaries 1A and 1B, moving from $k = 2$ (Christoffel) to $k \ge 3$ standard episturmian roots destroys both sparsity ($|\mathrm{Crit}| \ge 2^{k-1} > k$, growing as $2 F_{m+1} \asymp |T_m|^{0.790}$ on Tribonacci) and single-bigram disambiguation ($F_m$ colliding `0|1` and $F_{m-1}$ colliding `0|2` cuts per period on Tribonacci).

3. **Overlap-free binary shifts (permanent s-phrase desynchronisation).** By Theorem 2, #159's s-phrase shift synchronisation fails permanently on Thue-Morse $\mathbf{t}$ for *every* shift $k \ge 1$ ($\{5 \cdot 2^m, 13 \cdot 2^{m-1}\} \cap \{3 \cdot 2^m, 2^{m+2}\} = \emptyset$), even though maximal square runs still allow Construction 3 to recover arbitrarily long misaligned copies.

4. **Ternary square-free words (total collapse of run-boundary and periodic critical-cut anchoring).** Define Thue's ternary word $\mathbf{q} \in \{0, 1, 2\}^{\mathbb{N}}$ by letting $\mathbf{q}[i]$ be the number of `1`s between the $i$-th and $(i+1)$-th `0` in $\mathbf{t}$ (well-defined in $\{0, 1, 2\}$ since $111$ does not occur in $\mathbf{t}$ by Fact TM1). Then **$\mathbf{q}$ is square-free**: if $\mathbf{q}$ contained a square $U U$ ($U = d_1 \cdots d_r$, $r \ge 1$), decoding $U U$ followed by the next `0` in $\mathbf{t}$ yields $W W 0$ with $W = 0 1^{d_1} \cdots 0 1^{d_r}$ starting with `0`, an overlap in $\mathbf{t}$ contradicting Lemma 2. Consequently, $\mathbf{q}$ contains **zero maximal runs of exponent $\ge 2$ at any length**, and no interior cut of any factor carries an internal local square. On $X = \mathbf{q}[0..N)\,\#\,\mathbf{q}[0..N)$ (arbitrary copy length $N$), Construction 3 emits **0 anchors** (`check.out` K4d on $N = 100$, zero squares verified on length 2,000), and periodic critical-cut anchoring degenerates completely.

| Regime | #158 critical-cut sparsity & bigram uniqueness | #159 s-phrase shift sync ($T^k w \to w$) | Construction 3 run-boundary recovery |
|---|---|---|---|
| Binary Christoffel / Fibonacci (#158, #159) | Holds (`\|Crit\| = 2`, 1 each of `1\|0`, `0\|1`) | Holds (all $k \ge 0$, #154/#159) | Holds |
| Non-Christoffel binary periodic ($n \ge 6$) | **Fails** (`001101`: 3 cuts, `1\|0` collides) | N/A | Needs root/break key beyond bigram |
| $k \ge 3$ standard episturmian (Tribonacci) | **Fails exponentially** (`>= 2^{k-1}`, Tribonacci `2 F_{m+1}`) | Observed holds on Tribonacci ($k \le 20$; unproved) | Holds (Worked Example B) |
| Thue-Morse $\mathbf{t}$ ($E = 2$, binary) | N/A (aperiodic; squares only) | **Permanently fails for all $k \ge 1$** (Theorem 2) | Holds via squares (Worked Example A) |
| Thue ternary square-free $\mathbf{q}$ | **Degenerates** (no internal squares) | No periodic runs | **Fails completely** (0 runs at any length) |

---

## Open

1. **Tribonacci / general episturmian s-phrase shift synchronisation:** `probe` observations show $T^k \mathbf{tri}$ ($k = 1 \dots 20$) synchronising onto $\mathbf{tri}$'s s-phrase boundaries (`14, 27, 51, 95, 176, ...`) despite exponential critical-cut growth, and period-doubling shifts ($k = 1 \dots 20$) synchronising onto $\{2^m - 1, 3 \cdot 2^m - 1\}$. Proving Tribonacci shift synchronisation (and characterising which morphic words have a single s-phrase attractor vs multiple attractors like Thue-Morse) is open.
2. **Exact characterisations of binary roots with $|\mathrm{Crit}(r^{\mathbb{Z}})| = 2$:** Non-Christoffel binary roots such as `0011` still have $|\mathrm{Crit}| = 2$ (as #158 noted); Theorem 1 handles $\mu_x$-lifts, not general binary primitive words.
3. **Second reading (2026-12-10):** Theorems 1, 2, Corollaries 1A-1B, and Propositions 3-4 were independently re-read. Construction 3 required the right-break seed correction described above; the original finite checks missed this case. See the append-only investigation log and `second-reading.py`.
