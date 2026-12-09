+++
id = "construction.fibonacci-run-boundary-copy-localisation"
kind = "construction"
notation = "Binary alphabet {a, b}. Standard Sturmian sequence s_{-1} = b, s_0 = a, s_n = s_{n-1}^{d_n} s_{n-2} (d_n >= 1), characteristic word c = lim s_n, p_n = |s_n|, i_1 = d_1, i_{n+1} = i_n + d_{n+1} p_n = (d_{n+1} + 1) p_n + p_{n-1} - 2. Fibonacci case (d_n = 1): f = lim s_n, p_n = F_{n+2}, B(m) = F_m - 2, A(m) = F_{m-1} + F_{m-4} - 2. A maximal run (l, r, p) in T is a factor T[l, r) of least period p with r - l >= 2p that cannot be extended left or right with period p. R_p(T) = {r < |T| : (l, r, p) is a maximal run in T} is its genuine right-boundary table. L_right(n) = p_{n+1} + 3 p_n (Fibonacci: L_right(i) = F_{i+2} + 2 F_i for p = F_i)."
standing = "independently-proved (Theorems 1, 2, 3, Corollary 4, and the Thue-Morse ternary square-free proof below; written proofs here, no second reader); computational-evidence (C1-C7 and M1-M3 in research/word-structures/fibonacci-run-boundary-copy-localisation/check.py / check.out, with three diagnosed rule defects repaired in post-freeze check2.py / check2.out with 0 failures; the Tribonacci unique-root contrast and binary finite-length witnesses are computational evidence only)"
statement = "Can #159's exact Fibonacci shift copy boundaries B(m) = F_m - 2 and A(m) = F_{m-1} + F_{m-4} - 2 locate a long earlier copy when two occurrences have different phrase boundaries? As raw s-factorisation phrases, no during the pre-synchronisation transient [k, B(M+1)) (length up to (phi^6 - 1)(k+1)), where every A-phrase straddles a B-boundary. Extracted as maximal-run boundaries, yes: Theorem 1 proves that for every Sturmian word of directive (d_1, d_2, ...) and every convergent level n >= 1 with i_{n+1} >= 2 p_n (all n >= 2, and n = 1 when d_2 >= 2), every maximal p_n-run starts with the unique root s_n, has length i_{n+1} or i_{n+1} + p_n, overlaps the next by exactly p_n - 2, and has start- and right-endpoint gaps in {p_{n+1}, p_{n+1} + p_n}; at d_n = 1, the first two right endpoints are exactly #159's B(i+2) and A(i+4). Theorem 2 proves that indexing only R_{p_n}(T) (requiring no rotation inverse, shift k, intercept, or grammar alignment) guarantees a context-invariant aligned right-boundary pair (r_1, r_2) inside any repeated Sturmian factor v of length L >= L_right(n) = p_{n+1} + 3 p_n (sharp to the exact integer; for Fibonacci at maximal scale i*, yielding 1 to 3 anchors inside v and O(N/L) anchors overall), recovering the full copy by left/right extension; a 107-letter binary example T = f[0, 53) . bba . f[2, 53) recovers a 51-letter copy missed by chunked s-factorisation, greedy Fibonacci-SLP, and RePair whole-token matching. Theorem 3 and explicit witnesses characterise four failure modes off bounded-partial-quotient Sturmian words: #159 transient/non-shift limits, high-partial-quotient scale collapse (< 1/d_{n+1}, dual to #158's Christoffel critical cuts), non-Sturmian binary root/phase multiplicity and period-starved words, and ternary square-free complete starvation (0 anchors of any period)."
hypotheses = ["Theorem 1: any characteristic Sturmian word c with directive sequence (d_1, d_2, ...), d_k >= 1, and any convergent level n >= 1 with i_{n+1} >= 2 p_n (equivalently n >= 2, or n = 1 with d_2 >= 2); transports to every Sturmian word of the same slope via factor-language equality", "Theorem 2: any finite word T containing two occurrences T[i_1, i_1 + L) = T[i_2, i_2 + L) = v (i_1 < i_2) of a factor v of a Sturmian word of directive (d_1, d_2, ...) with L >= p_{n+1} + 3 p_n (Fibonacci: L >= F_{i+2} + 2 F_i for i >= 4, so L >= 14)", "Theorem 3: characteristic Sturmian word with d_{n+1} >= 2 on the plateau v = c[p_n, i_{n+1}) (or v = a^{d_1} at n = 0)"]
sources = [
  "library/laws/sturmian-copy-factorisations.md (Theorems 1, 8, 10; Facts F1-F3; Lemma A; (Alt); through research/word-structures/fibonacci-shift-exactness/)",
  "library/laws/fine-wilf.md (Fine-Wilf periodicity lemma, used to pin least period of primitive squares)",
  "library/laws/sturmian-characterisations.md (factor language of a Sturmian word depends only on slope, used to transport Theorem 2 to non-shift intercepts)",
  "library/derivations/2026-12-08-explore--synthesis-98ca0d.md (T1, T2, O5; duality with Christoffel critical cuts and episturmian contrast)"
]
dependencies = ["library/laws/sturmian-copy-factorisations.md", "library/laws/fine-wilf.md", "library/laws/sturmian-characterisations.md", "library/derivations/2026-12-08-explore--synthesis-98ca0d.md"]
evidence = ["research/word-structures/fibonacci-run-boundary-copy-localisation/LOG.md", "research/word-structures/fibonacci-run-boundary-copy-localisation/check.py", "research/word-structures/fibonacci-run-boundary-copy-localisation/check.out", "research/word-structures/fibonacci-run-boundary-copy-localisation/check2.py", "research/word-structures/fibonacci-run-boundary-copy-localisation/check2.out", "research/word-structures/fibonacci-run-boundary-copy-localisation/findings.tsv"]
+++

