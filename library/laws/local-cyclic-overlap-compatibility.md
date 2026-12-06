```toml
id = "local-cyclic-overlap-compatibility"
kind = "law"
notation = "GR(n), Phi_n, L_n, Des(pi), maj, comaj, tau_a, tau_c, tau_b^{up}, tau_b^{down}, std, delta = m_{ab}+m_{bc}-n_b, PW-bin (PBR), Adj-bin, PMC, Glob, Phi(s), Phi_{fwd}, Phi_{bwd}, Phi_{pre}, Phi_{suf}"
standing = "independently-proved"   # Theorems 1-5 and Lemmas 2a, 3a independently proved (not yet second-reader checked); exact minimality N = 18 combines algebraic proof (min(n_a,n_c)<=2 or n_b<=3) with exhaustive verification N<=17; general PW-bin => Glob in the remaining multi-descent overlap regime (delta>=2, |Des(pi_b)|>=2, n_b<=(n_a+n_c)/2) remains conjecture + computational-evidence
statement = "For ternary Gessel-Reutenauer / BWT local first-return cyclic orders in the overlap regime delta = m_{ab} + m_{bc} - n_b >= 0: (1) whenever a cut s in [n_b - m_{bc}, m_{ab}] satisfies the Split-Separation Conditions on pi_b, the O(n) Two-Way Split Overlap Splice Phi(s) constructs a global primitive necklace inducing literally Phi_{ab} and Phi_{bc} on the two adjacent pairs (generalising Chain Splice at delta = 0 and proving Adj-bin subset Glob unconditionally for min(n_a, n_c) <= 2 or n_b <= 3); (2) PW-bin excludes double descents {y*-1, y*} at delta = 1 and single-descent reversals pi_b(m_{ab}-1) > pi_b(n_b-m_{bc}), proving PW-bin subset Glob unconditionally for all delta <= 1, for all |Des(pi_b)| <= 1 (arbitrary delta), and for all Parikh vectors with n_b > (n_a + n_c)/2; (3) Prefix/Suffix Subdivision of Phi_{ac} constructs O(n) global realisations whenever pi_b = pi_c|_{[0,n_b)} (m_{ac} <= n_b <= n_c) or pi_b = pi_a|_{[n_a-n_b,n_a)} (m_{ac} <= n_b <= n_a); (4) in sharp contrast, Adj-bin not subset Glob and even Adj-bin cap PMC not subset Glob, with exact minimal total length N = 18 on (5,6,7) and (7,6,5) at delta = 1 (double-descent obstruction) and minimal single-descent failure at N = 19 on (6,5,8) (reversal obstruction)."
hypotheses = ["A = {a < b < c} totally ordered ternary alphabet (extensions noted explicitly)", "Parikh vector n = (n_a, n_b, n_c) in Z_{>=1}^3 with N = n_a + n_b + n_c", "Primitive necklaces identified via Gessel-Reutenauer / BWT bijection with single N-cycles Phi in GR(n) strictly increasing on each first-letter block B_a, B_b, B_c"]
sources = [
  "I. M. Gessel and C. Reutenauer (1993), Counting permutations with given cycle structure and descent set, J. Combin. Theory Ser. A 64(2), 189-215 (ambient bijection foundation; printed theorem numbers not directly re-read here)",
  "M. Crochemore, J. Desarmenien, and D. Perrin (2005), A note on the Burrows-Wheeler transformation, Theor. Comput. Sci. 332(1-3), 567-572 (arXiv:cs/0502073)",
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino (2007), An extension of the Burrows-Wheeler transform, Theor. Comput. Sci. 387(3), 298-312"
]
dependencies = [
  "library/constructions/local-cyclic-overlap-assembly.md",
  "library/laws/local-cyclic-order-realisability.md",
  "library/laws/multi-letter-local-cyclic-compatibility.md",
  "library/laws/multiletter-local-cycle-compatibility.md"
]
evidence = [
  "research/transformations-and-realisations/pbr-overlap-assembly/log.md",
  "research/transformations-and-realisations/pbr-overlap-assembly/overlap_assembly.py",
  "research/transformations-and-realisations/pbr-overlap-assembly/verify_all.py",
  "research/transformations-and-realisations/pbr-overlap-assembly/results.txt",
  "research/transformations-and-realisations/pbr-overlap-assembly/findings.tsv"
]
```

# Overlap compatibility, constructive splicing, and obstructions for local cyclic orders

## Setting, notation, and recalled binary foundations

Let $A = \{a < b < c\}$ and $\mathbf{n} = (n_a, n_b, n_c) \in \mathbb{Z}_{\ge 1}^3$ with total length $N = n_a + n_b + n_c$. Partition $[N] := \{0, \dots, N - 1\}$ into consecutive first-letter blocks $B_a = [0, n_a)$, $B_b = [n_a, n_a + n_b)$, $B_c = [n_a + n_b, N)$, identified order-isomorphically with $[n_a], [n_b], [n_c]$. Under the Gessel–Reutenauer / BWT bijection, primitive necklaces $\mathcal{N}_{\mathrm{prim}}(\mathbf{n})$ correspond bijectively to $\operatorname{GR}(\mathbf{n})$, the set of single $N$-cycles $\Phi \in S_N$ strictly increasing on each block $B_r$.

For $\Phi \in \operatorname{GR}(\mathbf{n})$, let $\pi_r \in \mathrm{Cyc}(n_r)$ be the local first-return cycle on $B_r$ in local ranks, defining $\mathcal{L}_{\mathbf{n}}([w]) = (\pi_a, \pi_b, \pi_c)$. Write $\operatorname{Des}(\pi) := \{i \in \{0, \dots, m - 2\} : \pi(i) > \pi(i + 1)\}$, $\operatorname{maj}(\pi) := \sum_{i \in \operatorname{Des}(\pi)} (i + 1)$, and $\operatorname{comaj}(\pi) := \sum_{i \in \operatorname{Des}(\pi)} (m - 1 - i)$. Note the exact identity
$$\operatorname{maj}(\pi) + \operatorname{comaj}(\pi) = m \cdot |\operatorname{Des}(\pi)| \qquad (\pi \in S_m).$$

We study four compatibility classes for a triple $(\pi_a, \pi_b, \pi_c) \in \mathrm{Cyc}(n_a) \times \mathrm{Cyc}(n_b) \times \mathrm{Cyc}(n_c)$:
- $\text{Glob}(\mathbf{n}) := \operatorname{im}(\mathcal{L}_{\mathbf{n}})$ (globally realisable);
- $\text{PW-bin}(\mathbf{n})$ (equivalently PBR): $(\pi_a, \pi_b) \in \operatorname{im}(\mathcal{L}_{(n_a, n_b)})$, $(\pi_b, \pi_c) \in \operatorname{im}(\mathcal{L}_{(n_b, n_c)})$, and $(\pi_a, \pi_c) \in \operatorname{im}(\mathcal{L}_{(n_a, n_c)})$;
- $\text{Adj-bin}(\mathbf{n})$: $(\pi_a, \pi_b) \in \operatorname{im}(\mathcal{L}_{(n_a, n_b)})$ and $(\pi_b, \pi_c) \in \operatorname{im}(\mathcal{L}_{(n_b, n_c)})$;
- $\text{PMC}(\mathbf{n})$: every pair among $\{a, b, c\}$ appears as a 2-block marginal of some global element of $\operatorname{GR}(\mathbf{n})$.

