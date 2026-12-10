+++
id = "law.sturmian-shift-copy-synchronisation"
kind = "law"
notation = "Binary alphabet {a, b} for Sturmian words; arbitrary finite alphabet Sigma for Theorem 5. Standard sequence s_{-1} = b, s_0 = a, s_n = s_{n-1}^{d_n} s_{n-2} (d_n >= 1); characteristic Sturmian word c = lim s_n; p_n = |s_n|; i_n = p_n + p_{n-1} - 2 (n >= 1); Phi_n = c[i_n, i_{n+1}) of length d_{n+1} p_n; Fibonacci word f has d_n = 1 and B(m) = F_m - 2 = i_{m-3}. T is the shift; positions of u = T^k c are written in c-coordinates (u[x] sits at X = x + k). Extended window W~_m = [k + p_m, p_{m+1} - 2] (m >= 2). A maximal run (a, b, p) of w has b - a >= 2p, least period p, and breaks at a - 1 (when a >= 1) and b (when b <= |w| - 1)."
standing = "independently-proved (Theorems 1, 2, 3, 4, 5 and the boundary-bleeding and square-free parts of Theorem 6; complete self-contained proofs below using only definitions and already-proved lemmas of law.sturmian-copy-factorisations and law.fine-wilf; second-read 2026-12-10: Theorems 1–5 re-derived against the pinned dependencies; a false global-run claim in the surrounding duality discussion was removed, and the run-locator input contract clarified; see the review receipt below); computational-evidence (K1-K5, K7, K9, K10 in research/word-structures/sturmian-shift-copy-synchronisation/ with 0 failures on all proved clauses; K3's original non-overlapping sub-clause was refuted on 269 cases and replaced by Theorem 4, verified by K10 with 0 unaccounted cases across 1,025 pairs; Thue-Morse and Tribonacci shift behaviours in Theorem 6 are computational evidence only on finite prefixes)"
statement = "(1) General Lemma P' and P: for every characteristic Sturmian word c(d_1, d_2, ...) and n >= 1, the least period of c[0, N) is p_n for all i_n < N <= i_{n+1}, and the occurrences of c[0, p_n - 1) in (0, p_{n+1}) are exactly r*p_n (1 <= r <= d_{n+1}). (2) General Sturmian shift synchronisation: for every k >= 0, let m_0 >= 3 be least with p_{m_0 - 2} >= k + 2 and M_bound = m_0 if d_{m_0 + 1} >= 2 else m_0 + 1; the overlapping s-factorisation of T^k c enters W~_{m*} at a least m* >= 2 with p_{m*} >= k + 2 and m* <= M_bound, ends that phrase at i_{m* + 1}, and thereafter equals Phi_n = c[i_n, i_{n+1}) (forced iff d_{n+1} >= 2). Consequently, T^k c has infinitely many forced overlapping s-phrases iff d_n >= 2 infinitely often (proving Conjecture 6 of law.sturmian-copy-factorisations for all shifts T^k c). (3) Refutation of Conjecture 6 for general Sturmian words of slope 1/phi^2: w_+ = ab*f and w_- = ba*f are Sturmian words with L(w_pm) = L(f) whose overlapping s-phrases from B(5) resp. B(6) onward are [B(2r+1), B(2r+3)) resp. [B(2r), B(2r+2)), every one forced, with z_s^no - z_s = Omega(log N). (4) Mersenne persistence and reset for non-overlapping s-factorisation: a phase defect r (1 <= r <= p_{n-1} - 2 - k) at i_n - r persists unchanged across level n + 1 iff d_{n+1} = 2^t - 1 is Mersenne, and resets to r = 0 at i_{n+1} for every non-Mersenne d_{n+1}; for d_1 >= 3, d_n = 1 (n >= 2), T^1 c stays permanently shifted at i_m - 1 forever. (5) Parse-independent run-break copy localisation: any maximal run u[a, b) of least period p with a >= 1 or b <= L - 1 preserves its interior break in any ambient text T under any phrase or grammar parse; anchor-and-extend from maximal run breaks recovers the exact maximal copy across disjoint s-phrase and Re-Pair grammar boundaries, complementing #158's periodic Christoffel critical cuts when high partial quotients suppress interior period-p_n breaks. (6) Exact failure modes off the families: boundary-bleeding spanning runs, non-overlapping Mersenne shifts, non-shift Sturmian intercepts ab*f and ba*f, ternary square-free words (0 maximal runs), and (computational) Thue-Morse shifts (0/32 synchronise with t; contrast Tribonacci shifts 50/50)."
hypotheses = ["Theorems 1, 2, 4: characteristic Sturmian words c(d_1, d_2, ...) with every d_n >= 1 and shifts T^k c with k >= 0", "Theorem 3: Fibonacci word f (d_n = 1) and its Sturmian left extensions ab*f, ba*f", "Theorem 5: finite words T over any finite alphabet Sigma, exact access to T and a complete maximal-run table with least periods; locator requires at least one non-spanning maximal run (a >= 1 or b <= L - 1) inside the repeated factor u", "Theorem 6: Thue-Morse (k <= 32, prefix 20 000) and Tribonacci (k <= 50, prefix 6 000) shift statements are finite computational observations, not proofs"]
sources = [
  "library/laws/sturmian-copy-factorisations.md (at 2fc2a18f827b4d18e74e5f7db1d83067457ebe52): F1-F4, Lemmas A, B, C, E, Theorems 1-3, 8, 10, (Pairs), Conjecture 6",
  "library/derivations/2026-12-08-explore--synthesis-98ca0d.md (at 2fc2a18f827b4d18e74e5f7db1d83067457ebe52): Christoffel two critical cuts T1, T2, C4, O5",
  "library/laws/copy-and-factor-complexity.md (at 2fc2a18f827b4d18e74e5f7db1d83067457ebe52): overlapping and non-overlapping s-factorisations, forced phrases, T1-T5",
  "library/laws/fine-wilf.md (at 2fc2a18f827b4d18e74e5f7db1d83067457ebe52): Fine-Wilf periodicity lemma",
  "Investigation evidence: research/word-structures/sturmian-shift-copy-synchronisation/ (LOG.md, sam.c, check.py, check.out, diag.py, diag.out, check2.py, check2.out, check3.py, check3.out, findings.tsv)"
]
dependencies = ["library/laws/sturmian-copy-factorisations.md", "library/derivations/2026-12-08-explore--synthesis-98ca0d.md", "library/laws/copy-and-factor-complexity.md", "library/laws/fine-wilf.md"]
evidence = ["research/word-structures/sturmian-shift-copy-synchronisation/LOG.md", "research/word-structures/sturmian-shift-copy-synchronisation/sam.c", "research/word-structures/sturmian-shift-copy-synchronisation/check.py", "research/word-structures/sturmian-shift-copy-synchronisation/check.out", "research/word-structures/sturmian-shift-copy-synchronisation/diag.py", "research/word-structures/sturmian-shift-copy-synchronisation/diag.out", "research/word-structures/sturmian-shift-copy-synchronisation/check2.py", "research/word-structures/sturmian-shift-copy-synchronisation/check2.out", "research/word-structures/sturmian-shift-copy-synchronisation/check3.py", "research/word-structures/sturmian-shift-copy-synchronisation/check3.out", "research/word-structures/sturmian-shift-copy-synchronisation/findings.tsv"]
+++

