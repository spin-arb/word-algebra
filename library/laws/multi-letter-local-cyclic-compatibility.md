```toml
id = "multi-letter-local-cyclic-compatibility"
kind = "law"
notation = "GR(n), Phi_n, rho_r(sigma), <_r, cdes, casc, rev_m, fwd_m, PBR, PMC, ITBM"
standing = "independently-proved"  # see 'Standing by part'; PBR => Global remains conjecture
statement = "For k >= 3 ordered letters in the Gessel-Reutenauer / BWT setting: (1) local return cycles obey the Return-Word Descent-Code characterisation and the Master Cyclic-Descent Transition Isomorphism rho_a|_I ~= rho_b|_{sigma(I)}; (2) pairwise marginal compatibility does not imply global realisability (exact minimum ternary length n = 11 on (3,5,3)), global realisability does not imply pairwise binary realisability (third-letter catalysis), and pairwise binary realisability does not imply all-pairs induced two-block monotonicity (n = 9 on (3,3,3)); (3) the binary-forbidden anti-monotone pair (rev_m, fwd_m) on (m,m) (m >= 3) has exact catalysis threshold m - 2 at extremal alphabet positions and 2m - 5 at the middle position."
hypotheses = ["A = {a_1 < ... < a_k} finite totally ordered", "Parikh vector n = (n_1, ..., n_k) with n_r >= 1", "primitive necklaces identified with single n-cycles sigma in GR(n) increasing on each first-letter block B_r"]
sources = ["Gessel & Reutenauer (1993), J. Combin. Theory Ser. A 64(2): 189-215 (bibliographic metadata; bijection foundation)", "Mantaci, Restivo, Rosone & Sciortino (2007), Theor. Comput. Sci. 387(3): 298-312 (bibliographic metadata; BWT standard permutation)", "Lothaire trilogy: cow ch. 5 & 10, acow ch. 2 & 11, appcw ch. 2 & 9 (background context; printed locators not used as proof premises)", "Provenance of motivating question: lmmx/mibz2 docs/journal/2026-12-05-algebra-of-computational-structures/parallel-research-directions-decision.md"]
dependencies = ["library/constructions/local-cyclic-block-refinement.md"]
evidence = ["research/transformations-and-realisations/multi-letter-cyclic-order-gluing/README.md", "research/transformations-and-realisations/multi-letter-cyclic-order-gluing/gluing.py", "research/transformations-and-realisations/multi-letter-cyclic-order-gluing/verify_all.py", "research/transformations-and-realisations/multi-letter-cyclic-order-gluing/results.txt"]
```

# Multi-letter compatibility, catalysis, and obstructions of local first-return cyclic orders

## Setting and notation

Let $A = \{a_1 < \dots < a_k\}$ be a finite totally ordered alphabet and $\mathbf{n} = (n_1, \dots, n_k) \in \mathbb{Z}_{>0}^k$ a Parikh vector of length $n = \sum_{r=1}^k n_r$. Partition $[n] = \{0, \dots, n-1\}$ into consecutive first-letter blocks $B_1, \dots, B_k$ ($|B_r| = n_r$). Let $\operatorname{GR}(\mathbf{n})$ be the set of single $n$-cycles $\sigma \in S_n$ strictly increasing on each block $B_r$. Under the Gessel–Reutenauer bijection (BWT forward shift / FL-mapping), $\operatorname{GR}(\mathbf{n})$ corresponds bijectively to primitive necklaces $\mathcal{N}_{\mathrm{prim}}(\mathbf{n})$.

For each letter $r$, let $\rho_r(\sigma) \in C_{n_r}$ be the order-preserving standardisation to $[n_r]$ of the first-return map $\sigma|_{B_r}$, and let $\Phi_{\mathbf{n}}(\sigma) = (\rho_1(\sigma), \dots, \rho_k(\sigma))$. For a single cycle $\rho \in C_m$, define $\operatorname{Des}(\rho) = \{i \in \{0, \dots, m-2\} : \rho(i) > \rho(i+1)\}$, $\operatorname{cdes}(\rho) = |\{i \in [m] : i > \rho(i)\}|$, and $\operatorname{casc}(\rho) = |\{i \in [m] : i < \rho(i)\}|$. Write
$$\rho_m^{\mathrm{rev}} = (0, m-1, m-2, \dots, 1), \qquad \rho_m^{\mathrm{fwd}} = (0, 1, 2, \dots, m-1).$$