**Recalled binary results (used as dependencies, retaining their current standing).** For a binary pair $(\pi_x, \pi_y) \in \operatorname{im}(\mathcal{L}_{(n_x, n_y)})$ over $x < y$:
- Its realisation $\Phi_{xy} \in \operatorname{GR}(n_x, n_y)$ and run count $m_{xy}$ are unique (`local-cyclic-order-realisability.md` L4–L6; `multiletter-local-cycle-compatibility.md` Theorem 1).
- The run count satisfies $m_{xy} = \max(1,\, r_x,\, r_y)$ where $r_x := n_x - 1 - \min\operatorname{Des}(\pi_x)$ ($n_x \ge 2$) and $r_y := 1 + \max\operatorname{Des}(\pi_y)$ ($n_y \ge 2$), with marginal bounds $\operatorname{comaj}(\pi_x) \le n_y$ and $\operatorname{maj}(\pi_y) \le n_x$ (`local-cyclic-order-realisability.md` L3–L4).
- Writing $S_{xx}^{(xy)} = [0, n_x - m_{xy})$ (on which $\pi_x$ is strictly increasing with $\pi_x(u) > u$), $S_{xy}^{(xy)} = [n_x - m_{xy}, n_x)$, $S_{yx}^{(xy)} = [0, m_{xy})$, $S_{yy}^{(xy)} = [m_{xy}, n_y)$ (on which $\pi_y$ is strictly increasing with $\pi_y(v) < v$), let $E_x := [n_x] \setminus \pi_x(S_{xx}^{(xy)})$ and $E_y := [n_y] \setminus \pi_y(S_{yy}^{(xy)})$ be the $m_{xy}$-element external entry sets, and let $\tau_x(\pi_x, m_{xy}) : E_x \to S_{xy}^{(xy)}$ and $\tau_y(\pi_y, m_{xy}) : E_y \to S_{yx}^{(xy)}$ be the forward exit maps iterating $\pi_x$ in $S_{xx}^{(xy)}$ (resp. $\pi_y$ in $S_{yy}^{(xy)}$). Then the exit-pattern equations hold (`local-cyclic-order-realisability.md` L5):
  $$\text{(C1): } \operatorname{std}\bigl(\pi_x|_{[n_x - m_{xy},\, n_x)}\bigr) = \operatorname{std}\bigl(\tau_y(\pi_y, m_{xy})\bigr), \qquad \text{(C2): } \operatorname{std}\bigl(\pi_y|_{[0,\, m_{xy})}\bigr) = \operatorname{std}\bigl(\tau_x(\pi_x, m_{xy})\bigr).$$
  For the middle block $B_b$ we disambiguate the two exit maps as $\tau_b^{\mathrm{down}}(\pi_b, m_{ab})$ (from $\Phi_{ab}$, where $b$ is larger and $S_{bb}^{(ab)} = [m_{ab}, n_b)$) and $\tau_b^{\mathrm{up}}(\pi_b, m_{bc})$ (from $\Phi_{bc}$, where $b$ is smaller and $S_{bb}^{(bc)} = [0, n_b - m_{bc})$).
- For every $(\pi_a, \pi_b, \pi_c) \in \text{Adj-bin}(\mathbf{n})$, $S_{bb}^{(bc)} = [0, n_b - m_{bc})$ and $S_{bb}^{(ab)} = [m_{ab}, n_b)$ are disjoint (by Lemma 0 exceedances), so the **overlap**
  $$\delta := m_{ab} + m_{bc} - n_b \ge 0$$
  is always nonnegative (`multiletter-local-cycle-compatibility.md` Theorem 3). Partition $B_b$ into the three contiguous intervals
  $$P := [0,\, n_b - m_{bc}), \qquad M := [n_b - m_{bc},\, m_{ab}) \quad (|M| = \delta), \qquad Q := [m_{ab},\, n_b).$$

**Alphabet-reversal duality.** Conjugating $\Phi \in \operatorname{GR}(n_a, n_b, n_c)$ by $x \mapsto N - 1 - x$ gives $\bar{\Phi} \in \operatorname{GR}(n_c, n_b, n_a)$ with local cycles $(\bar{\pi}_c, \bar{\pi}_b, \bar{\pi}_a)$ where $\bar{\pi}_r(i) = (n_r - 1) - \pi_r(n_r - 1 - i)$. It preserves $\text{Glob}, \text{PW-bin}, \text{Adj-bin}, \text{PMC}$ and $\delta$, swaps $m_{ab} \leftrightarrow m_{bc}$, and sends $\operatorname{Des}(\pi_b)$ to $\{n_b - 2 - d : d \in \operatorname{Des}(\pi_b)\}$.

---

## Standing by part

| Result | Standing | Verification / Proof |
|---|---|---|
| Theorem 1 (Two-Way Split Overlap Splice $\Phi(s)$ & Corollaries 1a–1c) | `independently-proved` | Proof below; `verify_all.py` V1 (1,557 valid cuts), V9 (267 small-block triples) |
| Lemma 2a & Theorem 2 ($\text{PW-bin}_{\delta \le 1} \subseteq \text{Glob}$ via Double-Descent Exclusion) | `independently-proved` | Proof below; `verify_all.py` V2 (313/313 $\delta=1$ $\text{PW-bin}$ triples up to $N = 27$) |
| Lemma 3a & Theorem 3 (Single-Descent & Middle-Dominant $n_b > (n_a + n_c)/2$: $\text{PW-bin} \subseteq \text{Glob}$) | `independently-proved` | Proof below; `verify_all.py` V3 (1,950 middle-dominant + 2,141 extra single-descent $\text{PW-bin}$ triples up to $N = 30$) |
| Theorem 4 (Prefix & Suffix Subdivision of $\Phi_{ac}$) | `independently-proved` | Proof below; `verify_all.py` V4 (918 prefix + 918 suffix cases) |
| Theorem 5 (Refutation of $\text{Adj-bin} \subseteq \text{Glob}$ and $\text{Adj-bin} \cap \text{PMC} \not\subseteq \text{Glob}$, exact minimum $N = 18$ and single-descent sharpness at $N = 19$) | `independently-proved` (existence, dual empty-fibre certificates, small-block proof) + `computational-evidence` (exhaustive $N \le 17$ scan for $n_a, n_c \ge 3, n_b \ge 4$) | Proof + dual solver certificates (`direct_bwt_solver` & `block_flow_solver_ternary`); `verify_all.py` V5–V6 |
| Remaining ternary/quaternary $\text{PW-bin} \subseteq \text{Glob}$ ($\delta \ge 2$, $|\operatorname{Des}(\pi_b)| \ge 2$, $n_b \le (n_a + n_c)/2$) | `conjecture` + `computational-evidence` | `verify_all.py` V8: 0 counterexamples across 7,928 ternary $\text{PW-bin}$ triples up to $N = 30$ (7,866/7,928 = 99.22% solved in $O(n)$ by Theorems 1 + 4) and 271 quaternary $\text{PW-bin}$ quadruples up to $N = 24$ |

---

## Theorem 1 (Two-Way Split Overlap Splice)

Let $(\pi_a, \pi_b, \pi_c) \in \text{Adj-bin}(n_a, n_b, n_c)$ with unique binary realisations $\Phi_{ab} \in \operatorname{GR}(n_a, n_b)$, $\Phi_{bc} \in \operatorname{GR}(n_b, n_c)$ and run counts $m_{ab}, m_{bc}$ ($\delta = m_{ab} + m_{bc} - n_b \ge 0$). Suppose there exists a cut $s \in [n_b - m_{bc},\, m_{ab}]$, splitting the overlap $M = [n_b - m_{bc}, m_{ab})$ into $M_1 = [n_b - m_{bc}, s)$ (size $\delta_1 = s - (n_b - m_{bc})$) and $M_2 = [s, m_{ab})$ (size $\delta_2 = m_{ab} - s$, $\delta_1 + \delta_2 = \delta$), satisfying the **Split-Separation Conditions**:
1. $\pi_b$ is strictly increasing on $M_1$ and strictly increasing on $M_2$;
2. $\max \pi_b(P \sqcup M_2) < \min \pi_b(M_1)$ (vacuous if $P \sqcup M_2 = \emptyset$ or $M_1 = \emptyset$);
3. $\max \pi_b(M_2) < \min \pi_b(M_1 \sqcup Q)$ (vacuous if $M_2 = \emptyset$ or $M_1 \sqcup Q = \emptyset$).

Then the map $\Phi(s) : [N] \to [N]$ defined in [local-cyclic-overlap-assembly.md](../constructions/local-cyclic-overlap-assembly.md) (with transition matrix $M(s)$ having $M_{aa} = n_a - m_{ab}$, $M_{ab} = m_{ab} - \delta_1$, $M_{ac} = \delta_1$, $M_{ba} = m_{ab} - \delta_2 = s$, $M_{bb} = 0$, $M_{bc} = m_{bc} - \delta_1 = n_b - s$, $M_{ca} = \delta_2$, $M_{cb} = m_{bc} - \delta_2$, $M_{cc} = n_c - m_{bc}$) is a single block-monotone $N$-cycle in $\operatorname{GR}(n_a, n_b, n_c)$ realising $(\pi_a, \pi_b, \pi_c)$. Moreover, its induced two-block first-return maps on $B_a \cup B_b$ and $B_b \cup B_c$ coincide **literally** with $\Phi_{ab}$ and $\Phi_{bc}$ (so both adjacent pairs satisfy ITBM).

