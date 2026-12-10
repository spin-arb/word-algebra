+++
id = "law.sturmian-shift-synchronisation"
kind = "law"
notation = "Binary alphabet {a, b} for Sturmian words ({0, 1} for Thue-Morse). Standard sequence s_{-1} = b, s_0 = a, s_n = s_{n-1}^{d_n} s_{n-2} with arbitrary directive d_n >= 1; c = lim s_n the characteristic Sturmian word; p_n = |s_n| (p_{-1} = p_0 = 1, p_n = d_n p_{n-1} + p_{n-2}); i_n = p_n + p_{n-1} - 2 (n >= 1), so i_{n+1} = i_n + d_{n+1} p_n. u = T^k c (k >= 0) is written in c-coordinates: u[x] sits at X = x + k. W_n = [k + p_n, i_n] and extended capture window W~_n = [k + p_n, p_{n+1} - 2]. s-factorisation (overlapping copies), forced phrases, z_s, z_s^no, and maximal runs as in law.copy-and-factor-complexity. Thue-Morse morphism mu(0) = 01, mu(1) = 10, t = lim mu^n(0); Delta is the ternary gap word of 0-run lengths between consecutive 1s in t."
standing = "independently-proved (Theorems 1, 3, 4, Corollary 2, Lemmas C', P', P, D', F, Parse-Invariance Lemma, and Thue-Morse Parity Lemma; full self-contained proofs below, not yet second-read); computational-evidence (check.py -> check.out, 0 failures across C0-C7; Thue-Morse orbit entry for 2 <= k <= 500 and Delta shift synchronisation for 1 <= k <= 20 are computational observations only)"
statement = "Theorem 1 (General Sturmian Shift Synchronisation): for every characteristic Sturmian word c with arbitrary directive (d_1, d_2, ...), d_j >= 1, and every shift k >= 0, let n >= 3 be the least index with p_{n-2} >= k + 2. The s-factorisation of T^k c synchronises with c's exact phrase boundaries i_r at or before i_{n+1} when d_{n+1} >= 2 (via the extended capture window W~_n = [k + p_n, p_{n+1} - 2]) and at or before i_{n+2} when d_{n+1} = 1; every subsequent phrase is Phi_r = c[i_r, i_{r+1}) with least copy distance p_r, forced iff d_{r+1} >= 2. Corollary 2 (Conjecture 6 of law.sturmian-copy-factorisations for all shifts of all slopes): T^k c has infinitely many forced s-phrases iff d_r >= 2 infinitely often; when d_r = 1 for r > R, every shift has finitely many forced phrases and uniformly bounded overlap charge z_s^no - z_s. Theorem 3 (Unbounded Lag & Run-Boundary Copy Location): on d^(D) = (1, 1, D, 1, 1, ...) (D >= 2) at fixed shift k = 2, T^2 c^(D) has exact phrases [2,3), [3,4), [4,5), [5, 3D+3), [3D+3, 6D+2), [6D+2, 9D+10) (forced), synchronising at i_5 = 9D + 10 with lag ratio (9D+8)/3 -> infinity, refuting Fibonacci's phi^6 - 1 bound off bounded partial quotients; c^(D) and T^2 c^(D) share zero whole s-phrases across the (9D+7)-letter copy c^(D)[3, 9D+10) (25 letters at D = 2), yet the unique strictly-interior maximal period-3 run [3D+2, 6D+8) locates and recovers the exact full copy via outward LCE; conversely c^(D)[0, i_3) contains no strictly interior maximal run of period >= p_2 = 3 (high-d obstruction). Theorem 4 (Thue-Morse Permanent Desynchronisation): for t = mu^infinity(0), t's s-phrase boundaries from 20 onward are {5*2^m, 13*2^{m-1} : m >= 2}, while T^1 t's from 8 onward are {2^m, 3*2^{m-1} : m >= 3} (and any T^k t, k >= 1, entering that orbit with 2^{m-1} >= k stays locked forever); their odd parts {5, 13} and {1, 3} are disjoint, so t and T^1 t share zero s-phrase boundaries on [7, infinity)."
hypotheses = ["Theorems 1-2: characteristic Sturmian words with arbitrary directive d_j >= 1, and shifts T^k c (k >= 0); uncountable non-shift intercepts are not covered", "Theorem 3: family d^(D) = (1, 1, D, 1, 1, ...) with D >= 2 and shift k = 2; Parse-Invariance Lemma holds for arbitrary finite words over any finite alphabet", "Theorem 4: Thue-Morse word t = lim mu^n(0) with mu(0) = 01, mu(1) = 10; permanent desynchronisation proved for k = 1 (and lock-in for all k >= 1 once entered); orbit entry for 2 <= k <= 500 is computational evidence only", "s-factorisations as defined in law.copy-and-factor-complexity (appcw manuscript pp. 410-411)"]
sources = [
  "appcw; appcw-ms; manuscript pp. 410-411; ch. 8, sec. 8.3.2; s-factorisation with and without copy overlap (through law.copy-and-factor-complexity)",
  "acow; acow-ms; manuscript pp. 56-70; ch. 2, sec. 2.2.1-2.2.2; standard Sturmian words (through law.sturmian-copy-factorisations)",
  "Investigation evidence: research/word-structures/sturmian-shift-synchronisation/ (LOG.md, check.py, check.out, findings.tsv)"
]
dependencies = ["library/laws/sturmian-copy-factorisations.md", "library/laws/copy-and-factor-complexity.md", "library/laws/fine-wilf.md", "library/derivations/2026-12-08-explore--synthesis-98ca0d.md"]
evidence = ["research/word-structures/sturmian-shift-synchronisation/LOG.md", "research/word-structures/sturmian-shift-synchronisation/check.py", "research/word-structures/sturmian-shift-synchronisation/check.out", "research/word-structures/sturmian-shift-synchronisation/findings.tsv"]
+++