# Sturmian shift copy-boundary synchronisation, run-break copy localisation, and exact failure modes

This record follows up PR #159 ([law.sturmian-copy-factorisations](sturmian-copy-factorisations.md), Theorems 8 and 10) and PR #158 ([synthesis-2026-12-08-christoffel-critical-residues](../derivations/2026-12-08-explore--synthesis-98ca0d.md)) on the constructive question: *when two occurrences of a long factor sit under different phrase or grammar boundaries, can Sturmian copy-boundary synchronisation or run-boundary data locate the exact earlier copy, what minimal data is needed, and what fails off those families?*

Four main results emerge:

1. **General Sturmian shift synchronisation (Theorems 1–2):** #159's Fibonacci shift synchronisation extends to **every** characteristic Sturmian word $c = c(d_1, d_2, \dots)$ and every shift $k \ge 0$, with an extended window $\widetilde{W}_m = [k + p_m, \; p_{m+1} - 2]$ that sharpens the bound by one level whenever $d_{m_0+1} \ge 2$. This proves Conjecture 6 of [law.sturmian-copy-factorisations](sturmian-copy-factorisations.md) for all shifts $T^k c$ of all slopes.
2. **Refutation of Conjecture 6 for general Sturmian words of slope $1/\varphi^2$ (Theorem 3):** The Sturmian left extensions $w_+ = ab \cdot f$ and $w_- = ba \cdot f$ have the exact same language and slope $1/\varphi^2$ as the Fibonacci word $f$, yet jump two levels per phrase (`[B(2r+1), B(2r+3))` and `[B(2r), B(2r+2))`), giving infinitely many forced s-phrases and $z_s^{\text{no}} - z_s = \Omega(\log N)$.
3. **Mersenne persistence and reset for non-overlapping s-factorisation (Theorem 4):** Unlike the overlapping s-factorisation, the non-overlapping s-factorisation of $T^k c$ can fail to synchronise with $c$ **forever**. A phase defect $r$ at $i_n - r$ persists across level $n + 1$ when $d_{n+1} = 2^t - 1$ is a Mersenne number ($1, 3, 7, \dots$), and resets to $0$ at $i_{n+1}$ at the first non-Mersenne partial quotient.
4. **Parse-independent run-break copy localisation and exact failure modes (Theorems 5–6):** Matching same-period interior maximal-run breaks (`a >= 1` or `b <= L - 1`) and extending left/right recovers the exact maximal copy across disjoint s-phrase and Re-Pair grammar boundaries — witnessed on small binary words of lengths 44 and 56 with zero shared interior s-phrase boundaries and zero aligned Re-Pair top-level tokens — while failing cleanly on boundary-bleeding spanning runs, ternary square-free words, and (at period $p_n$) inside high-quotient purely periodic Sturmian runs where #158's two Christoffel critical cuts provide phase information.

Every proof below uses only definitions and already-proved facts from [law.sturmian-copy-factorisations](sturmian-copy-factorisations.md) (F1–F4, Lemmas A and B, Theorems 1–3, `(Pairs)`) and [law.fine-wilf](fine-wilf.md).

---

## 1. General Lemma P' and General Lemma P (independently-proved; checked K1, K2)

Let $c = c(d_1, d_2, \dots)$ ($d_j \ge 1$) be any characteristic Sturmian word with standard lengths $p_0 = 1$, $p_1 = d_1 + 1 \ge 2$, $p_n = d_n p_{n-1} + p_{n-2}$ ($n \ge 1$), and prefix-run breaks $i_n = p_n + p_{n-1} - 2$ ($n \ge 1$). Note that $\gcd(p_n, p_{n-1}) = 1$ for all $n \ge 1$ (since $p_0 = 1$), $i_{n+1} = i_n + d_{n+1} p_n$, and the last letter of $s_n$ is $a$ for even $n$ and $b$ for odd $n$ (since $s_0 = a$, $s_1 = a^{d_1} b$, and $s_n = s_{n-1}^{d_n} s_{n-2}$ ends like $s_{n-2}$), giving:

- **(Alt)** $c[p_n - 1] \neq c[p_{n+1} - 1]$ for every $n \ge 0$.

