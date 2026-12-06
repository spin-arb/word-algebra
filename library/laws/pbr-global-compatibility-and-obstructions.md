```toml
id = "pbr-global-compatibility-and-obstructions"
kind = "law"
notation = "GR(n), L_n, Glob(n), PW-bin(n) (= PBR(n)), Adj-bin(n), PMC(n), m_ab, m_bc, m_ac, E_a(m), E_c(m), Des, maj, comaj, cdes, casc"
standing = "independently-proved"   # Laws L1-L6 independently proved (unchecked by a second reader; L1 infinite family uses a certified 35-case finite base box); interior PW-bin => Glob remains conjecture
statement = "In the Gessel-Reutenauer / BWT local first-return cyclic-order setting for k >= 3: (L1) adjacent binary realisability does NOT imply global realisability, even jointly with pairwise marginal compatibility (Adj-bin cap PMC not subset Glob), with exact minimal ternary length N = 18 uniquely on (5,6,7) and (7,6,5) (2 triples each, overlap d = 1), extending to a proved 2-parameter infinite family on (5+s, 6, 7+t) for all s, t >= 0 and a unimodal (|Des(pi_b)| = 1) witness at (8,5,8); (L2) every Adj-bin triple satisfies |Des(pi_b)| <= floor((n_a + n_c)/n_b) and every (rev_m, pi_b, fwd_m) in Adj-bin(m, n_b, m) satisfies n_b >= 2m - 4 > 2m - 5; (L3-L5) every ternary PW-bin triple satisfies m_ac <= max(m_ab, m_bc) <= n_b and is constructively globally realisable at the saturation boundary m_ac = n_b, whenever E_c(m_ac) = id with m_ac <= m_ab (or dual E_a(m_ac) = id with m_ac <= m_bc, without requiring the third pair), whenever pi_b is an all-ones subinterval contraction of pi_c or pi_a, and for all diagonal PW-bin tuples (pi,...,pi) across all k >= 3; (L6) Extreme-Rank Run Contraction preserves block-monotonicity and all other local cycles."
hypotheses = ["A = {a_1 < ... < a_k} finite totally ordered alphabet (k >= 2)", "Parikh vector n = (n_1, ..., n_k) in Z_{>= 1}^k with total length N = sum_r n_r", "Primitive necklaces identified with block-monotone single N-cycles Phi in GR(n) under the Gessel-Reutenauer / BWT bijection"]
sources = [
  "I. M. Gessel and C. Reutenauer (1993), Counting permutations with given cycle structure and descent set, J. Combin. Theory Ser. A 64(2): 189-215 (bibliographic foundation; exact printed theorem numbers not re-read)",
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino (2007), An extension of the Burrows-Wheeler transform, Theor. Comput. Sci. 387(3): 298-312 (bibliographic foundation)",
  "Internal dependencies: library/laws/local-cyclic-order-realisability.md, library/laws/multi-letter-local-cyclic-compatibility.md, library/laws/multiletter-local-cycle-compatibility.md (pins recorded in investigation log)"
]
dependencies = [
  "library/laws/local-cyclic-order-realisability.md",
  "library/laws/multi-letter-local-cyclic-compatibility.md",
  "library/laws/multiletter-local-cycle-compatibility.md",
  "library/constructions/overlap-splice-and-compatibility-assembly.md"
]
evidence = [
  "research/transformations-and-realisations/pbr-global-compatibility-and-assembly/README.md",
  "research/transformations-and-realisations/pbr-global-compatibility-and-assembly/assembly.py",
  "research/transformations-and-realisations/pbr-global-compatibility-and-assembly/verify_all.py",
  "research/transformations-and-realisations/pbr-global-compatibility-and-assembly/results.txt",
  "research/transformations-and-realisations/pbr-global-compatibility-and-assembly/findings.tsv"
]
```

# Pairwise vs. Adjacent Binary Realisability, Higher-Order Obstructions, and Constructive Overlap Assembly

## Setting and notation

Let $A = \{a_1 < \dots < a_k\}$ be a finite totally ordered alphabet and $\mathbf{n} = (n_1, \dots, n_k) \in \mathbb{Z}_{\ge 1}^k$ a Parikh vector of length $N = \sum_{r=1}^k n_r$. Partition $[N] = \{0, \dots, N-1\}$ into consecutive first-letter blocks $B_1, \dots, B_k$ ($|B_r| = n_r$). Let $\operatorname{GR}(\mathbf{n})$ denote the set of single $N$-cycles $\Phi \in S_N$ strictly increasing on each $B_r$ (in bijection with primitive necklaces $\mathcal{N}_{\mathrm{prim}}(\mathbf{n})$), and let $\mathcal{L}_{\mathbf{n}}(\Phi) = (\pi_1, \dots, \pi_k) \in \prod_r \mathrm{Cyc}(n_r)$ be the tuple of standardised local first-return cycles.