# Shift synchronisation of characteristic Sturmian words, run-boundary copy location, and permanent desynchronisation off Sturmian

The record [law.sturmian-copy-factorisations](sturmian-copy-factorisations.md) proved that every shift $T^k f$ of the Fibonacci word ($d_n \equiv 1$) synchronises with $f$'s s-factorisation by $F_{M+1} - 2 - k < (\phi^6 - 1)(k + 1) + 1$ (Theorems 8 and 10) and left open Conjecture 6 for other slopes and intercepts. Here we ask two coupled questions:

1. **Across all Sturmian slopes:** does copy-boundary synchronisation hold for every shift $T^k c$ of every characteristic Sturmian word $c$ with arbitrary partial quotients $d_n \ge 1$, and how does the lag before synchronisation behave when $d_n \ge 2$?
2. **Locating copies across differing phrase boundaries:** when two occurrences of a long factor have completely disjoint s-phrase boundaries, what minimal run-boundary data recovers the exact earlier copy, where does it fail inside high-exponent runs, and what fails off the Sturmian family (overlap-free Thue-Morse and square-free ternary words)?

Every proof below uses only F1–F4, Lemma A, Lemma B, and Theorems 1–2 of [law.sturmian-copy-factorisations](sturmian-copy-factorisations.md) together with [law.fine-wilf](fine-wilf.md) and [law.copy-and-factor-complexity](copy-and-factor-complexity.md) T5.

---

## 1. General Sturmian shift synchronisation (independently-proved; checked)

Let $c = \lim s_n$ be a characteristic Sturmian word with directive $(d_1, d_2, \dots)$, $d_j \ge 1$. Recall:
- **(A)** (Lemma A of `law.sturmian-copy-factorisations`): for $m \ge 1$, $c[0, i_{m+1})$ has period $p_m$, and $c[i_{m+1}] \neq c[i_{m+1} - p_m]$.
- **(B)** (Lemma B): inside $c[0, i_{m+1})$, any two occurrences of a factor of length $\ge p_m$ start at positions congruent mod $p_m$.
- **(F3)** $s_m = c[0, p_m)$ is primitive for every $m \ge 0$.
- **(Alt)** $c[p_m - 1] \neq c[p_{m-1} - 1]$ for every $m \ge 1$. *Proof.* $s_{-1} = b$ and $s_0 = a$ have different last letters, and $s_m = s_{m-1}^{d_m} s_{m-2}$ ends with the last letter of $s_{m-2}$ since $p_{m-2} \ge 1$. By induction, $c[p_m - 1]$ is $a$ for even $m \ge 0$ and $b$ for odd $m \ge 1$. ∎

Fix $k \ge 0$ and write $u = T^k c$ in $c$-coordinates ($u[x] = c[k + x]$).

### Lemma C' (sharp cap at $i_m$)

For every $m \ge 2$ and every $X \le p_m - 2$, no phrase of $u = T^k c$ starting at $X$ ends after $i_m$. (Even at $k = 0$, $c[X, i_m]$ has no earlier occurrence in $c$ starting before $X$.)

*Proof.* Suppose $c[X, i_m]$ occurs at some $s \in [0, X)$. Set $L = i_m - X = (p_m + p_{m-1} - 2) - X \ge p_{m-1}$. Both $[s, s + L)$ and $[X, i_m)$ lie in $[0, i_m)$, which has period $p_{m-1}$ by (A) at level $m - 1 \ge 1$. Since $L \ge p_{m-1}$, (B) gives $s \equiv X \pmod{p_{m-1}}$, hence $s + L \equiv X + L = i_m \pmod{p_{m-1}}$. Because $p_{m-1} \le L \le s + L < i_m$, period $p_{m-1}$ on $c[0, i_m)$ yields $c[s + L] = c[i_m - p_{m-1}] \neq c[i_m]$ by (A), contradicting $c[s, s + L] = c[X, i_m]$. ∎

*(Remark.)* Note $i_{m-1} = p_{m-1} + p_{m-2} - 2 \le d_m p_{m-1} + p_{m-2} - 2 = p_m - 2$, so Lemma C' strictly extends Theorem 8's cap $X \le i_{m-1}$ across the entire $(d_m - 1)p_{m-1}$ gap created when $d_m \ge 2$. Together with General Lemma P below, $X = p_m - 1$ cannot cross $i_m$ either, while $X = p_m$ does cross $i_m$ (since $c[p_m, i_m] = c[0, p_{m-1} - 1)$ occurs at $0$ and $p_{m-1}$).

### General Lemma P' (least periods of prefixes, non-inductive proof)

For every $m \ge 2$ and every $N$ with $i_{m-1} < N \le i_m$, the least period of $c[0, N)$ is $p_{m-1}$.

*Proof.* $p_{m-1}$ is a period of $c[0, i_m)$ by (A), hence of $c[0, N)$. For $m = 2$, $i_1 = d_1$, $p_1 = d_1 + 1$, and $c[0, d_1 + 1) = a^{d_1} b$ has no period $\le d_1$, because $c[d_1] = b \neq a$.

Now let $m \ge 3$ (so $p_{m-2} \ge p_1 \ge 2$ and $s_{m-2}$ contains both $a$ and $b$), and suppose $1 \le g < p_{m-1}$ is a period of $c[0, N)$. Note $N \ge i_{m-1} + 1 = p_{m-1} + p_{m-2} - 1$.