# Run-boundary copy localisation from #159's Fibonacci shift chains

The law record [law.sturmian-copy-factorisations](../laws/sturmian-copy-factorisations.md) (#154, #159) shows that every shift $T^k f$ ($k \ge 2$) of the Fibonacci word follows a secondary chain of s-factorisation boundaries $A(m) = F_{m-1} + F_{m-4} - 2$ before synchronising with $f$'s own chain $B(m) = F_m - 2$ at $B(M+1)$. That raises a concrete constructive question: when a long factor occurs twice in a text with **different** phrase or grammar boundaries, can #159's exact copy boundaries locate the earlier copy, what data does the construction actually need, and where does it break off the family?

The answer splits cleanly into two parts:
1. **As raw s-factorisation phrases, no (before synchronisation).** For every $m \ge 7$, $A(m) < B(m) < A(m+1)$, so every $A$-phrase $[A(m), A(m+1))$ and the synchronising forced phrase $[A(M), B(M+1))$ straddle a $B$-boundary of $f$. Matching whole s-phrases misses copies of length up to $F_{M+1} - 2 - k$ (approaching $(\varphi^6 - 1)(k+1)$).
2. **Extracted as maximal periodic-run right boundaries, yes — with zero grammar, shift, or rotation-inverse data.** Both chains $B(m)$ and $A(m)$ are literally the first two right endpoints of the maximal Fibonacci-period runs of $f$. That maximal-run lattice extends to **every** convergent scale of **every** Sturmian word, survives arbitrary flanking contexts and phrase parses, and gives an exact anchor-and-extend copy locator.

---

## 1. Theorem 1: Universal Sturmian convergent-run lattice and #159's chains (independently-proved)

Let $c = \lim s_n$ be the characteristic Sturmian word with directive sequence $(d_1, d_2, \dots)$, $d_k \ge 1$, where $s_{-1} = b$, $s_0 = a$, $s_n = s_{n-1}^{d_n} s_{n-2}$, $p_n = |s_n|$, and $i_{n+1} = (d_{n+1} + 1) p_n + p_{n-1} - 2 = p_{n+1} + p_n - 2$ ($n \ge 1$). Note that $p_0 = 1$, $p_1 = d_1 + 1 \ge 2$, and $p_n \ge 3$ for all $n \ge 2$.

**Theorem 1.** Let $n \ge 1$ satisfy $i_{n+1} \ge 2 p_n$ (equivalently, every $n \ge 2$, and $n = 1$ whenever $d_2 \ge 2$). Let $0 = l_0 < l_1 < l_2 < \dots$ be the starting positions in $c$ of the $\phi_n$-images of maximal `a`-runs in the shifted characteristic word $c^{(n)}$ (where $\phi_n(a) = s_n$, $\phi_n(b) = s_{n-1}$). Then:

1. **Exact classification (existence and completeness).** The maximal runs of least period $p_n$ in $c$ are **precisely** the intervals $[l_k, r_k)$ ($k \ge 0$), where each run starts with the **unique** canonical primitive root $s_n = c[0, p_n)$ and has length either
   $$L_{\mathrm{short}}(n) = i_{n+1} = p_{n+1} + p_n - 2 \qquad\text{or}\qquad L_{\mathrm{long}}(n) = i_{n+1} + p_n = p_{n+1} + 2 p_n - 2.$$
   Both lengths occur in $c$.
2. **Constant overlap and bounded gaps.** For every $k \ge 0$,
   $$r_k - l_{k+1} = p_n - 2,$$
   and hence both start gaps and right-endpoint gaps satisfy
   $$l_{k+1} - l_k \in \{p_{n+1}, \, p_{n+1} + p_n\}, \qquad r_{k+1} - r_k = l_{k+2} - l_{k+1} \in \{p_{n+1}, \, p_{n+1} + p_n\}.$$
3. **Identification of #159's chains ($d_k \equiv 1$, Fibonacci $f$).** Writing $i = n + 2 \ge 4$ so $p_n = F_i$, $p_{n+1} = F_{i+1}$, $p_{n+1} + p_n = F_{i+2}$:
   - The first maximal $F_i$-run in $f$ is $[0, B(i+2))$ (short, length $F_{i+2} - 2$), whose right endpoint is #159's $B$-chain boundary $B(i+2)$.
   - The second maximal $F_i$-run in $f$ is $[F_{i+1}, A(i+4))$ (long, length $F_{i+2} + F_i - 2$), whose right endpoint is #159's $A$-chain boundary $A(i+4) = F_{i+3} + F_i - 2$.
   - No two short runs occur consecutively (`(S, S)` is forbidden), so no two $F_{i+1}$ gaps occur consecutively in $r_{k+1} - r_k$.

*Proof.* Define the morphism $\phi_n : \{a, b\}^* \to \{a, b\}^*$ by $\phi_n(a) = s_n$ and $\phi_n(b) = s_{n-1}$, and let $c^{(n)} = \lim s_k^{(n)}$ be the characteristic word with directive $(d_{n+1}, d_{n+2}, \dots)$. By induction on $k \ge -1$, $\phi_n(s_k^{(n)}) = s_{n+k}$ (base $k = -1, 0$ by definition; step $\phi_n((s_{k-1}^{(n)})^{d_{n+k}} s_{k-2}^{(n)}) = s_{n+k-1}^{d_{n+k}} s_{n+k-2} = s_{n+k}$), so $c = \phi_n(c^{(n)})$.

Put $d = d_{n+1}$, $U = a^d b$, and $V = a^{d+1} b$. We verify by induction on $m \ge 1$ that $s_{2m-1}^{(n)} \in U\{U, V\}^*$ and $s_{2m}^{(n)} \in U\{U, V\}^* a$: for $m = 1$, $s_1^{(n)} = U$ and $s_2^{(n)} = U^{d_{n+2}} a$; in the step, $s_{2m+1}^{(n)} = (s_{2m}^{(n)})^{d_{n+2m+1}} s_{2m-1}^{(n)}$ merges each trailing `a` of $s_{2m}^{(n)}$ with the leading $U$ of the next factor to form $a U = V$, giving $s_{2m+1}^{(n)} \in U\{U, V\}^*$, and $s_{2m+2}^{(n)} = (s_{2m+1}^{(n)})^{d_{n+2m+2}} s_{2m}^{(n)} \in U\{U, V\}^* a$. Hence $c^{(n)} = \lim s_{2m-1}^{(n)} \in U\{U, V\}^\omega$. Both $U$ and $V$ occur in $c^{(n)}$ ($U$ at position $0$, and $V$ at the join $s_2^{(n)} s_1^{(n)}$ inside $s_3^{(n)}$).

Let $0 = l_0 < l_1 < \dots$ be the starting positions in $c = \phi_n(c^{(n)})$ of the successive $U$ and $V$ blocks. Notice $|\phi_n(U)| = d p_n + p_{n-1} = p_{n+1}$ and $|\phi_n(V)| = p_{n+1} + p_n$, so $l_{k+1} - l_k \in \{p_{n+1}, p_{n+1} + p_n\}$.

- *Right-maximality and lengths.* Every block $U$ or $V$ is followed by a block starting with $a^d$ ($d \ge 1$), hence its image under $\phi_n$ is followed by $s_n$. For a $U$-block at $l_k$, $c[l_k ..)$ begins with $\phi_n(U) s_n = s_n^d s_{n-1} s_n$. By Lemma A of [law.sturmian-copy-factorisations](../laws/sturmian-copy-factorisations.md), this prefix has period $p_n$ on its first $i_{n+1} = p_{n+1} + p_n - 2$ letters and breaks at offset $i_{n+1}$. For a $V$-block at $l_k$, $c[l_k ..)$ begins with $s_n \cdot \phi_n(U) s_n$, extending the $p_n$-period by exactly $p_n$ letters to offset $i_{n+1} + p_n$, where it breaks. In both cases the length is $\ge i_{n+1} \ge 2 p_n$, and the prefix of length $2 p_n$ is $s_n^2$ (since $s_n$ is the prefix of length $p_n$ and period $p_n$ holds on length $\ge 2 p_n$).
- *Least period $p_n$.* By Fact F3 of [law.sturmian-copy-factorisations](../laws/sturmian-copy-factorisations.md), $s_n$ is primitive. If $s_n^2$ had a period $q < p_n$, then $q + p_n - 1 < 2 p_n$, so by [law.fine-wilf](../laws/fine-wilf.md) $\gcd(q, p_n) < p_n$ would be a period of $s_n$, contradicting primitivity. Thus every $[l_k, r_k)$ has least period $p_n$.
- *Left-maximality.* For $k = 0$, $l_0 = 0$ is trivially left-maximal. For $k \ge 1$, the letter immediately preceding block $k$ in $c^{(n)}$ is `b`, so $c[l_k - 1]$ is the last letter of $s_{n-1}$, whereas $c[l_k - 1 + p_n]$ is the last letter of $s_n$. From $s_j = s_{j-1}^{d_j} s_{j-2}$, the last letter of $s_j$ equals that of $s_{j-2}$; since $s_0 = a \ne b = s_{-1}$, the last letters of $s_n$ and $s_{n-1}$ differ (`(Alt)`). Thus $c[l_k - 1] \ne c[l_k - 1 + p_n]$.
- *Constant overlap and right-endpoint gaps.* If block $k$ is $U$, $r_k - l_{k+1} = (l_k + p_{n+1} + p_n - 2) - (l_k + p_{n+1}) = p_n - 2$. If block $k$ is $V$, $r_k - l_{k+1} = (l_k + p_{n+1} + 2 p_n - 2) - (l_k + p_{n+1} + p_n) = p_n - 2$. Hence $r_k = l_{k+1} + p_n - 2$ for every $k \ge 0$, which immediately gives $r_{k+1} - r_k = l_{k+2} - l_{k+1} \in \{p_{n+1}, p_{n+1} + p_n\}$.
- *Completeness (no other maximal $p_n$-run exists in $c$).* Let $[l, r)$ be any maximal run of period $p_n$ in $c$ ($r - l \ge 2 p_n$). Let $l_k$ be the largest start in $\{l_0, l_1, \dots\}$ with $l_k \le l$ (well-defined since $l_0 = 0$). If $r \le r_k$, then $[l, r) \subseteq [l_k, r_k)$, so maximality forces $[l, r) = [l_k, r_k)$. Otherwise $r > r_k$. Because $c[r_k] \ne c[r_k - p_n]$ and $[l, r)$ has period $p_n$, $[l, r)$ cannot contain both $r_k - p_n$ and $r_k$, so
  $$l > r_k - p_n = (l_{k+1} + p_n - 2) - p_n = l_{k+1} - 2.$$
  Together with $l < l_{k+1}$ (maximality of $l_k$), this leaves only $l = l_{k+1} - 1$. But left-maximality of $[l_{k+1}, r_{k+1})$ proved $c[l_{k+1} - 1] \ne c[l_{k+1} - 1 + p_n]$, contradicting that $[l, r)$ has period $p_n$ and length $\ge 2 p_n > p_n$.
- *Clause 3 (Fibonacci case $d_k \equiv 1$, $i = n + 2 \ge 4$).* Here $c^{(n)} = f$ begins `abaab... = U V ...`, so $l_0 = 0$, $r_0 = F_{i+2} - 2 = B(i+2)$, $l_1 = F_{i+1}$, and $r_1 = F_{i+1} + (F_{i+2} + F_i - 2) = F_{i+3} + F_i - 2 = A(i+4)$. Two consecutive short runs would mean `U U` preceded by `b` (or at $0$, where $f$ starts `UV`), i.e., `babab` in $f = \sigma(f)$ ($\sigma(a) = ab, \sigma(b) = a$); every `b` in $\sigma(f)$ ends $\sigma(a) = ab$, so `babab` forces `aaa` in the pre-image $f$, which is impossible since `aaa` would force `bb` in $f$. $\blacksquare$

*Boundary case $n = 1, d_2 = 1$.* When $n = 1$ and $d_2 = 1$, $i_2 = 2 p_1 + 1 - 2 = 2 p_1 - 1 < 2 p_1$, so $U$-blocks have exponent $< 2$ and drop out; only $V$-blocks yield maximal $p_1$-runs (with non-positive overlap, e.g. $p_1 = 2$ in $f$ has length-5 runs `ababa` with gaps 5 and 8).

---

## 2. Theorem 2: Exact run-boundary copy locator and sharp thresholds (independently-proved)

### Construction: `locate_copy_by_run_boundaries(T, L)`

**Data actually needed.** Given a text $T$ of length $N$ and a target copy length $L$ (for a Sturmian factor of directive $(d_1, d_2, \dots)$, e.g. Fibonacci $L \ge 14$):
1. Choose a convergent scale $p = p_n$ ($n \ge 1$, $i_{n+1} \ge 2 p_n$) with $L \ge L_{\mathrm{right}}(n) := p_{n+1} + 3 p_n$ (pick the **largest** such $n^*$ to minimise anchor density).
2. Compute the genuine maximal-run right-boundary table of $T$ at period $p$:
   $$\mathcal{R}_p(T) = \{ r \in \{2p, \dots, N - 1\} : (l, r, p) \text{ is a maximal run of least period } p \text{ in } T \}.$$
   This requires **only** the integer position $r$ and period $p$ — no rotation step $h$, no modular inverse $q = h^{-1} \bmod p$, no shift coordinate $k$, no intercept $\rho$, and no alignment with any external grammar or phrase parse.
3. For a query region $[i_2, i_2 + L)$ (or across all pairs $r_1 < r_2$ in $\mathcal{R}_p(T)$), pair each anchor $r_2 \in \mathcal{R}_p(T) \cap [i_2 + 2p, i_2 + L - 1]$ with earlier anchors $r_1 \in \mathcal{R}_p(T)$ ($r_1 < r_2$), and extend maximally left (`LCS`) and right (`LCP`) in $T$ from $(r_1, r_2)$ to obtain the copy $[r_1 - \ell_L, r_1 + \ell_R) = [r_2 - \ell_L, r_2 + \ell_R)$.

*Direct #159 specialisation (zero scanning when comparing $T^k f$ against $f$).* If $T[0..)$ is a prefix of $f$ and occurrence 2 lies in $T^k f$ ($k \ge 2$), even inside #159's pre-synchronisation transient $[k, B(M+1))$, any fully-interior maximal $F_i$-run $[l_2, r_2)$ ($i \ge 4$) in $T^k f$ maps directly to an earlier copy in $f$ from its length alone: short ($F_{i+2} - 2$) aligns $r_2 \mapsto B(i+2)$ (copy starting at $0$), and long ($F_{i+2} + F_i - 2$) aligns $r_2 \mapsto A(i+4)$ (copy starting at $F_{i+1}$).

### Correctness, sharpness, and anchor count

**Theorem 2.** Let $T$ be any finite word containing two occurrences $T[i_1, i_1 + L) = T[i_2, i_2 + L) = v$ ($i_1 < i_2$) of a finite factor $v$ of **any** Sturmian word $w$ of directive $(d_1, d_2, \dots)$ (characteristic or arbitrary intercept $\rho$), with arbitrary flanking letters outside both occurrences and arbitrary phrase/grammar boundaries. Let $n \ge 1$ satisfy $i_{n+1} \ge 2 p_n$.

1. **Guaranteed context-invariant anchor survival.** Whenever
   $$L \ge L_{\mathrm{right}}(n) := p_{n+1} + 3 p_n = (d_{n+1} + 3) p_n + p_{n-1}$$
   (for Fibonacci, $L \ge F_{i+2} + 2 F_i$, $i = n + 2 \ge 4$, starting at $L \ge 14$ for $p = 3$), there exists an offset $\delta \in [2 p_n, L - 1]$ such that **both** $r_1 = i_1 + \delta$ and $r_2 = i_2 + \delta$ belong to $\mathcal{R}_{p_n}(T)$. Extending left and right from $(r_1, r_2)$ recovers a copy containing $[i_1, i_1 + L) = [i_2, i_2 + L)$ (length $\ge L$) at exact alignment $r_2 - r_1 = i_2 - i_1$.
2. **Exact integer sharpness.** For every such $n$, there exists a factor $v$ of $c$ of length $L_{\mathrm{right}}(n) - 1$ containing **zero** context-invariant $p_n$-run right boundaries (no $r_k$ of $c$ lies in $[x + 2 p_n, x + L - 1]$).
3. **Fibonacci anchor count and density.** In the Fibonacci case ($d_k \equiv 1$), for every $L \ge 14$, let $i^* \ge 4$ be maximal with $F_{i^* + 2} + 2 F_{i^*} \le L$. Then $v$ contains **at least $1$ and at most $3$** context-invariant $F_{i^*}$-run right boundaries, $F_{i^*} = \Theta(L)$ ($L / F_{i^*} < \varphi^3 + 2\varphi \approx 7.472$ asymptotically), and any Fibonacci region of $T$ of length $N$ contributes at most $\lceil N / F_{i^*+1} \rceil + 1 = O(N / L)$ anchors to $\mathcal{R}_{F_{i^*}}(T)$.

*Proof.*
1. Every finite factor of a Sturmian word $w$ of slope $\alpha$ is a factor of the characteristic word $c$ of the same slope ([law.sturmian-characterisations](../laws/sturmian-characterisations.md)), so $v = c[x, x + L)$ for some $x \ge 0$. Consider the interval $I = [x + 2 p_n, x + L - 1]$ and the sequence $r_0 < r_1 < \dots$ of maximal $p_n$-run right endpoints of $c$ from Theorem 1.
   - If $x + 2 p_n \le r_0$: since $r_0 = i_{n+1} = p_{n+1} + p_n - 2 < p_{n+1} + 3 p_n - 1 \le x + L - 1$, we have $r_0 \in I$.
   - If $x + 2 p_n > r_0$: let $r_k$ be the largest right endpoint strictly less than $x + 2 p_n$. By Theorem 1(2), $r_{k+1} - r_k \le p_{n+1} + p_n$, so
     $$x + 2 p_n \le r_{k+1} \le (x + 2 p_n - 1) + (p_{n+1} + p_n) = x + L_{\mathrm{right}}(n) - 1 \le x + L - 1,$$
     hence $r_{k+1} \in I$.

   Put $r = r_0$ or $r_{k+1}$ accordingly, and set $\delta = r - x \in [2 p_n, L - 1]$. Then:
   - $[r - 2 p_n, r) \subseteq [x, x + L)$ lies entirely inside $v$ and equals $u u$ where $u$ is a conjugate of the primitive word $s_n$ (Theorem 1(1)); by Fine–Wilf, $u u$ has least period $p_n$.
   - $r \le x + L - 1$ lies inside $v$, so the break $v[\delta] = c[r] \ne c[r - p_n] = v[\delta - p_n]$ lies inside $v$.

   In any embedding $T[i, i + L) = v$, the maximal $p_n$-periodic run in $T$ extending $T[i + \delta - 2 p_n, i + \delta)$ to the left cannot cross $i + \delta$ to the right (because $T[i + \delta] \ne T[i + \delta - p_n]$), and its least period cannot be $< p_n$ (since its suffix $u u$ already has least period $p_n$) nor $> p_n$ (since it has period $p_n$). Therefore $i + \delta \in \mathcal{R}_{p_n}(T)$ independently of all letters of $T$ outside $[i, i + L)$. Applying this at $i = i_1$ and $i = i_2$ gives $r_1, r_2 \in \mathcal{R}_{p_n}(T)$ with $r_2 - r_1 = i_2 - i_1$; extending left and right from $(r_1, r_2)$ matches at least $\delta$ letters left and $L - \delta$ letters right, recovering $[i_1, i_1 + L) = [i_2, i_2 + L)$.
2. By Theorem 1, $V$ occurs in $c^{(n)}$, so there exists $k \ge 0$ with $l_{k+2} - l_{k+1} = p_{n+1} + p_n$, giving $r_{k+1} - r_k = p_{n+1} + p_n$. Set $a = r_k - 2 p_n + 1 \ge 1$ (since $r_k \ge r_0 = i_{n+1} \ge 2 p_n$) and $b = r_{k+1}$. Then $v = c[a, b)$ has length $b - a = (r_{k+1} - r_k) + 2 p_n - 1 = L_{\mathrm{right}}(n) - 1$, and $[a + 2 p_n, b - 1] = [r_k + 1, r_{k+1} - 1]$ contains no $r_j$.
3. For Fibonacci, maximality of $i^* \ge 4$ gives $L \le F_{i^*+3} + 2 F_{i^*+1} - 1$, so the interval $[x + 2 F_{i^*}, x + L - 1]$ has width at most $L - 2 F_{i^*} - 1 \le F_{i^*+3} + 2 F_{i^*-1} - 2$. By Theorem 1(3), consecutive gaps in $r_{k+1} - r_k \in \{F_{i^*+1}, F_{i^*+2}\}$ never take $F_{i^*+1}$ twice in a row. Hence any $4$ right boundaries ($3$ gaps) span at least $2 F_{i^*+1} + F_{i^*+2} = F_{i^*+3} + F_{i^*+1}$. Since $F_{i^*+1} = F_{i^*} + F_{i^*-1} > 2 F_{i^*-1}$ for all $i^* \ge 4$, no $4$ right boundaries fit, giving $1 \le \text{count} \le 3$. $\blacksquare$

*Symmetric note (fully-interior runs).* If one requires **both** endpoints of a single maximal $p_n$-run to lie strictly inside $v$ ($i + 1 \le l$ and $r \le i + L - 1$, as needed to read the run's full length short vs. long), the exact threshold is $L_{\mathrm{full}}(n) = 2(p_{n+1} + p_n) - p_n - 1 = 2 p_{n+1} + p_n - 1$? In the Fibonacci case, across an `(L, L)` pair $r_{k+1} - l_k = F_{i+2} + (F_{i+2} + F_i - 2) = 2 F_{i+2} + F_i - 2$, so the exact threshold is $2 F_{i+2} + F_i - 1$ (checked in `LOG.md` exploration). One-sided right-boundary anchoring is strictly cheaper by $F_{i+2} - F_i - 1 = F_{i+1} - 1$.

---

## 3. Worked example: a 51-letter copy missed by whole grammar tokens

Take #159's smallest forced-phrase shift $k = 2$ up to $B(10) = 53$:
$$U = f[0, 53), \qquad V = T^2 f[0, 51) = f[2, 53), \qquad T = U \cdot \texttt{bba} \cdot V \quad (|T| = 107).$$
Explicitly:
- $U = \texttt{abaababaabaababaababaabaababaabaababaababaabaababaaba}$ (positions $0..52$),
- separator $\texttt{bba}$ at positions $53..55$,
- $V = \texttt{aababaabaababaababaabaababaabaababaababaabaababaaba}$ (positions $56..106$).

Since $T[1] = b \ne a = T[55]$ and $V$ ends at $|T|$, the exact maximal shared copy between $U$ and $V$ is $T[2, 53) = T[56, 107) = f[2, 53)$ of length **$51$** (alignment shift $54$).

### What whole-token grammar/phrase matchers find (all miss the 51-letter copy)

| Tokenisation of $U$ and $V$ | Boundaries in $f$-coords inside $[2, 53)$ | Longest shared whole token | Longest aligned whole token at shift 54 |
|---|---|---|---|
| **Chunked s-factorisation** (#159: $B$-chain vs $A$-chain) | $U$: `3, 6, 11, 19, 32` ($B(5)..B(9)$)<br>$V$: `3, 4, 5, 8, 14, 24` ($A(7)..A(9)$) | `aba` (len 3, misaligned: `[3,6)` vs `[5,8)`) | `a` (len 1 at `[2,3)`); $V$'s 29-letter forced phrase `f[24, 53)` straddles $B(9) = 32$ |
| **Greedy Fibonacci-word SLP** ($s_k$ dictionary) | $U$: `{34, 47, 52}`<br>$V$: `{3, 6, 7, 8, 16, 19, 20, 21, 42, 50}` | none of length $> 1$ (interior cuts disjoint) | `0` (none) |
| **Chunked RePair grammar** (top-level nonterminals) | $U$: `X5(21), X5(21), X3(8), X1(3)`<br>$V$: `X5'(21), X5'(21), X3'(8), a(1)` | **none of any length** (`0` shared tokens) | `0` (none) |

### What `locate_copy_by_run_boundaries(T, 51)` finds

- **Guaranteed scale $p = F_6 = 8$** (Theorem 2: $L = 51 \ge L_{\mathrm{right}}(6) = F_8 + 2 F_6 = 37$, and $51 < L_{\mathrm{right}}(7) = 60$):
  The maximal $8$-runs in $T$ are $(0, 19)$, $(13, 40)$, $(34, 53)$, $(56, 73)$, $(67, 94)$, $(88, 107)$.
  Thus $\mathcal{R}_8(T) = \{19, 40, 53, 73, 94\}$ — **only 5 anchors** in the entire 107-letter text!
  Notice that $19 = B(8)$ and $40 = A(10)$ are literally #159's two chain points, and their shifted counterparts are $73 = 19 + 54$ and $94 = 40 + 54$.
  Extending left and right from **either** `(19, 73)` **or** `(40, 94)` recovers the exact 51-letter copy `T[2, 53) == T[56, 107)`!
- **Next scale $p = F_7 = 13$:** $\mathcal{R}_{13}(T) = \{32, 54, 86\}$ (**only 3 anchors**); the single aligned pair `(32, 86)` ($B(9)$) immediately extends to the exact 51-letter copy.

---

## 4. What fails off the Fibonacci-shift family (Theorem 3 and exact witnesses)

### F1. Pre-synchronisation transients and non-shift Sturmian intercepts (scope of #159 vs. Theorem 2)

- **Raw s-phrases of #159 fail on transients.** For every $m \ge 7$, $A(m) = F_{m-1} + F_{m-4} - 2 < F_{m-1} + F_{m-2} - 2 = B(m) < F_m + F_{m-3} - 2 = A(m+1)$ (since $F_{m-3} \ge 2$). By Theorem 10 of [law.sturmian-copy-factorisations](../laws/sturmian-copy-factorisations.md), every $A$-phrase $[A(m), A(m+1))$ and the last forced phrase $[A(M), B(M+1))$ of $T^k f$ ($k \ge 2$) straddle a $B$-boundary of $f$; matching whole s-phrases misses copies of length up to $F_{M+1} - 2 - k$ (as large as $(\varphi^6 - 1)(k+1)$).
- **Non-shift Sturmian words of Fibonacci slope.** For $\alpha = (3 - \sqrt{5})/2$ and $\rho = 1/2$, $1/2 \notin \mathbb{Z}\alpha + \mathbb{Z}$ (otherwise $\sqrt{5}$ would be rational), so the mechanical word $s_{\alpha, 1/2}$ is not $T^k f$ for any $k \ge 0$ (checked: $s_{\alpha, 1/2}[0..1500)$ agrees with $T^{304} f$ to index $1291$, diverges at $1291$, and matches no $T^k f$ for $k < 1000$). Even $b \cdot f$ has $0$ forced s-phrases on length $500$, so #159's shift-synchronisation statement does not apply. **By contrast, Theorem 2 still succeeds with 0 changes** (50/50 embedded copies recovered on $s_{\alpha, 1/2}$), because it depends only on the factor language.

### F2. High partial quotients ($d_{n+1} \gg 1$) in general Sturmian words: scale collapse and duality with #158

**Theorem 3 (High-partial-quotient plateau starvation; independently-proved).** Let $c$ be a characteristic Sturmian word with directive $(d_1, d_2, \dots)$, and let $n \ge 0$ with $d_{n+1} \ge 2$ (for $n = 0$, $d_1 \ge 2$). Consider the plateau factor $v = c[p_n, i_{n+1})$ of length $L = d_{n+1} p_n + p_{n-1} - 2$ (for $n = 0$, $v = a^{d_1}$ of length $d_1$). Then:
1. $v$ contains **zero** context-invariant maximal-run boundaries (left or right, with $2p$-square inside $v$) of any least period $p \ge p_n$.
2. Every strictly interior maximal run of $v$ has least period
   $$p < p_n \le \frac{L + 2}{d_{n+1}},$$
   and at $n = 0$ ($v = a^{d_1}$) $v$ contains **zero** strictly interior maximal runs of **any** period.

*Proof.* By Lemma A of [law.sturmian-copy-factorisations](../laws/sturmian-copy-factorisations.md), $c[0, i_{n+1})$ has period $p_n$, so $v$ itself has period $p_n$.
- Any subfactor $u$ of $v$ of length $\ge 2p$ with $p > p_n$ inherits period $p_n < p$ from $v$, so its least period is $\le p_n < p$; hence $v$ contains no maximal run of least period $p > p_n$.
- At $p = p_n$, any $p_n$-periodic run inside $v$ extends across the entire factor $v$ (and in $c$ extends left to $0 < p_n$ and right to $i_{n+1}$), so its only maximal run in $v$ is the whole-word spanning run $(0, |v|)$ with neither endpoint strictly inside $v$.
- At $n = 0$, $p_0 = 1$, so no period $p < 1$ exists. $\blacksquare$

*Ambient caveat (semi-convergent straddlers).* In the ambient word $c$, the next overlapping $p_n$-run (starting at $i_{n+1} - (p_n - 2)$) and semi-convergent runs of periods $p_{n-1} + j p_n$ ($1 \le j < d_{n+1}$) have left endpoints inside $(p_n, i_{n+1})$, but their $2p$-squares cross $i_{n+1}$ and are destroyed by changing the right flank (`check2.out`, C6r).

*Exact duality with #158.* Theorem 2's threshold ratio $L_{\mathrm{right}}(n) / p_n = d_{n+1} + 3 + p_{n-1}/p_n$ shows why bounded partial quotients ($d_k \le D$, especially Fibonacci $D = 1$) preserve scale-proportional anchoring $p_{n^*} = \Theta_D(L)$, whereas large $d_{n+1} \to \infty$ opens an arbitrarily wide starvation gap $[2 p_n, d_{n+1} p_n)$. Precisely on those high-exponent plateaus $s_n^{d_{n+1}}\dots$ — which are long Christoffel periodic runs — external run boundaries vanish from the interior, and #158's two interior Christoffel critical cuts take over.

### F3. Non-Sturmian binary words: root/phase multiplicity and period-starved words

1. **Loss of unique root and phase alignment.** Theorem 1's unique-root invariant (`roots = 1` per period) fails immediately off Sturmian words. In binary Thue–Morse (`tm[:512]`), every period $p \in \{1, 2, 3, 4, 6, 8, 12, 16, 24, 32\}$ has **2** distinct roots (complementary under $a \leftrightarrow b$; e.g. `aab`/`bba` at $p = 3$ are not even conjugate, while `abba`/`baab` at $p = 4$ are conjugate at different phases). More generally, in $W_{\mathrm{phase}} = \texttt{bb}\,\texttt{abaaba}\,\texttt{bbb}\,\texttt{baabaa}\,\texttt{aaa}\,\texttt{aabaab}\,\texttt{aa}$, a single binary conjugacy class at $p = 3$ produces maximal $3$-run right boundaries at **all three** phases mod $3$ (`aba`, `baa`, `aab`), so bare `(r, p)` matching without root/context verification generates false-phase pairings.
2. **Large-period starvation over a binary alphabet.** Even over $\{a, b\}$, arbitrarily long repeated copies need not contain any run of period $\ge 3$ (when cubes are allowed, avoiding 4th powers) or $\ge 4$ (even cube-free): `check2.out` (C7r) exhibits explicit length-120 binary witnesses with (a) no `aaaa`/`bbbb` and **0** squares of any period $p \ge 3$ (embedded length-120 copy has 0 interior anchors at $p \ge 3$), and (b) no `aaa`/`bbb` and **0** squares of any period $p \ge 4$. (By exhaustive DFS in C7r, the longest binary cube-free word with no square of period $\ge 3$ has length **72**.)

### F4. Ternary square-free words: complete run starvation (0 anchors of any period)

Let $t_{\mathrm{TM}}$ be the binary Thue–Morse word (overlap-free) and let $p_0 < p_1 < \dots$ be the positions of `a` in $t_{\mathrm{TM}}$. Because $t_{\mathrm{TM}}$ avoids `aaa` and `bbb`, the gap word $g[j] = p_{j+1} - p_j \in \{1, 2, 3\}$ is ternary.

**Proposition (complete starvation; independently-proved).** $g$ contains **no** square of any period $p \ge 1$. Consequently, for any length $L \ge 1$, two occurrences of $g[0, L)$ in $T = g[0, L) \cdot \texttt{aa} \cdot g[0, L)$ contain **zero** interior maximal runs of **any** period $p \ge 1$, so run-boundary localisation emits 0 anchors.

*Proof.* If $g[j..j+k) = g[j+k..j+2k)$ ($k \ge 1$), let $u = t_{\mathrm{TM}}[p_j .. p_{j+k})$. Since $u$ starts with `a` and its `b`-runs are uniquely determined by the gaps $g[j..j+k)$, we have $t_{\mathrm{TM}}[p_j .. p_{j+2k}] = u \, u \, a$, which is an overlap in $t_{\mathrm{TM}}$ (since $u$ begins with `a`), contradicting overlap-freeness of $t_{\mathrm{TM}}$. $\blacksquare$

### Contrast with #158 O5 (standard episturmian / Tribonacci words; computational-evidence)

In [synthesis-98ca0d](../derivations/2026-12-08-explore--synthesis-98ca0d.md) (O5), Christoffel critical-cut minimality is strictly binary and fails on every 3- and 4-letter standard episturmian root checked (e.g. `0102` has all 4 cuts critical). By contrast, on the 3-letter Tribonacci word `t[:600]` (`check.out`, C7), every observed maximal-run period $p \le 100$ (14 periods: $1, 2, 3, 4, 6, 7, 11, 13, 20, 24, 37, 44, 68, \dots$) still has a **unique root** (`roots = 1`), suggesting that bounded-partial-quotient run-boundary uniqueness extends to standard episturmian words (computational observation only; unproved here).

---

## 5. Checks (`research/word-structures/fibonacci-run-boundary-copy-localisation/`)

- **Frozen run (`check.py` -> `check.out`, 12.82 s):** C1 (1501 complete Fibonacci runs for $i = 4..12$, 0 non-Fibonacci periods in $f[:2000]$), C2 (375 Sturmian words, 1832 convergent levels, 92 990 runs), C3 (2500 survival tests across all 4 flanks, 7/7 sharpness witnesses, 3600 anchor-count checks with max count 3), and C5 (107-letter worked example) all passed with **0 failures**; all **3/3 mutants** (M1 threshold $-1$, M2 $A$-chain $+1$, M3 overlap $+1$) were caught.
- **Three diagnosed rule defects kept in frozen `check.out` and repaired in post-freeze `check2.py` -> `check2.out` (0 failures, 0.99 s):**
  1. C4 had 1 failure from testing `occ_in_f5000 == -1` on $s_{\alpha, 1/2}[0..500)$ (every finite Sturmian factor of slope $\alpha$ occurs in $f$; `C4r` confirms divergence from $T^{304} f$ at index $1291$ and 0 matches in $T^k f$ for $k < 1000$, plus 50/50 copy recovery).
  2. C6 had 4 failures from checking `all_maximal_runs(v)` without excluding the whole-word spanning run $(0, |v|)$ at $p = 5$ (`C6r` verifies 0 strictly interior runs of period $\ge 5$, and also confirms that all ambient runs in $c$ with boundary inside $(p_3, i_4)$ are context-dependent $2p$-square straddlers destroyed by flanking with `bbb`).
  3. C7 had 1 failure because binary cube-free words avoiding squares of period $\ge 3$ terminate at exact maximum length $72$ (`C7r` verifies max length $72$ and builds length-120 witnesses for both 4th-power-free avoiding $p \ge 3$ and cube-free avoiding $p \ge 4$).
- **Not done:** No second reader; no general proof of the Tribonacci / episturmian unique-root observation; no literature search on Sturmian run-boundary indexing (maximal runs of Fibonacci/Sturmian words themselves are classical; their use here as a minimal-data constructive copy locator bridging #159 and #158 is derived self-containedly from the library records).