For $\pi \in \mathrm{Cyc}(m)$, set $\operatorname{Des}(\pi) = \{i \in \{0, \dots, m-2\} : \pi(i) > \pi(i+1)\}$, $\operatorname{maj}(\pi) = \sum_{i \in \operatorname{Des}(\pi)} (i+1)$, $\operatorname{comaj}(\pi) = \sum_{i \in \operatorname{Des}(\pi)} (m-1-i)$, $\operatorname{cdes}(\pi) = |\{i : \pi(i) < i\}|$, and $\operatorname{casc}(\pi) = |\{i : \pi(i) > i\}|$. For a binary-realisable pair $(\pi_a, \pi_b) \in \operatorname{im}(\mathcal{L}_{(n_a, n_b)})$, let $m_{ab}$ be its unique binary run count and $\Phi_{ab}$ its unique binary block-monotone cycle (Theorem 1 of `multiletter-local-cycle-compatibility.md`); let $E_a(m) \in S_m$ be the standardised exit permutation from $[n_a] \setminus \pi_a([0, n_a - m))$ through $S_{aa} = [0, n_a - m)$ to $[n_a - m, n_a)$, and $E_c(m) \in S_m$ the standardised exit permutation from $[n_c] \setminus \pi_c([m, n_c))$ through $S_{cc} = [m, n_c)$ to $[0, m)$.

Recall the compatibility classes for $\boldsymbol{\pi} = (\pi_1, \dots, \pi_k)$ ($k \ge 3$):
- $\text{Glob}(\mathbf{n}) = \operatorname{im}(\mathcal{L}_{\mathbf{n}})$;
- $\text{PW-bin}(\mathbf{n})$ (= $\text{PBR}(\mathbf{n})$): $(\pi_c, \pi_d) \in \operatorname{im}(\mathcal{L}_{(n_c, n_d)})$ for all $1 \le c < d \le k$;
- $\text{Adj-bin}(\mathbf{n})$: $(\pi_c, \pi_{c+1}) \in \operatorname{im}(\mathcal{L}_{(n_c, n_{c+1})})$ for all $1 \le c \le k - 1$;
- $\text{PMC}(\mathbf{n})$: every pair $(\pi_c, \pi_d)$ ($c < d$) occurs in $\operatorname{im}(\mathcal{L}_{\mathbf{n}})$ for some $\Phi^{(c,d)} \in \operatorname{GR}(\mathbf{n})$.

This record resolves the stronger half ($\text{Adj-bin} \subseteq \text{Glob}$) of Conjecture 8 of `multiletter-local-cycle-compatibility.md` in the **negative**, proves four constructive overlap assembly laws covering 99.7% of all $N \le 21$ ternary $\text{PW-bin}$ triples in $O(N)$ time (100% with Monotone Middle-Letter Insertion), and sharply narrows the remaining open interior regime of $\text{PW-bin} \subseteq \text{Glob}$.

---

## Summary of laws and standing

All complete proofs (`P1`–`P7`) live in [the investigation log](../../research/transformations-and-realisations/pbr-global-compatibility-and-assembly/README.md) and all deterministic checks (`V1`–`V10`, 5.79 s, 0 failures) live in `verify_all.py` / `results.txt`. Every independent proof below is currently unchecked by a second reader.