- **Case $g \le p_{m-2}$.** Then $g + p_{m-1} - \gcd(g, p_{m-1}) \le p_{m-2} + p_{m-1} - 1 \le N$. By [law.fine-wilf](fine-wilf.md), $h = \gcd(g, p_{m-1})$ is a period of $c[0, N)$, hence of $s_{m-1} = c[0, p_{m-1})$. Since $h \mid p_{m-1}$ and $h \le g < p_{m-1}$, $s_{m-1}$ is a proper power, against (F3).
- **Case $p_{m-2} < g \le p_{m-1} - 2$.** Both $g$ and $p_{m-2}$ are periods of $c[0, i_{m-1})$. Since $g + p_{m-2} - \gcd(g, p_{m-2}) < g + p_{m-2} \le p_{m-1} + p_{m-2} - 2 = i_{m-1}$, Fine–Wilf makes $h = \gcd(g, p_{m-2})$ a period of $s_{m-2}$. By (F3), $h = p_{m-2}$, so $g = t p_{m-2}$ for an integer $t \ge 2$. Since $g < i_{m-1} < N$, period $g$ of $c[0, N)$ gives $c[i_{m-1}] = c[i_{m-1} - t p_{m-2}]$. Since $0 \le i_{m-1} - t p_{m-2} < i_{m-1} - p_{m-2} < i_{m-1}$ and $c[0, i_{m-1})$ has period $p_{m-2}$, we get $c[i_{m-1}] = c[i_{m-1} - p_{m-2}]$, contradicting (A) at level $m - 2$.
- **Case $g = p_{m-1} - 1$.** For $0 \le x < N - p_{m-1}$, $c[x + 1] = c[x + 1 + g] = c[x + p_{m-1}] = c[x]$. Thus $c[0, N - p_{m-1} + 1)$ is unary. Since $N - p_{m-1} + 1 \ge p_{m-2}$, $s_{m-2}$ would be unary, contradicting that $s_1 = a^{d_1} b$ is a prefix of $s_{m-2}$. ∎

### General Lemma P (prefix recurrences)

For every $m \ge 2$, the prefix $w = c[0, p_{m-1} - 1)$ occurs at a position $q \in (0, p_m)$ if and only if $q = t p_{m-1}$ for some $1 \le t \le d_m$.

*Proof.* For $1 \le t \le d_m$, $t p_{m-1} + (p_{m-1} - 1) \le (d_m + 1) p_{m-1} - 1 \le d_m p_{m-1} + p_{m-2} + p_{m-1} - 2 = i_m$ (as $p_{m-2} \ge 1$), so period $p_{m-1}$ on $c[0, i_m)$ places $w$ at $t p_{m-1}$.

Conversely, suppose $w$ occurs at $q \in (0, p_m)$ with $p_{m-1} \nmid q$. Since $q + (p_{m-1} - 1) \le p_m + p_{m-1} - 2 = i_m$, the occurrence lies inside $c[0, i_m)$. Set $r = q \bmod p_{m-1} \in (0, p_{m-1})$. Because $r + p_{m-1} - 1 \le 2 p_{m-1} - 2 \le i_m$, shifting by a multiple of $p_{m-1}$ gives an occurrence of $w$ at $r$, so $c[0, N)$ has period $r$, where $N = r + p_{m-1} - 1 \in [p_{m-1}, 2 p_{m-1} - 2] \subseteq [p_{m-1}, i_m]$.
- If $N > i_{m-1}$, General Lemma P' gives least period $p_{m-1} > r$ for $c[0, N)$, impossible.
- If $N \le i_{m-1}$, then $r = N - p_{m-1} + 1 \le p_{m-2} - 1$ (which forces $m \ge 3$ since $p_0 - 1 = 0$). Also $N \ge p_{m-1} = d_{m-1} p_{m-2} + p_{m-3} > p_{m-2} + p_{m-3} - 2 = i_{m-2}$, so $i_{m-2} < N \le i_{m-1}$. By General Lemma P' at level $m - 1$, the least period of $c[0, N)$ is $p_{m-2} > r$, impossible. ∎

### Lemma D' (extended capture window) and Lemma E (propagation)

Define the **extended capture window** at level $m \ge 2$ by $\widetilde{W}_m = [k + p_m, \; p_{m+1} - 2]$ (containing $W_m = [k + p_m, i_m]$, with equality iff $d_{m+1} = 1$).

- **Lemma D'.** Every phrase of $u = T^k c$ starting at $X \in \widetilde{W}_m$ ($m \ge 2$) ends **exactly at $i_{m+1}$**.
  *Proof.* Since $X \ge k + p_m$, $X - p_m \in [k, X)$. Since $X \le p_{m+1} - 2 < i_{m+1}$, period $p_m$ on $c[0, i_{m+1})$ makes $c[X, i_{m+1})$ occur at $X - p_m$, so the phrase reaches at least $i_{m+1}$. By Lemma C' at level $m + 1$ (since $X \le p_{m+1} - 2$), it goes no further. ∎
- **Lemma E.** If a phrase of $u$ ends at $i_{m+1}$ with $m \ge 2$ and $k \le p_m - 2$, then every later phrase of $u$ is $\Phi_r = c[i_r, i_{r+1})$ ($r \ge m + 1$), with least copy distance $p_r$, forced iff $d_{r+1} \ge 2$.
  *Proof.* $k \le p_m - 2$ gives $i_{m+1} = p_{m+1} + p_m - 2 \ge k + p_{m+1}$, so $i_{m+1} \in W_{m+1} \subseteq \widetilde{W}_{m+1}$. By Lemma D' the phrase at $i_{m+1}$ is $\Phi_{m+1}$, and the hypothesis persists since $p_r$ increases. For each $r \ge m + 1$, $i_r - p_r = p_{r-1} - 2 \ge p_m - 2 \ge k$ lies inside $u$: hence the least copy distance in $u$ equals $c$'s least copy distance $p_r$ (Theorem 1 of `law.sturmian-copy-factorisations`), when $d_{r+1} = 1$ the copy $[i_r - p_r, i_r)$ is non-overlapping (so $\Phi_r$ is unforced), and when $d_{r+1} \ge 2$ $\Phi_r$ has no non-overlapping copy in $c$ (Theorem 2 of `law.sturmian-copy-factorisations`), hence none in $u$ (so $\Phi_r$ is forced). ∎

### Theorem 1 (General Sturmian shift synchronisation)

