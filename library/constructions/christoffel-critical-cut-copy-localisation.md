+++
id = "construction.christoffel-critical-cut-copy-localisation"
kind = "construction"
notation = "Binary alphabet {0, 1} (with a <-> 0, b <-> 1 when composing with Sturmian words). For n >= 3, h in [1, n - 1] with gcd(h, n) = 1: q = h^-1 mod n in [1, n - 1], M = max(q, n - q), theta_j = j h mod n, W = w^Z with W[j] = 1 iff theta_j >= n - h (0 otherwise), w = W[0..n) = 0 z 1 the lower Christoffel word. For a finite word v of length L and cut i in {1, ..., L - 1}, rho_free(v, i) is the central local period with letters outside v free, and rho_int(v, i) is the least r <= min(i, L - i) with v[i - r, i) = v[i, i + r) (infty if none). For a text T, rho(T, t) = rho_free(T, t). A_n^type(T) = {(t, T[t - 1, t + 1)) : 1 <= t < |T|, rho(T, t) >= n}. LCE_<-, LCE_-> denote longest common extension left and right of two cuts."
standing = "independently-proved (Lemma 0, Theorems 1-5 and Corollary 4b, written proofs below; independently reviewed with corrections on 2026-12-10, see the review section); computational-evidence (frozen checks K1-K6 with 0 failures and mutants m1-m4 all caught in research/factorisation-and-periodicity/christoffel-critical-copy-localisation/check.out and mutants.out)"
statement = "The two critical cuts {0, n - q} mod n of a Christoffel periodic word W = (0 z 1)^Z (n >= 3, q = h^-1 mod n, M = max(q, n - q)) constructively locate an earlier copy of any repeated factor u = T[i_1, i_1 + L) = T[i_2, i_2 + L) containing a Christoffel-periodic core v = W[a, a + |v|), regardless of phrase or grammar boundary misalignment between the two occurrences. (1) Visibility threshold: |v| >= n + M - 1 guarantees least period p(v) = n and at least one context-invariant critical cut i* with rho(x v y, |x| + i*) >= n for every surrounding text x v y; the threshold is exact for every (n, h) (witnessed at n + M - 2 by a period-M factor). (2) M-margin interior separation: on the interior i in [M, |v| - M], rho(x v y, |x| + i) >= n iff a + i in {0, n - q} mod n in every surrounding context, with exact symmetric protection margin M (M - 1 always fails) and exact adjacent-letter typing 10 at residue 0 vs 01 at residue n - q; |v| >= 3M - 1 guarantees a clean interior anchor (limiting density 2/n, 1/n per type; finite intervals need endpoint rounding) and |v| >= 2M + n - 1 guarantees both types. (3) Sturmian bridge to #159: for every characteristic Sturmian word c = lim s_n (p_n = |s_n| >= 3), the critical residues of s_n^Z are exactly {p_n - 1, p_{n-1} - 1} mod p_n (one letter after the B-chain boundaries), alternating types by parity of n; every Fibonacci prefix run f[0, F_{m+2} - 2) (m >= 4) exceeds 3 F_{m-1} - 1. (4) Construction A (supplied scale n, computed typed local-period anchors + LCE) and Construction B (text-only maximal Christoffel-conjugate periodic intervals + rotation parameters (n, h, q, c_0) + boundary-pinned typed critical cuts + LCE) recover misaligned copies missed by whole-token matching; B completeness requires an interval endpoint strictly inside the copy (witnessed at length 30 under LZ78 and length 106 on the Fibonacci shift T^2 f under s-factorisation). (5) Off-family boundaries: below-threshold factors hide completely; non-Christoffel 2-critical binary roots retain r_prot <= max_gap (proved generally) but break the (0, n - q) rotation formula; multi-critical binary roots (>= 3 critical cuts, starting at 001011) always duplicate transition types and generically break r_prot <= max_gap; ternary episturmian roots (0102) and all-distinct roots have 100% critical cuts; square-free words give interior density 1 for the raw threshold detector of Construction A and 0 binary Christoffel intervals under Construction B."
hypotheses = ["binary Christoffel words w = 0 z 1 with n >= 3 and gcd(h, n) = 1 for Theorems 1, 2 and 4; n = 2 (w = 01) has M = 1 and every cut critical so offers no sparsification", "Theorem 3 covers characteristic Sturmian standard sequences s_{-1} = 1, s_0 = 0, s_n = s_{n-1}^{d_n} s_{n-2} with d_n >= 1 and p_n >= 3", "Lemma 0 (min) holds over every alphabet; Lemma 0 (sup = rho_int) assumes an alphabet with at least two letters; infinity is a supremum over finite contexts", "Construction B's 1-to-1 periodic-shift disambiguation (Corollary 4b) assumes the maximal periodic interval terminates on at least one side strictly inside the repeated factor u"]
sources = [
  "library/derivations/2026-12-08-explore--synthesis-98ca0d.md (#158, commit 2fc2a18f827b4d18e74e5f7db1d83067457ebe52); rotation identities (+)/(-), Theorems T1-T3, C4 and O5",
  "library/laws/sturmian-copy-factorisations.md (#159, commit 2fc2a18f827b4d18e74e5f7db1d83067457ebe52); F1-F4, Lemma A, Theorems 1, 8, 10 and Observation 5",
  "library/laws/binary-interior-tight-critical-gaps.md (#149, commit 2fc2a18f827b4d18e74e5f7db1d83067457ebe52); Lemmas O, T, L",
  "library/constructions/critical-factorisation/critical-factorisation-theorem.md; Critical Factorisation Theorem max_i rho_free(v, i) = p(v)",
  "library/laws/copy-and-factor-complexity.md; s-factorisation and LZ78 dictionary factorisation (appcw-ms pp. 82, 410-411)",
]
dependencies = ["library/derivations/2026-12-08-explore--synthesis-98ca0d.md", "library/laws/sturmian-copy-factorisations.md", "library/laws/binary-interior-tight-critical-gaps.md", "library/constructions/critical-factorisation/critical-factorisation-theorem.md", "library/laws/copy-and-factor-complexity.md"]
evidence = ["research/factorisation-and-periodicity/christoffel-critical-copy-localisation/LOG.md", "research/factorisation-and-periodicity/christoffel-critical-copy-localisation/check.py", "research/factorisation-and-periodicity/christoffel-critical-copy-localisation/check.out", "research/factorisation-and-periodicity/christoffel-critical-copy-localisation/mutants.out", "research/factorisation-and-periodicity/christoffel-critical-copy-localisation/findings.tsv", "research/factorisation-and-periodicity/christoffel-critical-copy-localisation/review_check.py", "research/factorisation-and-periodicity/christoffel-critical-copy-localisation/review-check.out", "research/factorisation-and-periodicity/christoffel-critical-copy-localisation/review-original-suite.out"]
+++