*Proof.* Write $B_a = [0, n_a)$, $B_b = [n_a, n_a + n_b)$, $B_c = [n_a + n_b, N)$, with $\Phi_{ab}$ on $[n_a + n_b]$ and $\Phi_{bc}$ on $[n_b + n_c]$. Recall the explicit definition of $\Phi := \Phi(s)$:
- On $B_a$: $\Phi(x) = \Phi_{ab}(x)$ for $x \in S_{aa} \sqcup S_{ab} = [0, n_a - \delta_1)$, and $\Phi(n_a - \delta_1 + i) = n_a + \Phi_{bc}(n_b - m_{bc} + i)$ for $0 \le i < \delta_1$ ($S_{ac} = [n_a - \delta_1, n_a)$).
- On $B_b$: $\Phi(n_a + y) = \Phi_{ab}(n_a + y)$ for $y \in S_{ba} = [0, s)$, and $\Phi(n_a + y) = n_a + \Phi_{bc}(y)$ for $y \in S_{bc} = [s, n_b)$.
- On $B_c$: $\Phi(n_a + n_b + i) = \Phi_{ab}(n_a + s + i)$ for $0 \le i < \delta_2$ ($S_{ca} = [0, \delta_2)$), and $\Phi(n_a + n_b + z) = n_a + \Phi_{bc}(n_b + z)$ for $z \in S_{cb} \sqcup S_{cc} = [\delta_2, n_c)$.

Check the four properties:
1. **Bijectivity.**
   - Into $B_a$: $\Phi(S_{aa}) = T_{aa}^{(ab)}$ and $\Phi(S_{ba}) \sqcup \Phi(S_{ca}) = \Phi_{ab}(n_a + [0, s)) \sqcup \Phi_{ab}(n_a + [s, m_{ab})) = T_{ba}^{(ab)}$, which partition $B_a$.
   - Into $B_b$: In $\Phi_{ab}$, $S_{ab}^{(ab)} = [n_a - m_{ab}, n_a)$ maps strictly increasingly onto $T_{ab}^{(ab)} = n_a + \pi_b(P \sqcup M_1 \sqcup M_2)$. By (2), $\pi_b(P \sqcup M_2)$ consists of the smallest $|P \sqcup M_2| = m_{ab} - \delta_1$ elements of $\pi_b(P \sqcup M_1 \sqcup M_2)$, so $\Phi(S_{ab}) = \Phi_{ab}([n_a - m_{ab}, n_a - \delta_1)) = n_a + \pi_b(P \sqcup M_2)$. Symmetrically, in $\Phi_{bc}$, $S_{cb}^{(bc)} = [0, m_{bc})$ maps strictly increasingly onto $T_{cb}^{(bc)} = \pi_b(M_1 \sqcup M_2 \sqcup Q)$; by (3), $\pi_b(M_2)$ consists of its smallest $\delta_2$ elements, so $\Phi(S_{cb}) = n_a + \Phi_{bc}(n_b + [\delta_2, m_{bc})) = n_a + \pi_b(M_1 \sqcup Q)$. Since $\pi_b$ is a bijection on $B_b = P \sqcup M_1 \sqcup M_2 \sqcup Q$, $\Phi(S_{ab}) \sqcup \Phi(S_{cb}) = B_b$.
   - Into $B_c$: $\Phi(S_{cc}) = n_a + T_{cc}^{(bc)}$ and $\Phi(S_{ac}) \sqcup \Phi(S_{bc}) = n_a + \Phi_{bc}([n_b - m_{bc}, s)) \sqcup n_a + \Phi_{bc}([s, n_b)) = n_a + T_{bc}^{(bc)}$, which partition $B_c$.
2. **Block-monotonicity.** On $B_a$, $\Phi$ is strictly increasing on $S_{aa}$ (into $B_a$), on $S_{ab}$ (into $B_b$), and on $S_{ac}$ (into $B_c$, inheriting strict monotonicity of $\Phi_{bc}$ on $M_1$), with $B_a < B_b < B_c$. On $B_b$, $\Phi$ is strictly increasing on $S_{ba}$ (into $B_a$) and on $S_{bc}$ (into $B_c$), with $B_a < B_c$. On $B_c$, $\Phi$ is strictly increasing on $S_{ca}$ (into $B_a$, inheriting strict monotonicity of $\Phi_{ab}$ on $M_2$), on $S_{cb}$ (into $B_b$), and on $S_{cc}$ (into $B_c$), with $B_a < B_b < B_c$.
3. **Excursions from $B_b$ and single-cyclicity.** For every $y \in P \sqcup M_1 \sqcup M_2 = S_{ba}^{(ab)}$, let $u_y := \Phi_{ab}(n_a + y) \in T_{ba}^{(ab)} \subseteq B_a$; following $\Phi_{ab}$ inside $B_a$ (which agrees with $\Phi$ on $S_{aa}$) reaches the unique $x_y \in S_{ab}^{(ab)}$ with $\Phi_{ab}(x_y) = n_a + \pi_b(y)$. Similarly, for every $y \in M_1 \sqcup M_2 \sqcup Q = S_{bc}^{(bc)}$, let $v_y := n_a + \Phi_{bc}(y) \in n_a + T_{bc}^{(bc)} \subseteq B_c$; following $\Phi_{bc}$ inside $B_c$ (which agrees with $\Phi$ on $S_{cc}$) reaches the unique $z_y \in S_{cb}^{(bc)}$ with $\Phi_{bc}(n_b + z_y) = \pi_b(y)$.
   - For $y \in P$: $n_a + y \in S_{ba} \xrightarrow{\Phi} u_y \rightsquigarrow x_y$. Since $\pi_b(y) \in \pi_b(P \sqcup M_2)$, $x_y \in S_{ab}$, so $\Phi(x_y) = \Phi_{ab}(x_y) = n_a + \pi_b(y) \in B_b$.
   - For $y = n_b - m_{bc} + i \in M_1$: $n_a + y \in S_{ba} \xrightarrow{\Phi} u_y \rightsquigarrow x_y$. By (1) and (2), $\pi_b(M_1)$ consists of the largest $\delta_1$ elements of $\pi_b(P \sqcup M_1 \sqcup M_2)$ in strictly increasing order, so $x_y = n_a - \delta_1 + i \in S_{ac}$. Hence $\Phi(x_y) = n_a + \Phi_{bc}(y) = v_y \in B_c \rightsquigarrow n_a + n_b + z_y$. Since $\pi_b(y) \in \pi_b(M_1 \sqcup Q)$, $z_y \in S_{cb}$, so $\Phi(n_a + n_b + z_y) = n_a + \pi_b(y) \in B_b$.
   - For $y = s + i \in M_2$: $n_a + y \in S_{bc} \xrightarrow{\Phi} v_y \rightsquigarrow n_a + n_b + z_y$. By (1) and (3), $\pi_b(M_2)$ consists of the smallest $\delta_2$ elements of $\pi_b(M_1 \sqcup M_2 \sqcup Q)$ in strictly increasing order, so $z_y = i \in S_{ca}$. Hence $\Phi(n_a + n_b + z_y) = \Phi_{ab}(n_a + y) = u_y \in B_a \rightsquigarrow x_y$. Since $\pi_b(y) \in \pi_b(P \sqcup M_2)$, $x_y \in S_{ab}$, so $\Phi(x_y) = n_a + \pi_b(y) \in B_b$.
   - For $y \in Q$: $n_a + y \in S_{bc} \xrightarrow{\Phi} v_y \rightsquigarrow n_a + n_b + z_y$. Since $\pi_b(y) \in \pi_b(M_1 \sqcup Q)$, $z_y \in S_{cb}$, so $\Phi(n_a + n_b + z_y) = n_a + \pi_b(y) \in B_b$.

   Every element of $B_a$ lies on a unique internal chain $u_y \rightsquigarrow x_y$ ($y \in P \sqcup M_1 \sqcup M_2$) and every element of $B_c$ lies on a unique internal chain $v_y \rightsquigarrow z_y$ ($y \in M_1 \sqcup M_2 \sqcup Q$), and each such chain appears in exactly one of the four excursion types above. Thus every element of $[N]$ visits $B_b$, and the first-return map on $B_b$ is the single $n_b$-cycle $\pi_b$; hence $\Phi$ is a single $N$-cycle with local cycle $\pi_b$ on $B_b$.
