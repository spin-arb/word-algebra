```toml
id = "law.critical-cut-anchoring-rigidity"
kind = "law"
notation = "W = r^Z the bi-infinite periodic extension of a primitive word r of length n; rho(W, i) and rho(T, i) the central local period at cut i (letters outside finite T free); Crit(W) = {i mod n : rho(W, i) = n}, c(W) = |Crit(W)|; w_{h,n} = 0 z 1 the lower Christoffel word of length n >= 3 with h = |w|_1, gcd(h, n) = 1, q = h^-1 mod n in [1, n-1], and overline{w_{h,n}} its 0<->1 complement; L_{n,q}(i) = (T[i-q] != T[i]) & (T[i-1] != T[i+n-q-1]) and U_{n,q}(i) = (T[i-(n-q)] != T[i]) & (T[i-1] != T[i+q-1]); mu_x(x) = x, mu_x(y) = xy (y != x) and sigma_delta(z) = mu_{x_1} o ... o mu_{x_m}(z) as in episturmian-bwt-run-count; L(u) the set of cuts preceding least conjugates of u^Z across all |alph(u)|! alphabet orders; t the Thue-Morse word and T^k its k-th shift"
standing = "independently-proved (Theorem 1, Corollary 1a, Proposition 1b, Theorem 2a, Theorem 2b, Lemma 3a, Theorem 3b, Corollary 3c, Proposition 3d, and the zero-forced-phrase / square-free parts of Theorem 4, using #149 Lemma L, #158 T1/(+)/(-), copy-and-factor-complexity T5, and overlap-freeness of the Thue-Morse word as recorded dependencies; written proofs below, no second reader); computational-evidence (frozen verification suite K1-K7 in check.py/check.out and diag.py/diag.out: 4 717 binary necklaces for K1, 4 384 Christoffel and 2 473 non-Christoffel classes for K2, 8 797 binary necklaces for K3, 2 802 standard episturmian words for K4, Thue-Morse shift non-synchronisation on 1 <= k <= 50 to length 3 000 in K5, and misaligned grammar-token witnesses W1-W4b in K6; 0 failures after diagnosing two frozen-script defects kept in check.out)"
statement = "(1) One-arc and two-arc rigidity (converse of #158 T1): a binary word W of least period n >= 3 has a q-square at every cut i in {1, ..., n-q-1} (for some 1 <= q <= n-2) iff gcd(q, n) = 1 and W is w_{h,n}^Z or overline{w_{h,n}}^Z (h = q^-1 mod n); hence the full (q, n-q)-square cover holds up to shift iff W is a shift of a Christoffel periodic word or its complement. (2) 4-letter rotation probes: on w_{h,n}^Z (n >= 3), L_{n,q} and U_{n,q} each inspect a length-n window, isolate {0} and {n-q}, and guarantee an in-bounds parse-independent anchor in every factor of length L >= n + max(q, n-q) - 1 (sharp); unlike the full square cover, these probes are NOT rigid off Christoffel (0011 has q undefined; 00011 misses cut 0 and multi-hits [2, 3, 4]; 000000101 is a 2-cut word with complete blackout L = U = empty; 00001011 uniquely hijacks non-critical cuts 2 and 7 of local period 1). (3) Binary critical-residue ceiling and phase-collision barrier: every binary periodic word W of least period n >= 4 has c(W) <= floor(n/2) (resolving #158's open extremal question; attained at n = 4, 6, 8, 11, 12, 15, 16 including 8 at n = 16, missed by 1 at n = 10, 14), and every critical cut is a 0|1 or 1|0 transition, so c(W) >= 3 (minimal n = 6, 001011) forces same-type phase collisions under 1-bit transition-typed anchoring. (4) Proof of #158 O5 and 100%-critical families: every mu_x is strictly lexicographically order-preserving on A^N for every total order and preserves primitivity; hence every standard episturmian word w = sigma_delta(z) over k letters has |L(w)| = 2^(k-1) and c(w^Z) >= 2^(k-1) (> k for all k >= 3). Zimin-type episturmian words w_k (length 2^(k-1)) and isolated-letter square-free gap roots u.c (all lengths n >= 4 over 4 letters via Thue-Morse's 1-gap word) have 100% critical-cut density. (5) Off-periodic and off-Fibonacci obstructions: the ternary 1-gap word of Thue-Morse is square-free (0 runs of exponent >= 2, 0 forced phrases); every Thue-Morse shift T^k t has 0 forced s-phrases, and computationally (1 <= k <= 50, len 3 000) T^k t locks onto {2^m, 3*2^(m-1)} disjoint from t's {5*2^m, 13*2^(m-1)}, failing #159's shift-synchronisation."
hypotheses = ["Theorem 1 & Corollary 1a: binary alphabet {0, 1}, least period n >= 3", "Proposition 1b: n >= 3 for uniqueness of L_{n,q} and U_{n,q} (at n = 2 both cuts of 01 are critical)", "Theorem 2a: binary alphabet, least period n >= 4 (at n = 3, 001 has 2 > floor(3/2) critical cuts); Theorem 2b: binary, n >= 2", "Theorem 3: finite alphabet A of size k >= 1; c(w^Z) >= 2^(k-1) uses #149 Lemma L for k >= 2", "Theorem 4: square-freeness of the 1-gap word and zero forced phrases of T^k t assume overlap-freeness of the Thue-Morse word; permanent s-boundary disjointness of T^k t from t is computational evidence only (1 <= k <= 50, length 3 000)"]
sources = [
  "Internal synthesis & laws: library/derivations/2026-12-08-explore--synthesis-98ca0d.md (#158: T1, T2, C4, O5 and open extremal question)",
  "Internal laws: library/laws/binary-interior-tight-critical-gaps.md (#149: Lemma L, Lemma T); library/laws/sturmian-copy-factorisations.md (#159: Theorems 8 and 10); library/laws/copy-and-factor-complexity.md (Theorem T5); library/laws/episturmian-bwt-run-count.md (sigma_delta and mu_x convention)",
  "Overlap-freeness of the Thue-Morse word: classical result (recorded in Lothaire I, cow ch. 2, as referenced across library records; not re-proved here)",
  "Investigation evidence: research/factorisation-and-periodicity/critical-cut-anchoring-rigidity/ (LOG.md, check.py, check.out, diag.py, diag.out, findings.tsv)"
]
dependencies = ["library/derivations/2026-12-08-explore--synthesis-98ca0d.md", "library/laws/binary-interior-tight-critical-gaps.md", "library/laws/sturmian-copy-factorisations.md", "library/laws/copy-and-factor-complexity.md", "library/laws/episturmian-bwt-run-count.md"]
evidence = ["research/factorisation-and-periodicity/critical-cut-anchoring-rigidity/LOG.md", "research/factorisation-and-periodicity/critical-cut-anchoring-rigidity/check.py", "research/factorisation-and-periodicity/critical-cut-anchoring-rigidity/check.out", "research/factorisation-and-periodicity/critical-cut-anchoring-rigidity/diag.py", "research/factorisation-and-periodicity/critical-cut-anchoring-rigidity/diag.out", "research/factorisation-and-periodicity/critical-cut-anchoring-rigidity/findings.tsv"]
```