Let $c$ be any characteristic Sturmian word ($d_j \ge 1$ for all $j \ge 1$) and let $k \ge 0$. Let $n \ge 3$ be the least index with $p_{n-2} \ge k + 2$. Then some phrase of $u = T^k c$ ends at $i_m$ for some $m \le n + 1$ when $d_{n+1} \ge 2$, and for some $m \le n + 2$ when $d_{n+1} = 1$. From that $i_m$ onward (and in particular from $i_{n+1}$ when $d_{n+1} \ge 2$, or $i_{n+2}$ when $d_{n+1} = 1$), every phrase of $u$ is $\Phi_r = c[i_r, i_{r+1})$ with least copy distance $p_r$, forced iff $d_{r+1} \ge 2$.

*Proof.* Because $n \ge 3$ and $p_{n-2} \ge k + 2$, we have $p_{n-1} \ge p_{n-2} + 1 \ge k + 3$, so $W_n = [k + p_n, i_n]$ is non-empty and $i_n > k$. If any phrase of $u$ starts in $W_n \subseteq \widetilde{W}_n$, Lemma D' ends it at $i_{n+1}$, and Lemma E (since $k \le p_{n-2} - 2 < p_n - 2$) completes the proof.

Otherwise, no phrase starts in $W_n$. Let $Y \in [k, i_n]$ be the start of the phrase containing position $i_n$, and let $E > i_n$ be its end. Since $Y \notin W_n$, $Y < k + p_n$. By Lemma C' at level $n$, $E > i_n$ forces $Y \ge p_n - 1$.

- **Case $Y = p_n - 1$.** Then $c[p_n - 1, i_n]$ occurs at some $s \in [k, p_n - 1)$. By (A) at level $n$ ($i_n < i_{n+1}$), $c[p_n, i_n] = c[0, p_{n-1} - 1) = w$, so $w$ occurs at $q = s + 1 \in (0, p_n)$. By General Lemma P, $q = t p_{n-1}$ for some $1 \le t \le d_n$. Then $s = t p_{n-1} - 1 < d_n p_{n-1} < i_n$, so period $p_{n-1}$ on $c[0, i_n)$ gives $c[s] = c[p_{n-1} - 1]$, contradicting (Alt) ($c[p_n - 1] \neq c[p_{n-1} - 1]$).
- **Case $Y = p_n + j$ with $0 \le j \le k - 1$.** (This requires $k \ge 1$.)
  - *General Lemma F:* For every $0 \le t < p_n - 2$, $p_{n-1} + t < i_n$ and $p_n + t < 2 p_n - 2 < i_{n+1}$ (since $i_{n+1} \ge 2 p_n + p_{n-1} - 2$ and $p_{n-1} \ge 3$), so (A) at levels $n - 1$ and $n$ gives $c[p_{n-1} + t] = c[t] = c[p_n + t]$. Because $j \le k - 1 \le p_{n-2} - 3 < p_n - 2$ and $p_{n-1} + j \ge p_{n-1} > k$, the factor $c[Y, 2 p_n - 2)$ occurs at $p_{n-1} + j \in [k, Y)$, so $E \ge 2 p_n - 2$. Also $E \le i_{n+1}$ by Lemma C' at level $n + 1$ (as $Y \le i_n \le p_{n+1} - 2$).
  - *Subcase $d_{n+1} = 1$.* Here $p_{n+1} = p_n + p_{n-1}$ and $p_n \ge p_{n-1} + p_{n-2}$, so $E \ge 2 p_n - 2 \ge p_{n+1} + p_{n-2} - 2 \ge k + p_{n+1}$. With $E \le i_{n+1}$, we have $E \in W_{n+1} \subseteq \widetilde{W}_{n+1}$. By Lemma D' at level $n + 1$, the next phrase ends at $i_{n+2}$, and Lemma E applies (since $k \le p_{n-2} - 2 < p_{n+1} - 2$).
  - *Subcase $d_{n+1} \ge 2$.* We first show $E \le p_{n+1} - 2$. Suppose instead $E \ge p_{n+1} - 1$; then $c[Y, p_{n+1} - 1)$ occurs at some $s \in [k, Y)$. Its length is $L = (p_{n+1} - 1) - (p_n + j) = (d_{n+1} - 1) p_n + p_{n-1} - 1 - j \ge p_n + p_{n-1} - 1 - (p_{n-2} - 3) > p_n$. Since $p_{n+1} - 1 < i_{n+1}$, both $[s, s + L)$ and $[Y, p_{n+1} - 1)$ lie in $c[0, i_{n+1})$, so (B) at level $n$ gives $s \equiv Y \pmod{p_n}$. Since $Y = p_n + j$ with $0 \le j < k < p_n$ and $0 \le s < Y$, the only such $s$ is $s = j < k$, contradicting $s \ge k$. Thus $E \le p_{n+1} - 2$. Together with $E \ge 2 p_n - 2 = p_n + (p_n - 2) \ge k + p_n$, this gives $E \in \widetilde{W}_n$. By Lemma D' at level $n$, the next phrase ends at $i_{n+1}$, and Lemma E applies. ∎

### Corollary 2 (Conjecture 6 for all shifts of all Sturmian slopes)

For every characteristic Sturmian word $c$ with directive $(d_1, d_2, \dots)$ and every shift $k \ge 0$:
1. $T^k c$ has **infinitely many forced s-phrases if and only if $d_r \ge 2$ infinitely often**.
2. If $d_r = 1$ for all $r > R$ (an eventually-1 directive), every shift $T^k c$ has **finitely many forced s-phrases**, all ending by $i_{\max(R,\, n + 1 + [d_{n+1}=1])}$ in $c$-coordinates; consequently, by T5 of [law.copy-and-factor-complexity](copy-and-factor-complexity.md), the overlap charge $z_s^{\mathrm{no}}(T^k c[0..L)) - z_s(T^k c[0..L))$ is uniformly bounded as $L \to \infty$.