4. **Induced adjacent maps and recovery of $\pi_a, \pi_c$.** Contracting $B_c$ in the four excursion types above sends $x_y \in S_{ac}$ ($y \in M_1$) to $n_a + \pi_b(y) = \Phi_{ab}(x_y)$, $n_a + y \in S_{bc}$ ($y \in Q$) to $n_a + \pi_b(y) = \Phi_{ab}(n_a + y)$, and $n_a + y \in S_{bc}$ ($y \in M_2$) to $u_y = \Phi_{ab}(n_a + y)$; on $S_{aa}, S_{ab}, S_{ba}$, $\Phi$ already equals $\Phi_{ab}$. Hence the induced first-return map on $B_a \cup B_b$ is literally $\Phi_{ab}$, forcing local cycle $\pi_a$ on $B_a$. Symmetrically, contracting $B_a$ yields literally $\Phi_{bc}$ on $B_b \cup B_c$, forcing local cycle $\pi_c$ on $B_c$. $\square$

### Corollaries of Theorem 1

- **Corollary 1a (Chain Splice and One-Way Overlap Splices).**
  - At $\delta = 0$ ($s = m_{ab} = n_b - m_{bc}$), $\Phi(s)$ is the tridiagonal Chain Splice of `multiletter-local-cycle-compatibility.md` Theorem 6.
  - At $s = m_{ab}$ ($\delta_1 = \delta, \delta_2 = 0$), the **Forward One-Way Overlap Splice** $\Phi_{\mathrm{fwd}} := \Phi(m_{ab})$ is valid iff $\pi_b$ is strictly increasing on $[0, m_{ab})$ (equivalently $\min\operatorname{Des}(\pi_b) \ge m_{ab} - 1$), because $\pi_b$ is already strictly increasing on $P = [0, n_b - m_{bc})$ so (1)–(2) reduce to monotonicity on $P \sqcup M = [0, m_{ab})$ and (3) is vacuous.
  - At $s = n_b - m_{bc}$ ($\delta_1 = 0, \delta_2 = \delta$), the **Backward One-Way Overlap Splice** $\Phi_{\mathrm{bwd}} := \Phi(n_b - m_{bc})$ is valid iff $\pi_b$ is strictly increasing on $[n_b - m_{bc}, n_b)$ (equivalently $\max\operatorname{Des}(\pi_b) \le n_b - m_{bc} - 1$).
- **Corollary 1b (Unconditional $\text{Adj-bin} \subseteq \text{Glob}$ for $\min(n_a, n_c) \le 2$ or $n_b \le 3$).** For every $(n_a, n_b, n_c) \in \mathbb{Z}_{\ge 1}^3$ with $\min(n_a, n_c) \le 2$ or $n_b \le 3$, every $(\pi_a, \pi_b, \pi_c) \in \text{Adj-bin}(n_a, n_b, n_c)$ satisfies the Split-Separation Conditions at an explicit cut $s$, hence lies in $\text{Glob}(n_a, n_b, n_c)$:
  - *$n_b = 1$:* $\operatorname{Des}(\pi_b) = \emptyset$, so $\Phi_{\mathrm{fwd}}$ applies.
  - *$n_b = 2$:* $\pi_b = (1, 0)$, $\operatorname{Des}(\pi_b) = \{0\}$; if $m_{ab} = 1$ or $m_{bc} = 1$, $\Phi_{\mathrm{fwd}}$ or $\Phi_{\mathrm{bwd}}$ applies; if $m_{ab} = m_{bc} = 2$, $s = 1$ has $M_1 = \{0\}, M_2 = \{1\}$ with $\pi_b(1) = 0 < 1 = \pi_b(0)$, so $\Phi(1)$ applies.
  - *$n_b = 3$:* By alphabet-reversal symmetry assume $\pi_b = \mathrm{fwd}_3 = (1, 2, 0)$ ($\operatorname{Des}(\pi_b) = \{1\}$). Then $m_{ab} \in \{2, 3\}$. If $m_{ab} = 2$, $\min\operatorname{Des}(\pi_b) = 1 = m_{ab} - 1$, so $\Phi_{\mathrm{fwd}}$ applies. If $m_{ab} = 3$, then $s = 2$ has $M_2 = \{2\}$ with $\pi_b(2) = 0 < \pi_b(y)$ for all $y \neq 2$ and $\pi_b$ increasing on $[0, 2)$, so $\Phi(2)$ applies.
  - *$n_c \le 2$ (and dually $n_a \le 2$):* If $n_c = 1$, then $m_{bc} = 1$, so $n_b - m_{bc} = n_b - 1$ and $\pi_b$ is strictly increasing on $[n_b - 1, n_b)$ (size $1$), so $\Phi_{\mathrm{bwd}}$ applies. If $n_c = 2$, then $\pi_c = (1, 0)$ has $r_c = 1$ and $m_{bc} \in \{1, 2\}$. If $m_{bc} = 1$, $\Phi_{\mathrm{bwd}}$ applies. If $m_{bc} = 2$, then $m_{bc} = \max(1, n_b - 1 - \min\operatorname{Des}(\pi_b), 1)$ forces $\min\operatorname{Des}(\pi_b) = n_b - 3$. Since $\operatorname{comaj}(\pi_b) \le n_c = 2$ and $n_b - 1 - (n_b - 3) = 2$, $\pi_b$ cannot have a second descent at $n_b - 2$ (which would give $\operatorname{comaj}(\pi_b) = 3 > 2$). Thus $\max\operatorname{Des}(\pi_b) = n_b - 3 = n_b - m_{bc} - 1$, so $\Phi_{\mathrm{bwd}}$ applies. $\square$

---

## Theorem 2 (Exact $\delta = 1$ Pairwise-to-Global Theorem)

**Lemma 2a (Double-Descent Exclusion at $\delta = 1$).** Let $(\pi_a, \pi_b, \pi_c) \in \text{PW-bin}(n_a, n_b, n_c)$ have overlap $\delta = m_{ab} + m_{bc} - n_b = 1$, and set $y^* := m_{ab} - 1 = n_b - m_{bc}$. Then $\{y^* - 1, y^*\}$ cannot both lie in $\operatorname{Des}(\pi_b)$.

*Proof.* Suppose for contradiction that $\{y^* - 1, y^*\} \subseteq \operatorname{Des}(\pi_b)$ (so $1 \le y^* \le n_b - 2$ and $n_b \ge 3$).
- Because $\pi_b$ is strictly increasing on $S_{bb}^{(bc)} = [0, y^*)$ and on $S_{bb}^{(ab)} = [y^* + 1, n_b)$, we have $\operatorname{Des}(\pi_b) = \{y^* - 1, y^*\}$. By Lemma 0 on $B_b$, $\pi_b(0) > 0$ and $\pi_b(n_b - 1) < n_b - 1$; since $\pi_b$ increases on $[0, y^* - 1]$ and $[y^* + 1, n_b - 1]$ with $\pi_b(y^* - 1) > \pi_b(y^*) > \pi_b(y^* + 1)$, the unique preimages of $n_b - 1$ and $0$ must be
  $$\pi_b(y^* - 1) = n_b - 1, \qquad \pi_b(y^* + 1) = 0.$$
