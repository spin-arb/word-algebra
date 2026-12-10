+++
id = "law.periodic-local-period-spectral-gap"
kind = "law"
notation = "W = r^Z a bi-infinite periodic word with primitive root r of length n >= 2 over any finite alphabet Sigma; rho(W, i) = min{p >= 1 : W[i-p..i) = W[i..i+p)} the central local period at cut i in Z/nZ; critical cuts satisfy rho(W, i) = n; rho_max(W) = max{rho(W, i) : rho(W, i) < n} (0 if all cuts are critical); G(W) = maximum cyclic distance between consecutive critical residues of W; for Christoffel word w_{h,n} = 0 z_{h,n} 1 (gcd(h, n) = 1, 1 <= h <= n - 1), q = h^{-1} mod n in [1, n - 1], m = min(q, n - q), M = max(q, n - q) = n - m; for finite text T and radius r >= 1, rho_r(T, i) = min{p in [1, r] : T[i-p..i) = T[i..i+p)} (inf if none) and A_r(T) = {i in [r, |T| - r] : rho_r(T, i) = inf}; rho(w, i) the finite-word central local period with external letters free"
standing = "independently-proved (Theorems 1-5, arguments below; Theorem 5(O3) uses overlap-freeness of binary Thue-Morse, classical/source-stated; Theorem 3 uses the criticality of cut 0 in w_{a,q}^Z from synthesis-98ca0d T1 / binary-interior-tight-critical-gaps Lemma L); computational-evidence (check.py, check.out, 0 failures across K1-K7 and post-run-1 K6b); no second reader"
statement = "Theorem 1 (Universal half-period spectral gap): for every primitive root r of length n >= 2 over any alphabet, every non-critical cut of W = r^Z satisfies rho(W, i) <= floor((n - 1) / 2); this bound is attained over {0, 1} for every n >= 3. Theorem 2 (Christoffel standard factorisation & reflection): for every lower Christoffel word w_{h,n} (n >= 3, q = h^{-1} mod n, qh - an = 1, b = h - a), cut q yields w_{h,n} = w_{a,q} w_{b,n-q}, and W satisfies W[n - q - 1 - j] = W[j]. Theorem 3 (Exact Christoffel non-critical maximum): for W = w_{h,n}^Z (n >= 3), every cut in the short open arc satisfies rho(W, i) <= M mod m < m, and max_{i not in {0, n - q}} rho(W, i) = rho(W, q) = rho(W, (n - 2q) mod n) = m = min(q, n - q); over coprime h, max_h rho_max(w_{h,n}) = floor((n - 1) / 2) for n != 2 (mod 4) and n/2 - 2 for n = 2 (mod 4), n >= 6. Theorem 4 (Parameter-free dyadic windowed critical-cut copy locator): for every periodic factor u = T[p_1..p_1+L) = T[p_2..p_2+L) of least period n >= 2, the dyadic radius r* = 2^{floor(log2(n - 1))} lies in [max(1, rho_max(W)), n - 1] (and on Christoffel runs r_dyad = 2^{ceil(log2 m)} also lies in [m, n - 1]); for any r in that operating window, A_r(T) intersected with [p_s + r, p_s + L - r] equals the exact critical residues of W, guarantees a shared cross-boundary anchor across all conjugates iff L >= 2r + G(W) - 1 (n + m - 1 optimal on Christoffel, < 5n/2 dyadic), and uniquely recovers (n, q, h) from three consecutive anchors iff L >= 2r + 2n - m - 1. Theorem 5 (Exact failure modes): (O1) finite-word truncation breaks the half-period gap up to p - 1 at w_p = 0^{p-1} 1 0^{p-2} (p >= 4); (O2) off-Christoffel periodic roots keep the spectral gap but break 2-cut sparsity and single-bit disambiguation (first binary collision at n = 6, 001011; ternary all-critical density 1 at 0102); (O3) square-free words give density 1 for all r >= 1, and binary Thue-Morse t has rho(t, 2k) <= 2 (k >= 1) and rho(t, 2k + 1) = inf, so A_r(t) is exactly all odd cuts in [r, |t| - r] with constant density 1/2 for every r >= 2."
hypotheses = ["Theorem 1: primitive root r of length n >= 2 over any finite alphabet Sigma; bi-infinite periodic extension W = r^Z (for finite words without interiority margin, see Theorem 5 O1)", "Theorems 2-3: binary alphabet {0, 1}, lower Christoffel word w_{h,n} with n >= 3 and gcd(h, n) = 1; n = 2 has no non-critical cuts and w_{1,2} = 01 = w_{0,1} w_{1,1}", "Theorem 4: two occurrences of a factor u of length L in T with u a factor of W = r_0^Z of least period n >= 2; anchor-based LCE requires no knowledge of phrase/grammar boundaries", "Theorem 5 (O3): overlap-freeness of the binary Thue-Morse word t = mu^inf(0) with mu(0) = 01, mu(1) = 10"]
sources = [
  "acow; acow-ms; manuscript pp. 60-63; ch. 2, sec. 2.2.1; central words, standard factorisation, Prop. 2.2.12 (through library/constructions/central-words.md and library/constructions/standard-sturmian-words.md)",
  "acow; acow-ms; manuscript pp. 249-253; ch. 8, sec. 8.2; central local periods and critical points (through library/laws/binary-interior-tight-critical-gaps.md)",
  "appcw; appcw-ms; manuscript pp. 410-411; ch. 8, sec. 8.3.2; s-factorisation (through library/laws/copy-and-factor-complexity.md and library/laws/sturmian-copy-factorisations.md)",
  "library/derivations/2026-12-08-explore--synthesis-98ca0d.md (base 2fc2a18f827b4d18e74e5f7db1d83067457ebe52, #158: T1, T2, T3, rotation identities (+) and (-), open item on standard factorisation at cut q)",
  "library/laws/sturmian-copy-factorisations.md (base 2fc2a18f827b4d18e74e5f7db1d83067457ebe52, #159: Theorems 8 and 10, A-chain and B-chain boundaries of T^k f)",
]
dependencies = ["library/derivations/2026-12-08-explore--synthesis-98ca0d.md", "library/laws/binary-interior-tight-critical-gaps.md", "library/laws/sturmian-copy-factorisations.md", "library/laws/copy-and-factor-complexity.md", "library/constructions/central-words.md", "library/constructions/standard-sturmian-words.md"]
evidence = ["research/factorisation-and-periodicity/periodic-local-period-spectral-gap/LOG.md", "research/factorisation-and-periodicity/periodic-local-period-spectral-gap/check.py", "research/factorisation-and-periodicity/periodic-local-period-spectral-gap/check.out", "research/factorisation-and-periodicity/periodic-local-period-spectral-gap/check.run1.out", "research/factorisation-and-periodicity/periodic-local-period-spectral-gap/check.run2.out", "research/factorisation-and-periodicity/periodic-local-period-spectral-gap/findings.tsv"]
+++