| Law | Statement | Standing | Proof / Evidence |
|---|---|---|---|
| **L1. Refutation of $\text{Adj-bin} \subseteq \text{Glob}$ and $\text{Adj-bin} \cap \text{PMC} \subseteq \text{Glob}$ ($N = 18$ minimal; infinite family)** | For ternary $\mathbf{n}$ with $N \le 17$, $\text{Adj-bin}(\mathbf{n}) \subseteq \text{Glob}(\mathbf{n})$. At exact minimal length $N = 18$, $(5, 6, 7)$ and its dual $(7, 6, 5)$ each have exactly $2$ triples in $(\text{Adj-bin} \cap \text{PMC}) \setminus \text{Glob}$ (overlap $d = 1$). Extending $(5, 6, 7)$ gives a 2-parameter infinite family $(\pi_a^{(s)}, \pi_b, \pi_c^{(t)}) \in (\text{Adj-bin} \cap \text{PMC}) \setminus (\text{Glob} \cup \text{PW-bin})$ on $(5+s, 6, 7+t)$ for all $s, t \ge 0$. A unimodal ($|\operatorname{Des}(\pi_b)| = 1$) counterexample exists at $(8, 5, 8)$ ($N = 21$, $d = 4$). | `independently-proved` (infinite family via Extreme-Rank Run Contraction + Law 2 cutoffs + certified 35-case finite base box) + `computational-evidence` (exact minimality $N \le 18$) | Proof P3; `V1`–`V3` (4,029 $N \le 17$ triples checked; 35-case base box 220,235 nodes). |
| **L2. `Adj-bin` descent-count bound & middle-catalysis separation** | Every $(\pi_a, \pi_b, \pi_c) \in \text{Adj-bin}(n_a, n_b, n_c)$ ($n_b \ge 2$) satisfies $|\operatorname{Des}(\pi_b)| \le \lfloor (n_a + n_c)/n_b \rfloor$ (from $\operatorname{maj}(\pi_b) + \operatorname{comaj}(\pi_b) = |\operatorname{Des}(\pi_b)| \cdot n_b$), giving a 2-line proof of $\text{Adj-bin} = \emptyset$ when $n_b > n_a + n_c$, unimodality ($|\operatorname{Des}(\pi_b)| = 1$) when $n_a + n_c < 2 n_b$, and unique marginal fibres on $(n, n, n)$ when $|\operatorname{Des}(\pi_b)| = 2$. Moreover, $(\mathrm{rev}_m, \pi_b, \mathrm{fwd}_m) \in \text{Adj-bin}(m, n_b, m)$ ($m \ge 3$) forces $n_b \ge 2m - 4 > 2m - 5$. | `independently-proved` | Proof P1; `V4` (937 middle cycles; $m = 3..8$). |
| **L3. Run-count bound & Saturation Boundary Theorem for `PW-bin`** | Every $(\pi_a, \pi_b, \pi_c) \in \text{PW-bin}(n_a, n_b, n_c)$ satisfies $m_{ac} \le \max(m_{ab}, m_{bc}) \le n_b$. At the saturation boundary $m_{ac} = n_b$, $(\pi_a, \pi_b, \pi_c) \in \text{Glob}(n_a, n_b, n_c)$ via the $O(N)$ uniform middle-letter lift $ac \mapsto abc$ ($m_{ab} = n_b$) or $ca \mapsto cba$ ($m_{bc} = n_b$) on $w_{ac}$. | `independently-proved` | Proof P4; `V9` (1,372/5,078 overlap triples at $N \le 21$). |
| **L4. Exit-Identity Bridge Splice Theorem** | If $(\pi_a, \pi_b)$ and $(\pi_a, \pi_c)$ are binary-realisable with $m_{ac} \le m_{ab}$ and $E_c(m_{ac}) = \mathrm{id}_{m_{ac}}$ (no hypothesis on $(\pi_b, \pi_c)$), then $(\pi_a, \pi_b, \pi_c) \in \text{Glob}(n_a, n_b, n_c)$ via an $O(N)$ block-monotone cycle $\Phi$ with $M_{bc} = M_{ca} = 0$ satisfying $\Phi|_{B_a \cup B_b} = \Phi_{ab}$ identically (and alphabet-reversal dual `c3` when $m_{ac} \le m_{bc}$ and $E_a(m_{ac}) = \mathrm{id}_{m_{ac}}$). | `independently-proved` | Proof P5; `V6` (152 `c4` + 165 `c3` including 197 non-PBR triples), `V9` (4,469/5,078 = 88.0% of $N \le 21$ overlap `PW-bin`). |
| **L5. Monotone Middle-Letter Insertion (`c3`/`c4`-Lift), All-Ones Contraction, and Universal Diagonal Realisability** | Inserting weakly decreasing positive $b$-runs $(r_0 \ge \dots \ge r_{m-1})$ into `ac` and $(s_0 \ge \dots \ge s_{t-1})$ into the first $t \le n_c - m$ `cc` transitions of $w_{ac}$ yields a primitive ternary necklace preserving $(\pi_a, \pi_c)$ identically with $w|_{\{a,c\}} = w_{ac}$, $M_{ba} = M_{ac} = 0$, and an exact closed-form $\pi_b(w)$. Specialising to all-ones proves $\text{Glob}$ whenever $m_{ac} \le n_b \le n_c$ and $\pi_b = \operatorname{std}(\pi_c|_{B_c \setminus \pi_c([n_b, n_c))})$ (or dual). For every $k \ge 3$, every diagonal $\text{PW-bin}$ tuple $(\pi, \dots, \pi) \in \text{Glob}(n, \dots, n)$ via $a \mapsto a_1,\; b \mapsto a_2 \cdots a_k$ (and 6 distinct ternary lifts for $k = 3, n \ge 2$). | `independently-proved` (construction & diagonal/all-ones laws); delimiting boundary of `c3`/`c4`-Lift at $(8, 10, 9)$ & $(9, 12, 9)$ (`c2` succeeds) | Proofs P6–P7; `V7`–`V10` (covers 100% of all 8,040 $N \le 21$ `PW-bin` triples together with Chain Splice & L4). |
| **L6. Extreme-Rank Run Contraction Law** | For any $\Phi \in \operatorname{GR}(n_1, \dots, n_k)$ ($k \ge 2$), contracting rank $0$ when $n_1 \ge 2$ and $\Phi(0) = 1$ (or rank $N-1$ when $n_k \ge 2$ and $\Phi(N-1) = N-2$) produces a valid block-monotone $(N-1)$-cycle preserving all other local cycles and contracting the extreme block's local cycle by removing rank $0$ (resp. $n_k - 1$). | `independently-proved` | Proof P2; `V5` (1,072 contractions verified). |
| **Remaining $\text{PW-bin} \subseteq \text{Glob}$ (interior overlap regime)** | Whether every $\text{PW-bin}(\mathbf{n})$ tuple in the remaining interior overlap regime ($m_{ab} + m_{bc} > n_b$, $m_{ac} < n_b$, $E_a(m_{ac}) \neq \mathrm{id}$, $E_c(m_{ac}) \neq \mathrm{id}$, not an all-ones contraction) lies in $\text{Glob}(\mathbf{n})$, and whether every ternary $\text{PW-bin}$ triple admits a 2-off-diagonal-zero realisation. | `conjecture` + `computational-evidence` | 0 counterexamples across all 8,040 $N \le 21$ ternary `PW-bin` triples (`V9`), 149 $k = 4$ overlap tuples up to $(6,6,6,6)$ (`V10`), and >4,000 targeted high-overlap ternary triples up to $N = 30$; 100% 2-off-diagonal-zero sparse coverage on all tested vectors including $(8,10,9)..(9,12,9)$. |