- On $S_{ba}^{(ab)} = [0, y^*]$, $\operatorname{std}(\pi_b|_{[0, y^*]})$ has a unique descent, at its last index $y^* - 1 = m_{ab} - 2$. By (C2) for $(\pi_a, \pi_b)$, $\operatorname{std}(\tau_a(\pi_a, m_{ab}))$ has a descent at its last index $m_{ab} - 2$. Write $E_a^{(ab)} = \{e_0 < \dots < e_{m_{ab} - 1}\}$. Since $\tau_a$ fixes $E_a^{(ab)} \cap S_{ab}^{(ab)}$ (hence is strictly increasing there), $\tau_a(e_{m_{ab} - 2}) > \tau_a(e_{m_{ab} - 1})$ forces $e_{m_{ab} - 2} \in S_{aa}^{(ab)}$ and $n_a - 1 \neq e_{m_{ab} - 1}$ (as $\tau_a(e_{m_{ab} - 1}) < n_a - 1$), so $n_a - 1 \in \pi_a(S_{aa}^{(ab)})$. Since $\pi_a$ is strictly increasing on $S_{aa}^{(ab)} = [0, n_a - m_{ab})$,
  $$\pi_a(n_a - m_{ab} - 1) = n_a - 1 \implies n_a - m_{ab} - 1 \in \operatorname{Des}(\pi_a).$$
  As $\pi_a$ increases on $S_{aa}^{(ab)}$, $\min\operatorname{Des}(\pi_a) = n_a - m_{ab} - 1$, i.e. $r_a = m_{ab}$. Symmetrically, from (C1) for $(\pi_b, \pi_c)$, $\pi_c(m_{bc}) = 0$ and $r_c = m_{bc}$.
- Therefore, in the binary realisation of $(\pi_a, \pi_c)$ (given by $\text{PW-bin}$), the exact run count is $m_{ac} = \max(r_a, r_c) = \max(m_{ab}, m_{bc})$. By alphabet-reversal duality ($m_{ab} \leftrightarrow m_{bc}$), assume $m_{ab} \le m_{bc}$, so $m_{ac} = m_{bc}$.
- **Case 1: $m_{ab} < m_{bc}$.** Then $n_a - m_{ac} \le n_a - m_{ab} - 1$, so $n_a - m_{ab} - 1 \notin S_{aa}^{(ac)} = [0, n_a - m_{ac})$, whence $n_a - 1 \notin \pi_a(S_{aa}^{(ac)})$. Thus $n_a - 1$ is the last element of $E_a^{(ac)}$ and satisfies $\tau_a(\pi_a, m_{ac})(n_a - 1) = n_a - 1$, so the last entry of $\operatorname{std}(\tau_a(\pi_a, m_{ac}))$ equals $m_{ac} - 1$. On the other hand, by (C2) for $(\pi_b, \pi_c)$ and $(\pi_a, \pi_c)$ at $m_{ac} = m_{bc}$,
  $$\operatorname{std}(\tau_a(\pi_a, m_{ac})) = \operatorname{std}(\pi_c|_{[0, m_{bc})}) = \operatorname{std}(\tau_b^{\mathrm{up}}(\pi_b, m_{bc})).$$
  Because $\pi_b(y^* - 1) = n_b - 1$ with $y^* - 1 \in S_{bb}^{(bc)} = [0, y^*)$, we have $n_b - 1 \notin E_b^{\mathrm{up}}$, so the unique entry $e^* \in E_b^{\mathrm{up}}$ exiting at $n_b - 1$ lies in $[0, y^*)$. Moreover, $|[0, y^*)| = y^* = m_{ab} - 1 < m_{bc} = |[y^*, n_b)|$, so $E_b^{\mathrm{up}} \cap [y^*, n_b)$ is nonempty; its last element exceeds $e^*$ and exits at a value $< n_b - 1$. Hence the last entry of $\operatorname{std}(\tau_b^{\mathrm{up}}(\pi_b, m_{bc}))$ is strictly less than $m_{bc} - 1$, contradiction.
- **Case 2: $m_{ab} = m_{bc} =: m$.** Then $n_b = 2m - 1$ ($m \ge 2$) and $y^* = m - 1$. By (C1) on $(\pi_a, \pi_b)$, $(\pi_a, \pi_c)$, and $(\pi_b, \pi_c)$ at the common run count $m$,
  $$\operatorname{std}(\tau_b^{\mathrm{down}}(\pi_b, m)) = \operatorname{std}(\pi_a|_{[n_a - m, n_a)}) = \operatorname{std}(\tau_c(\pi_c, m)) = \operatorname{std}(\pi_b|_{[m - 1, 2m - 1)}).$$
  Because $\pi_b(m - 1) > \pi_b(m) = 0$ and $\pi_b$ increases on $[m, 2m - 1)$, the right-hand side has its unique minimum $0$ at index $1$. On the left-hand side, $\pi_b(m) = 0 \in \pi_b(S_{bb}^{(ab)})$ forces $0 \notin E_b^{\mathrm{down}}$, so the unique entry $e_j \in E_b^{\mathrm{down}}$ exiting at $0$ lies in $S_{bb}^{(ab)} = [m, 2m - 1)$. Matching the index of the minimum forces $j = 1$, hence $|E_b^{\mathrm{down}} \cap [0, m)| \le 1$. Since $|S_{bb}^{(ab)}| = m - 1$, $|E_b^{\mathrm{down}} \cap [0, m)| \ge m - (m - 1) = 1$, forcing $|E_b^{\mathrm{down}} \cap [0, m)| = 1$ and $\pi_b([m, 2m - 1)) \subseteq [0, m)$. Writing $E_b^{\mathrm{down}} \cap [0, m) = \{e_0\}$ ($e_0 \ge 1$ since $0 \notin E_b^{\mathrm{down}}$), we get $\tau_b^{\mathrm{down}}(\pi_b, m) = (e_0, \pi_b(m), \dots, \pi_b(2m - 2))$, whose index-0 standardisation value is $e_0$. Comparing with $\pi_b|_{[m - 1, 2m - 1)} = (\pi_b(m - 1), \pi_b(m), \dots, \pi_b(2m - 2))$:
  - If $\pi_b(m - 1) = e_0$, then $\pi_b([0, m - 1)) = [m, 2m - 1)$ strictly increasingly (so $\pi_b(0) = m$), while $\pi_b(m) = 0$, giving a 2-cycle $(0, m)$ in $\pi_b \in \mathrm{Cyc}(2m - 1)$ ($2m - 1 \ge 3$), contradiction.
  - Otherwise $\pi_b(m - 1) \ge m > \max \pi_b([m, 2m - 1))$, so the index-0 standardisation value is $m - 1$, forcing $e_0 = m - 1$. Then $\pi_b([m, 2m - 1)) = [0, m - 1)$ strictly increasingly gives $\pi_b(2m - 2) = m - 2$, while $\pi_b(m - 2) = \pi_b(y^* - 1) = 2m - 2$, giving a 2-cycle $(m - 2, 2m - 2)$ in $\pi_b$, contradiction. $\square$

**Theorem 2 ($\text{PW-bin}_{\delta \le 1} \subseteq \text{Glob}$).** For every $(n_a, n_b, n_c) \in \mathbb{Z}_{\ge 1}^3$ and every $(\pi_a, \pi_b, \pi_c) \in \text{PW-bin}(n_a, n_b, n_c)$ with $\delta = m_{ab} + m_{bc} - n_b \le 1$, at least one of $\Phi_{\mathrm{fwd}}$ or $\Phi_{\mathrm{bwd}}$ constructs a global realisation in $\operatorname{GR}(n_a, n_b, n_c)$ in $O(N)$ time (inducing literally $\Phi_{ab}$ and $\Phi_{bc}$ on the adjacent pairs).

*Proof.* At $\delta = 0$, $\Phi_{\mathrm{fwd}} = \Phi_{\mathrm{bwd}}$ is the Chain Splice (Corollary 1a). At $\delta = 1$ with $y^* = m_{ab} - 1 = n_b - m_{bc}$, Lemma 2a guarantees that either $y^* - 1 \notin \operatorname{Des}(\pi_b)$ (whence $\pi_b$ is strictly increasing on $[0, m_{ab})$ and $\Phi_{\mathrm{fwd}}$ succeeds by Corollary 1a) or $y^* \notin \operatorname{Des}(\pi_b)$ (whence $\pi_b$ is strictly increasing on $[n_b - m_{bc}, n_b)$ and $\Phi_{\mathrm{bwd}}$ succeeds by Corollary 1a). $\square$

---

## Theorem 3 (Universal Single-Descent & Middle-Dominant Pairwise-to-Global Theorem)