# The half-period local-period spectral gap, Christoffel critical cuts, and parameter-free cross-boundary copy anchoring

The derivation [synthesis-98ca0d](../derivations/2026-12-08-explore--synthesis-98ca0d.md) (#158) proved that a Christoffel periodic word $W = w_{h,n}^{\mathbb{Z}}$ has exactly two critical residues, $0$ and $n - q$ ($q = h^{-1} \bmod n$), and bounded every non-critical local period by $\max(q, n - q) < n$. That bound can sit at $n - 1$, leaving a gap of only $1$ below the period $n$ and requiring prior knowledge of $n$ and $q$ to separate critical cuts from non-critical ones.

This record proves a sharper, universal phenomenon: **no bi-infinite periodic word $W = r^{\mathbb{Z}}$ over any alphabet ever has a local period in $(\lfloor (n - 1)/2 \rfloor, n)$** (Theorem 1). On Christoffel words, the non-critical maximum is exactly $m = \min(q, n - q) \le \lfloor (n - 1)/2 \rfloor$, attained at the standard-factorisation cut $q$ (Theorems 2–3, also proving the open standard-factorisation claim of #158). Because the gap is at least a factor of two, a **parameter-free dyadic windowed anchor family** $\mathcal{A}_{2^k}(T)$ requires no knowledge of $n$, $h$, $q$, run boundaries or phrase boundaries, extracts the exact critical residues of every periodic factor of period $n \ge 2$, and locates long earlier copies even when two occurrences have completely disjoint grammar or s-factorisation phrase boundaries (Theorem 4, Examples A–B). Finally, Theorem 5 separates what survives off the Christoffel and Fibonacci families from what fails: finite-word boundary truncation breaks the half-period gap up to $p - 1$; off-Christoffel periodic roots retain the gap but lose 2-cut sparsity and single-bit phase disambiguation; and overlap-free/square-free aperiodic words never sparsify (with an exact closed-form proof that binary Thue-Morse locks $\mathcal{A}_r(t)$ to all odd cuts at constant density $1/2$ for every $r \ge 2$).

Every computational check referenced below is in `research/factorisation-and-periodicity/periodic-local-period-spectral-gap/check.out` (0 failures across K1–K7 and post-run-1 K6b; prior defective runs preserved as `check.run1.out` and `check.run2.out`). Finite checks are computational evidence, not proof; no second reader has checked these proofs.

---

## Theorem 1: Universal half-period local-period spectral gap (independently-proved; checked)

Let $W = r^{\mathbb{Z}}$ be a bi-infinite periodic word with primitive root $r$ of length $n \ge 2$ over any finite alphabet $\Sigma$.

1. **(Euclidean square reduction.)** If cut $i \in \mathbb{Z}/n\mathbb{Z}$ carries a centred square of half-length $p$ with $\lfloor n/2 \rfloor < p < n$, put $q' = n - p$ (so $1 \le q' < n/2 < p$) and write $p = a q' + r'$ with $a = \lfloor p/q' \rfloor \ge 1$ and $0 \le r' < q'$. Then cut $i$ carries a centred square of half-length $r'$ when $r' > 0$, and of half-length $q'$ when $r' = 0$.
2. **(Universal spectral gap.)** Every non-critical cut $i$ of $W$ satisfies
   $$\rho(W, i) \le \left\lfloor \frac{n - 1}{2} \right\rfloor.$$
   Equivalently, the local-period spectrum $\{\rho(W, i) : i \in \mathbb{Z}/n\mathbb{Z}\}$ is disjoint from $(\lfloor (n - 1)/2 \rfloor, n)$.
3. **(Exact tightness for every $n \ge 3$.)** Over $\{0, 1\}$, $\max\{\rho(W, i) : \rho(W, i) < n\} = \lfloor (n - 1)/2 \rfloor$ is attained for every $n \ge 3$: by the Christoffel word $w_{2, 2k+1}$ for odd $n = 2k + 1$, by $0001$ for $n = 4$, and by $(0^{k-2} 1)^2 1 0$ for every even $n = 2k \ge 6$. (For $n = 2$, $r = 01$ has no non-critical cuts and the bound holds vacuously.)

*Proof.*

*(1)* By hypothesis, $W[i - p + u] = W[i + u]$ for every $0 \le u < p$. By period $n$, $W[i - n + u] = W[i + u] = W[i - p + u]$ for $0 \le u < p$. Setting $y = i - p + u$ gives $i - n + u = y - (n - p) = y - q'$, so
$$W[y - q'] = W[y] \qquad \text{for every } y \in [i - p, i).$$
- **Case $r' > 0$.** Let $0 \le t < r'$. Since $r' < q' < p$, we have $W[i + t] = W[i - p + t]$. For $s = 0, 1, \dots, a - 1$, put $y_s = i - r' + t - s q'$. Then $y_s \le i - r' + t < i$ and $y_s \ge i - r' - (a - 1)q' = i - p + q' > i - p$, so every $y_s \in [i - p, i)$. Chaining $W[y_s - q'] = W[y_s]$ across $s = 0, \dots, a - 1$ gives
  $$W[i - r' + t] = W[y_0] = W[y_1] = \dots = W[y_{a-1} - q'] = W[i - a q' - r' + t] = W[i - p + t] = W[i + t].$$
  Hence cut $i$ carries a centred square of half-length $r' < q' < n/2$.
- **Case $r' = 0$.** Here $p = a q'$ with $a \ge 2$ (since $p > n/2 > q'$). For $0 \le t < q'$, again $W[i + t] = W[i - p + t]$. For $s = 0, 1, \dots, a - 2$, $y_s = i - q' + t - s q'$ satisfies $i - p < i - p + q' \le y_s < i$, so chaining $a - 1$ steps gives $W[i - q' + t] = W[i - a q' + t] = W[i - p + t] = W[i + t]$. Hence cut $i$ carries a centred square of half-length $q' < n/2$.

*(2)* Let $p = \rho(W, i) < n$. By (1), $p$ cannot lie in $(\lfloor n/2 \rfloor, n)$, because a strictly shorter centred square would contradict minimality of $\rho(W, i)$. If $n = 2k$ is even and $p = k$, then $W[i - k..i) = W[i..i + k)$; by period $2k$, $W[i + k..i + 2k) = W[i - k..i) = W[i..i + k)$, so $W$ has period $k < n$, contradicting primitivity of $r$. Thus $p \le k - 1 = \lfloor (n - 1)/2 \rfloor$ for even $n = 2k$, and $p \le k = \lfloor (n - 1)/2 \rfloor$ for odd $n = 2k + 1$.

*(3)* For odd $n = 2k + 1 \ge 3$, $w_{2, 2k+1}$ has $q = 2^{-1} \bmod (2k+1) = k + 1$ and $m = \min(q, n - q) = k = \lfloor (n - 1)/2 \rfloor$, so Theorem 3 below gives $\rho(W, q) = k$. For $n = 4$, $r = 0001$ is primitive and $\rho(W, 1) = 1 = \lfloor 3/2 \rfloor$. For even $n = 2k \ge 6$, let $u = 0^{k-2} 1$ and $r = u u 1 0$ (length $2k$). Since $k \ge 3$, $r$ begins and ends with $0$, so the factor $11$ occurs at a unique residue $(2k - 3, 2k - 2)$ per period; hence $r$ is primitive. At cut $i = k - 1$, $W[0..k-1) = u = W[k-1..2k-2)$ gives a centred square of half-length $k - 1$. For any $1 \le p \le k - 2$, the last letter of the left half is $W[k - 2] = 1$, whereas the last letter of the right half is $W[k - 2 + p] = 0$ (since $k - 1 \le k - 2 + p \le 2k - 4$), so no shorter square exists. Thus $\rho(W, k - 1) = k - 1 = \lfloor (n - 1)/2 \rfloor$. $\blacksquare$

**Check (K1):** 0 failures across all 11,517 primitive necklaces (binary $2 \le n \le 15$, ternary $2 \le n \le 9$, quaternary $2 \le n \le 7$; 116,294 cuts, 780 direct reduction instances) and all 99 tightness witnesses ($n = 3..101$).

---

## Theorem 2: Standard factorisation of $w_{h,n}$ at cut $q$ and reflection symmetry (independently-proved; checked)

Let $w_{h,n} = 0 z_{h,n} 1$ be the lower Christoffel word with $n \ge 3$, $\gcd(h, n) = 1$, $1 \le h \le n - 1$, and $q = h^{-1} \bmod n \in [1, n - 1]$. Write $q h - a n = 1$ (so $a = (qh - 1)/n \in [0, h - 1]$) and $b = h - a \in [1, h]$. Adopt the single-letter conventions $w_{0,1} = 0$ and $w_{1,1} = 1$.

1. **(Standard factorisation at cut $q$.)** $w_{h,n}[0..q) = w_{a,q}$ and $w_{h,n}[q..n) = w_{b,n-q}$, with $\gcd(a, q) = \gcd(b, n - q) = 1$ and $b q - a(n - q) = 1$. Thus cut $q$ is the standard factorisation of $w_{h,n}$ into two lower Christoffel words (closing the open item of #158).
2. **(Reflection symmetry of $W = w_{h,n}^{\mathbb{Z}}$.)** For every $j \in \mathbb{Z}$, $W[n - q - 1 - j] = W[j]$. Consequently, the cut reflection $i \mapsto (n - q) - i \pmod n$ preserves $\rho(W, \cdot)$, exchanges the two critical cuts $0 \leftrightarrow n - q$, and exchanges $q \leftrightarrow (n - 2q) \bmod n$.

*Proof.*

*(1)* Recall from [central-words](../constructions/central-words.md) that $W[j] = \lfloor (j+1)h/n \rfloor - \lfloor jh/n \rfloor$ for all $j \in \mathbb{Z}$ (since $\theta_j = jh \bmod n \ge n - h$ iff $(j+1)h$ crosses a multiple of $n$ past $jh$). Notice $\gcd(a, q) = 1$ from $qh - an = 1$, and $(n - q)h - bn = nh - qh - (h - a)n = -(qh - an) = -1$ gives $\gcd(b, n - q) = 1$ and $bq - a(n - q) = hq - an = 1$.
- **Prefix $w_{h,n}[0..q)$:** If $q = 1$ then $h = 1$, $a = 0$, and $w_{1,n}[0..1) = 0 = w_{0,1}$. Otherwise $q \ge 2$ and $h/n = a/q + 1/(nq)$. For every $0 \le j \le q - 1$,
  $$0 \le \frac{j h}{n} - \frac{j a}{q} = \frac{j}{n q} < \frac{1}{n} < \frac{1}{q}.$$
  Because $j a / q \in \frac{1}{q}\mathbb{Z}$, adding a nonnegative quantity strictly less than $1/q$ never crosses an integer, so $\lfloor jh/n \rfloor = \lfloor ja/q \rfloor$ for $0 \le j \le q - 1$. At $j = q$, $\lfloor qh/n \rfloor = \lfloor a + 1/n \rfloor = a = \lfloor qa/q \rfloor$. Taking first differences gives $W[j] = w_{a,q}[j]$ for all $0 \le j \le q - 1$.
- **Suffix $w_{h,n}[q..n)$:** If $n - q = 1$ then $h = n - 1$, $a = n - 2$, $b = 1$, and $w_{n-1,n}[n-1..n) = 1 = w_{1,1}$. Otherwise $n - q \ge 2$ and $h/n = b/(n - q) - 1/(n(n - q))$. For every $0 \le t \le n - q - 1$,
  $$\frac{(q + t)h}{n} = a + \frac{1}{n} + \frac{t b}{n - q} - \frac{t}{n(n - q)} = a + \frac{t b}{n - q} + \frac{n - q - t}{n(n - q)},$$
  where $0 < \frac{n - q - t}{n(n - q)} \le \frac{1}{n} < \frac{1}{n - q}$. Hence $\lfloor (q + t)h/n \rfloor = a + \lfloor t b / (n - q) \rfloor$ for $0 \le t \le n - q - 1$, and at $t = n - q$ both sides equal $a + b = h$. Taking first differences gives $W[q + t] = w_{b, n-q}[t]$ for all $0 \le t \le n - q - 1$.

*(2)* Since $W$ has period $n$, it suffices to check $0 \le j \le n - 1$. By #158 T2, $W[n - q + t] = W[t]$ for $1 \le t \le n - 2$, while $W[n - q] = 1$ and $W[n - q - 1] = 0$ (as $W[n-q..2n-q) = 1 z 0$). By palindromicity of $z = W[1..n - 1)$ ([central-words](../constructions/central-words.md)), $W[n - 1 - j] = W[j]$ for $1 \le j \le n - 2$. Therefore, for $1 \le j \le n - 2$, $W[n - q - 1 - j] = W[n - q + (n - 1 - j)] = W[n - 1 - j] = W[j]$. At $j = 0$, $W[n - q - 1] = 0 = W[0]$. At $j = n - 1$, $W[n - q - n] = W[n - q] = 1 = W[n - 1]$. A letter-preserving reflection $j \mapsto n - q - 1 - j$ maps every centred square $W[i - p..i) = W[i..i + p)$ to a centred square of the same half-length at cut $(n - q) - i$, so $\rho(W, (n - q) - i) = \rho(W, i)$. $\blacksquare$

**Boundary case $n = 2$:** $w_{1,2} = 01$ has $q = 1$, $a = 0$, $b = 1$, $w_{1,2} = 0 \cdot 1 = w_{0,1} w_{1,1}$, and $W[n - q - 1 - j] = W[-j] = W[j]$ (since $W[0] = 0$ and $W[-1] = W[1] = 1$), so both clauses hold at $n = 2$ as well.

**Check (K2):** 0 failures across all 6,856 Christoffel words $3 \le n \le 150$.

---

## Theorem 3: Exact Christoffel non-critical local-period maximum and short-arc bound (independently-proved; checked)

Let $W = w_{h,n}^{\mathbb{Z}}$ with $n \ge 3$, $\gcd(h, n) = 1$, $q = h^{-1} \bmod n$, $m = \min(q, n - q)$, and $M = \max(q, n - q) = n - m$. The two open arcs between the critical cuts $0$ and $n - q$ are the **long open arc** (containing $M - 1$ cuts) and the **short open arc** (containing $m - 1$ cuts, empty when $m = 1$).

1. Every cut $i$ in the long open arc satisfies $\rho(W, i) \le m$.
2. Every cut $i$ in the short open arc satisfies $\rho(W, i) \le M \bmod m < m$ (vacuous when $m = 1$).
3. **Exact maximum:**
   $$\rho_{\max}(W) = \max_{i \notin \{0, n - q\}} \rho(W, i) = \rho(W, q) = \rho(W, (n - 2q) \bmod n) = m.$$
4. **Extremal value over coprime $h$:** $\max_{\gcd(h,n)=1} \rho_{\max}(w_{h,n})$ equals $\lfloor (n - 1)/2 \rfloor$ when $n \not\equiv 2 \pmod 4$, and $n/2 - 2$ when $n \equiv 2 \pmod 4$ ($n \ge 6$).

*Proof.*

*(1)* By #158 T1, every cut in $(0, n - q)$ carries a centred square of half-length $q$, and every cut in $(n - q, n)$ carries a centred square of half-length $n - q$. In both cases ($q < n - q$ or $n - q < q$), the long open arc carries squares of half-length $m = \min(q, n - q)$, while the short open arc carries squares of half-length $M = \max(q, n - q) > n/2$.

*(2)* When $m \ge 2$, every cut $i$ in the short open arc carries a centred square of half-length $M \in (\lfloor n/2 \rfloor, n)$. Since $\gcd(M, m) = \gcd(n, q) = 1$ and $m \ge 2$, the remainder $r' = M \bmod m$ satisfies $1 \le r' < m$. Applying Theorem 1(1) with $p = M$ and $q' = n - M = m$ gives a centred square of half-length $r' = M \bmod m$ at cut $i$, so $\rho(W, i) \le M \bmod m < m$.

*(3)* By (1) and (2), $\rho_{\max}(W) \le m$. Since $n \ge 3$ and $\gcd(q, n) = 1$, $q \ne n - q$, so cut $q$ lies in the long open arc and satisfies $\rho(W, q) \le m$. If $m = 1$, then $\rho(W, q) \ge 1 = m$ trivially. Assume $m \ge 2$ and suppose for contradiction that $W[q - p..q) = W[q..q + p)$ for some $1 \le p < m = \min(q, n - q)$. Let $u = w_{a, q} = W[0..q)$ from Theorem 2(1) and $U = u^{\mathbb{Z}}$.
- Since $p < q$, the left half satisfies $W[q - p..q) = u[q - p..q) = U[-p..0)$.
- For every $0 \le t < p$, we have $0 \le t \le p - 1 \le n - q - 2$, so $t \not\equiv -q, -q - 1 \pmod n$. By the rotation identity (+) of #158 ($W[q + t] \ne W[t] \iff t \equiv -q \text{ or } -q - 1 \pmod n$), we obtain $W[q + t] = W[t] = u[t] = U[t]$ for all $0 \le t < p$.
- Hence $U[-p..0) = W[q - p..q) = W[q..q + p) = U[0..p)$, giving a centred square of half-length $p < q$ at cut $0$ of $U = w_{a,q}^{\mathbb{Z}}$.
- However, cut $0$ of $U$ is critical by #158 T1 (or Lemma L of [binary-interior-tight-critical-gaps](binary-interior-tight-critical-gaps.md), as $w_{a,q}$ is primitive of period $q$ and lexicographically least among its conjugates), so $\rho(U, 0) = q > p$, a contradiction.

Thus $\rho(W, q) = m$, and by Theorem 2(2), $\rho(W, (n - 2q) \bmod n) = \rho(W, q) = m$.

*(4)* The value $\max_{\gcd(h,n)=1} \min(q, n - q)$ is the largest integer $m < n/2$ coprime to $n$. For odd $n = 2k + 1$, $\gcd(k, 2k+1) = 1$, giving $k = \lfloor (n-1)/2 \rfloor$. For $n = 4j$, $\gcd(2j - 1, 4j) = 1$, giving $2j - 1 = \lfloor (n - 1)/2 \rfloor$. For $n = 4j + 2 \ge 6$, $2j = n/2 - 1$ is even (not coprime to $n$), while $\gcd(2j - 1, 4j + 2) = \gcd(2j - 1, 4) = 1$, giving $2j - 1 = n/2 - 2$. $\blacksquare$

**Check (K3):** 0 failures across all 6,856 Christoffel words $3 \le n \le 150$.

---

## Theorem 4: Parameter-free dyadic windowed critical-cut copy locator (independently-proved; checked)

For any finite text $T = T[0..|T|)$ and scale parameter $r \ge 1$, define the **radius-$r$ windowed anchor set**
$$\mathcal{A}_r(T) = \{ i \in [r, |T| - r] : \text{no } p \in \{1, \dots, r\} \text{ satisfies } T[i - p..i) = T[i..i + p) \}.$$
The **dyadic anchor family** computes $\mathcal{A}_{2^k}(T)$ for $k = 0, 1, \dots, \lfloor \log_2(|T|/2) \rfloor$, using only the raw letters of $T$ — **zero knowledge** of period $n$, rotation parameters $(h, q)$, run boundaries or phrase/grammar boundaries.

Suppose $u = T[p_1..p_1 + L) = T[p_2..p_2 + L)$ ($p_1 < p_2$) is a factor of length $L$ of a periodic word $W = r_0^{\mathbb{Z}}$ with primitive root $r_0$ of length $n \ge 2$ over any finite alphabet $\Sigma$. Let $C(W) \subset \mathbb{Z}/n\mathbb{Z}$ be the critical residues of $W$, and let $G(W) \le n - 1$ be the maximum cyclic distance between consecutive elements of $C(W)$.

1. **(Exact local consistency.)** For every $r \ge 1$ and every $t \in [r, L - r]$, $p_1 + t \in \mathcal{A}_r(T) \iff p_2 + t \in \mathcal{A}_r(T)$, with identical radius-$r$ centred windows $T[p_1 + t - r..p_1 + t + r) = T[p_2 + t - r..p_2 + t + r)$.
2. **(Exact periodic operating window & universal dyadic coverage.)** For every $r$ in the operating window
   $$\max(1, \rho_{\max}(W)) \le r \le n - 1,$$
   and each occurrence $s \in \{1, 2\}$,
   $$\mathcal{A}_r(T) \cap [p_s + r, p_s + L - r] = \{ p_s + t : r \le t \le L - r,\; \text{cut } t \text{ of } u \text{ lies in } C(W) \}.$$
   By Theorem 1, the dyadic radius $r^* = 2^{\lfloor \log_2(n - 1) \rfloor}$ **always** lies in $[\max(1, \rho_{\max}(W)), n - 1]$ for every $n \ge 2$ and every primitive root $r_0$. On Christoffel words ($n \ge 3$), Theorem 3 gives the sharper dyadic radius $r_{\mathrm{dyad}} = 2^{\lceil \log_2 m \rceil} \in [m, n - 1]$ with $r_{\mathrm{dyad}} \le \max(1, 2m - 2)$.
3. **(Sharp minimum copy length for cross-boundary recovery.)** For $r$ in the operating window, every conjugate shift of $u$ contains at least one interior anchor in $[p_s + r, p_s + L - r]$ **if and only if**
   $$L \ge 2r + G(W) - 1.$$
   When this holds, taking any interior anchor $c_2 \in \mathcal{A}_r(T) \cap [p_2 + r, p_2 + L - r]$, its shifted partner $c_1 = c_2 - (p_2 - p_1)$ lies in $\mathcal{A}_r(T)$ with identical window and boundary letter $T[c_1] = T[c_2]$, and bidirectional longest common extension ($\mathrm{LCE}_{\leftarrow}, \mathrm{LCE}_{\rightarrow}$) from $(c_1, c_2)$ recovers the full copy $[p_1..p_1 + L) = [p_2..p_2 + L)$ (and its maximal extension) regardless of phrase or grammar boundaries. On Christoffel factors ($G(W) = n - m$):
   - at optimal $r = m$: $L \ge n + m - 1 \le \lfloor (3n - 3)/2 \rfloor$ (vs. $3(n - m) - 1$, up to $3n - 4$, from #158's unsharpened bound $\max(q, n - q)$);
   - at parameter-free dyadic $r = r_{\mathrm{dyad}}$: $L \ge 2 r_{\mathrm{dyad}} + n - m - 1 < \frac{5}{2} n$;
   - for any periodic root over any alphabet at universal $r^*$: $L \ge 2 r^* + G(W) - 1 \le 3n - 4$.
4. **(Exact rotation recovery from three consecutive Christoffel anchors.)** On a Christoffel factor ($n \ge 2$, $r$ in the operating window), every conjugate shift yields at least three interior anchors $c_1 < c_2 < c_3$ in $[p_s + r, p_s + L - r]$ **if and only if**
   $$L \ge 2r + 2n - m - 1.$$
   From $(c_1, T[c_1]), (c_2, T[c_2]), (c_3, T[c_3])$ alone, the exact rotation parameters are uniquely reconstructed: $n = c_3 - c_1$; the transition bits alternate between $0$ (residue $0$, $1|0$) and $1$ (residue $n - q$, $0|1$), so the gap from $0$ to $1$ is $n - q$, the gap from $1$ to $0$ is $q$, and $h = q^{-1} \bmod n$.

*Proof.*

*(1)* Membership of $p_s + t$ in $\mathcal{A}_r(T)$ depends exclusively on $T[p_s + t - r..p_s + t + r) = u[t - r..t + r)$, which is identical for $s = 1, 2$ whenever $r \le t \le L - r$.

*(2)* For $t \in [r, L - r]$, the window $u[t - r..t + r)$ is a factor of $W$. If cut $t$ is non-critical in $W$, its minimal centred square in $W$ has half-length $\rho \le \rho_{\max}(W) \le r$, so that square lies entirely inside $u[t - r..t + r)$ and $p_s + t \notin \mathcal{A}_r(T)$. If cut $t$ is critical in $W$, no centred square of half-length $< n$ exists in $W$, hence none of half-length $\le r \le n - 1$ exists in $u[t - r..t + r)$, so $p_s + t \in \mathcal{A}_r(T)$. For dyadic coverage: $r^* = 2^{\lfloor \log_2(n - 1) \rfloor}$ satisfies $r^* \le n - 1$, $r^* \ge 1$, and $2 r^* > n - 1$, hence $2 r^* \ge n$ and $r^* \ge \lceil n/2 \rceil > \lfloor (n - 1)/2 \rfloor \ge \rho_{\max}(W)$ by Theorem 1. For Christoffel words ($n \ge 3$), $m \le \lfloor (n - 1)/2 \rfloor$ by Theorem 3: if $m = 1$, $r_{\mathrm{dyad}} = 1 \le 2 \le n - 1$; if $m = 2^j \ge 2$, $r_{\mathrm{dyad}} = m \le n - 1$; if $2^{j-1} < m < 2^j$, then $r_{\mathrm{dyad}} = 2^j \le 2(m - 1) = 2m - 2 \le n - 3 < n - 1$.

*(3)* The interior cut interval $[p_s + r, p_s + L - r]$ contains $K = L - 2r + 1$ consecutive cuts. On $\mathbb{Z}/n\mathbb{Z}$, the longest block of consecutive non-critical cuts has length $G(W) - 1$. Hence every shift of $K$ consecutive cuts meets $C(W)$ iff $K \ge G(W)$, i.e. $L \ge 2r + G(W) - 1$; at $L - 1$, placing the $G(W) - 1$ interior cuts on a maximal non-critical block yields zero anchors. On Christoffel words, #158 T1 gives $G(W) = \max(q, n - q) = n - m$; substituting $r = m$ gives $n + m - 1$, and substituting $r_{\mathrm{dyad}} \le 2m - 2$ (for $m \ge 3$) gives $2 r_{\mathrm{dyad}} + n - m - 1 \le n + 3m - 5 < \frac{5}{2} n$ (for $m \in \{1, 2\}$, $r_{\mathrm{dyad}} = m$ gives $n + m - 1 < \frac{5}{2} n$). Bidirectional LCE from $(c_1, c_2)$ extends at least $t = c_2 - p_2$ letters left and $L - t$ letters right because $T[p_1..p_1 + L) = T[p_2..p_2 + L)$.

*(4)* On $W = w_{h,n}^{\mathbb{Z}}$, the critical cuts lie at $0, n - q, n, 2n - q, \dots$ with alternating gaps $n - q$ and $q$ (summing to $n$). The longest open interval between critical cuts that contains at most two critical cuts is the longer of $(0, 2n - q)$ (length $2n - q - 1$) and $(n - q, 2n)$ (length $n + q - 1$), which has $n + \max(q, n - q) - 1 = 2n - m - 1$ cuts. Thus $K = L - 2r + 1 \ge 2n - m \iff L \ge 2r + 2n - m - 1$ is necessary and sufficient to guarantee $\ge 3$ interior anchors across all shifts. Since $W[0] = 0$ (cut before $0z1$) and $W[n - q] = 1$ (cut before $1z0$, #158 T2), the three consecutive anchors satisfy $c_3 - c_1 = (n - q) + q = n$, their starting letters alternate $\{0, 1\}$, and the oriented gap $0 \to 1$ equals $n - q$ while $1 \to 0$ equals $q$, uniquely determining $h = q^{-1} \bmod n$. $\blacksquare$

**Check (K4):** 0 failures across all 1,964 Christoffel words ($3 \le n \le 80$, plus $n = 2$), including sharpness failure at $L - 1$ and $L_3 - 1$ and exact $(n, q, h)$ reconstruction, plus universal $r^*$ extraction on all 2,690 primitive binary ($2 \le n \le 13$) and ternary ($2 \le n \le 8$) necklaces.

---

## Worked small examples: copies missed by whole-token matching (checked, K5)

### Example A: 38-letter binary text with a Christoffel copy ($w_{3,8} = 00100101$)

Take $w_{3,8} = 00100101$ ($n = 8, h = 3, q = 3, m = 3, M = 5$), operating window $[3, 7]$, dyadic scale $r_{\mathrm{dyad}} = r^* = 4$, and copy $u = w_{3,8}^2 = \texttt{0010010100100101}$ (length $L = 16 \ge 2(4) + 5 - 1 = 12$). Form the 38-letter binary text
$$T = \texttt{10}\;\underbrace{\texttt{0010010100100101}}_{\text{Occ 1: } [2, 18)}\;\texttt{111}\;\underbrace{\texttt{0010010100100101}}_{\text{Occ 2: } [21, 37)}\;\texttt{0}.$$

- **Greedy whole-token parse misses the copy completely:** Under greedy left-to-right tokenisation with codebook $\{\texttt{001}, \texttt{010}, \texttt{100}, \texttt{101}, \texttt{111}, \texttt{0}, \texttt{1}\}$:
  - $T$ parses as `100 | 010 | 010 | 100 | 100 | 101 | 111 | 001 | 001 | 010 | 010 | 010 | 1 | 0`.
  - Relative interior token boundaries inside Occ 1 are $\{1, 4, 7, 10, 13\}$ (tokens `010, 010, 100, 100, 101`); inside Occ 2 they are $\{3, 6, 9, 12, 15\}$ (tokens `001, 001, 010, 010, 010`).
  - Shared interior boundaries: $\emptyset$. Aligned whole-token matches at the copy offset $21 - 2 = 19$: **0**. (Even matching whole tokens at arbitrary shifts finds only `010, 010` at the wrong offset.)
- **Parameter-free dyadic anchor locator $\mathcal{A}_4(T)$ recovers the exact copy:**
  - $\mathcal{A}_4(T) = \{4, 7, 10, 15, 17, 21, 26, 29, 34\}$.
  - Interior anchors of Occ 1 ($[6, 14]$): $7, 10$ (relative offsets $5, 8$, transition bits $T[7] = 1$, $T[10] = 0$, matching the two critical residues $n - q = 5$ and $0 \pmod 8$).
  - Interior anchors of Occ 2 ($[25, 33]$): $26, 29$ (exact same relative offsets $5, 8$, $T[26] = 1$, $T[29] = 0$).
  - Bidirectional LCE from $(7, 26)$ yields left match $5$, right match $11$, recovering the exact maximal copy $T[2..18) = T[21..37)$ of length $16$.

### Example B: Fibonacci shift misalignment $T^7 f$ vs. $f$ (#159)

In [sturmian-copy-factorisations](sturmian-copy-factorisations.md) Theorem 10 (#159), for $k = 7$ ($M = 11$, $B(12) = 142$), the s-factorisations of $f$ and $T^7 f$ have completely disjoint interior phrase boundaries across the 118-letter pre-synchronisation interval $[A(9), B(12)) = [24, 142)$ in $f$-coordinates:
- $f$'s s-phrase boundaries in $[24, 142]$: $\{32, 53, 87, 142\}$ ($B(9), B(10), B(11), B(12)$);
- $T^7 f$'s s-phrase boundaries in $[24, 142]$: $\{24, 40, 66, 142\}$ ($A(9), A(10), A(11), B(12)$);
- Shared interior boundaries: $\emptyset$; shared whole s-phrases: $\emptyset$.

Yet on $f[0..160)$ and $T^7 f[0..153)$ (joined by separator `1110` so LCE stops cleanly at $k = 7$), $\mathcal{A}_r$ at dyadic scales $r = 4, 8, 16$ produces **100% identical** interior anchor coordinates in $[24 + r, 142 - r]$ ($33$, $12$, and $6$ anchors respectively, e.g. at $r = 8$: $33, 41, 46, 54, 67, \dots$), and LCE from the first matched anchor recovers the entire copy $f[7..160) = T^7 f[0..153)$ of length $153$ — bypassing the $A$-chain/$B$-chain misalignment before $B(12)$.

---

## Theorem 5: What survives and what fails off the periodic and Christoffel families (independently-proved / checked)

Theorem 1 shows that **the half-period spectral gap and dyadic extraction of all critical residues never fail on any periodic word over any alphabet**. What actually fails when leaving the Christoffel or periodic families separates cleanly into three mechanisms:

### (O1) Finite-word boundary truncation breaks the half-period spectral gap up to $p - 1$ (independently-proved; checked)

For every integer $p \ge 4$, the finite word $w_p = 0^{p-1} 1 0^{p-2}$ (length $2p - 2$) has least period $p$ and finite central local period $\rho(w_p, p) = p - 1 > \lfloor (p - 1)/2 \rfloor$.

*Proof.* Clearly $p$ is a period of $w_p$ (the only $1$ sits at index $p - 1$, and $(p - 1) + p = 2p - 1 > 2p - 2$). Any smaller period $d < p$ would force $w_p[p - 1 - d] = w_p[p - 1] = 1$, impossible since $w_p[0..p-1) = 0^{p-1}$. So the least period is $p$. At cut $i = p$ ($0^{p-1} 1 \mid 0^{p-2}$):
- For every $1 \le k \le p - 2$, $w_p[p - 1] = 1 \ne 0 = w_p[p - 1 + k]$, so no central repetition of half-length $k \le p - 2$ exists.
- For $k = p - 1$, the comparison aligns $w_p[1..p) = 0^{p-2} 1$ against $w_p[p..2p-1) = 0^{p-2}\,*$, where the $(p - 1)$-th letter $w_p[p - 1] = 1$ matches the free external position $2p - 2$.
Hence $\rho(w_p, p) = p - 1$. $\blacksquare$

Thus Theorem 1 is strictly a bi-infinite / interior law (transferring to finite words between their first and last critical points via Lemma T of [binary-interior-tight-critical-gaps](binary-interior-tight-critical-gaps.md), and to $\mathcal{A}_r(T)$ via the margin $r$). **Check (K6):** 0 failures for $p = 4..60$.

### (O2) Off-Christoffel periodic roots: sparsity loss and single-bit phase collisions (checked, K6)

Although Theorem 1 and Theorem 4(2) still extract $C(W)$ at dyadic $r^*$ for every primitive root $r_0$, leaving Christoffel words breaks two properties used for sparse phase matching:
- **Anchor proliferation:** Over $\{0, 1\}$, non-Christoffel primitive roots reach up to $\lfloor n/2 \rfloor$ critical cuts per period ($3$ at $n = 6$ `001011`, $4$ at $n = 8$ `00101101`, $6$ at $n = 12$ `001011001101`, $7$ at $n = 15$ `000101101001011`; K6). Over $\{0, 1, 2\}$, primitive words can have **100% critical density** ($|C(W)| = n$): e.g. `012` ($n = 3$), `0102` ($n = 4$, also the smallest ternary standard episturmian root of #158 O5), `010212` ($n = 6$), `01021012` ($n = 8$).
- **Single-bit phase disambiguation failure:** On Christoffel words, $T[c] \in \{0, 1\}$ uniquely determines $c \bmod n$. By pigeonhole, single-bit disambiguation fails whenever $|C(W)| > |\Sigma|$: the smallest binary witness is `001011` ($n = 6$, critical cuts $\{0, 2, 4\}$ with starting letters $0, 1, 1$, colliding on $1$); the smallest ternary witness is `0102` ($n = 4$, critical cuts $\{0, 1, 2, 3\}$ with starting letters $0, 1, 0, 2$, colliding on $0$). Disambiguating such runs requires matching a longer context fingerprint (such as $T[c - r..c + r)$) rather than a single bit.

### (O3) Aperiodic square-free and overlap-free words never sparsify (independently-proved for Thue-Morse; checked)

- **Square-free words:** In any square-free word $S$, no cut carries a centred square of any half-length $p \ge 1$, so $\mathcal{A}_r(S) = [r, |S| - r]$ (density $1$ for every $r \ge 1$). **Check (K6):** confirmed on the length-2000 ternary square-free Thue-Morse difference word for $r \in \{1, 2, 4, 8, 16, 32\}$.
- **Binary Thue-Morse exact anchor theorem (independently-proved):** Let $t = \mu^{\infty}(0)$ with $\mu(0) = 01$, $\mu(1) = 10$ be the binary Thue-Morse word (classical property: $t$ is overlap-free, i.e., contains no factor $v v v[0]$ with $v \ne \varepsilon$). Then:
  1. Every even cut $i = 2k$ ($k \ge 1$) satisfies $\rho(t, 2k) \le 2$.
  2. Every odd cut $i = 2k + 1$ ($k \ge 0$) carries **no centred square of any half-length $p \ge 1$**, i.e. $\rho(t, 2k + 1) = \infty$.
  3. Consequently, for **every** radius $r \ge 2$, $\mathcal{A}_r(t) = \{ 2k + 1 \in [r, |t| - r] \}$, giving constant anchor density $1/2$ at every scale $r \ge 2$ (no sparsification as $r \to \infty$).

*Proof.*
*(1)* Write $t$ as a sequence of blocks $B_j = t[2j..2j + 2) \in \{01, 10\}$. At cut $2k$, if $B_{k-1} = B_k$ then $t[2k - 2..2k) = t[2k..2k + 2)$ (square of half-length $2$). If $B_{k-1} \ne B_k$ then one is $01$ and the other is $10$, so $t[2k - 1] = t[2k]$ (square of half-length $1$). Thus $\rho(t, 2k) \le 2$.

*(2)* Suppose $t[2k + 1 - p..2k + 1) = t[2k + 1..2k + 1 + p)$ for some $p \ge 1$.
- **Even $p = 2m \ge 2$:** By the block pairing $t[2j] = \overline{t[2j + 1]}$, we have $t[2k - 2m] = \overline{t[2k + 1 - 2m]} = \overline{t[2k + 1]} = t[2k]$. Extending the square one letter left yields $t[2k - 2m..2k + 1) = t[2k..2k + 2m + 1)$, which is an overlap $v v v[0]$ with $v = t[2k - 2m..2k)$, contradicting overlap-freeness of $t$.
- **Odd $p = 2m + 1$:** For $p = 1$, $t[2k] = t[2k + 1]$ contradicts $t[2k..2k + 2) \in \{01, 10\}$. For $p \ge 3$ ($m \ge 1$), for every $0 \le s < m$, the indices $2(k - m) + 2s$ and $2(k - m) + 2s + 1$ form a pair, so their letters differ; copying across the square forces $t[2k + 1 + 2s] \ne t[2k + 2 + 2s]$. Since $2k + 2 + 2s$ and $2k + 3 + 2s$ also form a pair, $t[2k + 2 + 2s] \ne t[2k + 3 + 2s]$. Over $\{0, 1\}$, this forces $t[2k + 1 + 2s] = t[2k + 3 + 2s]$ for all $0 \le s < m$, so the right half $u = t[2k + 1..2k + 1 + p)$ strictly alternates ($a \bar{a} a \dots a$). If $p \ge 5$, $u$ contains the overlap $a \bar{a} a \bar{a} a$; if $p = 3$, $u = a \bar{a} a$, so the square $u u = a \bar{a} a a \bar{a} a$ still violates $t[2k - 2..2k + 4)$ having pair $t[2k] \ne t[2k+1]$ — specifically $u[2] = u[0] = a$ gives $t[2k] = a = t[2k + 1]$, contradicting $t[2k] \ne t[2k + 1]$! Thus no odd $p$ exists either.

*(3)* Immediate from (1) and (2): at any $r \ge 2$, every even cut in $[r, |t| - r]$ is rejected by $p \in \{1, 2\} \le r$, and every odd cut survives for all $r$. $\blacksquare$

**Check (K6b, labelled post-run-1 extension):** 0 failures on $|t| = 4096$ for all $r \in \{2, 4, 8, 16, 32, 64, 128\}$ and all even cuts $2k \in [2, 4094]$.

---

## Checks and open threads

- **Checks (`research/factorisation-and-periodicity/periodic-local-period-spectral-gap/check.py`, `check.out`):** `TOTAL_FAILURES=0` across K1–K7 and post-run-1 K6b; all three mutants (M1 bound $-1$, M2 cut $q + 1$, M3 length $-1$) caught (`174, 336, 912`). Run 1 and Run 2 defects (both solely in Example A's padding choices, never in any theorem check) are archived in `check.run1.out`, `check.run2.out` and `LOG.md`.
- **Open threads:**
  - Independent second reading of Theorems 1–5.
  - Characterising the exact set of all cuts attaining $\rho(W, i) = m$ in $w_{h,n}^{\mathbb{Z}}$ beyond the reflection pair $\{q, (n - 2q) \bmod n\}$ (in small examples, cuts $q$ and $n - 2q$ are often the only ones, or joined by periodic translates inside long runs).
  - Exact asymptotic anchor density of $\mathcal{A}_{2^k}(f)$ on the Fibonacci word $f$ and general Sturmian words $c$ as $k \to \infty$ (scaling as $O(1/2^k)$ along Fibonacci convergent periods $F_m$, contrasting sharply with Thue-Morse's constant $1/2$).
  - Sharp upper bound on $|C(W)|/n$ for primitive binary periodic words $W = r^{\mathbb{Z}}$ ($n \ge 4$): K6 observed $\max |C(W)| \le \lfloor n/2 \rfloor$ for $4 \le n \le 15$ (with exact values $4$ at $n = 10$ and $6$ at $n = 14$), not proved here.

## Independent review and executable input contract (2026-12-10)

This receipt updates the historical "no second reader" notices above. The second
reading of input head `3ae04a2521f3107b60b1e364a192bc5af58751a5` accepts the
arguments of Theorems 1–5 with the qualifications below. The existing finite
checks were reproduced unchanged. An independent checker,
`research/factorisation-and-periodicity/periodic-local-period-spectral-gap/review_check.py`,
checks 3,002 primitive roots and 23,530 cuts (all binary roots of lengths 2–10
and ternary roots of lengths 2–6), extraction for every rotation at the universal
dyadic radius, and the raw-text copy example; `review_check.out` records zero
failures. Enumeration is supporting evidence, not the universal proof.

### Finding a copy versus extending an already matched pair

Theorem 4(1)–(3) is first a **conditional consistency and coverage theorem**:
its proof names two equal occurrences, and its displayed equation
`c1 = c2 - (p2 - p1)` uses their offset. That equation alone does not find an
unknown occurrence. The following exhaustive construction supplies the missing
search step and requires only a finite text with exact letter access/equality:

1. For every dyadic radius `r` with `2r <= |T|`, compute `A_r(T)` from the letters.
2. Group anchors by their **entire exact** length-`2r` centred window. Enumerate
   every distinct pair `a < b` in each group, including overlapping pairs.
3. Extend left and right by direct letter comparisons (or exact LCE queries).
   If the extensions have lengths `ell` and `d`, output the equal intervals
   `[a-ell,a+d)` and `[b-ell,b+d)`. Deduplicate identical outputs if desired.

No occurrence, period, cut, run, grammar, phrase boundary, or hash collision
assumption is supplied. Every output is a verified maximal equal pair. For each
copy satisfying Theorem 4's periodic hypothesis and length bound at an available
dyadic operating radius, the theorem supplies an interior anchor pair with equal
windows; step 2 enumerates it and step 3 returns a maximal extension containing
that copy. The output need not recover the original, arbitrarily chosen endpoints
of a non-maximal copy. An optional minimum output length is just a reporting
filter. This construction proves completeness in the stated class, not an
indexing speedup: there can be quadratically many anchor pairs at a scale, and
this reference implementation materialises windows and uses direct comparisons.

For Example A the input is just
`10001001010010010111100100101001001010`. At radius 4, anchors 7 and 26 have the
same window `01001010`; enumerating that bucket finds their offset 19 without
being told it. Left extension is 5 and right extension is 11, so the output is
`[2,18) = [21,37)`, the word `0010010100100101`. The checker finds this among 62
maximal duplicate pairs over all dyadic scales. The parameters `n=8, q=3, m=3`
explain its guarantee (`L=16 >= 12`); they are not inputs to the search.

### What the three-anchor reconstruction assumes

Theorem 4(4) requires a promise that all three anchors lie in the interior of
one Christoffel-periodic factor, are consecutive there, and were extracted at
one radius in its operating window. The letters use the fixed alphabet order
`0 < 1`. Under those hypotheses the triple determines `(n,q,h)`. It is not an
unconditional certificate that three arbitrary text anchors are critical cuts,
or that the chosen scale is valid. The length bound guarantees a triple for
every phase; a particular phase can contain one in a shorter factor.

For example, in `T = (000101)^4`, radius 1 gives consecutive anchors 3, 4, 5
with bits `1,0,1`. Applying the gap formula without its premises would infer
`n=2`, although this text's primitive root has length 6 and its non-critical
maximum is 2: radius 1 is outside `[2,5]`. This counterexample does not contradict
Theorem 4(4); it identifies the missing promise in an attempted blind decoder.

### Evidence and boundary qualifications

- Example A's original K5 implementation checked the greedy codebook parse only.
  Direct s-factorisation gives intervals `(0,1), (1,2), (2,4), (4,7), (7,9),
  `(9,14), (14,18), (18,21), (21,37), (37,38)`. Its two occurrence interiors have
  relative boundaries `{2,5,7,12}` and `{}`. Thus they also have zero shared
  interior s-boundaries and zero aligned whole s-phrases. The second occurrence
  is itself a single s-phrase; absence of whole-token alignment is not absence
  of a copy known to the s-parser.
- In Theorem 5(O3), the exact finite statement is "all odd cuts in the eligible
  interval." Density `1/2` is the limiting density (or has an endpoint error of
  at most one cut in a finite interval), not always an exact finite ratio. For
  example the recorded length-4096, radius-2 count is `2046/4093`.
- The record's original under-15-second execution budget was not achieved by
  its recorded run (17.4 seconds CPU, 36.2 seconds wall). Its zero failure counts
  remain valid computational evidence; they do not erase that budget miss.
- The Thue–Morse proof continues to assume the classical overlap-free property;
  this review does not claim to prove that source premise or a new literature
  priority result. Example B's specific s-boundary formulas remain conditional
  on the cited `sturmian-copy-factorisations` Theorem 10.
