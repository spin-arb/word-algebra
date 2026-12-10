+++
id = "construction.christoffel-critical-cut-copy-locator"
kind = "construction"
notation = "Binary alphabet {0, 1} (and ambient alphabet Sigma >= {0, 1} in Theorem 3). n >= 2, 1 <= h <= n - 1, gcd(h, n) = 1, q = h^-1 mod n in [1, n - 1], M = max(q, n - q), s = min(q, n - q). theta_j = j h mod n; W = (0 z 1)^Z with W[j] = 1 iff theta_j >= n - h (lower Christoffel word w_{h,n} = W[0..n) = 0 z 1). For a factor v = T[a, b) = W[phi .. phi + L), C_0(a, b; phi) = {x in [a, b] : x - a + phi = 0 mod n} (lower critical cuts, starting 0 z 1) and C_1(a, b; phi) = {x in [a, b] : x - a + phi = n - q mod n} (upper critical cuts, starting 1 z 0). Height function S_h(k) = n |v[0..k)|_1 - h k (0 <= k < n). rho(T, x) is the central local period at cut x with letters outside T free (acow ch. 8; binary-interior-tight-critical-gaps). P_{q, n-q}(T, x) holds iff cut x is the centre of neither an internal q-square nor an internal (n - q)-square in T. D_s(r) = {j mod n : W[j] != W[j + s]}. LCE_left, LCE_right are longest common extensions to left and right."
standing = "independently-proved (Theorems 1, 1b, 2, 2b, 3, 4, 5a, 5b, 5c, arguments below; no second reader; builds on T1-T2 of synthesis-2026-12-08-christoffel-critical-residues, proved there without second reader); computational-evidence (checks K1-K7 and diagnostics in research/factorisation-and-periodicity/christoffel-critical-cut-copy-locator/, 0 failures after K4b hypothesis refinement); novelty is not claimed and no external literature search was made"
statement = "The two critical cuts C_0, C_1 of a Christoffel periodic word locate an earlier copy T[i_1, i_1 + L) = T[i_2, i_2 + L) = u even when the two occurrences have completely disjoint grammar or phrase boundaries, under three exact data regimes. (1) Height-extremum (needs only n, or (n, h) at length n - 1): S_h(k) = n|v[0..k)|_1 - h k satisfies theta_{phi+k} = theta_phi - S_h(k) exactly, with unique max on C_0 and unique min on C_1; max S_h - min S_h = n - 1 characterises Christoffel conjugates among all non-unary binary words of length n. (2) Single-shift LCE (needs s = min(q, n - q) and length >= n - 1 + s, sharp): one LCE(v, v[s..]) query plus 2 letter reads locates C_0 or C_1; having a shift with two adjacent mismatches characterises Christoffel conjugates and s in {q, n - q}. (3) Ambient parse-free anchoring (needs zero run boundaries): inside any word T containing T[a, b) = W[phi .. phi + l), rho(T, x) >= n on [a + n - 1, b - (n - 1)] (only n needed) and P_{q, n-q}(T, x) on [a + M, b - M] (only q, n - q needed) both equal C_0 union C_1 with T[x] separating 0 from 1; guaranteed labelled anchor at l >= 2n + M - 3 (resp. l >= 3M - 1), both lengths and margins sharp. (4) Under two-sided run-boundary drift, storing (a, b, c_0(R)) per run recovers the exact longest prefix of R_2 in R_1 in O(1) arithmetic whenever that longest prefix has length >= n - 1 (in particular whenever |R_1| >= 2n - 2). (5) A 42-bit word T with a 17-bit copy u has zero aligned whole tokens and disjoint token sets under both an explicit SLP and deterministic LZ78, yet all four locators recover u exactly. (6) Off Christoffel words: argmax/argmin S_h remain unique critical cuts for every coprime binary root, failing only via ties when gcd(h, n) > 1 (minimal: 001011 at n = 6, both tied at 00101101, n = 8); single-shift anchoring fails completely at 0001011 (n = 7, |D_s| >= 4 for all s); P_{q, n-q} attains count 2 iff Christoffel and >= 4 for every non-Christoffel coprime root; binary roots with >= 3 critical cuts collide on T[x] (001011, coprime 0001011); ternary standard episturmian 0102 makes all 4 cuts critical; overlap-free words (e.g. Thue-Morse) never reach 2n + M - 3 for M >= 4 (all n >= 7), while balanced low-period runs (n = 3, 5) still reach 3M - 1 at exponent <= 2."
hypotheses = ["binary alphabet {0, 1} for Christoffel roots; Theorem 3 allows any ambient alphabet Sigma >= {0, 1}", "n >= 2, 1 <= h <= n - 1, gcd(h, n) = 1 for Christoffel constructions", "Theorem 4b requires the longest prefix of R_2 occurring in R_1 to have length >= n - 1 (guaranteed unconditionally when |R_1| >= 2n - 2)", "standing of T1-T2 from synthesis-2026-12-08-christoffel-critical-residues is proved-there, not second-read"]
sources = [
  "acow; acow-ms; manuscript pp. 60-63, 249-253; ch. 2 sec. 2.2.1 (Christoffel/central words) and ch. 8 sec. 8.2 (local periods, critical cuts); used through the recorded dependencies",
  "appcw; appcw-ms; manuscript p. 82; ch. 1 sec. 1.8.5; dictionary (LZ78) factorisation used in Section 5 (through library/laws/copy-and-factor-complexity.md)",
  "Investigation evidence: research/factorisation-and-periodicity/christoffel-critical-cut-copy-locator/ (LOG.md, check.py, check.run1.out, check2.py, check2.out, diag.py, diag.out, findings.tsv)"
]
dependencies = ["library/derivations/2026-12-08-explore--synthesis-98ca0d.md", "library/laws/binary-interior-tight-critical-gaps.md", "library/laws/sturmian-copy-factorisations.md", "library/laws/copy-and-factor-complexity.md"]
+++

# Locating misaligned copies from the two critical cuts of a Christoffel periodic word

When a text $T$ is segmented into grammar tokens or phrases (by an SLP, RePair, BPE, LZ78, or a shifted factorisation), two occurrences $T[i_1, i_1 + L) = T[i_2, i_2 + L) = u$ of a long repeated factor $u$ can be cut at completely different phrase boundaries. Matching whole grammar tokens then misses the copy even when $|u|$ is large.