*Proof.* Immediate from Theorem 1 (after synchronisation at $i_m$, the forced phrases are exactly $\Phi_r$ with $r \ge m$ and $d_{r+1} \ge 2$) and T5 of `law.copy-and-factor-complexity` (each forced phrase contributes at most $\lceil \log_2 e_f \rceil - 1$ to $z_s^{\mathrm{no}} - z_s$). ∎

---

## 2. Unbounded lag off Fibonacci and run-boundary copy location (independently-proved; checked)

On the Fibonacci word ($d_n \equiv 1$), Theorem 8/10 of `law.sturmian-copy-factorisations` bounds the synchronisation lag $(S(f, k) - k)/(k + 1)$ by $\phi^6 - 1 \approx 15.944$. That constant bound is specific to bounded partial quotients: a single large partial quotient $d_3 = D$ breaks it linearly in $D$ already at shift $k = 2$, creating arbitrarily long identical copies with **zero matching whole s-phrase tokens**.

### Parse-Invariance Lemma (interior maximal runs, any finite alphabet)

Let $T$ be any word containing two occurrences $T[p_1, p_1 + L) = T[p_2, p_2 + L) = x$ of a factor $x$, with offset $\Delta = p_2 - p_1$. If $R_2 = [\ell_2, r_2)$ is a maximal run of $T$ of least period $p_R$ that is **strictly interior** to the second occurrence ($p_2 < \ell_2$ and $r_2 < p_2 + L$), then $R_1 = [\ell_2 - \Delta, r_2 - \Delta)$ is a maximal run of $T$ strictly interior to the first occurrence, with the exact same period $p_R$, length $r_2 - \ell_2$, left/right break letters $(T[\ell_2 - 1], T[r_2])$, and relative offset $\ell_1 - p_1 = \ell_2 - p_2$. Consequently, indexing maximal runs by their run-boundary signature $\kappa(R) = (p_R, |R|, T[\ell - 1], T[r])$ and running outward longest common extension (LCE) from $(r_1, r_2)$ recovers the exact maximal copy containing $[p_1, p_1 + L)$ and $[p_2, p_2 + L)$, independently of any phrase or grammar boundaries.

*Proof.* Because $p_2 < \ell_2$ and $r_2 < p_2 + L$, the closed-open interval $[\ell_2 - 1, r_2 + 1)$ lies completely inside $[p_2, p_2 + L)$. Shifting by $-\Delta$ preserves every letter of $T[\ell_2 - 1, r_2 + 1)$, hence preserves period $p_R$, least-period minimality, and both boundary mismatches $T[\ell - 1] \neq T[\ell - 1 + p_R]$ and $T[r] \neq T[r - p_R]$. ∎

### Theorem 3 (Unbounded lag, small whole-token miss, run-boundary recovery, and high-$d$ obstruction)

For any integer $D \ge 2$, let $c^{(D)}$ be the characteristic Sturmian word with directive $(1, 1, D, 1, 1, \dots)$, so $p_1 = 2$, $p_2 = 3$, $p_3 = 3D + 2$, $p_4 = 3D + 5$, $p_5 = 6D + 7$, and $i_3 = 3D + 3$, $i_4 = 6D + 5$, $i_5 = 9D + 10$.

1. **Exact misaligned s-factorisation at $k = 2$.** The s-factorisation of $T^2 c^{(D)}$ (in $c^{(D)}$-coordinates) begins with the six exact phrases
   $$[2, 3), \; [3, 4), \; [4, 5), \; [5, 3D + 3), \; [3D + 3, 6D + 2), \; [6D + 2, 9D + 10),$$
   where $[6D + 2, 9D + 10)$ is forced, synchronisation with $c^{(D)}$ occurs at $i_5 = 9D + 10$, and every later phrase is $\Phi_r = c^{(D)}[i_r, i_{r+1})$ (unforced). In particular, the lag ratio $(i_5 - 2)/(2 + 1) = 3D + 8/3 \to \infty$ as $D \to \infty$, violating Fibonacci's $\phi^6 - 1$ bound for every $D \ge 5$.
2. **Complete whole-token miss.** Across the $(9D + 7)$-letter identical copy $x = c^{(D)}[3, 9D + 10)$, $c^{(D)}$'s whole s-phrases are $[3, 3D+3)$, $[3D+3, 6D+5)$, $[6D+5, 9D+10)$, while $T^2 c^{(D)}$'s are $[3, 4)$, $[4, 5)$, $[5, 3D+3)$, $[3D+3, 6D+2)$, $[6D+2, 9D+10)$. **Zero whole s-phrases match** between the two parses.
3. **Exact run-boundary recovery.** The interval $R = [3D + 2, 6D + 8)$ is a strictly interior maximal run of $x$ of least period $p_2 = 3$ and length $3D + 6 = (D + 2)p_2$ (left break $c[3D + 1] = b \neq a = c[3D + 4]$, right break $c[6D + 8] = b \neq a = c[6D + 5]$), and it is the **unique** maximal period-3 run of length $3D + 6$ in $c^{(D)}[0, 9D + 10)$. By the Parse-Invariance Lemma, matching this single anchor `(p=3, len=3D+6)` between $c^{(D)}[0, 9D+10)$ and a shifted occurrence of $x$ aligns position $6D + 8$ with zero ambiguity, and outward LCE recovers the exact $(9D + 7)$-letter copy $x$.
4. **High-$d$ interior-run obstruction.** Inside the prefix run $c^{(D)}[0, i_3)$ of length $3D + 3$, no maximal run of period $\ge p_2 = 3$ is strictly interior: the entire prefix has period $3$ (so its period-3 boundaries lie outside the interior), and every factor of length $\ge 6$ inside it is a factor of $(aba)^\mathbb{Z}$ whose least period is $3$. Thus large-scale run-boundary anchoring fails for copies contained inside a single high-exponent run, where periodic phase/critical-cut anchoring ([synthesis-2026-12-08-christoffel-critical-residues](../derivations/2026-12-08-explore--synthesis-98ca0d.md)) takes over.