**Lemma 3a (Single-Descent Separation Lemma for $\text{PW-bin}$).** Let $(\pi_a, \pi_b, \pi_c) \in \text{PW-bin}(n_a, n_b, n_c)$ with $|\operatorname{Des}(\pi_b)| = 1$, say $\operatorname{Des}(\pi_b) = \{d\}$. If $n_b - m_{bc} \le d \le m_{ab} - 2$, then necessarily
$$\pi_b(m_{ab} - 1) < \pi_b(n_b - m_{bc}).$$

*Proof.* Suppose for contradiction that $\pi_b(m_{ab} - 1) > \pi_b(n_b - m_{bc})$ (equality is impossible as $m_{ab} - 1 \neq n_b - m_{bc}$). Because $\pi_b \in \mathrm{Cyc}(n_b)$ has unique descent $d$, $\pi_b$ is strictly increasing on $[0, d]$ (with $\pi_b(y) > y$, otherwise $\pi_b([0, y]) \subseteq [0, y]$ would give a proper invariant subset) and strictly increasing on $[d + 1, n_b)$ (with $\pi_b(y) < y$); in particular $\pi_b(d) = n_b - 1$ and $\pi_b(d + 1) = 0$.
- Since $d \le m_{ab} - 2$, $1 + \max\operatorname{Des}(\pi_b) = 1 + d < m_{ab}$, so Law L4 on $(\pi_a, \pi_b)$ forces $r_a = m_{ab}$ (i.e. $\min\operatorname{Des}(\pi_a) = n_a - 1 - m_{ab}$). Symmetrically, $d \ge n_b - m_{bc}$ forces $r_c = m_{bc}$. Hence in $(\pi_a, \pi_c)$, $m_{ac} = \max(r_a, r_c) = \max(m_{ab}, m_{bc})$.
- By alphabet-reversal duality ($a \leftrightarrow c$, $m_{ab} \leftrightarrow m_{bc}$, $d \mapsto n_b - 2 - d$, which preserves the condition $\pi_b(m_{ab} - 1) > \pi_b(n_b - m_{bc})$ since $\bar{\pi}_b(m_{bc} - 1) = n_b - 1 - \pi_b(n_b - m_{bc})$ and $\bar{\pi}_b(n_b - m_{ab}) = n_b - 1 - \pi_b(m_{ab} - 1)$), assume without loss of generality that $m_{ab} \le m_{bc}$, so $m_{ac} = m_{bc}$.
- By (C1) on $(\pi_a, \pi_c)$ and $(\pi_b, \pi_c)$ at $m_{ac} = m_{bc}$, we have the common standardisation identity
  $$\operatorname{std}\bigl(\pi_a|_{[n_a - m_{bc},\, n_a)}\bigr) = \operatorname{std}\bigl(\tau_c(\pi_c, m_{bc})\bigr) = \operatorname{std}\bigl(\pi_b|_{[n_b - m_{bc},\, n_b)}\bigr).$$
- **Case 1: $m_{ab} = m_{bc} =: m$.** Combining this identity with (C1) for $(\pi_a, \pi_b)$ at $m$ gives $\operatorname{std}(\tau_b^{\mathrm{down}}(\pi_b, m)) = \operatorname{std}(\pi_b|_{[n_b - m, n_b)})$. Because $d + 1 \le m - 1 < m$, $\pi_b(d + 1) = 0 \notin \pi_b([m, n_b))$, so $0$ is the smallest element of $E_b^{\mathrm{down}}$ and $\tau_b^{\mathrm{down}}(0) = 0$ puts the minimum at index $0$. Yet on the right-hand side, $0 = \pi_b(d + 1)$ lies at relative index $d + 1 - (n_b - m) \ge 1$ (since $n_b - m \le d$), contradiction.
- **Case 2: $m_{ab} < m_{bc}$.** Since $n_b - m_{bc} \le d \le n_b - 2$, $\pi_b|_{[n_b - m_{bc}, n_b)}$ has a unique descent at relative index $d - (n_b - m_{bc})$. By the standardisation identity above, $\pi_a|_{[n_a - m_{bc}, n_a)}$ has a unique descent at absolute index $i^* := n_a - n_b + d$. Because $m_{ab} < m_{bc}$, $\min\operatorname{Des}(\pi_a) = n_a - 1 - m_{ab}$ lies in $[n_a - m_{bc}, n_a - 1)$, forcing $n_a - 1 - m_{ab} = i^* = n_a - n_b + d$, i.e., $m_{ab} + d = n_b - 1$ (so $n_b - m_{ab} = d + 1 \ge 1$), and $\operatorname{Des}(\pi_a) = \{i^*\}$.

  Now apply (C2) for $(\pi_a, \pi_b)$ at $m_{ab}$: $\operatorname{std}(\tau_a(\pi_a, m_{ab})) = \operatorname{std}(\pi_b|_{[0, m_{ab})})$. Since $S_{aa}^{(ab)} = [0, i^*]$ and $S_{ab}^{(ab)} = [i^* + 1, n_a)$, the entry set is $E_a^{(ab)} = [n_a] \setminus \pi_a([0, i^*]) = \pi_a([i^* + 1, n_a)) = \{e_0 < \dots < e_{m_{ab} - 1}\}$. Let $t := |E_a^{(ab)} \cap [0, i^*]|$. Because $\tau_a(e_r) = e_r$ for $r \ge t$ (strictly increasing on $[t, m_{ab})$) while $\operatorname{std}(\pi_b|_{[0, m_{ab})})$ has its unique descent at $d$, we have $t \ge d + 1$. The $t$ exits $X := \{\tau_a(e_0), \dots, \tau_a(e_{t - 1})\}$ equal $S_{ab}^{(ab)} \setminus E_a^{(ab)} = \pi_a([0, i^*]) \cap S_{ab}^{(ab)}$; since $\pi_a$ is strictly increasing on $[0, i^*]$, these are the $t$ largest values of $\pi_a([0, i^*])$, namely
  $$X = \bigl\{\pi_a(i^* - t + 1) < \dots < \pi_a(i^*)\bigr\}.$$
  Set $u := d - (n_b - m_{bc}) \in [0, d]$ and $a_0 := n_a - m_{bc} = i^* - u$ (using $n_b = m_{ab} + d + 1$). Then $u + 1 \le d + 1 \le t$, so $\pi_a(a_0) = \pi_a(i^* - u)$ is the $(u + 1)$-th largest element of $X$. On the $(d + 1)$-element subset $Y := \{\tau_a(e_0) < \dots < \tau_a(e_d)\} \subseteq X$ (strictly increasing because $\pi_b$ increases on $[0, d]$), the $(u + 1)$-th largest element is $\tau_a(e_{d - u}) = \tau_a(e_{n_b - m_{bc}})$. Since $Y \subseteq X$,
  $$\pi_a(a_0) \ge \tau_a(e_{n_b - m_{bc}}).$$
  Because $\tau_a : E_a^{(ab)} \to S_{ab}^{(ab)} = [n_a - m_{ab}, n_a)$ is a bijection and $\operatorname{std}(\tau_a) = \operatorname{std}(\pi_b|_{[0, m_{ab})})$, letting $R := |\{y \in [0, m_{ab}) : \pi_b(y) < \pi_b(n_b - m_{bc})\}|$ gives $\tau_a(e_{n_b - m_{bc}}) = (n_a - m_{ab}) + R$. Hence $\pi_a(a_0) \ge (n_a - m_{ab}) + R$, so
  $$(n_a - 1) - \pi_a(a_0) \le (m_{ab} - 1) - R.$$
  On the other hand, because $\operatorname{Des}(\pi_a) = \{i^*\}$ and $a_0 \le i^*$, every $x < a_0$ satisfies $\pi_a(x) < \pi_a(a_0)$, so all elements of $[0, n_a)$ with $\pi_a(x) > \pi_a(a_0)$ lie in $[a_0, n_a) = [n_a - m_{bc}, n_a)$. By the standardisation identity above, their count $(n_a - 1) - \pi_a(a_0)$ equals $|\{y \in [n_b - m_{bc}, n_b) : \pi_b(y) > \pi_b(n_b - m_{bc})\}|$. Split $[n_b - m_{bc}, n_b) = [n_b - m_{bc}, m_{ab}) \sqcup [m_{ab}, n_b)$:
  - On $[n_b - m_{bc}, m_{ab})$: since $\pi_b$ increases on $[0, n_b - m_{bc}]$, no $y < n_b - m_{bc}$ has $\pi_b(y) > \pi_b(n_b - m_{bc})$, so this contributes $(m_{ab} - 1) - R$.
  - On $[m_{ab}, n_b)$: since $m_{ab} < m_{bc} \le n_b$, $[m_{ab}, n_b)$ has size $n_b - m_{ab} \ge 1$; because $\pi_b$ increases on $[d + 1, n_b)$ and $m_{ab} - 1 \ge d + 1$, every $y \in [m_{ab}, n_b)$ satisfies $\pi_b(y) > \pi_b(m_{ab} - 1) > \pi_b(n_b - m_{bc})$.
  Hence $(n_a - 1) - \pi_a(a_0) = (m_{ab} - 1) - R + (n_b - m_{ab}) \ge (m_{ab} - 1) - R + 1$, contradicting the upper bound above. $\square$