**Theorem 1a (General Lemma P': least periods of prefixes of $c$).** For every $n \ge 1$ and every $N$ with $i_n < N \le i_{n+1}$, the least period of $c[0, N)$ is $p_n$.

*Proof.* By Lemma A of [law.sturmian-copy-factorisations](sturmian-copy-factorisations.md), $p_n$ is a period of $c[0, N)$ and $p_{n-1}$ is a period of $c[0, i_n)$ (for $n \ge 2$).

- *Case $n = 1$:* $i_1 = d_1$, $p_1 = d_1 + 1$, and $N \ge d_1 + 1$, so $c[0, N)$ begins with $a^{d_1} b$. Any period $g$ with $1 \le g \le d_1$ would force $b = c[d_1] = c[d_1 - g] = a$, contradiction.
- *Case $n \ge 2$:* Here $p_{n-1} \ge p_1 \ge 2$, $\gcd(p_n, p_{n-1}) = 1$, and $i_n = p_n + p_{n-1} - 2 \ge p_n$. Suppose $1 \le g < p_n$ is a period of $c[0, N)$.
  - If $g \le p_{n-1}$, then $g + p_n - \gcd(g, p_n) \le p_{n-1} + p_n - 1 = i_n + 1 \le N$. By Fine–Wilf, $\gcd(g, p_n) < p_n$ is a period of $s_n = c[0, p_n)$, contradicting primitivity (F3).
  - If $p_{n-1} < g < p_n$, put $d = p_n - g$, so $1 \le d < p_n - p_{n-1}$. For every $0 \le x < N - p_n$, both $g$ and $p_n$ are periods of $c[0, N)$, so $c[x + d] = c[x + d + g] = c[x + p_n] = c[x]$. Thus $c[0, N - g)$ has period $d$. Put $L_1 = \min(N - g, i_n)$. Since $N \ge p_n + p_{n-1} - 1$, $N - g \ge p_{n-1} + d - 1$; and since $d < p_n - p_{n-1} < p_n - 1$, $p_{n-1} + d - 1 < p_n + p_{n-1} - 2 = i_n$. Hence $L_1 \ge p_{n-1} + d - 1 \ge p_{n-1} + d - \gcd(p_{n-1}, d)$. On $c[0, L_1)$, both $p_{n-1}$ and $d$ are periods, so Fine–Wilf and primitivity of $s_{n-1}$ (F3) force $p_{n-1} \mid d$. In particular $d \ge p_{n-1}$, so $g = p_n - d \le p_n - p_{n-1}$, giving $g + p_{n-1} - \gcd(g, p_{n-1}) \le p_n - 1 < i_n$. Applying Fine–Wilf to $g$ and $p_{n-1}$ on $c[0, i_n)$ yields $p_{n-1} \mid g$. Therefore $p_{n-1} \mid (g + d) = p_n$, contradicting $\gcd(p_n, p_{n-1}) = 1$ and $p_{n-1} \ge 2$. ∎

**Theorem 1b (General Lemma P: prefix recurrences in $c$).** For every $n \ge 1$, the occurrences of $w_n = c[0, p_n - 1)$ at positions $q$ with $0 < q < p_{n+1}$ are exactly $q = r p_n$ for $r = 1, 2, \dots, d_{n+1}$.

*Proof.* For $1 \le r \le d_{n+1}$, $r p_n + (p_n - 1) \le (d_{n+1} + 1) p_n - 1 \le (d_{n+1} + 1) p_n + p_{n-1} - 2 = i_{n+1}$, so $w_n$ occurs at $r p_n$ by Lemma A. Conversely, suppose $w_n$ occurs at $q \in (0, p_{n+1})$ with $p_n \nmid q$.

- If $q > p_n$, put $r = \lfloor q / p_n \rfloor \in \{1, \dots, d_{n+1}\}$. Since $q \le p_{n+1} - 1$, we have $q + (p_n - 1) \le p_{n+1} + p_n - 2 = i_{n+1}$. By Lemma A ($c[0, i_{n+1})$ has period $p_n$), $w_n$ also occurs at $q' = q - r p_n \in (0, p_n)$.
- Thus it suffices to exclude $0 < q < p_n$. For $n = 1$, $w_1 = a^{d_1}$ and $c[0, p_1) = a^{d_1} b$, so every factor of length $d_1$ starting in $(0, d_1]$ contains $b = c[d_1]$. For $n \ge 2$, $c[0, N)$ has period $q$ where $N = q + p_n - 1 \in [p_n, 2p_n - 2]$. Since $i_{n-1} = p_{n-1} + p_{n-2} - 2 < p_n \le N$ and $2p_n - 2 \le i_{n+1}$:
  - If $N > i_n$, Theorem 1a gives least period $p_n > q$, contradiction.
  - If $N \le i_n$, then $q = N - p_n + 1 \le i_n - p_n + 1 = p_{n-1} - 1 < p_{n-1}$, while Theorem 1a at $n - 1$ gives least period $p_{n-1} > q$, contradiction. ∎

---

## 2. General Sturmian shift synchronisation (independently-proved; checked K3)

Fix $c = c(d_1, d_2, \dots)$ and $k \ge 0$, and write $u = T^k c$ in $c$-coordinates. Define the **extended window** of level $m \ge 2$:
$$\widetilde{W}_m = [k + p_m, \; p_{m+1} - 2] = [k + p_m, \; i_{m+1} - p_m].$$
When $d_{m+1} = 1$, $p_{m+1} - 2 = i_m$, so $\widetilde{W}_m$ reduces to the Fibonacci window $W_m = [k + p_m, i_m]$ of #159; when $d_{m+1} \ge 2$, $\widetilde{W}_m$ extends $(d_{m+1} - 1) p_m$ positions past $i_m$.

**Lemma C (cap; identical to #159).** For $m \ge 2$, an overlapping s-phrase of $u$ starting at $X \le i_m$ ends at or before $i_{m+1}$. *Proof.* Otherwise $c[i_m, i_{m+1}]$ would occur before $i_m$, against Theorem 1 of [law.sturmian-copy-factorisations](sturmian-copy-factorisations.md). ∎

**Lemma D' (extended window).** For $m \ge 2$, an overlapping s-phrase of $u$ starting at $X \in \widetilde{W}_m$ ends **exactly** at $i_{m+1}$.

*Proof.* Since $X - p_m \ge k$ and $X \le i_{m+1} - p_m < i_{m+1}$, Lemma A gives $c[X, i_{m+1}) = c[X - p_m, i_{m+1} - p_m)$, so the phrase reaches at least $i_{m+1}$. Suppose $c[X, i_{m+1}]$ occurs at $s \in [k, X)$. Because $X \le i_{m+1} - p_m$, the factor $c[X, i_{m+1})$ has length $i_{m+1} - X \ge p_m$ and lies, together with its copy at $s$, inside $c[0, i_{m+1})$. By Lemma B, $s \equiv X \pmod{p_m}$. Then $s + i_{m+1} - X \in [p_m, i_{m+1})$ is congruent to $i_{m+1} \pmod{p_m}$, so Lemma A gives $c[s + i_{m+1} - X] = c[i_{m+1} - p_m] \neq c[i_{m+1}]$, contradiction. ∎

**Lemma E (propagation).** If an overlapping s-phrase of $u$ ends at $i_{m+1}$ with $m \ge 2$ and $p_m \ge k + 2$, then every later overlapping s-phrase of $u$ is $\Phi_n = c[i_n, i_{n+1})$ for $n \ge m + 1$, and $\Phi_n$ is forced in $u$ iff $d_{n+1} \ge 2$.

*Proof.* Since $p_m \ge k + 2$, $i_{m+1} = p_{m+1} + p_m - 2 \ge k + p_{m+1}$, so $i_{m+1} \in \widetilde{W}_{m+1}$. By Lemma D' the phrase at $i_{m+1}$ ends at $i_{m+2}$, and $p_n$ is strictly increasing so induction yields every later phrase $\Phi_n = c[i_n, i_{n+1})$. If $d_{n+1} = 1$, then $|\Phi_n| = p_n$ and its copy at $i_n - p_n = p_{n-1} - 2 \ge p_m - 2 \ge k$ lies inside $u$ and ends at $i_n$ (non-overlapping), so $\Phi_n$ is not forced. If $d_{n+1} \ge 2$, Theorem 2 of [law.sturmian-copy-factorisations](sturmian-copy-factorisations.md) shows $\Phi_n$ has no non-overlapping earlier copy even in $c$, hence none in $u$, so it is forced. ∎

**Theorem 2 (General Sturmian shift synchronisation).** Let $c = c(d_1, d_2, \dots)$ ($d_j \ge 1$) and $k \ge 0$. Let $m_0$ be the least $m \ge 3$ with $p_{m-2} \ge k + 2$, and set
$$M_{\text{bound}}(k) = \begin{cases} m_0 & \text{if } d_{m_0 + 1} \ge 2, \\ m_0 + 1 & \text{if } d_{m_0 + 1} = 1. \end{cases}$$
Then there exists a least $m^* \ge 2$ with $p_{m^*} \ge k + 2$ such that some overlapping s-phrase of $u = T^k c$ starts in $\widetilde{W}_{m^*}$. It satisfies $m^* \le M_{\text{bound}}(k)$, that phrase ends at $i_{m^* + 1}$, and every later overlapping s-phrase of $u$ is $\Phi_n = c[i_n, i_{n+1})$ ($n \ge m^* + 1$), forced in $u$ iff $d_{n+1} \ge 2$.

*Proof.* Put $m = m_0 \ge 3$, so $p_{m-2} \ge k + 2$ and hence $p_m > p_{m-1} > p_{m-2} \ge k + 2$. Suppose no overlapping s-phrase of $u$ starts in $\widetilde{W}_m$, and let $Y \le i_m$ be the start of the phrase containing $i_m$.
- $Y \le i_{m-1}$ is impossible by Lemma C at $m - 1 \ge 2$.
- If $i_{m-1} < Y \le p_m - 2$, then $k + p_{m-1} \le p_{m-1} + p_{m-2} - 2 = i_{m-1} < Y \le p_m - 2$, so $Y \in \widetilde{W}_{m-1}$. By Lemma D' at $m - 1$ the phrase starting at $Y$ ends at $i_m$, so it does not contain $i_m$.
- Thus $Y \ge p_m - 1$. Since $Y \le i_m \le p_{m+1} - 2$ and $Y \notin \widetilde{W}_m$, we have $Y = p_m + j$ with $-1 \le j \le k - 1$.

*Case $j = -1$ ($Y = p_m - 1$):* The phrase contains $i_m$, so its length is at least $i_m - (p_m - 1) + 1 = p_{m-1}$, and $c[p_m - 1, p_m - 1 + p_{m-1})$ occurs at some $s \in [k, p_m - 1)$. Since $p_m + p_{m-1} - 1 = i_m + 1 \le i_{m+1}$, Lemma A gives $c[p_m, p_m + p_{m-1} - 1) = c[0, p_{m-1} - 1) = w_{m-1}$. Thus $w_{m-1}$ occurs at $q = s + 1 \in (0, p_m)$. By Theorem 1b at $m - 1$, $q = r p_{m-1}$ for some $1 \le r \le d_m$. Because $r p_{m-1} - 1 \le d_m p_{m-1} - 1 < p_m + p_{m-1} - 2 = i_m$, Lemma A at $m - 1$ gives $c[q - 1] = c[p_{m-1} - 1] \neq c[p_m - 1]$ by (Alt), contradiction.

*Case $0 \le j \le k - 1$ ($Y = p_m + j$):* Let $E$ be the end of this phrase.
- *Lower bound (General Lemma F):* For $0 \le t < p_m - 2$, we have $p_{m-1} + t < i_m$ and $p_m + t < 2p_m - 2 < i_{m+1}$, so Lemma A at $m - 1$ and $m$ gives $c[p_{m-1} + t] = c[t] = c[p_m + t]$. Since $j < k < p_m - 2$ and $p_{m-1} + j > k$, copying from $p_{m-1} + j \in [k, Y)$ forces $E \ge p_m + (p_m - 2) = 2p_m - 2$.
- *Upper bound (via Lemma B):* We claim $E < Y + p_m = 2p_m + j$. Otherwise $c[Y, Y + p_m)$ has an earlier copy at $s \in [k, Y)$. Since $j \le k - 1 \le p_{m-2} - 3 \le p_{m-1} - 4$, we have $Y + p_m = 2p_m + j < 2p_m + p_{m-1} - 2 \le i_{m+1}$, so both occurrences lie in $c[0, i_{m+1})$. Lemma B gives $s \equiv p_m + j \pmod{p_m}$. Since $0 \le j < p_m$ and $0 \le s < p_m + j$, the unique solution is $s = j < k$, contradiction.
- Hence $2p_m - 2 \le E \le 2p_m + k - 2$, and $E \le i_{m+1}$ by Lemma C at $m$.
  - If $d_{m+1} \ge 2$: $E \ge 2p_m - 2 \ge k + p_m$, and $E \le 2p_m + k - 2 < 2p_m + p_{m-1} - 2 \le d_{m+1} p_m + p_{m-1} - 2 = p_{m+1} - 2$, so $E \in \widetilde{W}_m$, contradicting that no phrase starts in $\widetilde{W}_m$! Thus some phrase must start in $\widetilde{W}_{m_0}$.
  - If $d_{m+1} = 1$: $p_{m+1} = p_m + p_{m-1}$, so $E \ge 2p_m - 2 = p_{m+1} + (p_m - p_{m-1}) - 2 \ge p_{m+1} + p_{m-2} - 2 \ge k + p_{m+1}$, and $E \le i_{m+1} \le p_{m+2} - 2$, so $E \in \widetilde{W}_{m_0 + 1}$.

In either case, some phrase starts in $\widetilde{W}_{m'}$ with $m' \le M_{\text{bound}}(k)$ and $p_{m'} > p_{m_0 - 2} \ge k + 2$. Taking the least such $m^* \ge 2$ with $p_{m^*} \ge k + 2$ and applying Lemmas D' and E completes the proof. ∎

**Corollary 2a (Conjecture 6 of `law.sturmian-copy-factorisations` holds for all shifts $T^k c$).** For every characteristic Sturmian word $c = c(d_1, d_2, \dots)$ and every $k \ge 0$, $T^k c$ has infinitely many forced overlapping s-phrases **if and only if** $d_n \ge 2$ infinitely often.

*Proof.* Before $i_{m^* + 1}$ there are finitely many phrases; from $i_{m^* + 1}$ onward, Theorem 2 identifies the phrases as $\Phi_n$ ($n \ge m^* + 1$), forced iff $d_{n+1} \ge 2$. ∎

---

## 3. Refutation of Conjecture 6 for general Sturmian words of slope $1/\varphi^2$ (independently-proved; checked K7)

Conjecture 6 of [law.sturmian-copy-factorisations](sturmian-copy-factorisations.md) asserted that *every* Sturmian word of slope $1/\varphi^2$ has only finitely many forced s-phrases. Corollary 2a proves this for all forward shifts $T^k f$ ($k \ge 0$), and #154 already checked $a \cdot f$ (1 forced phrase) and $b \cdot f$ (0 forced phrases). Two steps backward in the Sturmian shift space break it completely.

**Theorem 3 (Two Sturmian counterexamples of slope $1/\varphi^2$ with infinitely many forced s-phrases).** Let $f$ be the characteristic Fibonacci word (slope $1/\varphi^2$, $B(m) = F_m - 2$), and define $w_+ = ab \cdot f$ and $w_- = ba \cdot f$.
1. Both $w_+$ and $w_-$ are Sturmian words of slope $1/\varphi^2$, with the exact same factor language $\mathcal{L}(w_+) = \mathcal{L}(w_-) = \mathcal{L}(f)$.
2. Written in $f$-coordinates (so $w_\pm$ starts at $-2$):
   - The overlapping s-factorisation of $w_+$ is `[-2,-1), [-1,0), [0,3)` followed by **`[B(2r+1), B(2r+3))` for every $r \ge 2$** ($B(5)=3, B(7)=11, B(9)=32, \dots$). Every phrase $[B(2r+1), B(2r+3))$ is forced, with earlier copy at $-2$, copy distance $F_{2r+1}$, and length $F_{2r+2}$.
   - The overlapping s-factorisation of $w_-$ is `[-2,-1), [-1,0), [0,1), [1,6)` followed by **`[B(2r), B(2r+2))` for every $r \ge 3$** ($B(6)=6, B(8)=19, B(10)=53, \dots$). Every phrase $[B(2r), B(2r+2))$ is forced, with earlier copy at $-2$, copy distance $F_{2r}$, and length $F_{2r+1}$.
3. On prefixes of length $N$, both $w_+$ and $w_-$ have $z_s(w_\pm[0, N)) = \frac{1}{2}\log_\varphi N + O(1)$ (half that of $f$), and unbounded non-overlapping gap
   $$z_s^{\text{no}}(w_\pm[0, N)) - z_s(w_\pm[0, N)) \ge \left(1 - \frac{1}{2\log_2 \varphi}\right)\log_2 N - O(1) \approx 0.2798 \log_2 N - O(1) \to \infty.$$

*Proof.*
1. By `(Pairs)` and Lemma A of [law.sturmian-copy-factorisations](sturmian-copy-factorisations.md), for every odd $m \ge 5$, $f[B(m), F_m) = ab$ and $f[F_m, B(m+2)) = f[0, F_{m+1} - 2)$. Thus every finite prefix of $ab \cdot f$ occurs as a factor of $f$. Conversely, $f$ is a suffix of $ab \cdot f$. Hence $\mathcal{L}(ab \cdot f) = \mathcal{L}(f)$, so $p_{w_+}(n) = p_f(n) = n + 1$ for all $n \ge 0$ and the letter frequencies match $f$, making $w_+$ a Sturmian word of slope $1/\varphi^2$. The same argument at even $m \ge 6$ (where `pair_m = ba`) establishes $\mathcal{L}(ba \cdot f) = \mathcal{L}(f)$.
2. Direct check on $f[0..12) = \texttt{abaababaabaa}$:
   - $w_+[-2..6) = \texttt{ababaaba}$: `[-2,-1)=a` (fresh), `[-1,0)=b` (fresh), `[0,3)=aba = w_+[-2,1)` (forced; `abaa` does not occur at `-2` or `-1`), landing at $3 = B(5)$.
   - $w_-[-2..8) = \texttt{baabaababa}$: `[-2,-1)=b` (fresh), `[-1,0)=a` (fresh), `[0,1)=a` (copy at `-1`; `aa` does not occur earlier), `[1,6)=baaba = w_-[-2,3)` (forced; `baabab` does not occur at `-2, -1, 0`), landing at $6 = B(6)$.
   - *Induction step:* Let $m \ge 5$ be odd for $w_+$ (resp. $m \ge 6$ even for $w_-$), and suppose a phrase starts at $B(m)$. By `(Pairs)` and Lemma A, $w_\pm[B(m), B(m+2)) = \text{pair}_m \cdot f[0, F_{m+1} - 2) = w_\pm[-2, F_{m+1} - 2)$, so the phrase reaches at least $B(m+2)$. Suppose $w_\pm[B(m), B(m+2)]$ occurred at some $s \in [-2, B(m))$. Then its suffix $f[B(m+1), B(m+2)]$ would occur at $s' = s + B(m+1) - B(m) = s + F_{m-1}$. Since $m \ge 5$ gives $F_{m-1} \ge 3$, we have $s' \ge 1 > 0$, placing an occurrence of $f[B(m+1), B(m+2)]$ inside $f$ strictly before $B(m+1)$, contradicting Theorem 1 of [law.sturmian-copy-factorisations](sturmian-copy-factorisations.md). Hence the phrase is exactly $[B(m), B(m+2))$. In 0-indexed coordinates of $w_\pm$, it starts at $x = B(m) + 2 = F_m$ and has length $L = B(m+2) - B(m) = F_{m+1} > F_m = x$, so no non-overlapping earlier copy can fit before $x$: every such phrase is forced.
3. For $N = F_{2r+3}$ ($w_+$) or $F_{2r+2}$ ($w_-$), part 2 gives $z_s = r + O(1) = \frac{1}{2}\log_\varphi N + O(1)$. In any non-overlapping s-factorisation, every phrase starting at $x$ has length $\le x$ (so the covered prefix at most doubles per phrase), giving $z_s^{\text{no}}(w_\pm[0, N)) \ge 1 + \log_2 N$. Subtracting gives the stated $\Omega(\log N)$ lower bound. ∎

---

## 4. Mersenne persistence and reset for non-overlapping s-factorisation (independently-proved; checked K10)

Theorem 2 shows that the **overlapping** s-factorisation of $T^k c$ always synchronises with $c$. For the **non-overlapping** s-factorisation, a surprising number-theoretic obstruction appears: a phase shift $r \ge 1$ is preserved across any partial quotient of the form $2^t - 1$ (a Mersenne number) and erased at the first non-Mersenne partial quotient.

**Theorem 4 (Mersenne persistence and reset law).** Let $c = c(d_1, d_2, \dots)$, $k \ge 0$, and $u = T^k c$. Suppose the non-overlapping s-factorisation of $u$ has a boundary at $X = i_n - r$ ($n \ge 2$) with $1 \le r \le p_{n-1} - 2 - k$.
1. **(Mersenne persistence):** If $d_{n+1} = 2^t - 1$ for some $t \ge 1$ ($d_{n+1} \in \{1, 3, 7, 15, \dots\}$), then the next $t$ non-overlapping s-phrases of $u$ have exact lengths $p_n, 2p_n, \dots, 2^{t-1} p_n$ and land at **exactly $i_{n+1} - r$**, preserving the phase defect $r$.
2. **(Non-Mersenne reset):** If $d_{n+1} \neq 2^t - 1$ for all $t \ge 1$ ($d_{n+1} \in \{2, 4, 5, 6, 8, \dots\}$), let $t = \lceil \log_2(d_{n+1} + 1) \rceil \ge 2$. Then the next $t - 1$ non-overlapping phrases have lengths $p_n, 2p_n, \dots, 2^{t-2} p_n$, and the $t$-th phrase truncates at **exactly $i_{n+1}$**, resetting $r$ to $0$; from $i_{n+1}$ onward, the non-overlapping s-factorisation of $u$ coincides identically with that of $c$.
3. **(Permanent desynchronisation witness family):** For every $d_1 \ge 3$ with $d_n = 1$ ($n \ge 2$), the non-overlapping s-factorisation of $T^1 c$ lands at $i_3 - 1$ and therefore consists of $[i_m - 1, i_{m+1} - 1)$ for **every $m \ge 3$**, sharing **zero** boundaries with $c$'s non-overlapping s-factorisation from $i_3$ to $\infty$.

*Proof.* Set $x_j = X + (2^j - 1) p_n$ and $s_0 = X - p_n = p_{n-1} - 2 - r \ge k$. Note $0 \le s_0 < p_n$.

*Step A (exact doubling pieces strictly below $i_{n+1}$):* Whenever $x_j + 2^j p_n < i_{n+1}$, the interval $[x_j, x_j + 2^j p_n)$ lies inside $c[0, i_{n+1})$ and has period $p_n$ by Lemma A. Copying from $s_0 \ge k$ gives a valid non-overlapping copy of length $2^j p_n$ (since $s_0 + 2^j p_n = x_j$). Suppose a non-overlapping copy of $c[x_j, x_j + 2^j p_n]$ (length $2^j p_n + 1 > p_n$) started at $s \in [k, x_j - 2^j p_n - 1]$. Since $x_j + 2^j p_n < i_{n+1}$, both occurrences lie inside $c[0, i_{n+1})$, so Lemma B forces $s \equiv x_j \equiv s_0 \pmod{p_n}$. Because $0 \le s_0 < p_n$ and $s \ge 0$, we must have $s \ge s_0 = x_j - 2^j p_n$, contradiction. Hence the greedy non-overlapping phrase at $x_j$ has length exactly $2^j p_n$ and ends at $x_{j+1}$.

1. If $d_{n+1} = 2^t - 1$, then $x_{t-1} + 2^{t-1} p_n = X + (2^t - 1) p_n = i_n - r + d_{n+1} p_n = i_{n+1} - r < i_{n+1}$. Step A applies for all $j = 0, \dots, t - 1$, landing at $x_t = i_{n+1} - r$.
2. If $2^{t-1} \le d_{n+1} \le 2^t - 2$, then for $0 \le j \le t - 2$ we have $x_j + 2^j p_n \le X + (2^{t-1} - 1) p_n \le i_{n+1} - p_n - r < i_{n+1}$, so Step A gives the first $t - 1$ phrases, reaching $x_{t-1} \le i_{n+1} - p_n - r$. At $x_{t-1}$, the non-overlap distance from $s_0 \ge k$ allows a copy to extend as far as $x_{t-1} + 2^{t-1} p_n = i_n - r + (2^t - 1) p_n \ge i_n - r + (d_{n+1} + 1) p_n = i_{n+1} + (p_n - r) > i_{n+1}$ (since $r < p_{n-1} < p_n$), so periodicity of $c[0,i_{n+1})$ supplies a non-overlapping copy through $i_{n+1}$ (no equality beyond that break is asserted). Because $i_{n+1} - x_{t-1} \ge p_n + r > p_n$, no copy (even overlapping) can cross $i_{n+1}$ by Lemma B and Lemma A (as in Lemma D'). Thus the $t$-th phrase ends at exactly $i_{n+1}$. Once at $i_m$ with $p_{m-1} - 2 \ge k$, the proof of Theorem 3 of [law.sturmian-copy-factorisations](sturmian-copy-factorisations.md) applies verbatim inside $u$ (every source $i_m - p_m = p_{m-1} - 2 \ge k$ lies in $u$).
3. For $d_1 \ge 3$ and $d_n = 1$ ($n \ge 2$), $p_1 = d_1 + 1$, $p_2 = d_1 + 2$, $i_1 = d_1$, $i_2 = 2d_1 + 1$, $i_3 = 3d_1 + 3$, and $c[0, 3d_1 + 3) = a^{d_1} b a^{d_1 + 1} b a^{d_1} b$. In $T^1 c$ (starting at $1$): $c[1, d_1) = a^{d_1 - 1}$ parses up to the fresh $b$ at $d_1$; fresh $b$ is $[d_1, d_1 + 1)$; at $d_1 + 1$, $a^{d_1 - 1}$ copies from $1..d_1$ while $a^{d_1}$ has not occurred in $T^1 c$, landing at $2d_1 = i_2 - 1$. At $2d_1$, $c[2d_1, 3d_1 + 2) = a^2 b a^{d_1 - 1}$ (length $p_2$) copies non-overlapping from $c[d_1 - 2, 2d_1)$ (valid since $d_1 \ge 3 \implies d_1 - 2 \ge 1$), whereas $c[2d_1, 3d_1 + 2] = a^2 b a^{d_1}$ contains $a^{d_1}$ which does not occur in $c[1, 2d_1)$. Thus a boundary lands at $3d_1 + 2 = i_3 - 1$, where $1 \le r = 1 \le p_2 - 2 - 1 = d_1 - 1$. Repeated application of part 1 gives $[i_m - 1, i_{m+1} - 1)$ for all $m \ge 3$. ∎

---

## 5. Parse-independent copy localisation from run-boundary data and duality with #158 (independently-proved; checked K4, K5, K9)

Now consider an arbitrary word $T$ over a finite alphabet $\Sigma$, parsed into phrases or grammar tokens by **any** method, containing two occurrences $T[y, y + L) = T[x, x + L) = u$ ($y < x$).

- **What #159 / Theorem 2's phrase boundaries alone can do:** If occurrence 1 is parsed by $c$'s overlapping s-factorisation and occurrence 2 by $T^k c$'s, then once $L > i_{M^* + 1} - k$ (at least one full synchronised phrase $\Phi_{M^*}$ appears), whole s-phrase matching locks onto the exact offset $x - y$ and recovers the entire copy (including the misaligned prefix). Strictly below $i_{M^*} - k$, or under a non-synchronising grammar (such as Re-Pair, or the non-overlapping Mersenne shifts of Theorem 4), whole-phrase / whole-token matching can fail completely.
- **What minimal run-boundary data locates the copy regardless of phrase boundaries:**

**Theorem 5 (One-sided interior run-break invariance & run-break copy locator).** Let $T[y, y + L) = T[x, x + L) = u$ ($y < x$) be two occurrences of $u$ in $T$.
1. *(Invariance)* Let $R_u = u[a, b)$ be any maximal run of $u$ of least period $p$ ($b - a \ge 2p$).
   - If $a \ge 1$ ($u[a - 1] \neq u[a - 1 + p]$), then both $y + a$ and $x + a$ are exact left endpoints of maximal runs of least period $p$ in $T$.
   - If $b \le L - 1$ ($u[b] \neq u[b - p]$), then both $y + b$ and $x + b$ are exact right endpoints of maximal runs of least period $p$ in $T$.
2. *(Exact construction)* Given the text $T$ (or exact letter access to it) and its complete maximal-run boundary table $\mathcal{R}(T) = \{(A, B, p)\}$ of $T$ (retaining interior left breaks $A > 0$ and interior right breaks $B < |T|$, tagged by least period $p$), the **run-break anchor-and-extend locator** pairs every $(A_1, A_2)$ with $A_1 < A_2$ sharing period $p$ (and every $(B_1, B_2)$ with $B_1 < B_2$ sharing period $p$) and extends left and right in $T$ by direct comparison. Whenever $u$ contains at least one **non-spanning** maximal run ($a \ge 1$ or $b \le L - 1$), this construction recovers the **exact maximal common copy** $[y - \ell_L, y + L + \ell_R) = [x - \ell_L, x + L + \ell_R)$ containing $(y, x, L)$, independently of any phrase or grammar boundaries on $T$.

*Proof.* By symmetry take $b \le L - 1$. In $T$, $[y + a, y + b)$ has period $p$ and length $\ge 2p$, so it extends to a unique maximal $p$-periodic interval $[A, B)$ in $T$. Since $T[y + b] = u[b] \neq u[b - p] = T[y + b - p]$, right extension stops at $B = y + b$. Any period $q < p$ of $T[A, B)$ would restrict to a period $q < p$ of $T[y + a, y + b) = u[a, b)$, contradicting that $p$ is the least period of $u[a, b)$. Hence $(A, y + b, p) \in \mathcal{R}(T)$, and identically $(A', x + b, p) \in \mathcal{R}(T)$. Pairing $B_1 = y + b$ with $B_2 = x + b$ anchors the exact offset $B_2 - B_1 = x - y$ inside the common factor, so maximal left/right letter extension recovers the exact maximal common copy. ∎

### What is supplied, and what is found

Theorem 5 is a **candidate-enumerating copy finder**. Its input is a finite text
$T$, its length, exact access to its letters, and a complete table of maximal
runs with their **least** periods. The table can itself be constructed from $T$
by enumerating intervals, testing periods, and checking both extension letters;
no target occurrence, source offset, phrase parse, or chosen period is required.
For each least period and side (left or right), enumerate every pair of interior
breaks, extend the equal letters maximally in both directions, and retain the
resulting nonempty repeated intervals. False candidate offsets are rejected by
letter comparison. Multiple earlier sources may remain: the theorem guarantees
that every copy containing a non-spanning run is among the results, not that it
returns a unique or earliest source. It gives no improved running-time bound.
With $R$ runs, there are at most $O(R^2)$ anchor pairs and a direct extension costs
$O(|T|)$ comparisons per pair, in addition to building the table.

In contrast, Theorems 1–4 describe a **specified** characteristic Sturmian word
and shift. Computing $p_n$, $i_n$, and the synchronisation bound needs the
directive coefficients through the levels used and the already known shift
$k$. Theorem 4 additionally assumes a non-overlapping parse boundary at
$i_n-r$ with its stated margin. These are structure and synchronisation results;
they do not infer the unknown shift or prove that an arbitrary text contains an
earlier copy. Equality of whole phrases can produce candidates, but repeated
phrase values alone do not choose a unique source offset.

For the first example below, the table contains $(7,20,4)$ and $(28,41,4)$.
Pairing their left breaks gives offset $28-7=21$. Letter comparison extends
left by $2$ and right by $16$, producing $T[5,23)=T[26,44)$, the exact
18-letter copy. The comparisons stop because $T[4]\ne T[25]$ on the left and
the second occurrence reaches the end of $T$ on the right. Neither $y=5$ nor
$x=26$ is an input to this enumeration.

### Small explicit examples missed by whole grammar tokens (checked K5, K9)

In the three binary examples below, $T = c[0, N) \cdot \texttt{bb} \cdot u$ with $u = c[k, k + L)$ (`bb` is forbidden in $c$ because $d_1 \ge 1$). Both occurrences of $u$ have **zero** shared interior s-phrase boundaries and **zero** aligned greedy Re-Pair top-level tokens, yet Theorem 5's run-break locator (restricted to $p \ge 2$) recovers the exact full copy:

| Family | $\|T\|$ | $y, x, L$ | $T$ | Shared interior s-bounds | Aligned Re-Pair top tokens (max interior NT) | Run-break anchors ($p \ge 2$) recovering exact $(y, x, L)$ |
|---|---|---|---|---|---|---|
| Sturmian $(2,1,2,1,\dots)$ | 44 | $5, 26, 18$ | `aabaaabaabaaabaaabaabaaabbabaabaaabaaabaabaa` | `[]` (`{9,16}` vs `{6,7,8,12,20}`) | `[]` (max NT 7 vs $L = 18$) | `(L,4,7,28)`, `(R,4,20,41)`, `(L,3,15,36)`, `(R,3,12,33)` |
| Sturmian $(1,2,1,2,\dots)$ | 47 | $6, 29, 18$ | `ababaababaabababaababaabababbbabaabababaababaab` | `[]` (`{15}` vs `{7,8,10,13,22}`) | `[]` (max NT 7 vs $L = 18$) | `(L,5,12,35)`, `(L,3,7,30)`, `(L,3,14,37)`, `(L,2,10,33)` |
| Fibonacci $(1,1,1,\dots)$ | 56 | $3, 34, 22$ | `abaababaabaababaababaabaababaababbababaabaababaababaabaa` | `[]` (`{6,11,19}` vs `{4,5,8,14,24}`) | `[]` (max NT 8 vs $L = 22$) | `(L,3,5,36)`, `(L,3,13,44)`, `(L,3,18,49)`, `(L,2,11,42)` |

### Duality with #158 (Christoffel two critical cuts) on Sturmian factors

For a factor $u$ of a characteristic Sturmian word $c(d_1, d_2, \dots)$, inspect its actual runs at scale $p_n$. The prefix break $i_{n+1}$ is not a global bound on runs elsewhere in $c$. The useful distinction is:

- **An interior run break is present:** Theorem 5 finds the exact offset by enumerating matching breaks and extending in the text. This requires a non-spanning run, not merely a small partial quotient or a length inequality. The former global claim was false: in the Fibonacci word, $p_2=3$, $i_3=6$, yet the maximal run $f[5,14)=\texttt{abaabaaba}$ has least period $3$ and length $9$. Lemma A only bounds the period-$p_n$ run beginning at the origin. Theorem 2 separately describes synchronised phrase boundaries when the characteristic word and its shift are specified.
- **Large partial quotient ($d_{n+1} \ge 3$; periodic Christoffel regime):** A long factor $u$ of length $L \le d_{n+1} p_n$ can sit strictly inside a single prefix run $c[0, i_{n+1})$ of period $p_n$ (witnessed in K6/E5 on $d = (1, 1, 1, 5, 1, \dots)$, $p_3 = 5, i_4 = 31$, $u = c[2, 27)$ of length $25 = 5 p_3$: zero interior period-5 run breaks). At period $p_n$, run-break anchoring vanishes because the run spans all of $u$ — precisely the regime where $u$ is a periodic word with Christoffel-conjugate root $s_n$ and #158's two critical cuts (Theorem T1 & C4 of [synthesis-2026-12-08-christoffel-critical-residues](../derivations/2026-12-08-explore--synthesis-98ca0d.md)) supply parse-independent phase anchors. A phase anchor determines a residue modulo $p_n$; an exact source offset still needs boundary information or enumeration and letter verification of candidate offsets. This paragraph does not claim that critical residues alone identify a unique earlier occurrence.

---

## 6. What fails off these families (Theorem 6)

1. **Boundary-bleeding spanning runs (independently-proved, K4):** Requiring $a \ge 1$ or $b \le L - 1$ in Theorem 5 is sharp. On $T = \texttt{bababbababa}$ ($|T| = 11$), $u = \texttt{abab}$ ($L = 4$) occurs at $y = 1$ and $x = 6$, and its unique maximal run $(0, 4, 2)$ spans all of $u$. In $T$ the two occurrences bleed in opposite directions into $(0, 5, 2)$ and $(6, 11, 2)$: left break $0$ is at the start of $T$, right break $11$ is at the end of $T$, and the remaining interior breaks (`R` at $5$, `L` at $6$) have opposite handedness. Zero run-break anchors in $T$ align $(1, 6, 4)$.
2. **Non-overlapping s-factorisation on Mersenne-tail Sturmian shifts (independently-proved, Theorem 4):** Permanent phase shift $[i_m - r, i_{m+1} - r)$ with zero shared boundaries with $c$ forever.
3. **Non-shift Sturmian intercepts (independently-proved, Theorem 3):** $ab \cdot f$ and $ba \cdot f$ never synchronise onto $f$'s full $B$-chain; they skip every second $B(m)$ and have infinitely many forced phrases despite $d_n \equiv 1$.
4. **Ternary square-free words (independently-proved obstruction; checked K6/E4):** Any square-free word over a $\ge 3$-letter alphabet (e.g. Thue's ternary square-free word obtained as the gap lengths between `0`s in Thue–Morse, verified to length 2,000 with 0 maximal runs) contains **no** maximal runs of any period $p \ge 1$ at any length $L$. Both run-break anchoring and periodic Christoffel critical-cut anchoring return $\emptyset$ on arbitrarily long misaligned copies (witnessed at $L = 50$ in `T_sqf`, $|T| = 131$: 0 runs, 0 copies found).
5. **Overlap-free / Thue–Morse shifts (computational-evidence only, K6/E3 & `diag.out`):** The Thue–Morse word $\mathbf{t}$ is overlap-free, so every run has exponent $\le 2$ and every shift has 0 forced s-phrases (by T5 of [law.copy-and-factor-complexity](copy-and-factor-complexity.md)). On prefixes of length 20,000, **0 of 32** shifts $T^k \mathbf{t}$ ($1 \le k \le 32$) synchronise onto $\mathbf{t}$'s own s-phrase boundaries (`..., 2560, 3328, 5120, 6656, 10240, 13312`); instead, all 32/32 lock onto the disjoint chain of $T^1 \mathbf{t}$ (`..., 2048, 3072, 4096, 6144, 8192, 12288, 16384`).
6. **Contrast — Tribonacci (standard episturmian) shifts (computational-evidence only, K6/E2):** On prefixes of length 6,000, **50 of 50** shifts $T^k \tau$ ($1 \le k \le 50$) DO synchronise onto $\tau$'s overlapping s-factorisation tail (`..., 1103, 2030, 3735, 6871`), even though #158 O5 observed that standard episturmian roots over 3 letters fail the $|\Sigma|$-critical-cut bound. Whether all shifts of standard episturmian words synchronise remains open.

---

## 7. Verification summary (`research/word-structures/sturmian-shift-copy-synchronisation/`)

- **K1 (`check.out`):** Theorem 1a on all 1,024 directive prefixes $(d_1, \dots, d_5) \in \{1, 2, 3, 4\}^5$ (370,652 prefix lengths $N \le 500$): **0 failures**.
- **K2 (`check.out`):** Theorem 1b on all 1,024 directive prefixes (8,133 $(d, n)$ cases): **0 failures**.
- **K3 (`check.out`):** Compiled C suffix automaton (`sam.c`) agrees identically with brute force on 260 overlapping/non-overlapping cases (0 failures). Theorem 2 (overlapping synchronisation) on 25 diverse directives $\times$ $0 \le k \le 500$ (12,525 shifts): **0 failures**, with 6,864 tight hits $m^* = M_{\text{bound}}$ (33 at $m^* = m_0$ with $d_{m_0+1} \ge 2$). K3's original frozen non-overlapping sub-clause failed on 269 cases, which led to Theorem 4 (kept honestly in `LOG.md` and `check.out`).
- **K4 (`check.out`):** Theorem 5 on 500 random shifted Sturmian copy embeddings: **0 invariance failures**, **0 locator failures**; boundary-bleeding counterexample `bababbababa` caught.
- **K5 & K9 (`check.out`, `check2.out`):** Explicit binary examples of lengths 44, 47, 56 verified directly against s-factorisation and greedy Re-Pair.
- **K7 (`check2.out`):** Theorem 3 on $ab \cdot f$ and $ba \cdot f$ to length 50,000 (10 forced phrases each, $\mathcal{L}_n(w_\pm) = \mathcal{L}_n(f)$ for $1 \le n \le 40$): **0 failures**.
- **K10 (`check3.out` + post-run witness `[3, 1, 1, 7]`):** Theorem 4 verified on $d_1 = 3..10, k = 1$ (8/8), Mersenne $d = 3$ and $d = 7$ tails, non-Mersenne resets $d_4 \in \{2, 4\}$ (2/2), and all 1,025 pairs (25 directives $\times$ $0 \le k \le 40$, prefix 50,000): 952 synchronised, 73 Mersenne-shifted, 0 non-Mersenne-shifted, 0 unaccounted.

## Open

- Cross-link Theorems 2 and 3 into `library/laws/sturmian-copy-factorisations.md` (outside this investigation's declared paths). The second reading itself is complete below.
- Exact sharpness of $m^*$ (an analogue of #159's Theorem 10 $A$-chain) for general directive sequences $(d_1, d_2, \dots)$.
- Characterising *all* Sturmian intercepts $\rho$ of slope $1/\varphi^2$ (beyond $ab \cdot f$ and $ba \cdot f$) that have infinitely many forced s-phrases.
- Proving the empirical Tribonacci synchronisation (50/50) and Thue–Morse non-synchronisation with $\mathbf{t}$ (0/32, locking onto $T^1 \mathbf{t}$).

## Independent review receipt (2026-12-10)

A different participant reviewed PR #170 at
`64ef09cb0173ca01037bb72652c1cb7b0afaaa9f`, re-derived Theorems 1–5 using
the pinned dependency statements, and agrees with those theorems. The finite
checks corroborate them; they are not their proofs. The review corrected the
false global run-length inference in the duality discussion using
`f[5:14] = abaabaaba`, clarified the required text access and exhaustive
candidate semantics in Theorem 5, and made the arithmetic/content distinction
in Theorem 4's reset proof explicit. No primary-source attribution was added.

An independent direct enumerator checked all binary texts of length at most 9:
23,524 equal-factor pairs, 792 interior-break witnesses and 678 eligible copies,
with no invariance or recovery failures. All three printed example anchors
recover their exact maximal copies. See `review_check.py`, `review_check.out`,
and the append-only `LOG.md` in the investigation directory. Rerunning the
original scripts reproduced their historical rejected cases (K3=269, K8=8,
and the incorrectly selected K10 witness=1); these remain visible and are not
represented as all-green suites. Their corrected theorem clauses and the
known-boundary hypothesis have been reviewed separately.