---

## Key explicit witnesses

### 1. Minimal $\text{Adj-bin} \cap \text{PMC} \setminus \text{Glob}$ obstruction ($N = 18$) and infinite 2-parameter family

On $(5 + s, 6, 7 + t)$ ($s, t \ge 0$), take:
$$\pi_a^{(s)} = (1, \dots, s,\; s+2, s+4, s+1, 0, s+3), \quad \pi_b = (1, 5, 3, 0, 2, 4), \quad \pi_c^{(t)} = (6+t, 2, 4, 5, 0, 1, 3, 6, \dots, 5+t).$$
- **Binary witnesses:** $w_{ab}^{(s)} = a^{2+s} b a^2 b^3 a b^2$ ($m_{ab} = 3$), $w_{bc}^{(t)} = b^3 c^{2+t} b c^2 b c b c^2$ ($m_{bc} = 4$; overlap $d = 1$).
- **Ternary PMC witnesses in $(5+s, 6, 7+t)$:** $W_{ab}^{(s,t)} = a^{2+s} b a^2 c^{7+t} b^3 a b^2$, $W_{bc}^{(s,t)} = a^{5+s} b^3 c^{2+t} b c^2 b c b c^2$, and $W_{ac}^{(s,t)} = a^{2+s} b c^2 b a^2 c^{2+t} b c^2 b a c b^2$.
- **Non-PBR certificate:** $r_{\mathrm{lo}}(\pi_a^{(s)}, \pi_c^{(t)}) = 4$, yet $E_a(4) = (1, 0, 2, 3) \neq (3, 0, 1, 2) = \operatorname{std}(\pi_c^{(t)}|_{[0, 4)})$, violating (C2) for every $s, t \ge 0$.
- **Global impossibility:** Minimal-counterexample induction via L6 reduces any counterexample with $s \ge 1$ (resp. $t \ge 1$) to $M_{aa} = 0$ (resp. $M_{cc} = 0$); Law 2 (`casc`/`cdes`) forces $s \le 6$ and $t \le 4$; all 35 constrained base-box cases are certified empty (`V2`).

At $(5, 6, 7)$ ($s = t = 0$), the unique second failing triple is $\pi_a = (2, 4, 3, 1, 0)$, $\pi_b = (2, 5, 4, 0, 1, 3)$, $\pi_c = (3, 6, 4, 5, 0, 1, 2)$ (also $\text{Adj-bin} \cap \text{PMC} \setminus \text{Glob}$, $d = 1$).