*Proof.* Writing out $s_1 = ab$, $s_2 = aba$, $s_3 = (aba)^D ab$, $s_4 = (aba)^D ab \cdot aba$, $s_5 = s_4 s_3$, $s_6 = s_5 s_4$, we read the exact prefix $c^{(D)}[0, 9D + 10)$:
$$c^{(D)}[0, 3D) = (aba)^D, \quad c^{(D)}[3D, 3D + 2) = ab, \quad c^{(D)}[3D + 2, 6D + 5) = (aba)^{D+1}, \quad c^{(D)}[6D + 5, 6D + 7) = ab, \quad c^{(D)}[6D + 7, 9D + 10) = (aba)^D ab a.$$
In particular, $s_5 = s_4 s_3$ ends with $c[6D + 5, 6D + 7) = ab$, and $s_4 = (aba)^D ab\,aba$ appended at $6D + 7$ begins with $a b a a$, so $c[6D + 5, 6D + 8) = aba$ extends the period-3 run $[3D + 2, 6D + 5)$ to $c[3D + 2, 6D + 8) = (aba)^{D+2}$, followed by $c[6D + 8] = b \neq a = c[6D + 5]$.
Now check each clause:
1. Since $D \ge 2$, $c[2, 6) = aaba$, giving $T^2 c^{(D)}$'s first three phrases $[2, 3) = a$ (fresh), $[3, 4) = a$ (copies from $2$; $ab$ absent in $[2, 3)$), $[4, 5) = b$ (fresh). At $X = 5$, note $5 \in \widetilde{W}_2 = [2 + 3, 3D] = [5, 3D]$, so Lemma D' gives the exact phrase $[5, 3D + 3) = [5, i_3)$. At $X = 3D + 3$, $c[3D + 3, 6D + 2) = ba(aba)^{D-1}$ equals $c[4, 3D + 3)$ (source $4 \ge 2$). Could $c[3D + 3, 6D + 3) = ba(aba)^{D-1}a$ (period $3$, length $3D \ge 6$) occur at any $s \in [2, 3D + 3)$? At $s \in \{2, 3\}$, $c[s] = a \neq b$; at $s = 4$, $c[4 + 3D - 1] = c[3D + 3] = b \neq a$; for $5 \le s \le 3D$, $s \le i_3 - 3$ and $s + 3D > i_3$, so period $3$ would force $c[i_3] = c[i_3 - 3]$, contradicting (A); for $s = 3D + 1$, $c[3D+1, 3D+4) = bab \neq baa$; for $s = 3D + 2$, $c[s] = a \neq b$. Thus phrase 5 is exactly $[3D + 3, 6D + 2)$. At $X = 6D + 2$, since $D \ge 2$ we have $2 + p_4 = 3D + 7 \le 6D + 2 \le 6D + 5 = i_4$, so $6D + 2 \in W_4$. By Lemma D', phrase 6 is $[6D + 2, i_5) = [6D + 2, 9D + 10)$, and Lemma E propagates all later phrases. Its length is $3D + 8 > p_4 = 3D + 5$; by (B) at level $4$ inside $c[0, i_5)$, its only earlier copy in $[2, 6D + 2)$ starts at $6D + 2 - p_4 = 3D - 3$, which overlaps $[6D + 2, 9D + 10)$ by $3$ letters, so it is forced.
2. Comparing the two interval lists on $[3, 9D + 10)$ directly shows their intersection is empty.
3. Since $c[3D + 2, 6D + 8) = (aba)^{D+2}$ (period $3$, length $3D + 6$), $c[3D + 1] = b \neq a = c[3D + 4]$, and $c[6D + 8] = b \neq a = c[6D + 5]$, $[3D + 2, 6D + 8)$ is a maximal period-3 run strictly inside $[3, 9D + 10)$. Any other maximal period-3 run in $[0, 9D + 10)$ lies either in $[0, 3D + 3)$ (length $3D + 3 < 3D + 6$) or starts at or after $6D + 7$ (remaining length inside $[0, 9D + 10)$ is at most $3D + 3 < 3D + 6$). Thus $[3D + 2, 6D + 8)$ is unique.
4. $c^{(D)}[0, i_3) = (aba)^{D+1}$ has period $3$; any subfactor of length $2q$ with $q \ge 3$ already has period $3$, so its least period is at most $3$, and if its least period is $3$ it extends to the full $[0, i_3)$, hence is not strictly interior. ∎

**Small explicit example ($D = 2$, 25-letter copy missed 100% by whole-token matching).**
For $d = (1, 1, 2, 1, 1, \dots)$, $i_5 = 28$ and $c^{(2)}[0, 28) = \texttt{abaabaababaabaabaababaabaaba}$. On the 25-letter factor $x = c^{(2)}[3, 28) = \texttt{abaababaabaabaababaabaaba}$:
- $c^{(2)}$ parses $x$ into 3 whole s-phrases: `abaaba` (`[3,9)`), `baabaaba` (`[9,17)`), `ababaabaaba` (`[17,28)`).
- $T^2 c^{(2)}$ parses $x$ into 5 whole s-phrases: `a` (`[3,4)`), `b` (`[4,5)`), `aaba` (`[5,9)`), `baaba` (`[9,14)`), `abaababaabaaba` (`[14,28)`).
- Matching whole tokens finds **0 matches**. Yet the unique maximal period-3 run `[8, 20) = abaabaabaaba` (length 12, breaks `c[7]=b != c[10]=a` and `c[20]=b != c[17]=a`) is strictly interior to $x$, aligns position 20 directly, and outward LCE recovers all 25 letters of $x$ (and at $D = 4$, recovers all 43 letters of $c^{(4)}[3, 46)$ via `[14, 32) = (aba)^6`).