# Locating misaligned earlier copies from Christoffel critical cuts

When a repeated factor $u = T[i_1, i_1 + L) = T[i_2, i_2 + L)$ occurs twice in a text $T$ inside different surrounding contexts, deterministic phrase and grammar parses (such as LZ78, Crochemore's $s$-factorisation, or straight-line grammars) can cut the two occurrences at completely disjoint phrase boundaries. Matching whole tokens then misses the copy even when $u$ is long.

This construction answers whether the two critical cuts of a Christoffel periodic word ([synthesis-98ca0d](../derivations/2026-12-08-explore--synthesis-98ca0d.md), #158) can serve as phrase-boundary-independent anchors that locate $i_1$ from $i_2$. The answer is **yes**, with exact, sharp length and margin thresholds governed by a single rotation parameter $M = \max(q, n - q)$, a direct bridge to the Sturmian standard-word prefix runs of [sturmian-copy-factorisations](../laws/sturmian-copy-factorisations.md) (#159), two concrete constructions (one using only local periods, one using maximal Christoffel periodic intervals and rotation data), small explicit examples missed by whole-token matching, and exact failure boundaries off the Christoffel family.

---

## 1. Context-extremal local periods (Lemma 0)

Embed a finite factor $v$ of length $L$ inside an arbitrary surrounding text $T = x v y$ at start position $s = |x|$. A cut $i \in \{1, \dots, L - 1\}$ inside $v$ becomes cut $t = s + i$ in $T$.

**Lemma 0 (independently-proved).** For every finite word $v$ of length $L$ and every cut $i \in \{1, \dots, L - 1\}$:
1. For every surrounding text $T = x v y$ over any alphabet, $\rho(x v y, |x| + i) \ge \rho_{\text{free}}(v, i)$, and equality is attained by some $x, y$ over the alphabet of $v$ (in particular by empty contexts).
2. If $\rho_{\text{int}}(v, i) < \infty$, then $\rho(x v y, |x| + i) \le \rho_{\text{int}}(v, i)$ for every $x, y$, with equality attained over every alphabet of size $\ge 2$. If $\rho_{\text{int}}(v, i) = \infty$, then over such an alphabet $\rho(x v y, |x| + i)$ can exceed any prescribed finite bound. Thus the supremum over finite contexts equals $\rho_{\text{int}}$; infinity is not attained by a finite context.

*Proof.* Fix $r \ge 1$. A central square of half-length $r$ centred at $t = |x| + i$ in $T = x v y$ is the conjunction of the $r$ equalities $T[t - r + k] = T[t + k]$ for $0 \le k \le r - 1$. Because $t - r + k < t \le t + k$, the left indices $\{t - r, \dots, t - 1\}$ and right indices $\{t, \dots, t + r - 1\}$ are disjoint, so the $r$ equalities pair $2r$ distinct positions into $r$ independent pairs.
- If a pair has both endpoints inside $[s, s + L)$, its equality holds iff $v[i - r + k] = v[i + k]$. Hence any $r$ that produces a central square in $x v y$ is also a valid free-boundary central repetition of $v$ at $i$, giving $\rho(x v y, t) \ge \rho_{\text{free}}(v, i)$. Conversely, taking $r^* = \rho_{\text{free}}(v, i)$ and setting any outside endpoint of each of the $r^*$ pairs equal to its partner (or to a fixed letter of $v$ when both lie outside) produces $x, y$ with $\rho(x v y, t) \le r^*$.
- If $v$ contains a complete interior square $v[i - r, i) = v[i, i + r)$ with $r \le \min(i, L - i)$, that square sits wholly inside $v$ regardless of $x, y$, so $\rho(x v y, t) \le \rho_{\text{int}}(v, i)$. Conversely, kill the candidate radii in increasing order up to $\rho_{\text{int}}-1$, or up to any finite bound when it is infinite. If the radius-$r$ window lies wholly inside $v$, it already fails. Otherwise at least one extreme position $i-r$ or $i+r-1$ is outside $v$ and has never appeared at a smaller radius. Assign that position a letter different from the fixed central partner $v[i]$ or $v[i-1]$, respectively. This breaks the radius-$r$ square without changing any earlier obstruction. Fill other exterior positions arbitrarily. This single simultaneous context proves the asserted equality or unboundedness. ∎

Lemma 0 reduces adversarial context-invariance of cut anchors directly to the classical free-boundary local period $\rho_{\text{free}}$ (lower bound: protection against false suppression) and interior squares $\rho_{\text{int}}$ (upper bound: suppression of non-critical cuts).

---

## 2. Exact visibility threshold and $M$-margin separation (Theorems 1–2)

Let $w = 0 z 1$ be the lower Christoffel word of length $n \ge 3$ and $1$-count $h \in [1, n - 1]$ with $\gcd(h, n) = 1$, let $q = h^{-1} \bmod n \in [1, n - 1]$, put $M = \max(q, n - q)$, and let $W = w^{\mathbb{Z}}$ with $W[j] = \mathbf{1}[\theta_j \ge n - h]$, $\theta_j = jh \bmod n$. Recall from [synthesis-98ca0d](../derivations/2026-12-08-explore--synthesis-98ca0d.md) (#158):
- $(+)$ $W[j + q] \neq W[j] \iff j \equiv -q \text{ or } -q - 1 \pmod n$;
- $(-)$ $W[j + n - q] \neq W[j] \iff j \equiv 0 \text{ or } -1 \pmod n$;
- **T1–T2:** $W$ has exactly two critical residues, $0$ (starting $0 z 1$, adjacent pair $10$) and $n - q$ (starting $1 z 0$, adjacent pair $01$). Every cut in $(0, n - q) \pmod n$ is the centre of a $q$-square in $W$; every cut in $(n - q, n) \pmod n$ is the centre of an $(n - q)$-square in $W$.

### Theorem 1: exact visibility threshold (independently-proved; checked K1, m1)

Let $v = W[a, a + L)$ be a factor of $W$ of length $L$.
1. If $L \ge n + M - 1$, then $v$ has least period $p(v) = n$. Consequently, $v$ has at least one cut $i^* \in \{1, \dots, L - 1\}$ with $\rho_{\text{free}}(v, i^*) = n$; every such cut satisfies $a + i^* \equiv 0$ or $n - q \pmod n$, and satisfies $\rho(x v y, |x| + i^*) \ge n$ for every surrounding text $x v y$.
2. The bound $n + M - 1$ is exact for every coprime $(h, n)$ ($n \ge 3$): at $L = n + M - 2$, the factor
   $$u_* = \begin{cases} W[n - q + 1, \; 2n - 1) & \text{if } q \ge n - q, \\ W[1, \; 2n - q - 1) & \text{if } n - q \ge q \end{cases}$$
   has length $n + M - 2$ and global period $M < n$, hence $\rho_{\text{free}}(u_*, i) \le M < n$ at every cut $i$.

*Proof.*
(1) Clearly $n$ is a period of $v$. Suppose for contradiction that $v$ has a period $p \in \{1, \dots, n - 1\}$, so $W[j + p] = W[j]$ for all $j \in [a, a + L - p)$.
- *Case A ($1 \le p \le M$).* The interval $[a, a + L - p)$ contains $L - p \ge (n + M - 1) - M = n - 1$ consecutive integers, so it misses at most one residue mod $n$. Let $\delta = (ph) \bmod n \in \{1, \dots, n - 1\}$ (nonzero since $\gcd(h, n) = 1$). In $\mathbb{Z}/n$, $W[j] = 1 \iff \theta_j \in B = [n - h, n - 1]$ and $W[j + p] = 1 \iff \theta_j \in B - \delta$. Since $1 \le h \le n - 1$ and $\delta \not\equiv 0 \pmod n$, $B \neq B - \delta$ while $|B| = |B - \delta|$, so $B \triangle (B - \delta)$ contains at least one element of $B \setminus (B - \delta)$ and at least one of $(B - \delta) \setminus B$, hence at least $2$ residues. Because $j \mapsto \theta_j$ is a bijection on $\mathbb{Z}/n$, the mismatch set $\{j \bmod n : W[j + p] \neq W[j]\}$ has size $\ge 2$, so it must intersect $[a, a + L - p)$. Contradiction.
- *Case B ($M < p \le n - 1$).* Put $d = n - p$, so $1 \le d \le n - M - 1 < M$. Putting $y = j - d$ and using period $n = p + d$ of $W$, $W[y + d] = W[j] = W[j + p] = W[y + n] = W[y]$ for all $y \in [a - d, a + L - n)$. Therefore the factor $W[s, e)$ with $s = a - d$ and $e = a + L - n + d$ has period $d$. Its inner cut set $C = [s + d, e - d]$ contains
  $$(e - d) - (s + d) + 1 = (L - n + 2d) - 2d + 1 = L - n + 1 \ge M$$
  consecutive integers. By #158 T1, the consecutive cyclic gaps between the two critical residues $\{0, n - q\} \pmod n$ are $q$ and $n - q$, both $\le M$, so $C$ contains some critical residue $c \in \{0, n - q\} \pmod n$. Since $s \le c - d$ and $c + d \le e$, both $[c - d, c)$ and $[c, c + d)$ lie inside $[s, e)$, giving a central square $W[c - d, c) = W[c, c + d)$ of half-length $d < n$ at the critical cut $c$, contradicting $\rho(W, c) = n$.

Thus $p(v) = n$. By the Critical Factorisation Theorem ([critical-factorisation-theorem](critical-factorisation/critical-factorisation-theorem.md)), $\max_{1 \le i < L} \rho_{\text{free}}(v, i) = p(v) = n$, so some cut $i^*$ has $\rho_{\text{free}}(v, i^*) = n$. Because $v \subset W$, $\rho_{\text{free}}(v, i^*) \le \rho(W, a + i^*) \le n$, forcing $\rho(W, a + i^*) = n$, i.e. $a + i^* \in \{0, n - q\} \pmod n$. Lemma 0 then gives $\rho(x v y, |x| + i^*) \ge n$ for every $x, y$.

(2) When $q \ge n - q$, $M = q$. By $(+)$, $W[j + q] = W[j]$ for every $j \in [n - q + 1, 2n - q - 2]$ (avoiding both $-q$ and $-q - 1 \pmod n$), so $u_* = W[n - q + 1, 2n - 1)$ has length $n + q - 2 = n + M - 2$ and period $M$. Symmetrically, when $n - q \ge q$, $(-)$ gives period $n - q = M$ on $u_* = W[1, 2n - q - 1)$ of length $n + M - 2$. Every word of period $M$ has $\rho_{\text{free}}(u_*, i) \le M$ at every cut (extend periodically by $M$). ∎

### Theorem 2: exact $M$-margin interior separation and typed anchors (independently-proved; checked K2, K3, m2)

Let $W = w^{\mathbb{Z}}$ ($n \ge 3$, $M = \max(q, n - q)$) and let $v = W[a, a + L)$ be embedded at $s = |x|$ in an arbitrary text $T = x v y$.
1. **Exact protection at margin $M$:** Every cut $i \in [M, L - M]$ with $a + i \equiv 0$ or $n - q \pmod n$ satisfies $\rho_{\text{free}}(v, i) = n$, hence $\rho(T, s + i) \ge n$ in every context. Margin $M$ is sharp for every $(n, h)$ and both critical cuts: $\rho_{\text{free}}(W[c - (M - 1), c + (M - 1)), M - 1) \le M < n$ for both $c \in \{0, n - q\}$.
2. **Exact suppression at margin $M$:** Every cut $i \in [M, L - M]$ with $a + i \not\equiv 0, n - q \pmod n$ satisfies $\rho_{\text{int}}(v, i) \le M < n$, hence $\rho(T, s + i) \le M < n$ in every context.
3. **Bijective typed classification on $[M, L - M]$:** For every $i \in [M, L - M]$ and every surrounding text $T = x v y$,
   $$\rho(T, s + i) \ge n \iff a + i \equiv 0 \text{ or } n - q \pmod n,$$
   and, among the selected critical cuts only, adjacent-letter transition $T[s + i - 1, s + i + 1) = 10$ iff $a + i \equiv 0 \pmod n$ (lower Christoffel $0 z 1$) and $01$ iff $a + i \equiv n - q \pmod n$ (upper Christoffel $1 z 0$).
4. **Clean interior existence:** Whenever $L \ge 3M - 1$, $[M, L - M]$ contains at least one clean context-invariant critical anchor (with limiting density $2/n$, or $1/n$ per type). Whenever $L \ge 2M + n - 1$, $[M, L - M]$ contains anchors of both types $10$ and $01$.

*Proof.*
(1) Let $c \in \{0, n - q\}$ and consider the symmetric window $v_0 = W[c - M, c + M)$ of length $2M$ centred at cut $M$ (which lies inside $v$ whenever $i \in [M, L - M]$). We show $v_0$ has no free-boundary central repetition of half-length $p \in \{1, \dots, n - 1\}$ at cut $M$:
- *Case 1 ($1 \le p \le M$).* Both $[c - p, c)$ and $[c, c + p)$ lie wholly inside $[c - M, c + M)$, so a repetition of half-length $p$ would be a central square of $W$ at $c$, contradicting $\rho(W, c) = n$.
- *Case 2 ($M < p \le n - 1$).* Put $d = n - p \in [1, n - M - 1]$. The pairs $(c - p + k, c + k)$ with both endpoints in $[c - M, c + M)$ are exactly $k \in [p - M, M - 1]$ (nonempty since $2M \ge n > p$). By period $n = p + d$ of $W$, $W[c + k] = W[c - p + k] = W[c + d + k]$ for all $k \in [p - M, M - 1]$. Setting $x = c + k$, the factor $W[c + p - M, c + M + d)$ has period $d$. Its inner cuts at distance $\ge d$ from both ends form the interval
  $$[c + p - M + d, \; c + M] = [c + n - M, \; c + M].$$
  Let $c'$ be the other critical residue in $\{0, n - q\} \setminus \{c\}$. Since the two cyclic distances from $c$ to $c'$ are $n - M$ and $M$, one representative of $c' \pmod n$ equals either $c + n - M$ or $c + M$, hence lies in $[c + n - M, c + M]$. Thus both $[c' - d, c')$ and $[c', c' + d)$ lie inside $[c + p - M, c + M + d)$, giving a central $d$-square in $W$ at $c'$, contradicting $\rho(W, c') = n$.

Hence $\rho_{\text{free}}(v, i) \ge \rho_{\text{free}}(v_0, M) = n$ (and $\le \rho(W, c) = n$), so Lemma 0 gives $\rho(T, s + i) \ge n$.

*Sharpness at $M - 1$:* On $W[c - (M - 1), c + (M - 1))$ centred at $c$, testing a free-boundary repetition of half-length $p = M$ checks only $k \in [1, M - 2]$, i.e. $W[j] = W[j + M]$ for $j \in [c - M + 1, c - 2]$.
- If $M = q$, the only failures of $(+)$ are $j \equiv -q, -q - 1 \pmod n$. For $c = 0$, $j \in [-q + 1, -2]$ misses both (since $q \le n - 1$); for $c = -q$, $j \in [-2q + 1, -q - 2]$ also misses both (since $-2q + 1 > -q - n \iff q < n + 1$).
- If $M = n - q$, the only failures of $(-)$ are $j \equiv 0, -1 \pmod n$. For $c = 0$, $j \in [-(n - q) + 1, -2]$ misses both; for $c = n - q$, $j \in [1, n - q - 2]$ misses both.
Thus $\rho_{\text{free}}(W[c - (M - 1), c + (M - 1)), M - 1) \le M < n$ in all cases.

(2) By #158 T1, every non-critical residue $j \not\equiv 0, n - q \pmod n$ has a central square in $W$ of half-length $q$ or $n - q$, both $\le M$. For $i \in [M, L - M]$, that square lies wholly inside $v$, so $\rho_{\text{int}}(v, i) \le M < n$, and Lemma 0 gives $\rho(T, s + i) \le M$.

(3) Immediate from (1), (2), and #158 T2: $W[0..n) = 0 z 1$ gives $(W[-1], W[0]) = (1, 0)$, and $W[n - q .. 2n - q) = 1 z 0$ gives $(W[n - q - 1], W[n - q]) = (0, 1)$.

(4) The closed interval $[M, L - M]$ contains $L - 2M + 1$ consecutive cuts. On any $K$ consecutive cuts, each residue class appears either $\lfloor K/n\rfloor$ or $\lceil K/n\rceil$ times, accounting for finite endpoint rounding. Since consecutive critical cuts are at most $M$ apart, $L - 2M + 1 \ge M \iff L \ge 3M - 1$ guarantees at least one critical cut in $[M, L - M]$. Since every $n$ consecutive cuts contain both residues $0$ and $n - q \pmod n$, $L - 2M + 1 \ge n \iff L \ge 2M + n - 1$ guarantees both types. ∎

**Remark (general 2-critical protection).** The proof of Case 1 and Case 2 of Theorem 2(1) uses only that $W = r^{\mathbb{Z}}$ has exactly two critical residues $c_0, c_1 \pmod n$ with larger cyclic gap $M_{\text{gap}} = \max((c_1 - c_0) \bmod n, (c_0 - c_1) \bmod n)$. Therefore symmetric margin $M_{\text{gap}}$ protects both critical cuts for *every* 2-critical periodic word over any alphabet (confirmed on all 384 binary 2-critical classes for $4 \le n \le 14$ in K6). What is special to Christoffel words is that $M_{\text{gap}} = \max(q, n - q)$ is determined from $(n, h)$ alone, simultaneously bounds all non-critical local periods, and is sharp at $M - 1$.

---

## 3. Exact bridge to Sturmian standard-word runs (#159)

Let $c = \lim s_n$ be a characteristic Sturmian word with directive sequence $(d_1, d_2, \dots)$, $d_n \ge 1$, defined by $s_{-1} = 1$, $s_0 = 0$, $s_n = s_{n-1}^{d_n} s_{n-2}$ (identifying $a \leftrightarrow 0, b \leftrightarrow 1$ in [sturmian-copy-factorisations](../laws/sturmian-copy-factorisations.md), #159), with $p_n = |s_n|$ and $h_n = |s_n|_1$.

### Theorem 3: critical cuts of Sturmian prefix runs (independently-proved; checked K4, m3)

For every $n \ge 1$ with $p_n \ge 3$:
1. The standard word $s_n$ is a conjugate of the lower Christoffel word $w_{h_n, p_n}$, and the two critical residues of $s_n^{\mathbb{Z}}$ (the periodic extension of the level-$n$ prefix run $c[0, i_{n+1})$ of #159 Lemma A) are exactly
   $$p_n - 1 \pmod{p_n} \qquad \text{and} \qquad p_{n-1} - 1 \pmod{p_n},$$
   sitting one letter after the $B$-chain boundaries $p_n - 2$ and $p_{n-1} - 2$.
2. For odd $n$, $q_n = p_{n-1}$: cut $p_n - 1$ is upper Christoffel ($0|1$, starting $1 z_n 0$) and cut $p_{n-1} - 1$ is lower Christoffel ($1|0$, starting $0 z_n 1$). For even $n$, $p_n - q_n = p_{n-1}$: cut $p_n - 1$ is lower Christoffel ($1|0$, starting $0 z_n 1$) and cut $p_{n-1} - 1$ is upper Christoffel ($0|1$, starting $1 z_n 0$).
3. For the Fibonacci word $f$ ($d_n \equiv 1$, $p_n = F_{n+2}$, $M_n = \max(F_{n+1}, F_n) = F_{n+1}$), every prefix run $f[0, B(m + 2)) = f[0, F_{m+2} - 2)$ of period $F_m$ satisfies $F_{m+2} - 2 \ge 3 F_{m-1} - 1$ for all $m \ge 4$, and $F_{m+2} - 2 \ge 2 F_{m-1} + F_m - 1$ for all $m \ge 5$, so its clean interior always carries context-invariant period-$F_m$ critical anchors (and both types for $m \ge 5$).

*Proof.* Recall the standard-pair operators $\Gamma(x, y) = (x, xy)$ and $\Delta(x, y) = (yx, y)$ from #158 Section 2, starting from $(0, 1) = (s_0, s_{-1})$. By induction on $n \ge 1$:
- For odd $n$, applying $\Gamma^{d_n}$ to the standard pair $(s_{n-1}, s_{n-2})$ yields $(s_{n-1}, s_n)$, and the final $\Gamma$-step writes $s_n = x y$ for the standard pair $(x, y) = (s_{n-1}, s_{n-1}^{d_n - 1} s_{n-2})$. By #158's Lemma, $s_n = z_n 0 1$ with $z_n = z_{h_n, p_n}$. Rotating $s_n$ to start at cut $p_n - 1$ gives $1 z_n 0$, the upper Christoffel word of slope $h_n / p_n$, with transition $0|1$.
- For even $n$, applying $\Delta^{d_n}$ to $(s_{n-2}, s_{n-1})$ yields $(s_n, s_{n-1})$, and the final $\Delta$-step writes $s_n = y x = z_n 1 0$. Rotating $s_n$ to start at cut $p_n - 1$ gives $0 z_n 1$, the lower Christoffel word of slope $h_n / p_n$, with transition $1|0$.

By #159 F3, with $A_n = p_n - h_n$ and $B_n = h_n$, $p_n h_{n-1} - p_{n-1} h_n = A_n B_{n-1} - B_n A_{n-1} = (-1)^n$, so $p_{n-1} h_n \equiv (-1)^{n-1} \pmod{p_n}$ (with $1 \le p_{n-1} < p_n$ since $p_n \ge 3$).
- When $n$ is odd, $q_n = h_n^{-1} \bmod p_n = p_{n-1}$. Since cut $p_n - 1$ starts $1 z_n 0$ (which sits at $p_n - q_n$ after $0 z_n 1$ by #158 T2), the lower Christoffel cut $0 z_n 1$ sits at $(p_n - 1) + q_n \equiv p_{n-1} - 1 \pmod{p_n}$.
- When $n$ is even, $p_n - q_n = p_{n-1}$. Since cut $p_n - 1$ starts $0 z_n 1$, the upper Christoffel cut $1 z_n 0$ sits at $(p_n - 1) + (p_n - q_n) \equiv p_{n-1} - 1 \pmod{p_n}$.

For (3): $F_{m+2} - 2 = F_{m+1} + F_m - 2 = (2 F_{m-1} + F_{m-2}) + F_m - 2 = 2 F_{m-1} + F_m + (F_{m-2} - 2)$. For all $m \ge 4$, $F_{m-2} \ge F_2 = 1$, so $F_{m-2} - 2 \ge -1$, giving $F_{m+2} - 2 \ge 2 F_{m-1} + F_m - 1 > 3 F_{m-1} - 1$ (since $F_m = F_{m-1} + F_{m-2} > F_{m-1}$). Thus both clean-interior thresholds of Theorem 2(4) are already met for every $m \ge 4$. ∎

---

## 4. Exact constructions for misaligned copies (Theorem 4)

The constructions use **no grammar or phrase boundaries**. What they actually need is only local period data (Construction A) or maximal Christoffel-conjugate periodic intervals and their rotation parameters $(n, h, q, c_0)$ (Construction B).

**Input and discovery contract.** Construction A requires the text and a supplied
integer scale $n$; it does not infer the relevant period. It computes cuts rather
than assuming a critical cut or an earlier occurrence. Construction B requires
only the text, and explicitly enumerates and checks its periodic intervals,
roots and rotations to obtain $(n,h,q,c_0)$. Neither construction needs a parse,
an occurrence pair, a known core, or its endpoints as algorithm input. The core
and internal-break hypotheses are conditions for the completeness proof, not
inputs available to the search. The baseline global search pairs all eligible
anchors and returns maximal equal intervals; a query may restrict later cuts to
a supplied region. Many candidate pairs can remain, and no efficient index,
unique earlier occurrence, or subquadratic search bound is claimed.

Here a **maximal period-$n$ interval** is a factor with least period $n$ that
cannot be extended left or right by one letter while preserving period $n$.
Its required length is $n+M-1$, which may be less than $2n$. A conventional
*run* additionally requires length at least $2n$; a standard run enumerator
alone is therefore insufficient for Construction B at the advertised threshold.
The preserved `check.py` calls these intervals `maximal_christoffel_runs` but
implements the shorter threshold explicitly. The independent `review_check.py`
uses `intervals` and accepts no supplied copy coordinates.

### Construction A (scale-$n$ local-period anchor-and-extend)

- **Input:** Text $T[0, N)$, target period scale $n \ge 3$.
- **Index:** Scan cuts $t \in \{1, \dots, N - 1\}$; emit $(t, \tau)$ with $\tau = (T[t - 1], T[t])$ whenever $\rho(T, t) \ge n$ (tested up to half-length $n - 1$). Group emitted anchors by type $\tau \in \{(1, 0), (0, 1)\}$.
- **Query / locate:** For each anchor $(t_2, \tau)$ in the current region and each earlier anchor $(t_1, \tau)$ of the same type ($t_1 < t_2$), compute $L_- = \text{LCE}_{\leftarrow}(T, t_1, t_2)$ and $L_+ = \text{LCE}_{\rightarrow}(T, t_1, t_2)$, returning the exact copy $T[t_1 - L_-, t_1 + L_+) = T[t_2 - L_-, t_2 + L_+)$.

### Construction B (parameter-free maximal-periodic-interval Christoffel extractor)

- **Input:** Text $T[0, N)$.
- **Index:** Extract every maximal periodic interval $R = T[\ell, r)$ of least period $n \ge 3$ whose root $r_0 = R[0..n)$ is conjugate to a lower Christoffel word $w_{h, n}$ (checked from $h = |r_0|_1$, $\gcd(h, n) = 1$, $q = h^{-1} \bmod n$, and the rotation offset $c_0 \in [\ell, \ell + n)$ where the periodic extension of $R$ starts $0 z 1$) and whose length satisfies $r - \ell \ge n + M - 1$ ($M = \max(q, n - q)$). For each such interval, compute its critical cuts strictly inside $(\ell, r)$ directly from the rotation formula:
  $$C_{10}(R) = \{t \in (\ell, r) : t \equiv c_0 \pmod n\}, \qquad C_{01}(R) = \{t \in (\ell, r) : t \equiv c_0 + n - q \pmod n\}.$$
  Index each interval under signature $(n, h)$ by its **boundary-pinned** critical cuts: $\min C_\tau(R)$ and $\max C_\tau(R)$ for $\tau \in \{10, 01\}$ (at most $4$ cuts per interval, independent of its length).
- **Query / locate:** Pair intervals $R_1, R_2$ of identical signature $(n, h)$ on their corresponding pinned cuts ($\min C_\tau(R_1) \leftrightarrow \min C_\tau(R_2)$ and $\max C_\tau(R_1) \leftrightarrow \max C_\tau(R_2)$) and extend via $(\text{LCE}_{\leftarrow}, \text{LCE}_{\rightarrow})$.

### Theorem 4: soundness, completeness and run-boundary disambiguation (independently-proved; checked K3, K5)

Let $u = T[i_1, i_1 + L) = T[i_2, i_2 + L)$ ($i_1 < i_2$) be any repeated factor of $T$, regardless of how any grammar or phrase parse cuts $[i_1, i_1 + L)$ and $[i_2, i_2 + L)$. Suppose $u$ contains a Christoffel-periodic core $v = T[i_1 + \delta, i_1 + \delta + |v|) = W[a, a + |v|)$ of period $n \ge 3$ and length $|v| \ge n + M - 1$.
1. **Construction A completeness and sparsity:** By Theorem 1, $v$ contains a cut $i^* \in (0, |v|)$ with $\rho_{\text{free}}(v, i^*) = n$, so both $(i_1 + \delta + i^*, \tau)$ and $(i_2 + \delta + i^*, \tau)$ appear in $\mathcal{A}_n^{\text{type}}(T)$ with the same transition type $\tau \in \{10, 01\}$. Extending from this pair recovers a copy containing $[i_1, i_1 + L) = [i_2, i_2 + L)$ exactly. When $|v| \ge 3M - 1$, Theorem 2 guarantees zero non-critical anchors inside $[\delta + M, \delta + |v| - M]$, so its anchors are exactly the two critical residue classes. In an interval of $K$ consecutive eligible cuts, each type occurs between $\lfloor K/n\rfloor$ and $\lceil K/n\rceil$ times. Density $2/n$ ($1/n$ per type) is a limiting or full-period-block statement, not a bound for every finite interval.
2. **Construction B internal-boundary disambiguation (Corollary 4b):** Let $R_1 = T[\ell_1, r_1)$ and $R_2 = T[\ell_2, r_2)$ be the maximal period-$n$ periodic intervals in $T$ extending the core $v$ at $i_1 + \delta$ and $i_2 + \delta$. Both have signature $(n, h)$ and length $\ge |v| \ge n + M - 1$.
   - If the period-$n$ interval terminates on the left strictly inside $u$ (i.e. $i_1 < \ell_1$ and $i_2 < \ell_2$, so $\ell_2 - \ell_1 = i_2 - i_1$), then $\min C_\tau(R_2) - \min C_\tau(R_1) = i_2 - i_1$, fixing the displacement for this corresponding interval pair, with zero $\bmod n$ shift ambiguity (not a globally unique match)!
   - Symmetrically, if the interval terminates on the right strictly inside $u$ ($r_1 < i_1 + L$ and $r_2 < i_2 + L$), then $\max C_\tau(R_2) - \max C_\tau(R_1) = i_2 - i_1$, again fixing this corresponding pair's displacement!
   - If neither endpoint lies strictly inside $u$, then $u$ is wholly $n$-periodic. This guarantees only the internal equality $u[0,L-n)=u[n,L)$, not another full length-$L$ occurrence at distance $n$. The pinned-cut search remains sound, but no completeness for this particular occurrence pair is asserted without an internal endpoint. Same-type critical pairs have offset congruent to $i_2-i_1$ modulo $n$, which alone does not recover that displacement.

*Proof.* (1) follows directly from Theorems 1 and 2 and the fact that $T[i_1, i_1 + L) = T[i_2, i_2 + L)$ forces $L_- \ge \delta + i^*$ and $L_+ \ge L - (\delta + i^*)$. (2) Because $R_1$ and $R_2$ both contain $v$ of length $\ge n + M - 1$, Theorem 1 ensures both have least period $n$ and Christoffel signature $(n, h)$. Since $u$ agrees at $i_1$ and $i_2$, if $T[\ell_1 - 1] \neq T[\ell_1 - 1 + n]$ occurs inside $u$ (i.e. $\ell_1 > i_1$), the exact same left mismatch occurs at $\ell_2 = \ell_1 + (i_2 - i_1) > i_2$, so $\ell_2 - \ell_1 = i_2 - i_1$, and the congruence class of $C_\tau$ shifts identically, making $\min C_\tau(R_2) = \min C_\tau(R_1) + (i_2 - i_1)$. The right-endpoint case is symmetric. ∎

---

## 5. Small worked examples missed by whole-token matching (checked K5, m4)

### Example 1: 30-character binary word under LZ78 vs Christoffel $w_{2,5} = 00101$

Take $w_{2,5} = 00101$ ($n = 5, h = 2, q = 3, M = 3$, visibility threshold $n + M - 1 = 7$, clean interior threshold $3M - 1 = 8$). Form the 13-letter factor $u = 1100101001011$, whose interior $v = u[1, 12) = 10010100101$ is a maximal period-5 Christoffel run of length $11 \ge 8$ (left break at $u[0] = 1 \neq u[5] = 0$; right break at $u[12] = 1 \neq u[7] = 0$). Embed $u$ twice in the 30-letter binary text:
$$T = 0 \cdot 1100101001011 \cdot 00 \cdot 1100101001011 \cdot 0 = \texttt{011001010010110011001010010110},$$
where $T[0, 15) = T[15, 30)$ is an exact 15-letter copy containing $u$ at $i_1 = 1$ and $i_2 = 16$.

- **LZ78 dictionary factorisation** (`appcw` sec. 1.8.5):
  $$\texttt{0 | 1 | 10 | 01 | 010 | 0101 | 100 | 11 | 00 | 101 | 001 | 011 | 0}.$$
  - Occurrence 1 ($[1, 14)$) is covered by tokens `1, 10, 01, 010, 0101, 100` (interior relative cuts `{1, 3, 5, 8, 12}`).
  - Occurrence 2 ($[16, 29)$) is covered by tokens `11, 00, 101, 001, 011` (interior relative cuts `{2, 4, 7, 10}`).
  - **Zero shared tokens** (even counting 1-letter tokens) and **zero shared interior boundaries**. Matching whole LZ78 tokens (or any SLP built over these phrase boundaries) misses the copy completely.
- **Christoffel critical-cut localisation:**
  - Inside the core interior $[M, |v| - M] = [3, 8]$ of $v$ (positions $[5, 10]$ and $[20, 25]$ of $T$), Construction A at $n = 5$ selects **only** the three critical cuts per occurrence:
    $$\text{occ 1: } (5, 0|1), \; (8, 1|0), \; (10, 0|1); \qquad \text{occ 2: } (20, 0|1), \; (23, 1|0), \; (25, 0|1).$$
  - Pairing the unique interior `1|0` anchor $t_1 = 8$ with $t_2 = 23$ gives $(\text{LCE}_{\leftarrow}, \text{LCE}_{\rightarrow}) = (8, 7)$, recovering the **full 15-letter copy** $T[0, 15) = T[15, 30)$. Construction B detects the maximal period-5 runs $R_1 = T[2, 13)$ and $R_2 = T[17, 28)$ (signature $(5, 2)$, $c_0 \equiv 3$), pins their first/last critical cuts $(3, 18), (8, 23), (5, 20), (10, 25)$, and recovers the exact 15-letter copy 1-to-1.
  - Dropping transition typing (`m4`, pairing $(5, 0|1)$ with $(23, 1|0)$) yields wrong offset $18 \neq 15$ and $\text{LCE} = (0, 0)$.

### Example 2: Fibonacci shift misalignment (#159) — $f[0, 53)$ vs $T^2 f[0, 51)$

In the Fibonacci word $f = \texttt{0100101001001}\dots$, the factor `11` never occurs. Form the 106-letter binary text $T = f[0, 53) \cdot \texttt{11} \cdot f[2, 53)$, containing the 51-letter repeated factor $f[2, 53) = T[2, 53) = T[55, 106)$ (and maximal 52-letter copy $T[1, 53) = T[54, 106)$ including the preceding `1`).
- **Whole-phrase $s$-factorisation (#159 Observation 5 & Theorem 10):** Before synchronisation at $B(10) = 53$, $f[0, 53)$ cuts at `[0, 1), [1, 2), [2, 3), [3, 6), [6, 11), [11, 19), [19, 32), [32, 53)` while $T^2 f[0, 51) = f[2, 53)$ cuts (in $f$-coordinates) at `[2, 3), [3, 4), [4, 5), [5, 8), [8, 14), [14, 24), [24, 53)` — **zero aligned multi-letter phrases** and **zero shared interior boundaries $> 3$** (`{6, 11, 19, 32}` vs `{4, 5, 8, 14, 24}`).
- **Critical-cut localisation via Theorem 3:** By Theorem 3, the period-$8$ prefix run $f[0, 19)$ ($M = 5$) has critical cuts at $7 \pmod 8$ (`1|0`) and $4 \pmod 8$ (`0|1`), and the period-$13$ prefix run $f[0, 32)$ ($M = 8$) has critical cuts at $12 \pmod{13}$ (`0|1`) and $7 \pmod{13}$ (`1|0`). Inside $T$, Construction A at $n = 8$ matches $(7, 60)$ and $(12, 65)$, Construction A at $n = 13$ matches $(12, 65)$ and $(20, 73)$, and Construction B pairs the maximal Christoffel periodic intervals of periods $3, 5, 8, 13, 21$ — the 75 target-covering pairs reported by K5 recover the full 52-letter copy $T[1, 53) = T[54, 106)$ containing $f[2, 53)$.

---

## 6. What fails off the Christoffel family (Theorem 5; checked K6)

Each hypothesis of Theorems 1–4 is necessary; dropping any one produces an explicit failure mode:

1. **Below-threshold Christoffel cores ($|v| \le n + M - 2$):** Theorem 1(2) is exact. On $w_{2,5} = 00101$ ($n = 5, M = 3$), the length-6 factor $v = W[3, 9) = \texttt{010010}$ has period $3$; embedded twice in its period-3 extension $T = (\texttt{010})^6$, **0** cuts have $\rho(T, t) \ge 5$, so Constructions A and B both miss the copy completely.
2. **Non-Christoffel 2-critical binary roots break the rotation formula:** Although the Remark after Theorem 2 shows that symmetric margin $M_{\text{gap}}$ still protects both critical cuts on all 2-critical periodic words (0 failures across all 384 binary 2-critical Lyndon classes for $4 \le n \le 14$, of which 324 are non-Christoffel), the Christoffel rotation formula $(0, n - q)$ fails:
   - for $r = \texttt{0011}$ ($n = 4, h = 2$), $\gcd(h, n) = 2 \neq 1$ so $q = h^{-1} \bmod n$ does not exist;
   - even when $\gcd(h, n) = 1$, for $r = \texttt{0000111}$ ($n = 7, h = 3, q = 5$), the actual critical residues are $\{0, 4\}$ (gaps $4, 3$), whereas $n - q = 2$ lands on a non-critical cut with $\rho(W, 2) = 1$.
3. **Multi-critical binary roots ($\ge 3$ critical cuts) break unique typing, sparsity and $M_{\text{gap}}$-protection:**
   - *Unique typing (proved by pigeonhole):* Every critical cut must sit at a letter transition ($0|1$ or $1|0$, since $0|0$ and $1|1$ have $\rho = 1$). Over a binary alphabet there are only two transition types, so **every** periodic word with $\ge 3$ critical residues must assign the same transition type to at least two distinct critical residues mod $n$, creating spurious cross-residue matches within one period (confirmed on all 2 149 multi-critical binary Lyndon classes for $4 \le n \le 14$).
   - *$M_{\text{gap}}$-margin protection breakdown:* Already at $n = 6$, $r = \texttt{001011}$ has 3 critical residues $\{0, 2, 4\}$ with transitions $(10, 01, 01)$ and $M_{\text{gap}} = 2$, yet **every** critical cut requires symmetric protection margin $4 = 2 M_{\text{gap}}$ (`r_prots = [4, 4, 4]`). At $n = 8$, $r = \texttt{00001011}$ has $M_{\text{gap}} = 4$ and **asymmetric** protection margins `[4, 4, 6]`, while $r = \texttt{00101101}$ has 4 critical cuts $\{0, 2, 4, 6\}$ (density $1/2$, duplicating both `10` and `01`). Across all 2 149 multi-critical binary Lyndon classes for $4 \le n \le 14$, 2 125 (`98.9%`) violate $r_{\text{prot}} \le M_{\text{gap}}$.
4. **Larger alphabets (ternary standard episturmian and all-distinct roots) lose sparsification:** Over $|\Sigma| \ge 3$, the shortest ternary standard episturmian root $r = \texttt{0102}$ ($n = 4$, from #158 O5) has **all 4 cuts critical** ($\rho(W, i) = 4$ for $i = 0, 1, 2, 3$: density $1$). More generally, for every $k \ge 3$, the all-distinct root $r = 0\,1\cdots(k-1)$ has every cut critical ($\rho(W, i) = k$, since no letter repeats within distance $< k$).
5. **Aperiodic / square-free regions:** On any square-free word (witnessed by a length-200 Thue-Morse gap-coded ternary square-free word), no interior cut has a square of any half-length $r \ge 1$. Consequently the raw local-period threshold detector of Construction A, before restricting to binary transition types, at scale $n = 5$ marks **every** cut at distance at least $n$ from both text ends (`191/191`, density $1.0$, zero sparsification), whereas Construction B finds **0** periodic runs (complete blindness).

---

## Verification and limits

All checks were frozen in [LOG.md](../../research/factorisation-and-periodicity/christoffel-critical-copy-localisation/LOG.md) before running [check.py](../../research/factorisation-and-periodicity/christoffel-critical-copy-localisation/check.py) (`check.out`, `mutants.out`), using direct brute-force oracles from definitions:
- **K1:** 1 964 Christoffel classes ($3 \le n \le 80$), 0 failures (mutant `m1` at $L = n + M - 2$: 1 964 failures, every class).
- **K2:** 1 964 classes / 3 928 critical cuts ($3 \le n \le 80$) and clean interior existence ($3 \le n \le 40$), 0 failures (mutant `m2` at margin $M - 1$: 3 928 failures, every critical cut).
- **K3:** 10 248 adversarial flanking-context instances ($3 \le n \le 15$, $L = 3M - 1$), 0 failures.
- **K4:** 2 386 Sturmian standard words across $\{1..5\}^4$ plus Fibonacci $s_2 \dots s_{12}$ (up to $F_{14} = 377$) and Fibonacci prefix-run inequalities ($m = 4..30$), 0 failures (mutant `m3` with $+1$ shift: 2 394 failures).
- **K5:** Worked Examples 1 (len 30, LZ78) and 2 (len 106, Fibonacci shift $s$-factorisation), 0 failures (mutant `m4` dropping transition typing: caught).
- **K6:** Off-family failure witnesses (below-threshold $w_{2,5}$, all primitive binary Lyndon classes $4 \le n \le 14$, ternary `0102`, $k = 3..8$, len-200 square-free word), 0 failures.

**Not done / open:**
- The original claims were independently read on 2026-12-10; corrections and the precise review scope are recorded below.
- Exact characterisation of the non-Christoffel 2-critical binary classes (e.g. whether $\max_{i \text{ non-crit}} \rho(W, i) \le M_{\text{gap}}$ holds for all 2-critical binary periodic words, observed on all 494 classes up to $n = 15$ during pre-freeze exploration, remains unproved beyond the Christoffel family).
- Direct construction from the Fibonacci shift $A$-chain / $B$-chain copy boundaries of #159 Theorem 10 without Christoffel run extraction is left open for separate investigation.


## Independent review and corrected scope (2026-12-10)

Reviewed PR #171 at `8a9587ef7726f8276099454412baf44e3e74b257`, including
all written proofs and the used #158 rotation identities and standard-pair
lemma. Theorems 1–3 and the general two-critical protection argument check
out against those dependencies. The original suite was rerun unchanged with
`TOTAL_FAILURES=0` (`review-original-suite.out`). Those checks are computational
confirmation, not proofs of universal claims.

The review supplies the simultaneous-extension argument in Lemma 0 (the original
proof chose mismatches separately), replaces `max = infinity` over finite
contexts by a supremum, corrects the finite-window density bound, and makes
Construction B's interval convention and internal-endpoint completeness
hypothesis explicit. For instance `0010100` has least period 5 and length 7,
meeting $n+M-1$ for $(n,h,q,M)=(5,2,3,3)$, but is not a conventional run.
In `0010100#0010100` there is no full length-7 copy at distance 5 despite the
periodicity of each occurrence. The unconditional fallback formerly asserted
in Theorem 4(2) is withdrawn. Construction A still has its completeness guarantee
at the supplied scale without an internal break.

Independent `review_check.py` verifies simultaneous contexts on 3,076 word/cut
pairs, 262,560 finite per-type counts, and the examples just given. Its locators
receive only `T` (B) or `T, n` (A) and find the 15-letter copy at starts 0 and 15
in Example 1; the producer's `target_span` functions instead filter candidate
results to score a known test occurrence. In Example 1 the six eligible cuts
5 through 10 contain three anchors: $3/6 > 2/5$, disproving the former literal
finite-density bound but agreeing with the corrected floor/ceiling count.

The off-family enumerations retain computational standing at their stated bounds;
no classification beyond those bounds or new efficient-search claim is added.
The original log, findings and delta are preserved as historical evidence; this
section and the appended review receipt supersede their overbroad clauses.