Three distinct multi-letter compatibility conditions arise for a target profile $\boldsymbol{\rho} = (\rho_1, \dots, \rho_k)$ at $\mathbf{n}$ ($k \ge 3$):
- **All-ITBM realisability:** $\exists \sigma \in \Phi_{\mathbf{n}}^{-1}(\boldsymbol{\rho})$ such that every induced two-block first-return map $\sigma|_{B_r \cup B_s}$ ($r < s$) is block-increasing on $B_r$ and $B_s$.
- **Pairwise binary realisability (PBR):** $\forall r < s$, $(\rho_r, \rho_s) \in \operatorname{Im}(\Phi_{(n_r, n_s)})$.
- **Pairwise marginal compatibility (PMC) in $\operatorname{GR}(\mathbf{n})$:** $\forall r < s$, $\exists \sigma^{(r,s)} \in \operatorname{GR}(\mathbf{n})$ with $\rho_r(\sigma^{(r,s)}) = \rho_r$ and $\rho_s(\sigma^{(r,s)}) = \rho_s$.

## Law 1: Return-word descent-code characterisation

For a primitive circular word $w$ of Parikh vector $\mathbf{n}$ and any letter $r \in A$, cut $w$ at its $n_r$ occurrences of $r$ into return words $u_0, \dots, u_{n_r - 1} \in (A \setminus \{r\})^*$. Equip $(A \setminus \{r\})^*$ with the prefix-free total order $u \prec_r v \iff u r <_{\mathrm{lex}} v r$. Then $\rho_r$ is the local first-return cycle of $w$ on $B_r$ if and only if the words assigned to the sorted ranks $0 < \dots < n_r - 1$ satisfy
$$u(0) \preceq_r u(1) \preceq_r \dots \preceq_r u(n_r - 1), \quad\text{with } u(i) \prec_r u(i+1) \text{ for all } i \in \operatorname{Des}(\rho_r).$$
Alphabet position determines the role of $\varepsilon$: minimal for $r = a_1$, maximal for $r = a_k$, and strictly between words starting with letters $< r$ and words starting with letters $> r$ when $a_1 < r < a_k$. (Proof P1 in the [investigation log](../../research/transformations-and-realisations/multi-letter-cyclic-order-gluing/README.md).)

## Law 2: Master cyclic-descent transition isomorphism and bound

For any $\sigma \in \operatorname{GR}(\mathbf{n})$ and any $a, b \in A$ (including $a = b$), let $I = \{x \in B_a : \sigma(x) \in B_b\}$ (size $k_{ab}$). Then $I$ is a contiguous interval of $B_a$, $\sigma|_I : I \to \sigma(I) \subseteq B_b$ is strictly increasing, and after order-preserving standardisation to $[k_{ab}]$:
$$\rho_a|_I = \rho_b|_{\sigma(I)}, \qquad \operatorname{cdes}(\rho_a|_I) \le \operatorname{cdes}(\rho_b), \qquad \operatorname{casc}(\rho_a|_I) \le \operatorname{casc}(\rho_b).$$
(Proof P2; verified across all 4,996 block-pair transitions in six Parikh vectors.)

## Law 3: Exact anti-monotone impossibility and position-dependent catalysis thresholds

For every $m \ge 3$ and $n_c \ge 0$, consider realising $(\rho_m^{\mathrm{rev}}, \rho_m^{\mathrm{fwd}})$ on the two $m$-blocks $(B_a, B_b)$ ($a < b$):
1. **Binary impossibility ($n_c = 0$):** Never realisable on $(m, m)$ for any $m \ge 3$ (certifying the motivating $(3, 3)$ obstruction $((0\ 2\ 1), (0\ 1\ 2))$ without enumeration).
2. **Extremal catalyst ($c < a < b$ or $a < b < c$):** Realisable if and only if $n_c \ge m - 2$.
   - *Lower bound:* $k_{aa} + k_{ab} - k_{bc} \le 2$ (via the Descending-Bounce Lemma $|P \cap \sigma(B_a)| \le 1$), whence $n_c = m - (k_{aa} + k_{ab} - k_{bc}) + k_{cc} \ge m - 2$ (Proof P3a; bottom case by order-reversal duality $x \mapsto n - 1 - x$).
   - *Constructive upper bound:* $W_3 = a^2 c b a b^2$ and $W_m = a^2 c b (ac)^{m-4} a b^{m-2} c a b$ ($m \ge 4$) realise $(\rho_m^{\mathrm{rev}}, \rho_m^{\mathrm{fwd}})$ on $(m, m, m - 2)$ (Proof P3b).
3. **Middle catalyst ($a < x < b$):** Realisable if and only if $n_x \ge 2m - 5$.
   - *Lower bound:* $k_{aa} \le 1$, $k_{bb} \le 1$, Law 2 yields $k_{ab} \le 2$ and $k_{ba} \le 2$, and arc exclusion refutes $k_{aa} = k_{bb} = 1, k_{ab} = k_{ba} = 2$, giving $k_{aa} + k_{ab} + k_{ba} + k_{bb} \le 5$ and $n_x \ge 2m - 5$ (Proof P3c).
   - *Constructive upper bound:* $U_m = a^2 (bx)^{m-3} b^2 a b x (ax)^{m-3}$ realises $(\rho_m^{\mathrm{rev}}, \rho_m^{\mathrm{fwd}})$ on $(m, 2m - 5, m)$ (Proof P3d).