The derivation [synthesis-2026-12-08-christoffel-critical-residues](../derivations/2026-12-08-explore--synthesis-98ca0d.md) (#158) proved that the periodic extension $W = (0 z 1)^{\mathbb{Z}}$ of a lower Christoffel word $w_{h,n} = 0 z 1$ ($n \ge 2$, $\gcd(h, n) = 1$, $q = h^{-1} \bmod n$) has **exactly two critical residues** $\bmod n$: cut $0$ (before $0 z 1$) and cut $n - q$ (before $1 z 0$), while every other cut is the centre of a square of half-length $q$ or $n - q$. Because those cuts depend only on the letters of the word and not on any parse, they yield exact, parse-independent anchor constructions for locating earlier copies.

This record gives three exact anchor constructions ordered by how little rotation or run-boundary data they need, proves sharp length and margin thresholds for each, resolves two-sided run-boundary drift, exhibits a 42-bit example where whole-token matching fails under both an explicit SLP and deterministic LZ78 while every anchor construction recovers the full copy, and characterises exactly what survives and what breaks off the Christoffel family.

Recall the two rotation identities of #158 for $\theta_j = j h \bmod n$ and $W[j] = 1 \iff \theta_j \in [n - h, n - 1]$:
- $(+)$ $\theta_{j+q} = \theta_j + 1 \pmod n$, so $W[j + q] \ne W[j] \iff j \equiv -q \text{ or } -q - 1 \pmod n$.
- $(-)$ $\theta_{j+n-q} = \theta_j - 1 \pmod n$, so $W[j + n - q] \ne W[j] \iff j \equiv 0 \text{ or } -1 \pmod n$.

---

## 1. Height-extremum anchor: one period, $O(n)$ scan, no $(h, q)$ needed (Theorem 1)

For any binary word $v$ of length $L \ge n - 1$ ($n \ge 2$) and integer $h \in [1, n - 1]$, define the **rotation height function** on cuts $k \in \{0, 1, \dots, n - 1\}$ (using only $v[0..n - 1)$):
$$S_h(k) = n \cdot |v[0..k)|_1 - h \cdot k = \sum_{j=0}^{k-1} (n \cdot v[j] - h).$$

**Theorem 1 (Height-extremum anchor; independently-proved, checked K1).**
Let $v = T[a, b) = W[\phi .. \phi + L)$ be any factor of $W = (0 z 1)^{\mathbb{Z}}$ of length $L \ge n - 1$.
1. For every $k \in \{0, 1, \dots, n - 1\}$,
   $$\theta_{\phi + k} = \theta_\phi - S_h(k)$$
   holds as an **exact integer identity** (with no modular reduction).
2. As $k$ runs over $\{0, \dots, n - 1\}$, $S_h(k)$ takes the $n$ consecutive integer values $\{\theta_\phi - (n - 1), \dots, \theta_\phi\}$.
3. $S_h$ attains its **unique maximum** at $k_0$ with $\phi + k_0 \equiv 0 \pmod n$ (the lower critical cut $c_0 = a + k_0 \in C_0$), where $\theta_\phi = S_h(k_0)$, and its **unique minimum** at $k_1$ with $\phi + k_1 \equiv n - q \pmod n$ (the upper critical cut $c_1 = a + k_1 \in C_1$), where $S_h(k_0) - S_h(k_1) = n - 1$ and $(k_0 - k_1) \bmod n = q$.
4. When $L \ge n$, $h = |v[0..n)|_1$ is read directly from $v$, so **only $n$** is required as input to recover $(h, q, \theta_\phi, c_0, c_1)$ in $O(n)$ time and $O(1)$ space.
5. **Sharpness:**
   - With $(n, h)$ known, $L = n - 1$ is sharp: for every $n \ge 3$, the central word $z = W[1..n - 1) = W[n - q + 1..2n - q - 1)$ of length $n - 2$ occurs at two distinct phases $1$ and $n - q + 1 \pmod n$ (since $q \not\equiv 0$), so no map on length-$(n - 2)$ factors recovers $\phi \bmod n$.
   - Without $h$, $L = n$ is sharp in general: `01` ($n = 3$) occurs in both $w_{1,3} = 001$ and $w_{2,3} = 011$, and `0101` ($n = 5$) occurs in both $w_{2,5} = 00101$ and $w_{3,5} = 01011$.

*Proof.* For $k = 0$, $S_h(0) = 0$ and $\theta_\phi = \theta_\phi - 0$. Inductively, if $W[\phi + k] = 0$, then $\theta_{\phi + k} < n - h$, so $\theta_{\phi + k + 1} = \theta_{\phi + k} + h = \theta_\phi - (S_h(k) - h) = \theta_\phi - S_h(k + 1)$. If $W[\phi + k] = 1$, then $\theta_{\phi + k} \ge n - h$, so $\theta_{\phi + k + 1} = \theta_{\phi + k} + h - n = \theta_\phi - (S_h(k) + n - h) = \theta_\phi - S_h(k + 1)$. This proves (1). Since $\gcd(h, n) = 1$, $\theta_{\phi + k} = (\phi + k)h \bmod n$ visits every element of $\{0, 1, \dots, n - 1\}$ exactly once as $k$ runs over $\{0, \dots, n - 1\}$, proving (2). The unique maximum of $S_h(k) = \theta_\phi - \theta_{\phi + k}$ occurs at $\theta_{\phi + k_0} = 0 \iff \phi + k_0 \equiv 0 \pmod n$ (giving $S_h(k_0) = \theta_\phi$). The unique minimum occurs at $\theta_{\phi + k_1} = n - 1 \equiv -1 \pmod n \iff \phi + k_1 \equiv -h^{-1} \equiv n - q \pmod n$, giving $S_h(k_0) - S_h(k_1) = n - 1$ and $k_0 - k_1 \equiv 0 - (n - q) \equiv q \pmod n$. For (4), any length-$n$ factor of $W$ is a conjugate of $w_{h,n}$, hence contains $h$ ones. For (5), $z = W[1..n - 1)$ agrees with $W[n - q + 1..2n - q - 1)$ by #158 T2 ($W[n - q..2n - q) = 1 z 0$). ∎

**Theorem 1b (Height-spread characterisation of Christoffel conjugates; independently-proved, checked K1 and `diag.out`).**
Let $r$ be any binary word of length $n \ge 2$ with $h = |r|_1 \in [1, n - 1]$.
1. $r$ is conjugate to the Christoffel word $w_{h,n}$ **if and only if** $\max_{0 \le k < n} S_h(k) - \min_{0 \le k < n} S_h(k) = n - 1$. (In particular, spread $= n - 1$ automatically forces $\gcd(h, n) = 1$.)
2. Every **primitive** binary word of length $n \ge 2$ satisfies $\max S_h - \min S_h \ge n - 1$ (with equality iff Christoffel).

*Proof.* ($\Rightarrow$) is Theorem 1(3). For ($\Leftarrow$) and (2), let $d = \gcd(h, n)$ and $M_S = \max_{0 \le k < n} S_h(k)$, $m_S = \min_{0 \le k < n} S_h(k)$. Since $d \mid n$ and $d \mid h$, $d$ divides every $S_h(k)$ and hence divides $M_S - m_S$.
- If $d > 1$: then $M_S - m_S \ne n - 1$ because $\gcd(d, n - 1) = 1$. Suppose $r$ is primitive and $M_S - m_S \le n - 1$; then $M_S - m_S \le n - d$. Define $\psi_k = M_S - S_h(k) \in \{0, d, 2d, \dots, n - d\}$ for all $k \ge 0$ (extending $r$ periodically: $S_h(k + n) = S_h(k)$ since $|r|_1 = h$). Then $\psi_{k+1} = \psi_k + h - n r[k] \in [0, n - d]$ with $h \in \{d, \dots, n - d\}$. If $\psi_k < n - h$, then $\psi_k + h \le n - d$ while $\psi_k + h - n < 0$, forcing $r[k] = 0$; if $\psi_k \ge n - h$, then $\psi_k + h \ge n > n - d$ while $\psi_k + h - n \in [0, n - d]$, forcing $r[k] = 1$. Hence $\psi_k = (\psi_0 + kh) \bmod n$ and $r[k]$ both have period $n/d < n$, contradicting primitivity.
- If $d = 1$: $S_h(k) \equiv -hk \pmod n$ are $n$ pairwise distinct integers, so $M_S - m_S \ge n - 1$. When $M_S - m_S = n - 1$, $\psi_k = M_S - S_h(k)$ takes values in $\{0, 1, \dots, n - 1\}$ and satisfies $\psi_{k+1} = \psi_k + h - n r[k] \in [0, n - 1]$. As above, $\psi_k < n - h$ forces $r[k] = 0$ and $\psi_k \ge n - h$ forces $r[k] = 1$. Choosing $\phi \in \mathbb{Z}/n\mathbb{Z}$ with $\phi h \equiv \psi_0 \pmod n$ gives $\psi_k = \theta_{\phi + k}$ and $r[k] = W[\phi + k]$, so $r$ is conjugate to $w_{h,n}$. ∎

---

## 2. Single-shift $O(1)$-LCE anchor (Theorem 2)

If $T$ is compressed (e.g. an SLP supporting $O(\log N)$ longest common extension queries) and the period $n$ is large, scanning $O(n)$ letters to compute $S_h$ can be avoided completely when $s = \min(q, n - q)$ is known.

**Theorem 2 (Single-shift LCE anchor; independently-proved, checked K2).**
Let $v = T[a, b) = W[\phi .. \phi + L)$ and $s = \min(q, n - q) \in [1, \lfloor n/2 \rfloor]$.
1. For shift $s_0 = n - q$: $v[j] \ne v[j + s_0]$ holds iff $\phi + j \equiv -1 \pmod n$ (where $(v[j], v[j + s_0]) = (1, 0)$, so cut $a + j + 1 \in C_0$) or $\phi + j \equiv 0 \pmod n$ (where $(v[j], v[j + s_0]) = (0, 1)$, so cut $a + j \in C_0$).
2. For shift $s_1 = q$: $v[j] \ne v[j + s_1]$ holds iff $\phi + j \equiv n - q - 1 \pmod n$ (where $(v[j], v[j + s_1]) = (0, 1)$, so cut $a + j + 1 \in C_1$) or $\phi + j \equiv n - q \pmod n$ (where $(v[j], v[j + s_1]) = (1, 0)$, so cut $a + j \in C_1$).
3. Consequently, whenever $L \ge n - 1 + s$, the single query $d = \mathrm{LCE}_{\rightarrow}(a, a + s)$ satisfies $0 \le d \le n - 2$ and locates an exact critical cut (in $C_0$ when $s = n - q$, in $C_1$ when $s = q$) from **one LCE query and two letter lookups**.
4. **Sharpness:** For every coprime $(h, n)$ ($n \ge 2$), at $L = n - 2 + s$ there is a phase ($\phi = 1$ if $s = n - q$; $\phi = n - q + 1$ if $s = q$) where $v[j] = v[j + s]$ for every $0 \le j < L - s$ (zero mismatches).

*Proof.* By $(-)$, $W[j] \ne W[j + n - q]$ iff $j \equiv -1$ or $0 \pmod n$. At $j \equiv -1$, $\theta_{-1} = n - h \ge n - h$ so $W[-1] = 1$, and $\theta_{n-q-1} = n - h - 1 < n - h$ so $W[n - q - 1] = 0$; at $j \equiv 0$, $\theta_0 = 0 < n - h$ so $W[0] = 0$, and $\theta_{n-q} = n - 1 \ge n - h$ so $W[n - q] = 1$. This gives (1). By $(+)$, $W[j] \ne W[j + q]$ iff $j \equiv n - q - 1$ or $n - q \pmod n$. At $j \equiv n - q - 1$, $\theta_j = n - h - 1$ ($W[j] = 0$) and $\theta_{j+q} = n - h$ ($W[j + q] = 1$); at $j \equiv n - q$, $\theta_j = n - 1$ ($W[j] = 1$) and $\theta_{j+q} = 0$ ($W[j + q] = 0$). This gives (2). In both cases the two mismatching residues are adjacent mod $n$, so their complement in $\mathbb{Z}/n\mathbb{Z}$ is a single arc of $n - 2$ residues. Hence any $n - 1$ consecutive indices $j \in \{0, \dots, n - 2\}$ contain at least one mismatch, which requires $L - s \ge n - 1 \iff L \ge n - 1 + s$, giving $d \le n - 2$. At $L = n - 2 + s$, starting immediately after the two adjacent mismatching residues ($\phi = 1$ for $n - q$, $\phi = n - q + 1$ for $q$) places all $L - s = n - 2$ tested indices inside the mismatch-free arc, proving (4). ∎

**Theorem 2b (Adjacent two-mismatch characterisation; independently-proved, checked K2).**
A primitive binary word $r$ of length $n \ge 2$ has a shift $s \in [1, n - 1]$ whose mismatch set $D_s(r) = \{j \in \mathbb{Z}/n\mathbb{Z} : W[j] \ne W[j + s]\}$ consists of exactly two adjacent residues $\{j_0, j_0 + 1\} \bmod n$ **if and only if** $r$ is conjugate to a Christoffel word $w_{h,n}$ and $s \in \{q, n - q\}$.

*Proof.* ($\Leftarrow$) is $(+)$ and $(-)$. For ($\Rightarrow$), shift $r$ so $D_s = \{-1, 0\} \bmod n$. If $g = \gcd(s, n) > 1$, then $-1$ and $0$ lie in distinct cosets of $\langle s \rangle \subset \mathbb{Z}/n\mathbb{Z}$, so the coset of $0$ has exactly one transition between $0$ and $1$ around a closed cycle, which is impossible. Thus $\gcd(s, n) = 1$. Let $\tilde{h} = s^{-1} \bmod n \in [1, n - 1]$ and set $\psi_j = -j \tilde{h} \bmod n$, so $\psi_{j + s} = \psi_j - 1 \bmod n$. As $\psi$ steps by $-1$ around $\mathbb{Z}/n\mathbb{Z}$, $W$ changes value only across the two cuts $(0, n - 1)$ (at $j = 0$) and $(\tilde{h}, \tilde{h} - 1)$ (at $j = -1$). Hence $\{\psi_j : W[j] = 1\}$ is either $[\tilde{h}, n - 1]$ or $[0, \tilde{h} - 1]$.
- If $[\tilde{h}, n - 1]$: set $h = n - \tilde{h}$; then $\theta_j = j h \bmod n = \psi_j$, so $W[j] = 1 \iff \theta_j \in [n - h, n - 1]$ is $w_{h,n}$ and $s \equiv \tilde{h}^{-1} \equiv -h^{-1} \equiv n - q \pmod n$.
- If $[0, \tilde{h} - 1]$: set $h = \tilde{h}$; then $-\psi_j \equiv j h = \theta_j \pmod n$, so $\psi_j \in [0, h - 1] \iff \theta_j \in \{0\} \cup [n - h + 1, n - 1] \iff \theta_{j - q} \in [n - h, n - 1]$ (since $\theta_{j - q} = \theta_j - 1 \bmod n$). Thus $W[j]$ is the conjugate $W_{h,n}[j - q]$ (the upper Christoffel word) and $s \equiv h^{-1} = q \pmod n$. ∎

---

## 3. Ambient parse-free anchoring: zero run boundaries needed (Theorem 3)

Now suppose we do **not** know the run boundaries $a, b$, and $T[a, b) = W[\phi .. \phi + \ell)$ sits inside an arbitrary ambient word $T = T[0..N)$ over any alphabet $\Sigma \supseteq \{0, 1\}$, whose letters outside $[a, b)$ are unrestricted and may differ between the two occurrences of a copy.

**Theorem 3 (Ambient local-period and two-square anchoring; independently-proved, checked K3).**
Let $T[a, b) = W[\phi .. \phi + \ell)$ with $W = (0 z 1)^{\mathbb{Z}}$ and $M = \max(q, n - q) \in [\lceil n/2 \rceil, n - 1]$.
1. **Local-period anchor (needs only $n$, zero rotation data $(h, q)$):**
   - For every cut $x \in [a + n - 1, b - (n - 1)]$:
     $$\rho(T, x) \ge n \iff x \in C_0(a, b; \phi) \cup C_1(a, b; \phi),$$
     with $T[x] = 0 \iff x \in C_0$ and $T[x] = 1 \iff x \in C_1$.
   - For every $x \in [a + n, b - n]$: $\rho(T, x) = n \iff x \in C_0 \cup C_1$.
   - Every factor of length $\ell \ge 2n + M - 3$ guarantees at least one labelled critical cut $(x, T[x])$ in $[a + n - 1, b - (n - 1)]$ (and $\ell \ge 3n - 3$ guarantees both a $0$-cut and a $1$-cut).
2. **Two-square anchor (needs only $(q, n - q)$):**
   Define $P_{q, n-q}(T, x)$ to hold iff cut $x$ is the centre of neither an internal $q$-square $T[x - q, x) = T[x, x + q)$ nor an internal $(n - q)$-square $T[x - (n - q), x) = T[x, x + (n - q))$.
   - For every cut $x \in [a + M, b - M]$:
     $$P_{q, n-q}(T, x) \iff x \in C_0(a, b; \phi) \cup C_1(a, b; \phi),$$
     with $T[x] = 0 \iff x \in C_0$ and $T[x] = 1 \iff x \in C_1$.
   - Every factor of length $\ell \ge 3M - 1$ guarantees at least one labelled critical cut in $[a + M, b - M]$ (and $\ell \ge 2M + n - 1$ guarantees both).
3. **Sharpness of lengths and margins:**
   - For every coprime $(h, n)$ ($n \ge 2$), at $\ell = 2n + M - 4$ (for $\rho \ge n$) and at $\ell = 3M - 2$ (for $P_{q, n-q}$) there exists a phase $\phi$ with zero critical cuts in the interior $[a + \mu, b - \mu]$.
   - Reducing either margin by $1$ allows adversarial ambient letters outside $[a, b)$ to produce false positives or false negatives:
     - *False positive for $P_{q, n-q}$ at margin $M - 1$:* for $w_{2,5} = 00101$ ($q = 3, n - q = 2, M = 3$), in `T = 111·100101001·00` ($a = 3, \phi = 4$), cut $x = 5 = a + (M - 1)$ has non-critical residue $1 \pmod 5$; flipping $T[2]$ from $W[3] = 0$ to `1` destroys the $3$-square `010|010`, causing $P_{3,2}(T, 5) = \text{true}$.
     - *False negative for $\rho \ge n$ at margin $n - 2$:* for $w_{1,5} = 00001$ ($n = 5$), in `T = 0·0001000·1` ($a = 1, b = 8, \phi = 1$), cut $x = 5$ has critical residue $0 \pmod 5$ at distance $b - x = 3 = n - 2$; setting $T[8] = 1$ (flipping $W[3] = 0$) creates the $4$-square `0001|0001`, dropping $\rho(T, 5)$ to $4 < 5$.

*Proof.*
For (1), if $x \in [a + n - 1, b - (n - 1)]$, then for every $1 \le r \le n - 1$ the window $[x - r, x + r)$ lies entirely inside $[a, b)$, where $T$ coincides with $W$ (no overhang past $0$ or $N$). By #158 T1: if $x \in C_0 \cup C_1$, $W$ has no square of half-length $r \le n - 1$ centred at $x$, so $\rho(T, x) \ge n$ (and if $x \in [a + n, b - n]$, $[x - n, x + n) \subseteq [a, b)$ is an $n$-square, so $\rho(T, x) = n$). If $x \notin C_0 \cup C_1$, $W$ has a square of half-length $r \in \{q, n - q\} \subseteq [1, M] \subseteq [1, n - 1]$ centred at $x$, lying inside $[a, b)$, so $\rho(T, x) \le M < n$. By #158 T2, $W[0] = 0$ and $W[n - q] = 1$, so $T[x]$ separates $C_0$ from $C_1$.

For (2), if $x \in [a + M, b - M]$, then both $[x - q, x + q)$ and $[x - (n - q), x + (n - q))$ lie entirely inside $[a, b)$. Thus every non-critical cut retains its $q$- or $(n - q)$-square (making $P_{q, n-q}(T, x)$ false), while at every critical cut both squares fail in $W$ and therefore in $T$ (making $P_{q, n-q}(T, x)$ true).

For the length thresholds, the interior $[a + \mu, b - \mu]$ contains $\ell - 2\mu + 1$ consecutive integer cuts. By #158 T1, $C_0 \cup C_1$ partitions $\mathbb{Z}/n\mathbb{Z}$ into gaps of $q - 1$ and $n - q - 1$ non-critical cuts, so the maximum run of consecutive non-critical cuts is $M - 1$. Thus every $M$ consecutive cuts meet $C_0 \cup C_1$, while some block of $M - 1$ consecutive cuts misses it. Requiring $\ell - 2\mu + 1 \ge M \iff \ell \ge 2\mu + M - 1$ gives $2n + M - 3$ for $\mu = n - 1$ and $3M - 1$ for $\mu = M$, sharp at one less (including $n = 2, M = 1$, where $\ell = 1$ makes $[a + 1, b - 1] = \emptyset$). Requiring $\ell - 2\mu + 1 \ge n$ guarantees a full residue class (both $C_0$ and $C_1$). ∎

---

## 4. End-to-end copy recovery across misaligned parses and run-boundary drift (Theorem 4)

**Theorem 4 (Copy recovery; independently-proved, checked K4a, `diag.out`).**
Let $T[i_1, i_1 + L) = T[i_2, i_2 + L) = u$ ($i_1 < i_2$) be two occurrences of a factor $u$ in $T$, under an arbitrary phrase or grammar parse $\mathcal{P}$ (whose boundaries on the two occurrences may be completely disjoint).
1. **Parse-free ambient recovery (4a):** If $u$ contains a Christoffel-periodic factor $v = u[r, r + \ell)$ with $\ell \ge 2n + M - 3$ (for $\rho(T, x) \ge n$) or $\ell \ge 3M - 1$ (for $P_{q, n-q}(T, x)$), then there is at least one labelled anchor $(x_1, \sigma)$ in $[i_1 + r + \mu, i_1 + r + \ell - \mu]$ and its exact translate $(x_2, \sigma) = (x_1 + i_2 - i_1, \sigma)$ in $[i_2 + r + \mu, i_2 + r + \ell - \mu]$ ($\sigma = T[x_1] = T[x_2] \in \{0, 1\}$). Bidirectional LCE from $(x_1, x_2)$ recovers the entire maximal common copy containing $[i_1, i_1 + L) \leftrightarrow [i_2, i_2 + L)$.
2. **Run-indexed $O(1)$ recovery under two-sided run-boundary drift (4b):** Suppose $R_1 = T[a_1, b_1)$ and $R_2 = T[a_2, b_2)$ are two runs of the same Christoffel conjugacy class $[w_{h,n}]$ with $|R_1|, |R_2| \ge n$, storing only the three integers $(a, b, c_0(R))$ per run (where $c_0(R) \in C_0(R)$ is computed by Theorem 1 or 2). Set
   $$r = (a_2 - c_0(R_2)) \bmod n, \qquad s_1 = a_1 + \bigl((c_0(R_1) + r - a_1) \bmod n\bigr) \in [a_1, a_1 + n).$$
   Then $T[s_1, s_1 + \ell_{\text{ph}}) = T[a_2, a_2 + \ell_{\text{ph}})$ for $\ell_{\text{ph}} = \min(|R_2|, b_1 - s_1)$ is an exact copy of a prefix of $R_2$ inside $R_1$ (even when both run boundaries $a_1, b_1$ drift relative to $a_2, b_2$). Moreover, **whenever the longest prefix of $R_2$ occurring inside $R_1$ has length $\ge n - 1$** (in particular whenever $b_1 - s_1 \ge n - 1$, and unconditionally whenever $|R_1| \ge 2n - 2$), $\ell_{\text{ph}}$ equals that exact longest prefix.
   - *Sharpness of the $\ge n - 1$ condition (caught by frozen check K4b):* if $b_1 - s_1 \le n - 2$ (possible when $|R_1| \le 2n - 3$), an off-phase position in $[a_1, s_1)$ can share a common factor of length $\le n - 2$ (up to the central word $z$) and strictly beat $b_1 - s_1$.
3. **Extending outside a bounded run:** If $u$ extends strictly past at least one boundary of the maximal run $R_2$ (say $a_2 > i_2$ so $a_2 - a_1 = i_2 - i_1$, or $b_2 < i_2 + L$ so $b_2 - b_1 = i_2 - i_1$), then the first (resp. last) $C_0$-cut of $R_1$ and $R_2$ satisfies $c_2 - c_1 = i_2 - i_1$ directly, and bidirectional LCE recovers all of $u$.

*Proof.* (1) follows immediately from Theorem 3, because the anchor predicate on $[a + \mu, b - \mu]$ depends only on $T[a, b) = v$, which is identical in both occurrences. For (2), $s_1 - c_0(R_1) \equiv r \equiv a_2 - c_0(R_2) \pmod n$, so $s_1$ and $a_2$ have the same phase in $W$, whence $T[s_1, s_1 + \ell_{\text{ph}}) = T[a_2, a_2 + \ell_{\text{ph}})$. Suppose some position $p \in [a_1, b_1)$ matches a prefix of $R_2$ of length $k \ge n - 1$. Then $W[\phi_p .. \phi_p + n - 1) = W[\phi_{a_2} .. \phi_{a_2} + n - 1)$. By Theorem 1(1)–(3), any length-$(n - 1)$ factor of $W$ uniquely determines its phase mod $n$ (more generally, every primitive word of length $n$ has all $n$ cyclic length-$(n - 1)$ factors distinct), so $\phi_p \equiv \phi_{a_2} \equiv \phi_{s_1} \pmod n$. Since $s_1$ is the **earliest** position in $[a_1, b_1)$ with phase $\phi_{a_2}$, we have $p \ge s_1$, hence $k \le \min(|R_2|, b_1 - p) \le \min(|R_2|, b_1 - s_1) = \ell_{\text{ph}}$. When $|R_1| \ge 2n - 2$, $b_1 - s_1 \ge b_1 - (a_1 + n - 1) = |R_1| - (n - 1) \ge n - 1$, so the hypothesis holds unconditionally. (3) is immediate because a shared run boundary implies the two runs share the same boundary phase, so their first (resp. last) $C_0$-cuts have offset $i_2 - i_1$. ∎

---

## 5. Worked example: a copy missed by whole grammar tokens (checked K5)

Take $w_{2,5} = 00101$ ($n = 5, h = 2, q = 3, n - q = 2, M = 3, s = 2$). Its thresholds are $5$ (Theorem 1), $6$ (Theorem 2), $8$ (Theorem 3, $P_{3,2}$), and $10$ (Theorem 3, $\rho \ge 5$). Form the non-periodic 17-bit copy
$$u = 0 \cdot (00101)^3 \cdot 1 = \mathtt{00010100101001011},$$
whose flanking `0` and `1` break period $5$ at both ends, making $(00101)^3$ (length 15) a maximal period-5 run inside $u$. Embed $u$ twice in the 42-bit word
$$T = \mathtt{10} \cdot u \cdot \mathtt{1101} \cdot u \cdot \mathtt{01} = \mathtt{100001010010100101111010001010010100101101},$$
with occurrences at $[i_1, i_1 + 17) = [2, 19)$ and $[i_2, i_2 + 17) = [23, 40)$ (true shift $\Delta = 21$).

**Why whole grammar token matching misses $u$:**
1. **Explicit SLP / grammar parse** with boundaries $[0, 3, 8, 13, 18, 21, 25, 28, 32, 36, 40, 42]$:
   - Tokens overlapping occurrence 1 ($[2, 19)$): `100 | 00101 | 00101 | 00101 | 111` (interior relative boundaries $\{1, 6, 11, 16\}$).
   - Tokens overlapping occurrence 2 ($[23, 40)$): `0100 | 010 | 1001 | 0100 | 1011` (interior relative boundaries $\{2, 5, 9, 13, 17\}$).
   - **Zero shared token strings** ($\{\mathtt{100}, \mathtt{00101}, \mathtt{111}\} \cap \{\mathtt{0100}, \mathtt{010}, \mathtt{1001}, \mathtt{1011}\} = \emptyset$) and **zero aligned boundaries**.
2. **Deterministic LZ78 (dictionary) parse** of the same $T$:
   $$\mathtt{1 \mid 0 \mid 00 \mid 01 \mid 010 \mid 0101 \mid 001 \mid 011 \mid 11 \mid 0100 \mid 01010 \mid 010100 \mid 10 \mid 110 \mid 1}.$$
   - Tokens inside $[2, 19)$: `00, 01, 010, 0101, 001, 011`.
   - Tokens inside $[23, 40)$: `01010, 010100, 10` (plus straddling `0100` and `110`).
   - **Zero aligned whole tokens** and **zero shared whole tokens**.

**How all four critical-cut locators recover $[2, 19) \leftrightarrow [23, 40)$:**
- **Theorem 1 (Height-extremum on $R_1 = [3, 18)$, $R_2 = [24, 39)$):** $S_2 = [0, -2, -4, 1, -1]$ gives unique max at $k_0 = 0$ ($c_0 = 3$ and $24$) and unique min at $k_1 = 2$ ($c_1 = 5$ and $26$). Extending $(3, 24)$ by $\mathrm{LCE}_{\leftarrow} = 1$, $\mathrm{LCE}_{\rightarrow} = 16$ recovers $[2, 19) \leftrightarrow [23, 40)$.
- **Theorem 2 (Single-shift LCE with $s = 2$):** $\mathrm{LCE}_{\rightarrow}(3, 5) = 0$ with $(T[3], T[5]) = (\mathtt{0}, \mathtt{1})$ gives $c_0 = 3$; $\mathrm{LCE}_{\rightarrow}(24, 26) = 0$ gives $c_0 = 24$. Bidirectional LCE recovers $[2, 19) \leftrightarrow [23, 40)$.
- **Theorem 3a (Ambient $\rho(T, x) \ge 5$, zero rotation/run data):** Interior labelled anchors in $[7, 14]$ are `[(8, '0'), (10, '1'), (13, '0')]`; in $[28, 35]$ they are `[(29, '0'), (31, '1'), (34, '0')]` — exact shift $+21$ on every anchor, and LCE from $(8, 29)$ recovers $[2, 19) \leftrightarrow [23, 40)$.
- **Theorem 3b (Ambient $P_{3,2}(T, x)$, zero run data):** Interior labelled anchors in $[6, 15]$ are `[(8, '0'), (10, '1'), (13, '0'), (15, '1')]`; in $[27, 36]$ they are `[(29, '0'), (31, '1'), (34, '0'), (36, '1')]` — again exact shift $+21$, recovering $[2, 19) \leftrightarrow [23, 40)$.

---

## 6. What survives and what fails off the Christoffel family (Theorem 5)

The three constructions degrade sharply and differently once we leave Christoffel words.

### 6.1 Construction 1 extends to all coprime binary roots, then breaks at $\gcd(h, n) > 1$

**Theorem 5a (Height-extremum criticality for all coprime binary roots; independently-proved, checked K6).**
Let $r$ be **any** binary word of length $n \ge 2$ with $h = |r|_1$ satisfying $\gcd(h, n) = 1$, and $W = r^{\mathbb{Z}}$.
1. $S_h(0), \dots, S_h(n - 1)$ are pairwise distinct, so $k_0 = \arg\max S_h$ and $k_1 = \arg\min S_h$ are unique.
2. Both $k_0$ and $k_1$ are **critical cuts** of $W$, with $W[k_0 - 1] = 1, W[k_0] = 0$ and $W[k_1 - 1] = 0, W[k_1] = 1$.
3. **What fails off Christoffel:**
   - If $\gcd(h, n) = 1$ and $r$ is not Christoffel (smallest: `00011` at $n = 5$, spread $6 > 4$), then $\max S_h - \min S_h > n - 1$ (Theorem 1b), so $S_h$ no longer tracks a rotation $\theta_k \in [0, n - 1]$ and $k_1 - k_0$ need not equal $n - q$.
   - If $\gcd(h, n) > 1$, uniqueness of $\arg\max S_h$ and $\arg\min S_h$ fails by ties: smallest primitive tie is `001011` ($n = 6, h = 3$, unique max `[0]` but tied minima `[2, 4]`); smallest primitive root with **both** max and min tied is `00101101` ($n = 8, h = 4$, max `[0, 6]`, min `[2, 4]`).

*Proof.* Since $S_h(k) \equiv -hk \pmod n$ and $\gcd(h, n) = 1$, the $n$ values are pairwise distinct modulo $n$, hence distinct integers, giving (1). For (2), extend $S_h$ periodically ($S_h(k + n) = S_h(k)$ since $|r|_1 = h$). Suppose a square of half-length $\ell \in [1, n - 1]$ is centred at cut $k$: $W[k - \ell..k) = W[k..k + \ell)$. Both halves have the same number of ones, so
$$S_h(k) - S_h(k - \ell) = S_h(k + \ell) - S_h(k).$$
This common difference is congruent to $-h\ell \not\equiv 0 \pmod n$ (since $\gcd(h, n) = 1$ and $1 \le \ell \le n - 1$), so it is nonzero. Therefore $S_h(k)$ lies strictly between $S_h(k - \ell)$ and $S_h(k + \ell)$, and cannot be a global maximum or minimum of $S_h$. Hence neither $k_0$ nor $k_1$ carries any square of half-length $< n$, so both are critical cuts of $W$. At $k_0$, $S_h(k_0) > S_h(k_0 - 1)$ forces $W[k_0 - 1] = 1$ and $S_h(k_0) > S_h(k_0 + 1)$ forces $W[k_0] = 0$; symmetrically at $k_1$. ∎

### 6.2 Construction 2 fails completely when $|D_s| \ge 4$ for every shift

By Theorem 2b, adjacent two-mismatch shifts exist **only** on Christoffel conjugates. Non-adjacent two-mismatch shifts can still occur on some non-Christoffel roots (e.g. `00011` at $s = 1$; `001011` at $s = 3$ with $D_3 = \{1, 4\}$), but fail completely once $|D_s| \ge 4$ for every shift $s \in [1, n - 1]$. Exhaustive search over all primitive binary necklaces $n \le 16$ (K6) shows the minimal such root is `0001011` ($n = 7, h = 3$, coprime): every $s \in \{1, \dots, 6\}$ has $|D_s| = 4$, so a single mismatch cannot pin the phase.

### 6.3 Construction 3 breaks on every non-Christoffel coprime root for $P_{q, n-q}$, and by extra critical cuts for $\rho \ge n$

**Theorem 5b (Two-square-free IFF characterisation; independently-proved, checked K7).**
Let $r$ be a binary word of length $n \ge 2$ with $h = |r|_1 \in [1, n - 1]$, $\gcd(h, n) = 1$, $q = h^{-1} \bmod n$, and $W = r^{\mathbb{Z}}$. Let $D_q = \{j \in \mathbb{Z}/n\mathbb{Z} : W[j] \ne W[j + q]\}$ have size $m \ge 2$ ($m$ even) and cyclic gap lengths $g_1, \dots, g_m \ge 1$ ($\sum_{t=1}^m g_t = n$). Then:
1. The exact number of residues where $P_{q, n-q}(W, i)$ holds is
   $$|\{i \in \mathbb{Z}/n\mathbb{Z} : P_{q, n-q}(W, i)\}| = n - \sum_{t=1}^{m} \bigl(\max(0, g_t - q) + \max(0, g_t - (n - q))\bigr).$$
2. This count equals $2$ **if and only if** $r$ is conjugate to $w_{h,n}$; for **every** non-Christoffel coprime binary word $r$, the count is **at least $4$** (and in fact $\ge 5$ for all $4\,426$ non-Christoffel coprime necklaces with $n \le 16$, attained at `00011`, where all 5 residues trigger $P_{3,2}$).

*Proof.* A cut $i$ fails to have a $q$-square iff $[i - q, i - 1]$ meets $D_q$, i.e. $i \in A_q := D_q + \{1, \dots, q\}$. Similarly $D_{n-q} = \{j : W[j] \ne W[j - q]\} = D_q + q$, so $i$ fails to have an $(n - q)$-square iff $i \in A_{n-q} := D_{n-q} + \{1, \dots, n - q\} = D_q + \{q + 1, \dots, n\}$. Since $\{1, \dots, q\}$ and $\{q + 1, \dots, n\}$ partition $\mathbb{Z}/n\mathbb{Z}$, no cut can lie outside both $A_q$ and $A_{n-q}$ (that would force $D_q = \emptyset$, impossible since $1 \le h \le n - 1$). Thus $A_q^c$ and $A_{n-q}^c$ are disjoint. Each cyclic gap of length $g_t$ in $D_q$ contributes $\max(0, g_t - q)$ elements to $A_q^c$ and $\max(0, g_t - (n - q))$ elements to $A_{n-q}^c$, proving (1).

For (2), let $s = \min(q, n - q)$, $M = \max(q, n - q)$ ($s + M = n$), and $F(g_1, \dots, g_m) = \sum_{t=1}^m \phi(g_t)$ where $\phi(g) = \max(0, g - s) + \max(0, g - M)$. Since $\phi$ is convex on $\mathbb{Z}_{\ge 1}$ with $\phi(1) = 0$, $F$ is maximised over $\sum_{t=1}^m g_t = n$ ($g_t \ge 1$) at $(n - m + 1, 1, \dots, 1)$.
- If $m \ge 4$ (so $n \ge 4$): $F \le \phi(n - 3)$. Checking the three ranges of $n - 3$ against $s, M$ gives: if $n - 3 \ge M$, $\phi(n - 3) = 2(n - 3) - n = n - 6$; if $s \le n - 3 < M$, $\phi(n - 3) = n - 3 - s \le n - 4$; if $n - 3 < s$, $\phi(n - 3) = 0 \le n - 4$. Hence $n - F \ge 4$.
- If $m = 2$: $g_1 + g_2 = n$ with $g_1 \ge g_2 \ge 1$. If $g_2 = 1$, the two elements of $D_q$ are adjacent, so $r$ is Christoffel by Theorem 2b and $F(n - 1, 1) = n - 2$, giving count $2$. If $g_2 \ge 2$ and $s = 1$, then $h \in \{1, n - 1\}$, where the only binary necklace is $0^{n-1}1$ or $01^{n-1}$, already Christoffel (impossible with $g_2 \ge 2$). If $g_2 \ge 2$ and $s \ge 2$: for $g_2 \le s$ we have $g_1 \ge M$ and $F = 2g_1 - n = n - 2g_2 \le n - 4$; for $g_2 > s$ we have $g_1 < M$ and $F = (g_1 - s) + (g_2 - s) = n - 2s \le n - 4$. Hence $n - F \ge 4$. ∎

For full ambient local period $\rho(T, x) \ge n$:
- **Extra critical cuts and letter collision:** Off Christoffel roots, $W$ can have $\ge 3$ critical cuts (minimal: `001011` at $n = 6$ with critical cuts $\{0, 2, 4\}$; minimal coprime: `0001011` at $n = 7$ with critical cuts $\{0, 3, 5\}$, where cuts $3$ and $5$ both start with `1`). Thus single-letter disambiguation $T[x] \in \{0, 1\}$ fails and yields spurious cross-residue anchor pairs.
- **2-critical-cut non-Christoffel roots** (such as `0011` at $n = 4$ and `00011` at $n = 5$) still enjoy two critical residues under full $\rho \ge n$, but **all** $270$ coprime ones with $n \le 16$ fail $P_{q, n-q}$ by Theorem 5b.

### 6.4 Multi-letter collapse and low-exponent / non-periodic copies

- **Multi-letter / standard episturmian collapse (#158 O5):** Over $|\Sigma| \ge 3$, even standard episturmian words fail T1. On the smallest ternary standard episturmian root `0102` ($n = 4$), every cut is critical ($\rho(W, i) = 4$ for $i = 0, 1, 2, 3$, with two `0`-cuts at $0$ and $2$), collapsing ambient local-period anchoring to density $1$ with no phase separation.
- **Low-exponent and overlap-free words (Theorem 5c; proved, checked K6 and `diag.out`):**
  On any overlap-free binary word (critical exponent $2$, such as Thue–Morse, where every period-$n$ factor has length $\le 2n$):
  - **Local-period anchor $\rho \ge n$:** $2n + M - 3 > 2n \iff M \ge 4$. Since $M \ge \lceil n/2 \rceil$, **no** Christoffel period $n \ge 7$ (and no $M \ge 4$ at $n = 5, 6$) can ever attain the guaranteed threshold $2n + M - 3$. On Thue–Morse's prefix of length $4096$, only $n = 3$ ($2n + M - 3 = 5 \le 6$) attains it; zero runs with $n \ge 4$ do (`diag.out`).
  - **Two-square anchor $P_{q, n-q}$ (an unexpected nuance):** Because $3M - 1 \approx 1.5 n < 2n$ for balanced Christoffel roots ($M \approx n/2$), $P_{q, n-q}$ **can still fire inside exponent-$< 2$ runs**: on Thue–Morse (length 4096), $w_{2,5} = 00101$ reaches length $8$ (exponent $1.6 < 2$) $340$ times and triggers $P_{3,2}$ (threshold $3(3) - 1 = 8$), alongside $n = 3$ ($1024$ hits); zero Christoffel runs with $n \ge 6$ hit. Skewed roots with $3M - 1 > 2n$ (e.g. $h = 1, n - 1$ for $n \ge 4$) can never trigger on an overlap-free word, and **no** Christoffel root of any period $n \ge 2$ can trigger $P_{q, n-q}$ on a word of critical exponent $< 3/2$ (since $(3M - 1)/n \ge (3\lceil n/2 \rceil - 1)/n$, which is $\ge 3/2$ for all odd $n \ge 3$ and $= 3/2 - 1/n$ for even $n \ge 2$; at $n = 2$, $3M - 1 = 2$, exponent $1$).

---

## 7. Verification summary and honest defects

All checks live in `research/factorisation-and-periodicity/christoffel-critical-cut-copy-locator/` (`LOG.md`, `check.py`, `check.run1.out`, `check2.py`, `check2.out`, `diag.py`, `diag.out`, `findings.tsv`), with frozen hypotheses and rules written before running code:
- **K1 (H1a, H1b):** $351\,176$ $(h, n, \phi)$ instances ($n \le 120$) and $131\,038$ binary words ($n \le 16$), 0 failures.
- **K2 (H2a, H2b):** $351\,176$ instances ($n \le 120$) and $8\,798$ primitive necklaces ($n \le 16$), 0 failures.
- **K3 (H3a, H3b, H3c):** $489$ classes ($n \le 40$), $634\,020$ interior cuts each for $\rho \ge n$ and $P_{q, n-q}$, plus explicit margin-violation witnesses, 0 failures.
- **K4a:** $831$ end-to-end parse-free recoveries, 0 failures.
- **K4b (frozen hypothesis refined):** The unqualified frozen H4b failed on $109 / 2\,216$ drift instances (`check.run1.out`), all with $b_1 - s_1 \le n - 2$ and longest prefix $\le n - 2$. With the sharp condition (longest prefix $\ge n - 1$, or $|R_1| \ge 2n - 2$), $0 / 2\,216$ fail (`diag.out`).
- **K5:** 42-bit example verified under both explicit SLP and deterministic LZ78, 0 failures (`check2.out`).
- **K6 & K7 (post-frozen):** $4\,505$ coprime binary necklaces ($n \le 16$), 0 failures on Theorem 5a and Theorem 5b (`check2.out`). K6 also corrected three details in our frozen H6 text (kept honestly in `LOG.md`): `001011` has a non-adjacent 2-mismatch shift ($s = 3$) and $3$ critical cuts (not $4$), so the true minimal $|D_s| \ge 4$ witness is `0001011` ($n = 7$); and Thue–Morse still admits $P_{3,2}$ hits at $n = 5$ (exponent $1.6 < 2$).
- **Mutants caught:** `m1` ($k_1 + 1$): $351\,176$ failures; `m2` ($L = n - 2 + s$): $4\,386$ failures; `m3` (margin $M - 1$): $8\,169$ failures.

## Open / not done

- No second reader yet.
- Exact non-Christoffel minimum of $|P_{q, n-q}|$: Theorem 5b proves $\ge 4$ for every non-Christoffel coprime binary root, while all $4\,426$ non-Christoffel coprime necklaces with $n \le 16$ actually attain $\ge 5$. Whether count $4$ is ever attained by a non-Christoffel coprime binary word (at some $n \ge 17$) is left open.
- Complementary question for #159 (Fibonacci / Sturmian shift s-factorisation synchronisation across different phrase boundaries) is left separate.