---

## 3. Failure modes off the Sturmian family: Thue-Morse permanent desynchronisation and square-free empty anchors

Copy-boundary synchronisation fails permanently on the canonical overlap-free binary non-Sturmian word — the Thue-Morse word $t = \lim \mu^n(0)$ ($\mu(0) = 01$, $\mu(1) = 10$) — where critical exponent $2$ removes the exponent-$>2$ prefix runs that create Sturmian capture windows.

### Parity Lemma (self-contained recognisability for Thue-Morse $t$)

In $t = \lim \mu^n(0)$:
1. None of `000`, `111`, `01010`, `10101` occurs in $t$.
2. Every factor $v$ of $t$ of length $|v| \ge 5$ occurs only at positions of a single parity.
3. For integers $0 \le a < b$ with $b - a \ge 2$ (so $2(b - a) + 1 \ge 5$), the factor $t[2a, 2b + 1)$ occurs at position $s$ in $t$ **if and only if** $s = 2 s'$ is even and $t[s', s' + b - a] = t[a, b]$.

*Proof.* By definition $t[2j, 2j + 2) = \mu(t[j]) \in \{01, 10\}$ for every $j \ge 0$, so `00` and `11` never occur at an even position. Thus `000` and `111` cannot occur (one of their two adjacent equal pairs would start at an even position). If `01010` occurred at $2j$, then $\mu(t[j, j + 3))$ would start `01010`, forcing $t[j, j + 3) = 000$; if it occurred at $2j + 1$, then $\mu(t[j, j + 3))$ would end `01010`, forcing $t[j, j + 3) = 111$; both are impossible, and `10101` is excluded by swapping $0 \leftrightarrow 1$.

The only length-5 binary words avoiding `00` and `11` are `01010` and `10101`, so every factor $v$ of $t$ of length $\ge 5$ contains `00` or `11`, whose offset inside $v$ must land on an odd index in $t$ — fixing the parity of every occurrence of $v$. For (3), any occurrence of $t[2a, 2b + 1)$ at $s$ therefore has $s = 2 s'$ even. Writing $t[2s', 2s' + 2(b - a) + 1) = \mu(t[s', s' + b - a)) \cdot \mathrm{first}(\mu(t[s' + b - a]))$, injectivity of $\mu$ and $\mathrm{first}(\mu(x)) = x$ give equivalence with $t[s', s' + b - a] = t[a, b]$. ∎

### Theorem 4 (Thue-Morse permanent desynchronisation, independently-proved; checked)

1. From position $20$ onward, the s-factorisation of $t$ ($k = 0$) consists of the exact phrases
   $$[5 \cdot 2^m, \; 13 \cdot 2^{m-1}) \quad (\text{copy at } 3 \cdot 2^{m-1}) \qquad\text{and}\qquad [13 \cdot 2^{m-1}, \; 5 \cdot 2^{m+1}) \quad (\text{copy at } 2^{m-1})$$
   for all $m \ge 2$.
2. From position $8$ onward (in $t$-coordinates), the s-factorisation of $T^1 t$ ($k = 1$) consists of the exact phrases
   $$[2^m, \; 3 \cdot 2^{m-1}) \quad (\text{copy at } 2^{m-1}) \qquad\text{and}\qquad [3 \cdot 2^{m-1}, \; 2^{m+1}) \quad (\text{copy at } 3 \cdot 2^{m-2})$$
   for all $m \ge 3$. Moreover, for every $m \ge 3$, $t[2^m, 3 \cdot 2^{m-1} + 1)$ has no occurrence in $[0, 2^m)$, and $t[3 \cdot 2^{m-1}, 2^{m+1} + 1)$ occurs in $[0, 3 \cdot 2^{m-1})$ **only at $s = 0$**. Hence any shift $T^k t$ ($k \ge 1$) that lands on $2^m$ (with $2^{m-1} \ge k$) or $3 \cdot 2^{m-1}$ (with $3 \cdot 2^{m-2} \ge k$) remains locked on $\{2^r, 3 \cdot 2^{r-1}\}$ forever.
3. **Permanent desynchronisation.** Beyond position $6$, every s-phrase boundary of $t$ has odd part $5$ or $13$ (the boundaries $\le 20$ are $1, 2, 3, 5, 6, 10, 13, 20$), whereas every s-phrase boundary of $T^1 t$ has odd part $1$ or $3$ (the boundaries $\le 8$ are $2, 3, 4, 6, 8$). The two boundary sets are **disjoint on $[7, \infty)$**: $t$ and $T^1 t$ share an infinite identical suffix $t[7, \infty)$ with **zero shared s-phrase boundaries**.