### 2. Unimodal ($|\operatorname{Des}(\pi_b)| = 1$) $\text{Adj-bin} \cap \text{PMC} \setminus \text{Glob}$ witness ($N = 21$)

On $(8, 5, 8)$: $\pi_a = (4, 5, 7, 0, 1, 2, 3, 6)$, $\pi_b = (1, 2, 4, 0, 3)$ ($\operatorname{Des}(\pi_b) = \{2\}$), $\pi_c = (1, 3, 4, 7, 0, 2, 5, 6)$ ($m_{ab} = 5, m_{bc} = 4, d = 4$). Both adjacent pairs are binary-realisable (`aabaabaababab`, `bbcbcbccccbcc`), all three pairs are marginally compatible in $(8, 5, 8)$, $(\pi_a, \pi_c)$ is not binary-realisable, and the global fibre is empty (`V3`, 6,863 nodes).

### 3. Delimiting boundary of Monotone `c3`/`c4`-Lift

On $(8, 10, 9)$ with $\pi_a = (1,2,5,7,0,3,4,6)$, $\pi_b = (3,5,6,7,8,9,0,1,2,4)$, $\pi_c = (6,4,5,7,8,0,1,2,3)$ (and similarly on $(9, 12, 9)$), the triple lies in $\text{PW-bin}$ ($m_{ab} = 6, m_{bc} = 5, m_{ac} = 5$), yet admits **no** realisation in `c3` ($M_{ba} = M_{ac} = 0$), `c4` ($M_{bc} = M_{ca} = 0$), `c1` ($M_{ab} = M_{ca} = 0$), or tridiagonal ($M_{ac} = M_{ca} = 0$) transition support. It **is** realised in `c2` ($M_{ac} = M_{cb} = 0$, e.g. `aaababbccabbcabccabbccabbcc`), demonstrating that a complete proof of $\text{PW-bin} \subseteq \text{Glob}$ must incorporate the outer-insertion `c2`/`c1` channel (or an overlap-bypass splice) alongside `c3`/`c4` (`V10`).

---

## Updated multi-letter compatibility hierarchy ($k \ge 3$)

Combining PRs #16, #18, #21, and this record:
$$\text{Glob-mono} \;\subsetneq\; \text{Glob-sub} \;\subsetneq\; \text{PW-bin} \;\subseteq^?\; \text{Glob},$$
while
$$\text{Adj-bin} \not\subseteq \text{Glob}, \qquad \text{Adj-bin} \cap \text{PMC} \not\subseteq \text{Glob} \quad (N = 18\text{ exact minimum}), \qquad \text{Glob} \not\subseteq \text{Adj-bin} \quad (N = 5).$$
Thus $\text{PW-bin}$ is strictly stronger than $\text{Adj-bin} \cap \text{PMC}$: the non-adjacent binary condition $(\pi_a, \pi_c) \in \operatorname{im}(\mathcal{L}_{(n_a, n_c)})$ is genuinely load-bearing for global realisability in the overlap regime $m_{ab} + m_{bc} > n_b$.

---

## Open problems

1. **Full proof or refutation of $\text{PW-bin} \subseteq \text{Glob}$ in the interior overlap regime:** Settle whether the remaining interior overlap cases (not covered by Chain Splice, L3, L4, or L5) always admit a global realisation — in particular, formalise the `c2`/`c1` outer-insertion splice witnessed at $(8, 10, 9)$ and $(9, 12, 9)$ and test whether every ternary $\text{PW-bin}$ triple admits a 2-off-diagonal-zero realisation.
2. **Sharpness of $|\operatorname{Des}(\pi_b)| = 1$ in $\text{PW-bin}$ when $n_b > \min(n_a, n_c)$:** Across all tested vectors with $n_a < n_b$, $\text{PW-bin}(n_a, n_b, n_c)$ contained $0$ triples with $|\operatorname{Des}(\pi_b)| \ge 2$ (even when $\text{Adj-bin}$ had hundreds); prove or refute whether $n_b > \min(n_a, n_c)$ forces $|\operatorname{Des}(\pi_b)| = 1$ throughout $\text{PW-bin}$.
3. **Overlap run-count rigidity:** Across all 5,078 ternary $\text{PW-bin}$ overlap triples with $N \le 21$ (and all tested vectors up to $N = 30$), $m_{ab} + m_{bc} > n_b$ always forced $m_{ac} \in \{m_{ab}, m_{bc}\}$; determine whether this holds for all ternary $\text{PW-bin}$ overlap triples.