# Rigidity and off-family obstructions for critical-cut and shift-boundary copy anchoring

When a long factor $v$ occurs twice in a text $T$ at $T[s, s+L) = T[t, t+L)$ under **different** phrase or grammar-token boundaries, matching whole grammar tokens misses the copy. Two recent results in this library offer parse-independent structural anchors on structured families:

- **[#158 (Christoffel two critical cuts)](../derivations/2026-12-08-explore--synthesis-98ca0d.md):** every Christoffel periodic word $W = w_{h,n}^{\mathbb{Z}}$ ($q = h^{-1} \bmod n$) has exactly two critical residues, $0$ (`1|0`, before $0z1$) and $n - q$ (`0|1`, before $1z0$), with every other cut centred at a square of half-length $q$ or $n - q$.
- **[#159 (Fibonacci shift exact copy boundaries)](sturmian-copy-factorisations.md):** every shift $T^k f$ ($k \ge 2$) of the Fibonacci word synchronises its s-factorisation with $f$'s exact boundary chain $B(m) = F_m - 2$ at $B(M + 1)$ after a deterministic forced phrase $[A(M), B(M + 1))$.

This record establishes **how tightly those mechanisms are bound to their families** and classifies the exact obstructions that appear off them:

1. **Exact converse of #158 T1 (Theorem 1):** the $(q, n-q)$-square cover—in fact even a single open arc of $q$-squares—uniquely characterises Christoffel periodic words (up to shift and $0 \leftrightarrow 1$).
2. **4-letter rotation probes vs non-rigidity (Proposition 1b):** on Christoffel words, two 4-letter predicates reading a length-$n$ window isolate the two critical cuts and guarantee an aligned anchor in every copy of length $L \ge n + \max(q, n-q) - 1$ (sharp). Off Christoffel, however, the 4-letter probes are **not** rigid: they can be undefined (`0011`), miss critical cuts while multi-hitting (`00011`), black out completely on a 2-cut word (`000000101`), or fire uniquely on non-critical cuts of local period 1 (`00001011`).
3. **Binary critical-residue ceiling and phase collisions (Theorem 2):** every binary periodic word of least period $n \ge 4$ has at most $\lfloor n/2 \rfloor$ critical residues (answering #158's open extremal question), and every critical cut is a `0|1` or `1|0` transition; hence any binary root with $\ge 3$ critical cuts (minimal $n = 6$, `001011`) forces same-type phase collisions under 1-bit transition-typed anchoring.
4. **Proof of #158 O5 and 100%-critical density off binary (Theorem 3):** every standard episturmian word over $k$ letters has **exactly** $2^{k-1}$ order-minimal cuts across all $k!$ alphabet orders and therefore **at least** $2^{k-1}$ critical residues (proving #158 O5 for all $k \ge 3$). Both Zimin-type episturmian words and isolated-letter square-free gap roots attain 100% critical-cut density (zero anchor sparsification).
5. **Off-periodic and off-Fibonacci obstructions (Theorem 4):** square-free ternary words have zero runs of exponent $\ge 2$ and zero forced phrases; Thue-Morse shifts have zero forced s-phrases and computationally fail #159's synchronisation to the unshifted word.

---

## 1. Exact converse of #158 T1: one-arc and two-arc rigidity (independently-proved)

**Theorem 1 (One-arc rigidity).** *Let $W = r^{\mathbb{Z}}$ be a bi-infinite binary word of least period $n \ge 3$, and let $1 \le q \le n - 2$. Every cut $i \in \{1, \dots, n - q - 1\}$ is the centre of a $q$-square ($W[i - q..i) = W[i..i + q)$) **if and only if** $\gcd(q, n) = 1$ and $W$ is $w_{h,n}^{\mathbb{Z}}$ or $\overline{w_{h,n}}^{\mathbb{Z}}$, where $h = q^{-1} \bmod n \in [1, n - 1]$.*

*Proof.*
($\Leftarrow$) This is #158 Theorem T1 (and its invariance under exchanging $0 \leftrightarrow 1$).

($\Rightarrow$) A $q$-square at cut $i$ means $W[j + q] = W[j]$ for all $j \in [i - q, i - 1]$. Because $1 \le q \le n - 2$, the index set $\{1, \dots, n - q - 1\}$ is non-empty, and the union $\bigcup_{i=1}^{n-q-1} [i - q, i - 1]$ is the integer interval $[1 - q, n - q - 2]$ of length $(n - q - 2) - (1 - q) + 1 = n - 2$. Modulo $n$, it contains every residue of $\mathbb{Z}/n\mathbb{Z}$ except $-q$ and $-q - 1$. Thus $W[j + q] \neq W[j]$ can occur only at $j \equiv -q$ and $j \equiv -q - 1 \pmod n$.

Let $d = \gcd(q, n)$. Under $j \mapsto j + q \pmod n$, $\mathbb{Z}/n\mathbb{Z}$ partitions into $d$ directed cycles (the cosets of $\langle q \rangle$). On any binary cycle, the number of indices $j$ with $W[j + q] \neq W[j]$ is **even**, because each transition $0 \to 1$ must be matched by a transition $1 \to 0$. If $d \ge 2$, then $-q \equiv 0 \pmod d$ and $-q - 1 \equiv -1 \pmod d$ lie in distinct cosets, so every coset contains at most one of $\{-q, -q - 1\}$ and therefore **zero** transitions. Hence $W[j + q] = W[j]$ for all $j \in \mathbb{Z}$, making both $q$ and $n$ periods of the bi-infinite word $W$; therefore $d = \gcd(q, n) < n$ is a period of $W$, contradicting least period $n$.

Hence $d = 1$. Put $h = q^{-1} \bmod n \in [1, n - 1]$ and define $g(t) = W[tq]$ on $\mathbb{Z}/n\mathbb{Z}$. Then $g(t + 1) \neq g(t)$ can occur only when $tq \equiv -q$ ($t \equiv -1$) or $tq \equiv -q - 1$ ($t \equiv -1 - h \equiv n - h - 1$). Because $W$ has least period $n \ge 3$, $g$ is non-constant, so both transitions occur (and $-1 \not\equiv n - h - 1 \pmod n$ since $1 \le h \le n - 1$). Thus $g$ is constant on $[0, n - h - 1]$ and takes the opposite value on $[n - h, n - 1]$. Since $W[j] = g(jh \bmod n) = g(\theta_j)$, $W = w_{h,n}^{\mathbb{Z}}$ if $g(0) = 0$ and $W = \overline{w_{h,n}}^{\mathbb{Z}}$ if $g(0) = 1$. ∎

**Corollary 1a (Two-arc rigidity).** *A binary word $W$ of least period $n \ge 3$ admits a shift $c \in \mathbb{Z}/n\mathbb{Z}$ and $q \in \{1, \dots, n - 1\}$ such that every cut in $(c, c + n - q)$ is centred at a $q$-square and every cut in $(c + n - q, c + n)$ is centred at an $(n - q)$-square **if and only if** $W$ is a shift of a Christoffel periodic word or its binary complement.*

*Proof.* Shift the origin to $c$. If $1 \le q \le n - 2$, Theorem 1 applies directly to the first arc. If $q = n - 1$, the second arc $(1, n)$ gives $1$-squares at cuts $2, \dots, n - 1$, forcing $W[1] = W[2] = \dots = W[n - 1] \neq W[0]$, which is a shift of $(0^{n-1}1)^{\mathbb{Z}} = w_{1,n}^{\mathbb{Z}}$ or $(1^{n-1}0)^{\mathbb{Z}} = \overline{w_{1,n}}^{\mathbb{Z}}$. ∎

---

## 2. 4-letter rotation probes: sharp length threshold and off-Christoffel non-rigidity (independently-proved)

Given rotation data $(n, q)$ for a Christoffel periodic word $W = w_{h,n}^{\mathbb{Z}}$ ($n \ge 3$, $q = h^{-1} \bmod n$), define the two **4-letter rotation probes** at cut $i$:

$$L_{n,q}(i) \iff \big(W[i - q] \neq W[i]\big) \;\land\; \big(W[i - 1] \neq W[i + n - q - 1]\big),$$

$$U_{n,q}(i) \iff \big(W[i - (n - q)] \neq W[i]\big) \;\land\; \big(W[i - 1] \neq W[i + q - 1]\big).$$

**Proposition 1b (4-letter probe isolation, sharp copy length, and off-Christoffel failure).**
1. *Exact isolation on Christoffel words:* On $W = w_{h,n}^{\mathbb{Z}}$ ($n \ge 3$), $L_{n,q}(i)$ reads only the length-$n$ window $[i - q, i + n - q)$ and holds **iff** $i \equiv 0 \pmod n$ (the lower critical cut); $U_{n,q}(i)$ reads only the length-$n$ window $[i - (n - q), i + q)$ and holds **iff** $i \equiv n - q \pmod n$ (the upper critical cut).
2. *Sharp anchoring threshold:* Every factor $v = W[a, a + L)$ of length $L \ge L_{\min}(n, q) := n + \max(q, n - q) - 1$ contains at least one cut $i$ at which $L_{n,q}$ or $U_{n,q}$ fires with its length-$n$ probe window completely inside $[a, a + L)$ (hence identically in any two occurrences of $v$ regardless of surrounding text or phrase boundaries). For every coprime $(h, n)$ with $n \ge 3$, $L_{\min}(n, q) - 1$ fails for some phase $a \in \mathbb{Z}/n\mathbb{Z}$.
3. *Non-rigidity off Christoffel:* Unlike the full $(q, n-q)$-square cover (Theorem 1), the 4-letter probes fail off Christoffel in four distinct ways, all realised on small binary roots:
   - *Undefined $q$:* `0011` ($n = 4, h = 2, \gcd(h, n) = 2$).
   - *Missed critical cut + multi-hit:* `00011` ($n = 5, h = 2, q = 3$, $\mathrm{Crit} = \{0, 3\}$) has $L_{5,3} = \{2, 3, 4\}$ (misses critical cut $0$ and hits non-critical cuts $2, 4$ and upper cut $3$) and $U_{5,3} = \{0, 1, 4\}$.
   - *Complete blackout on a 2-cut word:* `000000101` ($n = 9, h = 2, q = 5$, $\mathrm{Crit} = \{0, 6\}$) has $L_{9,5} = \emptyset$ and $U_{9,5} = \emptyset$ (zero anchors found across the entire periodic word, whereas uninformed $\rho \ge 9$ locates both critical cuts).
   - *Non-critical hijack:* `00001011` ($n = 8, h = 3, q = 3$, $\mathrm{Crit} = \{0, 4, 6\}$) has $L_{8,3} = \{2\}$ and $U_{8,3} = \{7\}$—each fires at a **unique** residue mod $8$, yet cuts $2$ (`0|0`) and $7$ (`1|1`) both have local period $\rho = 1$ and are **not critical**. (Separately, `0000101` at $n = 7, h = 2, q = 4$ is non-Christoffel yet has $L_{7,4} = \{4\}, U_{7,4} = \{0\}$, coincidental unique hits on $\mathrm{Crit} = \{0, 4\}$.)

*Proof.*
(1) By #158's identity $(+)$, $W[j + q] \neq W[j]$ iff $j \equiv -q$ or $-q - 1 \pmod n$, so $W[i - q] \neq W[i]$ iff $i \in \{0, -1\} \pmod n$. By #158's $(-)$, $W[j + n - q] \neq W[j]$ iff $j \equiv 0$ or $-1 \pmod n$, so $W[i - 1] \neq W[i + n - q - 1]$ iff $i \in \{0, 1\} \pmod n$. For $n \ge 3$, $\{0, -1\} \cap \{0, 1\} = \{0\} \pmod n$. Because $1 \le q \le n - 1$, the four indices satisfy $i - q \le i - 1 < i \le i + n - q - 1$, spanning $[i - q, i + n - q)$ of length $n$. The proof for $U_{n,q}$ is symmetric: $\{n - q, n - q - 1\} \cap \{n - q, n - q + 1\} = \{n - q\} \pmod n$ on $[i - (n - q), i + q)$.

(2) Write $M = L - n \ge 0$. An in-bounds $L_{n,q}$ hit inside $W[a, a + L)$ exists iff there is $k \in \mathbb{Z}$ with $a + q \le kn \le a + M + q$, i.e., $a \bmod n$ lies in the closed cyclic arc $I_L = [n - q - M, \, n - q]$ of $M + 1$ residues. An in-bounds $U_{n,q}$ hit exists iff there is $k \in \mathbb{Z}$ with $a + n - q \le kn + n - q \le a + M + n - q$, i.e., $a \bmod n \in I_U = [-M, \, 0]$. The forward gap from $0$ to $n - q - M$ is empty iff $n - q - M \le 1$, i.e., $M \ge n - q - 1$; the forward gap from $n - q$ to $n - M$ is empty iff $n - M \le n - q + 1$, i.e., $M \ge q - 1$. Hence $I_U \cup I_L = \mathbb{Z}/n\mathbb{Z}$ iff $M \ge \max(q, n - q) - 1$, i.e., $L \ge n + \max(q, n - q) - 1$. At $M = \max(q, n - q) - 2$: if $q \ge n - q$, then $a = n - q + 1$ lies strictly in $(n - q, n - M)$ and misses $I_L$ (since $|I_L| = q - 1 < n$ cannot wrap around to $n - q + 1$); if $n - q > q$, then $a = 1$ misses both arcs symmetrically.

(3) Direct evaluation on each listed word (verified in `check.out` K2 and `diag.out` Diag K2). For `000000101` ($n = 9, q = 5$), the ones sit at $\{6, 8\}$, so $W[i - 5] \neq W[i]$ holds on $\{2, 4, 6, 8\}$ while $W[i - 1] \neq W[i + 3]$ holds on $\{0, 3, 5, 7\}$, whose intersection is empty; symmetrically $U_{9,5}$ intersects $\{1, 3, 6, 8\}$ with $\{0, 2, 4, 7\}$, also empty. ∎

**Consequence for anchoring:** A constant-time 4-letter rotation-probe detector **cannot** serve as a self-certifying critical-cut locator off the Christoffel family; verifying uniqueness of $L_{n,q}$ and $U_{n,q}$ does not rule out non-critical hijacks (`00001011`). By Theorem 1, certifying the $(q, n-q)$-square cover (or computing $\rho$ directly) is necessary.

*Comparison with uninformed local-period anchoring:* Without knowing $q$, testing $\rho(T, i) \ge n$ inside a factor $v$ of $W$ requires $[i - (n - 1), i + (n - 1)) \subseteq [s, s + L)$ so context outside $v$ cannot create a spurious square of half-length $< n$, giving $L - 2n + 3$ safe interior cuts. By #158 C4, critical cuts are separated by gaps of $q$ and $n - q$, so guaranteeing one safe critical cut needs $L - 2n + 3 \ge \max(q, n - q)$, i.e., $L \ge 2n + \max(q, n - q) - 3$—strictly $n - 2$ letters longer than the rotation-informed bound $L_{\min}(n, q) = n + \max(q, n - q) - 1$.

---

## 3. Binary critical-residue ceiling and phase-collision barrier (independently-proved)

#158 left open the extremal number of critical residues of a binary periodic class of length $n$ (noting $8$ at $n = 16$). The next theorem establishes the sharp ceiling $\lfloor n/2 \rfloor$ for all $n \ge 4$ and proves the phase-collision barrier as soon as $c(W) \ge 3$.

**Theorem 2a (Binary critical-residue ceiling).** *Every bi-infinite binary word $W = r^{\mathbb{Z}}$ of least period $n \ge 4$ satisfies*
$$c(W) \le \left\lfloor \frac{n}{2} \right\rfloor.$$

*Proof.* Let $C = \mathrm{Crit}(W) \subseteq \mathbb{Z}/n\mathbb{Z}$.
1. *Every $i \in C$ is a transition:* if $W[i - 1] = W[i]$, then cut $i$ carries a $1$-square, so $\rho(W, i) = 1 < n$ and $i \notin C$.
2. *Structure of critical pairs:* suppose both $i \in C$ and $i + 1 \in C$. Exchanging $0 \leftrightarrow 1$ if needed, take $W[i] = 0$. Step 1 at $i$ and $i + 1$ forces $W[i - 1] = 1$ and $W[i + 1] = 1$. Since $n \ge 4 > 2$, neither $i$ nor $i + 1$ has a $2$-square: at $i$, $W[i - 2]1 \neq 01$ forces $W[i - 2] = 1$; at $i + 1$, $10 \neq 1W[i + 2]$ forces $W[i + 2] = 1$. Hence $W[i - 2..i + 2] = 11011$.
3. *Forbidden radius-2 neighbourhood of a critical pair:* whenever $(i, i + 1)$ is a critical pair (with $W[i - 2..i + 2] = 11011$), **all four** cuts $i - 2, i - 1, i + 2, i + 3$ lie outside $C$. Indeed, cuts $i - 1$ (`1|1`) and $i + 2$ (`1|1`) carry $1$-squares. If $i - 2 \in C$, Step 1 forces $W[i - 3] = 0$, creating the $3$-square $W[i - 3..i) = 011 = W[i..i + 3)$ centred at cut $i$, contradicting $i \in C$ since $n \ge 4 > 3$. Symmetrically, if $i + 3 \in C$, Step 1 forces $W[i + 3] = 0$, creating the $3$-square $W[i - 2..i + 1) = 110 = W[i + 1..i + 4)$ centred at cut $i + 1$, contradicting $i + 1 \in C$.
4. *Injective matching into $(\mathbb{Z}/n\mathbb{Z}) \setminus C$:* by Step 3, no three consecutive cuts belong to $C$, so every element of $C$ is uniquely either an isolated critical cut $j$ ($j - 1, j + 1 \notin C$) or part of a unique critical pair $(i, i + 1)$. Define $f : C \to (\mathbb{Z}/n\mathbb{Z}) \setminus C$ by
   - $f(j) = j + 1 \pmod n$ for isolated $j \in C$, and
   - $f(i) = i + 2 \pmod n$, $f(i + 1) = i + 3 \pmod n$ for a critical pair $(i, i + 1)$.

   By Step 3, $f(C) \subseteq (\mathbb{Z}/n\mathbb{Z}) \setminus C$. To see $f$ is injective, suppose $f(x) = f(y) \pmod n$ with $x \neq y$. Two isolated cuts cannot collide ($x + 1 \equiv y + 1 \implies x = y$). An isolated $x$ cannot collide with a pair $(i, i + 1)$, since $x + 1 \in \{i + 2, i + 3\}$ forces $x \in \{i + 1, i + 2\}$, neither of which is isolated ($i + 1$ belongs to the pair; $i + 2 \notin C$). Within one pair, $i + 2 \not\equiv i + 3 \pmod n$ since $n \ge 4$. Between two distinct pairs $(i, i + 1)$ and $(i', i' + 1)$, $\{i + 2, i + 3\} \cap \{i' + 2, i' + 3\} \neq \emptyset$ forces $i' \in \{i - 1, i + 1\} \pmod n$, placing either $i - 1 \in C$ or $i + 2 = i' + 1 \in C$, contradicting Step 3.

Therefore $|C| \le n - |C|$, giving $c(W) = |C| \le \lfloor n/2 \rfloor$. ∎

*(At $n = 3$, `001` has $c(W) = 2 > \lfloor 3/2 \rfloor = 1$ because the $3$-square obstruction in Step 3 requires $n > 3$.)* In K3 ($3 \le n \le 16$, 8,797 primitive binary classes), $\lfloor n/2 \rfloor$ is attained at $n = 4, 6, 8, 11, 12, 15, 16$ (including #158's unique $n = 16$ maximiser `0010110011010011` with $c = 8$), and falls 1 short at $n = 10$ ($\max c = 4$) and $n = 14$ ($\max c = 6$).

**Theorem 2b (Pigeonhole phase-collision barrier).** *In any bi-infinite binary word $W$ of least period $n \ge 2$, every critical cut is a `0|1` or `1|0` transition. Hence whenever $c(W) \ge 3$, at least two distinct critical residues mod $n$ share the same transition type, so 1-bit transition-typed critical-cut anchoring emits spurious phase-shifted alignments.*

*Proof.* Every cut `0|0` or `1|1` has local period $1 < n$ and is non-critical. Partitioning the $\ge 3$ critical residues by their two possible transition labels `0|1` and `1|0` forces a collision by the pigeonhole principle. ∎

The minimal period with $c(W) \ge 3$ is $n = 6$: `001011` (and its reversal `001101`), with $\mathrm{Crit} = \{0, 2, 4\}$ (`1|0`, `0|1`, `0|1`). The minimal period with collisions in **both** transition types is $n = 8$: `00101101`, with $\mathrm{Crit} = \{0, 2, 4, 6\}$ (`1|0`, `0|1`, `0|1`, `1|0`). By $n = 16$, $3\,925$ of the $4\,080$ primitive binary classes ($96.2\%$) have $c(W) \ge 3$.

---

## 4. Proof of #158 O5: exponential lower bound $2^{k-1}$ on standard episturmian words and 100%-critical families (independently-proved)

#158 left O5 (that no standard episturmian root over $k \ge 3$ letters attains #149 Lemma L's bound of $k$ critical residues) as an unproved observation. We prove a much stronger exponential lower bound: every standard episturmian root over $k$ letters has at least $2^{k-1}$ critical residues, arising already from its **exact** count of $2^{k-1}$ least-conjugate cuts across all $k!$ alphabet orders.

**Lemma 3a (Order-preservation and primitivity of $\mu_x$).** *For any finite alphabet $A$ and any letter $x \in A$, let $\mu_x(x) = x$ and $\mu_x(y) = xy$ for $y \in A \setminus \{x\}$.*
1. *For **every** total order $<$ on $A$, $\mu_x : A^{\mathbb{N}} \to A^{\mathbb{N}}$ is strictly lexicographically order-preserving: $U < V \iff \mu_x(U) < \mu_x(V)$.*
2. *If $u \in A^+$ is primitive, then $\mu_x(u)$ is primitive.*

*Proof.*
(1) Let $U, V \in A^{\mathbb{N}}$ be distinct and let $j \ge 0$ be their first differing index, with $a = U[j] \neq V[j] = b$. Then $\mu_x(U)$ and $\mu_x(V)$ share the prefix $\mu_x(U[0..j))$, followed by $\mu_x(a)\mu_x(U[j+1..))$ vs $\mu_x(b)\mu_x(V[j+1..))$.
- If $a \neq x$ and $b \neq x$, these begin with $xa$ and $xb$, first differing at $a$ vs $b$.
- If $a = x$ and $b \neq x$, every image $\mu_x(c)$ begins with $x$, so $\mu_x(x)\mu_x(U[j+1..))$ begins with $xx$, while $\mu_x(b)\dots$ begins with $xb$; they first differ at $x$ vs $b$, which is $a$ vs $b$.
- The case $a \neq x, b = x$ is symmetric.

Hence $\mu_x(U) < \mu_x(V)$ iff $a < b$ iff $U < V$.

(2) If $u = x$, then $\mu_x(u) = x$ is primitive. Otherwise $u$ contains some letter $\neq x$. In $w^{\mathbb{Z}} = \mu_x(u)^{\mathbb{Z}}$, every letter $c \neq x$ is immediately preceded by $x$, and the codeword boundaries of $\mu_x(u)^{\mathbb{Z}}$ are locally determined by 1-letter lookahead: an $x$ followed by $c \neq x$ starts codeword $xc = \mu_x(c)$, while an $x$ followed by $x$ is codeword $x = \mu_x(x)$. Suppose $w = v^m$ with $m \ge 2$ and $d = |v| = |w|/m$. Because $w$ contains a letter $\neq x$, shifting $w^{\mathbb{Z}}$ by $d$ maps every codeword end (hence every codeword start) to a codeword start, so each length-$d$ period contains the same positive number $d' = |u|/m$ of codewords. Decoding yields $u = u_0^m$, contradicting primitivity of $u$. ∎

**Theorem 3b (Exact order-minimal count and proof of #158 O5).** *For every standard episturmian word $w = \sigma_\delta(z)$ with $k = |\mathrm{alph}(w)| \ge 1$ letters, the set $L(w)$ of cuts preceding least conjugates of $w^{\mathbb{Z}}$ across all $k!$ total orders of $\mathrm{alph}(w)$ has cardinality*
$$|L(w)| = 2^{k - 1}.$$
*Consequently, for every $k \ge 2$,*
$$c(w^{\mathbb{Z}}) \ge |L(w)| = 2^{k - 1}.$$
*In particular, for every $k \ge 3$, $c(w^{\mathbb{Z}}) \ge 2^{k-1} > k$, proving #158 O5 for all alphabet sizes $k \ge 3$ and all directive words $\delta$.*

*Proof.* Let $u \in A^+$ be primitive with alphabet $B = \mathrm{alph}(u)$, let $x \in A$, and set $w = \mu_x(u)$ (primitive by Lemma 3a(2)) with alphabet $B' = B \cup \{x\}$. For each $j \in \mathbb{Z}/|u|\mathbb{Z}$, let $\phi_x(j) \in \mathbb{Z}/|w|\mathbb{Z}$ be the starting cut of codeword $\mu_x(u[j])$ in $w^{\mathbb{Z}}$.

Take any total order $<$ on $B'$, let $i \in L(u)$ be the unique least conjugate of $u^{\mathbb{Z}}$ under the restriction $<|_B$ (for $|u| = 1$, $i = 0$ is unique), and let $m = \min_{<} B'$.
- *Case $m = x$:* every conjugate of $w^{\mathbb{Z}}$ beginning with $x$ starts at some codeword boundary $\phi_x(j)$ (every non-boundary letter is $\neq x$), with infinite suffix $\mu_x(u^{\mathbb{Z}}[j..))$. By Lemma 3a(1), this is uniquely minimised at $j = i$, giving the least conjugate cut $\phi_x(i)$.
- *Case $m \neq x$:* then $m = \min_{<|_B} B$, so $u[i] = m$. Every conjugate of $w^{\mathbb{Z}}$ beginning with $m$ is at cut $\phi_x(j) + 1$ for some $j$ with $u[j] = m$, with infinite suffix $m \cdot \mu_x(u^{\mathbb{Z}}[j + 1..))$. By Lemma 3a(1), minimising $\mu_x(u^{\mathbb{Z}}[j + 1..))$ over $\{j : u[j] = m\}$ is equivalent to minimising $u^{\mathbb{Z}}[j + 1..)$ over $\{j : u[j] = m\}$, i.e., minimising $u^{\mathbb{Z}}[j..)$, whose unique minimiser is $j = i$. This gives the least conjugate cut $\phi_x(i) + 1$.

Now count $L(w)$:
- If $x \in B$, then $B' = B$ and every order $<$ on $B$ sends its $u$-minimiser $i \in L(u)$ to $\psi(i) = \phi_x(i) + [u[i] \neq x] \in L(w)$. Because $\psi$ depends only on $i$, surjects onto $L(w)$, and is injective ($\phi_x$ is injective, while $\phi_x(j)$ precedes $x$ and $\phi_x(j') + 1$ precedes $u[j'] \neq x$), $|L(\mu_x(u))| = |L(u)|$.
- If $x \notin B$, every $i \in L(u)$ (realised by an order $<_0$ on $B$) yields **both** $\phi_x(i) \in L(w)$ (extending $<_0$ with $x$ least) and $\phi_x(i) + 1 \in L(w)$ (extending $<_0$ with $x$ greatest); conversely, every order on $B \cup \{x\}$ yields $\phi_x(i)$ or $\phi_x(i) + 1$ for its $<|_B$-minimiser $i \in L(u)$. Since $\{\phi_x(i)\}$ (preceding $x$) and $\{\phi_x(i) + 1\}$ (preceding letters of $B$) are disjoint, $|L(\mu_x(u))| = 2 |L(u)|$.

Inducting along $\delta$ from the single-letter seed $z$ (where $|\mathrm{alph}(z)| = 1$ and $|L(z)| = 1$), each of the $k - 1$ introductions of a new letter doubles $|L|$ and every repetition of an existing letter preserves $|L|$, yielding $|L(\sigma_\delta(z))| = 2^{k-1}$. For $k \ge 2$, #149 Lemma L states that every cut in $L(w)$ is critical in $w^{\mathbb{Z}}$, so $c(w^{\mathbb{Z}}) \ge 2^{k-1}$. ∎

Note that $c(w^{\mathbb{Z}})$ frequently **exceeds** $2^{k-1}$ (mutant M3 caught 2,064 cases in $k = 3, 4$, starting at Tribonacci `0102010` with $c = 6 > 4$).

**Corollary 3c (Zimin-type zero-sparsification family).** *For every $k \ge 1$, the standard episturmian word $w_k = \sigma_{0,1,\dots,k-2}(k - 1)$ has length $2^{k-1}$ and **all** $2^{k-1}$ cuts of $w_k^{\mathbb{Z}}$ are critical ($100\%$ critical density: `0102` for $k = 3$, `01020103` for $k = 4$, `0102010301020104` for $k = 5$).*

*Proof.* Each $\mu_j$ introduces a letter not yet present, doubling the length from $|w_1| = 1$ to $|w_k| = 2^{k-1}$. By Theorem 3b, $2^{k-1} = |L(w_k)| \le c(w_k^{\mathbb{Z}}) \le |w_k| = 2^{k-1}$. ∎

**Proposition 3d (Isolated-letter square-free gap lemma).** *If $r = u \cdot c$ has length $n \ge 2$ with $c \notin \mathrm{alph}(u)$ and $u$ square-free, then $r$ is primitive and every cut of $r^{\mathbb{Z}}$ is critical ($c(r^{\mathbb{Z}}) = n$).*

*Proof.* $r$ is primitive because $c$ occurs once. If $r^{\mathbb{Z}}$ had a square $W[i - \ell..i) = W[i..i + \ell)$ with $1 \le \ell < n$, the two halves could not match any occurrence of $c$ (since occurrences of $c$ are distance $n > \ell$ apart), so the entire square $W[i - \ell..i + \ell)$ would lie inside a single copy of $u$, contradicting that $u$ is square-free. ∎

In sharp contrast to the binary ceiling $c(W) \le \lfloor n/2 \rfloor$ of Theorem 2a, taking $u$ to be any prefix of the ternary square-free 1-gap word of Thue-Morse (Theorem 4 below) yields 4-letter periodic roots $r = u \cdot 3$ of **every** length $n \ge 4$ with 100% critical-cut density—destroying all anchor thinning off binary.

---

## 5. Off-periodic and off-Fibonacci obstructions (connecting #159)

**Theorem 4 (Square-free and overlap-free obstructions).**
1. *(Square-free ternary obstruction, proved from overlap-freeness of $\mathbf{t}$):* Let $p_0 < p_1 < \dots$ be the positions of `1` in the Thue-Morse word $\mathbf{t}$ and set $g_j = p_{j+1} - p_j - 1$. Then $g = g_0 g_1 \dots$ is an infinite ternary word over $\{0, 1, 2\}$ containing **no** square (hence **zero** runs of exponent $\ge 2$ and **zero** forced s-phrases in any factor). Neither run-boundary anchoring (#159-style) nor bounded-period critical-cut anchoring (#158-style) has any periodic anchor inside a copy from $g$.
2. *(Overlap-free binary Thue-Morse obstruction):*
   - *Zero forced phrases (proved from overlap-freeness of $\mathbf{t}$ and T5 of [law.copy-and-factor-complexity](copy-and-factor-complexity.md)):* Every shift $T^k \mathbf{t}$ ($k \ge 0$) has **zero** forced s-phrases, because T5 places every forced s-phrase in a run of exponent $> 2$ (an overlap), which $\mathbf{t}$ avoids. This contrasts directly with #159 Theorem 10, where every Fibonacci shift $T^k f$ ($k \ge 2$) has a forced phrase.
   - *Non-synchronisation of s-phrase boundaries (`computational-evidence`, K5):* On prefixes of length $3\,000$ for all $1 \le k \le 50$, $\mathbf{t}$'s own s-phrase boundaries lock onto $\{5 \cdot 2^m, 13 \cdot 2^{m-1}\}$ (`..., 320, 416, 640, 832, 1280, 1664, 2560`), whereas **every** shift $T^k \mathbf{t}$ ($1 \le k \le 50$) locks onto $\{2^m, 3 \cdot 2^{m-1}\}$ (`..., 256, 384, 512, 768, 1024, 1536, 2048`), sharing **zero** boundaries with $\mathbf{t}$ beyond position $52$ (only $k \in \{27..31\}$ touch $52$ transiently). Thus #159's Theorem 8/10 synchronisation of $T^k c$ to $c$'s own boundary chain fails completely on Thue-Morse.

*Proof of (1).* Because $\mathbf{t}$ is overlap-free, it avoids `000` (giving $g_j \in \{0, 1, 2\}$). If $g$ contained a non-empty square $g_j \dots g_{j+m-1} = g_{j+m} \dots g_{j+2m-1}$, then $\mathbf{t}[p_j..p_{j+2m}]$ would have the form $1 v 1 v 1$, an overlap, contradicting overlap-freeness of $\mathbf{t}$. Zero squares implies zero runs of exponent $\ge 2$, hence zero forced s-phrases by T5. ∎

---

## 6. Explicit misaligned grammar-token copy witnesses (executable check K6)

In each small witness below (`diag.py`, `diag.out`, 0 failures), a target text $T$ is partitioned into explicit whole grammar tokens (a top-level SLP expansion) so that the two maximal occurrences $T[s, s+L) = T[t, t+L) = v$ have **100% disjoint internal token boundaries** (zero aligned whole tokens of any length). The table separates all regimes cleanly:

| Witness | Root / family | $|T|$, copy $(s, t, L)$ | Internal token offsets (Occ 1 vs Occ 2) | Whole tokens | 4-letter rotation probes | Uninformed $\rho \ge n$ / run anchors |
|---|---|---|---|---|---|---|
| **W1** | Christoffel `00101` ($n=5, q=3$) | 27; $(2, 15, 10)$ | $\{1,4,7\}$ vs $\{2,5,8\}$ | Miss | **Finds** $(2,15,10)$ via $L_{5,3}$ at $7, 20$ | **Finds** $(2,15,10)$ via $\rho \ge 5$ at $7, 20$ |
| **W2a** | Non-Chr 2-cut `00011` ($n=5, q=3$) | 30; $(2, 16, 12)$ | $\{1,4,7,10\}$ vs $\{2,5,8,11\}$ | Miss | **Fails**: misses cut 7, multi-hits $\{5,6,9,10,11\}$ (spurious len 1) | **Finds** $(2,16,12)$ via $\rho \ge 5$ at $7, 10$ / $21, 24$ |
| **W2b** | Non-Chr 2-cut `000000101` ($n=9, q=5$) | 54; $(2, 28, 24)$ | $\{1,4,\dots,22\}$ vs $\{2,5,\dots,23\}$ | Miss | **Blackout**: $L_{9,5} = U_{9,5} = \emptyset$ | **Finds** $(2,28,24)$ via $\rho \ge 9$ at $11, 17$ / $37, 43$ |
| **W3** | Non-Chr 3-cut `001011` ($n=6$) | 38; $(2, 20, 16)$ | $\{1,4,7,10,13\}$ vs $\{2,5,8,11,14\}$ | Miss | Undefined ($\gcd(3,6)=3$) | **Phase collision**: two `0\|1` cuts in safe interior; $(10, 30)$ gives spurious len 2 vs true 16 |
| **W4a** | Episturmian `0102` ($n=4$) | 30; $(2, 16, 12)$ | $\{1,4,7,10\}$ vs $\{2,5,8,11\}$ | Miss | N/A ($k=3$) | **Zero thinning**: 7/7 safe interior cuts have $\rho \ge 4$ (100% density) |
| **W4b** | Square-free ternary $g[0..14)$ | 31; $(1, 16, 14)$ | $\{1,4,7,10,13\}$ vs $\{2,5,8,11\}$ | Miss | N/A | **Zero anchors**: 0 runs of exp $\ge 2$, 0 forced s-phrases |

---

## 7. Verification summary and caveats

All rules were frozen in `research/factorisation-and-periodicity/critical-cut-anchoring-rigidity/LOG.md` before `check.py` ran (`check.out`). Two defects in the frozen script were caught, kept unmodified in `check.py`/`check.out`, and diagnosed in `diag.py`/`diag.out`:
- In K2, the frozen check asserted `L_5_3 == []` on `00011`; in fact `00011` misses cut `0` and multi-hits `[2, 3, 4]`, while `000000101` ($n = 9, q = 5$) is the minimal genuine zero-hit blackout (`L = U = []`).
- In K6, W3's token slice ended at index 36 instead of 38; fixed in `diag.py`.

All checks passed with 0 remaining failures (K1: 4,717 classes; K2: 4,384 Christoffel + 1,100 sharpness + 2,473 non-Christoffel census; K3: 8,797 classes; K4: 2,802 episturmian roots + Zimin $w_2..w_5$ + 38 square-free gap roots; K5: ternary 1-gap len 300 + Thue-Morse SAM/brute + 50 shifts len 3,000; K6: W1–W4b). All three mutants were caught decisively in `diag.out` (M1: 4,384/4,384; M2: 39; M3: 2,064).

### Not done / open questions
- No second reader has checked these proofs yet.
- Exact characterisation of which $n \ge 4$ attain $c(W) = \lfloor n/2 \rfloor$ (why $n = 10$ and $n = 14$ fall 1 short while $n = 4, 6, 8, 11, 12, 15, 16$ attain it) is open.
- Permanent non-synchronisation of Thue-Morse shifts $T^k \mathbf{t}$ ($k \ge 1$) against $\mathbf{t}$ is recorded as computational evidence ($k \le 50$, length $3\,000$); a general proof is left open.
- General non-Fibonacci Sturmian shifts ($d_n \ge 2$ infinitely often) and arbitrary-intercept Sturmian words remain open (as in #159 Conjecture 6).