*Proof.*
- **Clause (1), induction on $m \ge 2$:** Finite inspection of $t[0, 41)$ verifies the prefix phrases $[0,1), [1,2), [2,3), [3,5), [5,6), [6,10), [10,13), [13,20)$ and base case $m = 2$: $t[20, 26) = t[6, 12)$ with $t[20, 27)$ absent in $[0, 20)$, and $t[26, 40) = t[2, 16)$ with $t[26, 41)$ absent in $[0, 26)$ (`check.out`, C6). Given level $m \ge 2$, applying $\mu$ to the two copies yields $t[5 \cdot 2^{m+1}, 13 \cdot 2^m) = t[3 \cdot 2^m, 6 \cdot 2^m)$ and $t[13 \cdot 2^m, 5 \cdot 2^{m+2}) = t[2^m, 2^m + 7 \cdot 2^m)$. Both extended factors $t[5 \cdot 2^{m+1}, 13 \cdot 2^m + 1)$ (length $3 \cdot 2^m + 1 \ge 13$) and $t[13 \cdot 2^m, 5 \cdot 2^{m+2} + 1)$ (length $7 \cdot 2^m + 1 \ge 29$) have even endpoints and length $\ge 5$. By the Parity Lemma (3), any occurrence before their start would halve to an occurrence of the corresponding level-$m$ extended factor before its start, contradicting the induction hypothesis.
- **Clause (2), induction on $m \ge 3$:** Finite inspection of $t[1, 17)$ verifies the prefix phrases of $T^1 t$ up to $8$ ($[1,2), [2,3), [3,4), [4,6), [6,8)$ — at $6$, $t[6, 9) = 011$ occurs only at $0 < 1$, forcing the split from $t$'s $[6, 10)$) and base case $m = 3$: $t[8, 12) = t[4, 8)$ with $t[8, 13) = 10010$ absent in $[0, 8)$, and $t[12, 16) = t[6, 10)$ with $t[12, 17) = 01101$ occurring in $[0, 12)$ only at $s = 0$ (`check.out`, C6). Given level $m \ge 3$, applying $\mu$ yields $t[2^{m+1}, 3 \cdot 2^m) = t[2^m, 2^{m+1})$ and $t[3 \cdot 2^m, 2^{m+2}) = t[3 \cdot 2^{m-1}, 5 \cdot 2^{m-1})$. By the Parity Lemma (3) (both extended lengths are $2^m + 1 \ge 9 \ge 5$, even endpoints), $t[2^{m+1}, 3 \cdot 2^m + 1)$ has no occurrence in $[0, 2^{m+1})$, and any occurrence of $t[3 \cdot 2^m, 2^{m+2} + 1)$ at $s \in [0, 3 \cdot 2^m)$ must have $s = 2 s'$ with $s' = 0$, hence $s = 0$ only. Because $s = 0 < k$ is forbidden in every $T^k t$ ($k \ge 1$), both the $T^1 t$ factorisation and the lock-in claim for $T^k t$ follow.
- **Clause (3):** Direct comparison of odd parts $\{5, 13\}$ vs $\{1, 3\}$. ∎

### Independence of synchronisation and run-boundary anchoring (observation)

Two non-Sturmian examples separate the two copy-location mechanisms cleanly:
- **Thue-Morse $t$:** phrase-boundary synchronisation fails permanently at $k = 1$ (and computationally every shift $1 \le k \le 500$ locks onto $\{2^m, 3 \cdot 2^{m-1}\}$, never synchronising with $t$), yet $t$ contains squares (maximal runs of exponent $2$ at arbitrarily large periods $2^r$) that remain parse-invariant anchors.
- **Thue's ternary square-free word $\Delta$** (gaps between consecutive `1`s in $t$): $\Delta$ has **zero maximal runs** (0 squares in prefix 2000, `check.out` C7), so run-boundary anchoring has an empty anchor set on copies of arbitrary length; yet all 20 shifts $T^k \Delta$ ($1 \le k \le 20$) tail-synchronised with $\Delta$ on prefix 10 000 (computational observation, not proved).

---

## Checks (`research/word-structures/sturmian-shift-synchronisation/check.py` -> `check.out`)

Rules C0–C7 and mutants M1–M3 were frozen in `LOG.md` before `check.py` ran (62.14 s, 0 theorem-check failures):
- **C0 (calibration):** SAM s-factoriser matches quadratic brute force on all 8 190 binary words of length $\le 12$ plus 20 Sturmian/Thue-Morse prefixes (8 200 checks, 0 failures).
- **C1 (Lemma C'):** 301 179 checks on $\{1, \dots, 4\}^5$ with tails of 1s and 2s, 0 failures.
- **C2 (General Lemma P'):** 291 296 checks on $\{1, \dots, 4\}^5$, 0 failures.
- **C3 (General Lemma P):** 6 417 checks on $\{1, \dots, 4\}^5$, 0 failures.
- **C4 (Theorem 1):** 1 007 shifts across constant, alternating, eventually-1, and 40 random directives in $\{1, \dots, 6\}^{25}$ (including 635 early $d_{n+1} \ge 2$ cases and 1 788 post-synchronisation phrase/forcedness/copy-distance checks), 0 failures.
- **C5 (Theorem 3):** all 49 cases $D = 2 \dots 50$ of $d^{(D)}$ at $k = 2$ pass exact phrases, forcedness, 0 whole-token matches, unique interior maximal period-3 run, exact outward-LCE copy recovery, and high-$d$ obstruction on $c^{(D)}[0, i_3)$ ($D \le 15$).
- **C6 (Theorem 4):** Parity Lemma, base cases, exact formulas on length 100 000 (32 phrases each, 0 shared boundaries past 6), and survey of $1 \le k \le 500$ (500/500 locked onto $\{2^m, 3 \cdot 2^{m-1}\}$).
- **C7 ($\Delta$):** 0 squares in prefix 2000; 20/20 shifts $1 \le k \le 20$ tail-synchronised on prefix 10 000.
- **Mutants:** Frozen **M1** ($X = p_m - 1$) gave 0/7 258 crossings (kept as a diagnosed rule defect: Case 1 of Theorem 1 sharpens Lemma C' to $X \le p_m - 1$); post-freeze **M1b** ($X = p_m$) was caught on 7 258/7 258 cases. **M2** (Fibonacci bound on $d^{(D)}$) was caught on 46/49 cases ($D \ge 5$). **M3** (universal binary recurrent shift sync) was caught on Thue-Morse $t$ vs $T^1 t$.

## Open

- Conjecture 6 of `law.sturmian-copy-factorisations` for uncountable non-shift intercepts $\rho \notin \mathbb{Z}\alpha \bmod 1$.
- Proof that every shift $T^k t$ ($k \ge 2$) of Thue-Morse enters the $\{2^m, 3 \cdot 2^{m-1}\}$ orbit (proved here for $k = 1$, plus permanent lock-in once entered for all $k \ge 1$).
- Proof of the observed shift synchronisation of Thue's ternary square-free word $\Delta$.
- Second-reader verification of Theorems 1–4.