Thus placing a catalyst letter between $a$ and $b$ requires asymptotically twice as many catalyst letters ($2m - 5$ vs $m - 2$) as placing it outside $\{a, b\}$, with accidental coincidence $1 = 1$ only at $m = 3$.

## Law 4: Three-way separation of compatibility notions and ITBM laws

1. **PMC $\not\Rightarrow$ Global (Borromean obstructions):** For $k = 3$, no PMC-Borromean obstruction exists for $n \le 10$ (all ternary Parikh vectors with $\min n_r \ge 3$ and $n \le 10$ are globally surjective). At $n = 11$, $(3, 5, 3)$ has exactly 2 PMC-Borromean obstructions — $((0\ 1\ 2), (0\ 2\ 3\ 1\ 4), (0\ 2\ 1))$ and its order-reversal dual $((0\ 1\ 2), (0\ 4\ 2\ 1\ 3), (0\ 2\ 1))$ — proved structurally from Law 1 (Proof P4); $(5, 3, 3)$ and $(3, 3, 5)$ have 6 each.
2. **Global $\not\Rightarrow$ PBR (Catalysis):** Already fails at $n = 5$ on $(1, 1, 3)$ and at $n = 7$ for the $(3, 3)$ obstruction via $W_3$ and $U_3$.
3. **PBR $\not\Rightarrow$ All-ITBM:** Already fails at $n = 9$ on $(3, 3, 3)$: $((0\ 1\ 2), (0\ 1\ 2), (0\ 1\ 2))$ is PBR and has 30 global realisations, yet 0 all-ITBM realisations.
4. **ITBM boundary laws:** Induced two-block monotonicity can fail for every omitted-letter position (bottom, middle, top). When omitting a singleton block $B_c = \{s\}$ with $x = \sigma^{-1}(s), y = \sigma(s)$, $\sigma|_{A \setminus \{c\}}$ is block-increasing iff $y$ lies strictly between $\sigma(x - 1)$ and $\sigma(x + 1)$ whenever those neighbours belong to the same block as $x$ (Proof P5b). For $(2, m, 1)$ and $(1, m, 2)$ ($\forall m \ge 1$), omitting the middle letter $b$ *always* preserves ITBM (Proof P5c).

## Boundary cases and symmetries

- **$k = 1$:** $\operatorname{GR}(1) = \{(0)\}$; $\operatorname{GR}(n) = \emptyset$ for $n \ge 2$ (no primitive unary word of length $\ge 2$).
- **Blocks of size $1$ or $2$:** $|C_1| = |C_2| = 1$, so any ternary Parikh vector with $\min(n_1, n_2, n_3) \le 2$ trivially satisfies PMC $\iff$ Global.
- **Order-reversal duality:** Conjugating $\sigma$ by $x \mapsto n - 1 - x$ reverses alphabet order $a_r \leftrightarrow a_{k+1-r}$ and conjugates each local cycle $\rho_r$ by $i \mapsto n_r - 1 - i$ (swapping $\rho_m^{\mathrm{rev}} \leftrightarrow \rho_m^{\mathrm{fwd}}$ and top $\leftrightarrow$ bottom catalysts while fixing middle catalysts).

## Standing by part

| Part | Standing | Evidence |
|---|---|---|
| Law 1 (Return-Word Descent-Code) | `independently-proved` | Proof P1 |
| Law 2 (Master Cyclic-Descent Transition Isomorphism & Bound) | `independently-proved` | Proof P2; 4,996 transitions verified |
| Law 3 (Anti-monotone binary impossibility; exact thresholds $m - 2$ extremal, $2m - 5$ middle) | `independently-proved` | Proofs P3a–P3d; $W_m, U_m$ verified $m=3..25$; lower bounds cross-checked $m \le 8$ (top), $m \le 6$ (middle) |
| Law 4 (PMC $\not\Rightarrow$ Global at $n = 11$ minimal; Global $\not\Rightarrow$ PBR; PBR $\not\Rightarrow$ All-ITBM at $n = 9$; ITBM iff & $(2,m,1)$ theorem) | `independently-proved` | Proofs P4, P5b, P5c; exhaustive $n \le 10$ check, `results.txt` |
| Binary PBR $\implies$ Global realisability | `conjecture` (`computational-evidence`) | 0 counterexamples across 149 PBR tuples up to $(6,6,6)$ and $(4,4,4,4)$; proof or counterexample open |