**Theorem 3 (Single-Descent & Middle-Dominant Pairwise-to-Global Theorem).**
1. For every $(n_a, n_b, n_c) \in \mathbb{Z}_{\ge 1}^3$ and every $(\pi_a, \pi_b, \pi_c) \in \text{PW-bin}(n_a, n_b, n_c)$ with $|\operatorname{Des}(\pi_b)| \le 1$, the $O(N)$ Two-Way Split Overlap Splice $\Phi(s)$ at $s = \min(\max(d + 1, n_b - m_{bc}), m_{ab})$ (where $\operatorname{Des}(\pi_b) = \{d\}$, or $s = 1$ for $n_b = 1$) constructs a global realisation in $\operatorname{GR}(n_a, n_b, n_c)$ inducing literally $\Phi_{ab}$ and $\Phi_{bc}$ on the adjacent pairs.
2. For every $(\pi_a, \pi_b, \pi_c) \in \text{Adj-bin}(n_a, n_b, n_c)$,
   $$n_b \cdot |\operatorname{Des}(\pi_b)| = \operatorname{maj}(\pi_b) + \operatorname{comaj}(\pi_b) \le n_a + n_c.$$
   Consequently, whenever $n_b > (n_a + n_c) / 2$ (in particular whenever $n_b > \max(n_a, n_c)$), every $(\pi_a, \pi_b, \pi_c) \in \text{PW-bin}(n_a, n_b, n_c)$ automatically has $|\operatorname{Des}(\pi_b)| \le 1$, and therefore
   $$\text{PW-bin}(n_a, n_b, n_c) \;\subseteq\; \text{Glob}(n_a, n_b, n_c) \qquad \text{for all } n_b > \frac{n_a + n_c}{2}.$$

*Proof.*
1. For $n_b = 1$, Corollary 1b applies. For $n_b \ge 2$ with $\operatorname{Des}(\pi_b) = \{d\}$, if $d \ge m_{ab} - 1$ then $s = m_{ab}$ gives $\Phi_{\mathrm{fwd}}$; if $d \le n_b - m_{bc} - 1$ then $s = n_b - m_{bc}$ gives $\Phi_{\mathrm{bwd}}$. Otherwise $n_b - m_{bc} \le d \le m_{ab} - 2$ and $s = d + 1$: $\pi_b$ is strictly increasing on $P \sqcup M_1 = [0, d]$ and on $M_2 \sqcup Q = [d + 1, n_b)$, so $\max \pi_b(P) < \min \pi_b(M_1)$ and $\max \pi_b(M_2) < \min \pi_b(Q)$ hold automatically, while Lemma 3a yields $\max \pi_b(M_2) = \pi_b(m_{ab} - 1) < \pi_b(n_b - m_{bc}) = \min \pi_b(M_1)$. Hence all three Split-Separation Conditions hold and Theorem 1 applies.
2. In $\text{Adj-bin}(n_a, n_b, n_c)$, binary realisability of $(\pi_a, \pi_b)$ gives $\operatorname{maj}(\pi_b) \le n_a$ and binary realisability of $(\pi_b, \pi_c)$ gives $\operatorname{comaj}(\pi_b) \le n_c$. Summing gives $n_b \cdot |\operatorname{Des}(\pi_b)| \le n_a + n_c < 2 n_b$ whenever $n_b > (n_a + n_c)/2$, forcing $|\operatorname{Des}(\pi_b)| \le 1$, and (1) applies. $\square$

---

## Theorem 4 (Prefix and Suffix Subdivision of $\Phi_{ac}$)

Let $(\pi_a, \pi_c) \in \operatorname{im}(\mathcal{L}_{(n_a, n_c)})$ have unique binary realisation $\Phi_{ac} \in \operatorname{GR}(n_a, n_c)$ and run count $m_{ac}$.
1. **Prefix Subdivision:** For every $n_b$ with $m_{ac} \le n_b \le n_c$, define $\Phi_{\mathrm{pre}} : [N] \to [N]$ ($N = n_a + n_b + n_c$) by:
   - $\Phi_{\mathrm{pre}}(x) = \iota_{n_b}(\Phi_{ac}(x))$ for $x \in [0, n_a)$, where $\iota_{n_b}(u) = u$ if $u < n_a$ and $\iota_{n_b}(u) = u + n_b$ if $u \ge n_a$;
   - $\Phi_{\mathrm{pre}}(n_a + r) = \iota_{n_b}(\Phi_{ac}(n_a + r))$ for $r \in [0, n_b)$;
   - $\Phi_{\mathrm{pre}}(n_a + n_b + z) = n_a + z$ for $z \in [0, n_b)$, and $\Phi_{\mathrm{pre}}(n_a + n_b + z) = \Phi_{ac}(n_a + z) + n_b$ for $z \in [n_b, n_c)$.
   Then $\Phi_{\mathrm{pre}} \in \operatorname{GR}(n_a, n_b, n_c)$ realises $(\pi_a,\, \pi_c|_{[0, n_b)},\, \pi_c)$ in $O(N)$ time (where $\pi_c|_{[0, n_b)}$ is the first-return restriction of $\pi_c$ to its prefix $[0, n_b)$), and its induced map on $B_a \cup B_c$ is literally $\Phi_{ac}$.
2. **Suffix Subdivision (dual):** For every $n_b$ with $m_{ac} \le n_b \le n_a$, applying alphabet-reversal duality to (1) yields $\Phi_{\mathrm{suf}} \in \operatorname{GR}(n_a, n_b, n_c)$ realising $(\pi_a,\, \pi_a|_{[n_a - n_b, n_a)},\, \pi_c)$ in $O(N)$ time, with induced map on $B_a \cup B_c$ literally equal to $\Phi_{ac}$.

*Proof.* For (1): Because $n_b \ge m_{ac}$, every $z \in [n_b, n_c) \subseteq S_{cc}^{(ac)}$ has $\Phi_{ac}(n_a + z) \ge n_a$, so $\Phi_{\mathrm{pre}}$ maps $[n_a + n_b + n_b, N)$ strictly increasingly into $B_c$. Bijectivity onto $B_a \sqcup B_c$ follows because $B_a$ and $B_b \sqcup [n_a + n_b + n_b, N)$ carry all images of $\iota_{n_b} \circ \Phi_{ac}$ bijectively, while $[n_a + n_b, n_a + 2n_b)$ maps bijectively onto $B_b$. Block-monotonicity holds on $B_a$ and $B_b$ (inheriting $\Phi_{ac}$ since $\iota_{n_b}$ is order-preserving) and on $B_c$ (mapping $[0, n_b)$ increasingly onto $B_b < B_c$ and $[n_b, n_c)$ increasingly into $B_c$). Contracting $B_b$ sends $n_a + n_b + z$ ($z < n_b$) via $n_a + z$ directly to $\iota_{n_b}(\Phi_{ac}(n_a + z))$, recovering $\Phi_{ac}$ literally on $B_a \cup B_c$; since $\Phi_{ac}$ is a single $(n_a + n_c)$-cycle and every $n_a + r \in B_b$ is entered from $n_a + n_b + r \in B_c$, $\Phi_{\mathrm{pre}}$ is a single $N$-cycle with local cycles $\pi_a$ on $B_a$, $\pi_c$ on $B_c$, and first-return cycle $\pi_c|_{[0, n_b)}$ on $B_b$ (via the bijection $n_a + r \leftrightarrow n_a + n_b + r$). Part (2) follows by exact order-reversal conjugation. $\square$

---

## Theorem 5 (Refutation of $\text{Adj-bin} \subseteq \text{Glob}$ and $\text{Adj-bin} \cap \text{PMC} \not\subseteq \text{Glob}$)

1. **Exact minimal failure ($N = 18$, $\delta = 1$, double-descent obstruction):** For every ternary Parikh vector $\mathbf{n} \in \mathbb{Z}_{\ge 1}^3$ with total length $N \le 17$ (and unconditionally whenever $\min(n_a, n_c) \le 2$ or $n_b \le 3$), $\text{Adj-bin}(\mathbf{n}) \subseteq \text{Glob}(\mathbf{n})$. At exact minimal length $N = 18$, $\text{Adj-bin}(5, 6, 7) \not\subseteq \text{Glob}(5, 6, 7)$ (and dually on $(7, 6, 5)$), with **exactly two** counterexamples on $(5, 6, 7)$:
   - **Ex. 1:** $\pi_a = (2, 4, 1, 0, 3)$, $\pi_b = (1, 5, 3, 0, 2, 4)$, $\pi_c = (6, 2, 4, 5, 0, 1, 3)$, with binary witnesses $w_{ab} = \texttt{aabaabbbabb}$ ($m_{ab} = 3$) and $w_{bc} = \texttt{bbbccbccbcbcc}$ ($m_{bc} = 4$), overlap $\delta = 1$, and double descent $\operatorname{Des}(\pi_b) = \{1, 2\} = \{y^* - 1, y^*\}$;
   - **Ex. 2:** $\pi_a = (2, 4, 3, 1, 0)$, $\pi_b = (2, 5, 4, 0, 1, 3)$, $\pi_c = (3, 6, 4, 5, 0, 1, 2)$, with binary witnesses $w_{ab} = \texttt{aababbaabbb}$ ($m_{ab} = 3$) and $w_{bc} = \texttt{bbcbccbbccbcc}$ ($m_{bc} = 4$), overlap $\delta = 1$, and double descent $\operatorname{Des}(\pi_b) = \{1, 2\} = \{y^* - 1, y^*\}$.
2. **Stronger separation ($\text{Adj-bin} \cap \text{PMC} \not\subseteq \text{Glob}$):** Both $(5, 6, 7)$ counterexamples also belong to $\text{PMC}(5, 6, 7)$, witnessed explicitly by ternary primitive necklaces in $\mathcal{N}_{\mathrm{prim}}(5, 6, 7)$:
   - Ex. 1: $(\pi_a, \pi_b, *)$ by $\texttt{aabaacccccccbbbabb}$, $(*, \pi_b, \pi_c)$ by $\texttt{aaaaabbccbccbcbccb}$, $(\pi_a, *, \pi_c)$ by $\texttt{aabccbaaccbccbacbb}$;
   - Ex. 2: $(\pi_a, \pi_b, *)$ by $\texttt{aababbaacccccccbbb}$, $(*, \pi_b, \pi_c)$ by $\texttt{aaaaabcbccbbccbccb}$, $(\pi_a, *, \pi_c)$ by $\texttt{aabacbccbbaaccbccb}$.
3. **Sharpness of Lemma 3a (single-descent $\text{Adj-bin} \cap \text{PMC}$ failure at $N = 19$):** On $(6, 5, 8)$, the triple $\pi_a = (3, 5, 0, 1, 2, 4)$, $\pi_b = (1, 4, 0, 2, 3)$ ($\operatorname{Des}(\pi_b) = \{1\}$, single descent!), $\pi_c = (1, 4, 5, 6, 7, 0, 2, 3)$ lies in $\text{Adj-bin}(6, 5, 8) \cap \text{PMC}(6, 5, 8)$ (binary witnesses $w_{ab} = \texttt{aabaabbabab}$ with $m_{ab} = 4$, $w_{bc} = \texttt{bcbcbccbccbcc}$ with $m_{bc} = 5$, $\delta = 4$; ternary PMC witnesses $\texttt{aabaaccccccccbbabab}$, $\texttt{aaaaaacbcbccbccbccb}$, $\texttt{aacbccbbaaccbaccacb}$) and exhibits the exact single-descent reversal $\pi_b(m_{ab} - 1) = 2 > 1 = \pi_b(n_b - m_{bc})$ excluded from $\text{PW-bin}$ by Lemma 3a, yet has **empty global fibre**.

*Certification.*
- **Minimality ($N \le 17$):** Every $(n_a, n_b, n_c)$ with $\min(n_a, n_c) \le 2$ or $n_b \le 3$ is covered algebraically by Corollary 1b. Every remaining vector with $n_a, n_c \ge 3$, $n_b \ge 4$, and $N \le 18$ satisfies $n_a + n_b \le 15$ and $n_b + n_c \le 15$ and is exhaustively verified in `verify_all.py` V5: 0 failures across 2,049 $\text{Adj-bin}$ triples for $N \le 17$, and uniquely Ex. 1 and Ex. 2 on $(5, 6, 7)$ (plus their two reversal duals on $(7, 6, 5)$) at $N = 18$.
- **Dual empty-fibre certificates (`verify_all.py` V6):** Global unrealisability of Ex. 1, Ex. 2, and Ex. 3 is independently certified by both `direct_bwt_solver` (6,641 / 6,945 / 8,943 search nodes) and `block_flow_solver_ternary` (47,125 / 47,125 / 61,922 target partitions across all balanced strongly-connected transition matrices). In particular, for Ex. 1, the 347 global solutions of $(\pi_a, \pi_b, *)$ and 49 global solutions of $(*, \pi_b, \pi_c)$ in $(5, 6, 7)$ share only two $b$-gap Parikh profiles — `((2,0),(2,0),(1,1),(0,2),(0,2),(0,2))` and `((1,0),(1,0),(1,1),(1,2),(1,2),(0,2))` — on which $\pi_a$ and $\pi_c$ force conflicting letter orders inside the mixed gaps (e.g. `('aa','aa','ca','cc','cc','cc')` vs `('aa','aa','ac','cc','cc','cc')`).

---

## Narrowed open frontier for $\text{PW-bin} \subseteq \text{Glob}$

Theorems 1–4 refute the $\text{Adj-bin} \subseteq \text{Glob}$ half of Conjecture 8 of `multiletter-local-cycle-compatibility.md` while proving $\text{PW-bin} \subseteq \text{Glob}$ in all $\delta \le 1$, all $|\operatorname{Des}(\pi_b)| \le 1$, and all middle-dominant ($n_b > (n_a + n_c)/2$) regimes. Any hypothetical ternary counterexample to $\text{PW-bin}(\mathbf{n}) \subseteq \text{Glob}(\mathbf{n})$ must simultaneously satisfy:
1. $\delta = m_{ab} + m_{bc} - n_b \ge 2$;
2. $|\operatorname{Des}(\pi_b)| \ge 2$ (hence $n_b \le (n_a + n_c)/2$, with $n_b \ge 4$ and $n_a, n_c \ge 3$);
3. no cut $s \in [n_b - m_{bc}, m_{ab}]$ satisfies the Split-Separation Conditions; and
4. neither $\pi_b = \pi_c|_{[0, n_b)}$ ($m_{ac} \le n_b \le n_c$) nor $\pi_b = \pi_a|_{[n_a - n_b, n_a)}$ ($m_{ac} \le n_b \le n_a$).

In `verify_all.py` V8, 0 counterexamples to $\text{PW-bin} \subseteq \text{Glob}$ exist across 7,928 ternary $\text{PW-bin}$ triples in 23 large Parikh vectors up to $N = 30$ (with 7,866/7,928 = 99.22% solved directly in $O(N)$ by Theorems 1 and 4, and all 62 remaining triples at $(11, 6, 11)$ and $(12, 6, 12)$ realised globally) and across 271 quaternary $\text{PW-bin}$ quadruples up to $N = 24$ ($(6,6,6,6)$, $(7,5,5,7)$).
