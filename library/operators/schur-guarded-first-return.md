---
id: schur-guarded-first-return
kind: operator
notation: |
  - $X$: finite state set; $B \subseteq X$ section; $\bar{B} = X \setminus B$.
  - $K$: arbitrary field; $\operatorname{Fun}(X, K)$: $K$-algebra of functions $X \to K$.
  - $\Sigma$: finite alphabet (possibly unary $|\Sigma| = 1$); $K\langle\langle \Sigma \rangle\rangle$: noncommutative formal power series.
  - $P_B, P_{\bar{B}} \in \operatorname{End}_K(\operatorname{Fun}(X, K))$: orthogonal idempotent projections $(P_B f)(x) = 1_B(x) f(x)$, $P_{\bar{B}} = I - P_B$.
  - $\mathcal{U} = \sum_{a \in \Sigma} a \cdot U_a \in \operatorname{End}_K(\operatorname{Fun}(X, K))\langle\langle \Sigma \rangle\rangle$: formal Koopman transfer series.
  - $\mathcal{U}_{IJ} = P_I \mathcal{U} P_J$ ($I, J \in \{B, \bar{B}\}$); $\mathcal{U}_B$: guarded first-return transfer operator.
standing: independently-proved (all universal operator identities, transfer corollary, and Crabtree–Haynsworth associativity proved here; verified computationally in V1; not independently second-read)
statement: |
  For any finite deterministic dynamical word system (either a word-driven action $(X, \{T_a\}_{a \in \Sigma})$ with $(U_a f)(x) = f(T_a(x))$, or a word-emitting single-map system $(X, T, \varepsilon : X \to \Sigma)$ with $(U_a f)(x) = \mathbf{1}_{\varepsilon(x) = a} f(Tx)$) and any section $B \subseteq X$, the guarded first-return transfer operator $\mathcal{U}_B \in \operatorname{End}_K(\operatorname{Fun}(B, K))\langle\langle \Sigma \rangle\rangle$ equals the exact Schur complement / Kleene star
  $$\mathcal{U}_B = P_B \, \mathcal{U} \, (I - P_{\bar{B}} \mathcal{U})^{-1} \, P_B = \mathcal{U}_{BB} + \mathcal{U}_{B\bar{B}} (I_{\bar{B}} - \mathcal{U}_{\bar{B}\bar{B}})^{-1} \mathcal{U}_{\bar{B}B}.$$
  Equivalently, $I_B - \mathcal{U}_B = (I - \mathcal{U}) / (I_{\bar{B}} - \mathcal{U}_{\bar{B}\bar{B}})$. For nested sections $B' \subseteq B \subseteq X$, iterated induction satisfies $(\mathcal{U}_B)_{B'} = \mathcal{U}_{B'}$ by the Crabtree–Haynsworth Schur-complement quotient identity. Any finite-dimensional subspace $W \subseteq \operatorname{Fun}(X, K)$ invariant under both $\{U_a\}_{a \in \Sigma}$ and $P_B$ splits as $W = W_B \oplus W_{\bar{B}}$ and carries $\mathcal{U}_B$ exactly on $W_B$ by finite-dimensional block Schur complement.
hypotheses: |
  - Formal-series form ($\mathcal{U}_B \in \operatorname{End}_K(\operatorname{Fun}(B, K))\langle\langle \Sigma \rangle\rangle$): holds unconditionally for arbitrary maps $T_a : X \to X$ or $(T, \varepsilon)$ on any finite set $X$, any field $K$, and any subset $B \subseteq X$ (including empty, full, non-bijective, and non-recurrent systems).
  - Scalar evaluation ($a \mapsto 1$, giving $U_{T_B} = U_{BB} + U_{B\bar{B}}(I_{\bar{B}} - U_{\bar{B}\bar{B}})^{-1} U_{\bar{B}B}$ in $\operatorname{End}_K(\operatorname{Fun}(B, K))$): requires $I_{\bar{B}} - U_{\bar{B}\bar{B}}$ to be invertible; for a unary deterministic map $T$, $U_{\bar{B}\bar{B}}$ is nilpotent (and the inverse is a finite polynomial $\sum_{j=0}^{R-1} U_{\bar{B}\bar{B}}^j$) if and only if every state of $\bar{B}$ enters $B$ in at most $R$ steps.
sources: |
  - D. E. Crabtree and E. V. Haynsworth, "An identity for the Schur complement of a matrix", Proc. Amer. Math. Soc. 22 (2) (1969), 364–366 (classical matrix Schur-complement quotient precedent; verified bibliographic metadata).
  - J. Berstel and C. Reutenauer, "Noncommutative Rational Series with Applications", Cambridge University Press, 2011 (classical Kleene–Schützenberger rational-series framework; verified bibliographic metadata).
  - Motivating guarded-selection obstruction: `lmmx/mibz2`, `docs/journal/2026-12-05-algebra-of-computational-structures/compatible-cuts-and-equivariant-clocks-synthesis-reviews.md` (commit `e200bdcdd89e8db1b36cd63b4fc9e057143acb9b`).
  - Verification receipt: `research/construction-discovery/schur-guarded-return-hankel/verify_envelopes.py` (`V1`) and `results.txt`.
dependencies:
  - library/laws/module-rigidity-and-hankel-return-blowup.md
  - research/construction-discovery/schur-guarded-return-hankel/log.md
---

# Operator: Schur-Complement Guarded First-Return Transfer ($\mathcal{U}_B$)

## 1. Domain, Operands, and Unified Conventions

Let $X$ be a finite set, $B \subseteq X$ a section, $\bar{B} = X \setminus B$, $K$ an arbitrary field, and $\Sigma$ a finite alphabet. Identify $\operatorname{Fun}(B, K)$ with the image of the section projection $P_B : f \mapsto 1_B \cdot f$ inside $\operatorname{Fun}(X, K)$, so that
$$\operatorname{Fun}(X, K) = P_B \operatorname{Fun}(X, K) \oplus P_{\bar{B}} \operatorname{Fun}(X, K) \cong \operatorname{Fun}(B, K) \oplus \operatorname{Fun}(\bar{B}, K).$$

Two dynamical word-system conventions are handled uniformly by a family of linear operators $\{U_a\}_{a \in \Sigma} \subset \operatorname{End}_K(\operatorname{Fun}(X, K))$ assembled into the formal operator series $\mathcal{U} = \sum_{a \in \Sigma} a \cdot U_a \in \operatorname{End}_K(\operatorname{Fun}(X, K))\langle\langle \Sigma \rangle\rangle$:

1. **Word-driven action $(X, \{T_a\}_{a \in \Sigma})$:** Each $a \in \Sigma$ acts by a map $T_a : X \to X$ with right word action $x \cdot \varepsilon = x$, $x \cdot (wa) = T_a(x \cdot w)$. The Koopman pullback $(U_a f)(x) := f(T_a(x))$ satisfies $U_{uv} = U_u U_v$ because $(U_u U_v f)(x) = (U_v f)(x \cdot u) = f((x \cdot u) \cdot v) = f(x \cdot uv)$.
2. **Word-emitting single-map system $(X, T, \varepsilon : X \to \Sigma)$:** Each transition $x \mapsto Tx$ emits a letter $\varepsilon(x) \in \Sigma$. The letter-guarded Koopman pullback $(U_a f)(x) := \mathbf{1}_{\varepsilon(x) = a} f(Tx)$ satisfies $(U_w f)(x) = \mathbf{1}_{\text{emitted}(x, |w|) = w} f(T^{|w|} x)$ for every $w \in \Sigma^*$. Specialising $a \mapsto 1$ yields the unlabelled Koopman operator $U = \sum_{a \in \Sigma} U_a = T^*$; specialising $a \mapsto Z$ yields the timing-generating operator $Z \cdot U$.

Block-decompose $\mathcal{U}$ relative to $P_B + P_{\bar{B}} = I$:
$$\mathcal{U} = \begin{pmatrix} \mathcal{U}_{BB} & \mathcal{U}_{B\bar{B}} \\ \mathcal{U}_{\bar{B}B} & \mathcal{U}_{\bar{B}\bar{B}} \end{pmatrix}, \qquad \mathcal{U}_{IJ} := P_I \mathcal{U} P_J \quad (I, J \in \{B, \bar{B}\}).$$

## 2. Construction and Proof of the Schur-Complement Identity

**Proposition O1 (Schur-complement / Kleene-star identity; `independently-proved`).**
In $\operatorname{End}_K(\operatorname{Fun}(X, K))\langle\langle \Sigma \rangle\rangle$, the element $I - P_{\bar{B}} \mathcal{U}$ is invertible with inverse $\sum_{m \ge 0} (P_{\bar{B}} \mathcal{U})^m$. The guarded first-return operator
$$\mathcal{U}_B := P_B \, \mathcal{U} \, (I - P_{\bar{B}} \mathcal{U})^{-1} \, P_B$$
satisfies both:
1. **Block Schur-complement form:**
   $$\mathcal{U}_B = \mathcal{U}_{BB} + \mathcal{U}_{B\bar{B}} (I_{\bar{B}} - \mathcal{U}_{\bar{B}\bar{B}})^{-1} \mathcal{U}_{\bar{B}B}, \qquad I_B - \mathcal{U}_B = (I - \mathcal{U}) / (I_{\bar{B}} - \mathcal{U}_{\bar{B}\bar{B}}).$$
2. **Exact pathwise semantics:** For every nonempty word $w = a_1 a_2 \cdots a_t \in \Sigma^+$ ($t \ge 1$), every $f \in \operatorname{Fun}(B, K)$, and every $x \in B$:
   - In a word-driven action:
     $$\bigl([w]\,\mathcal{U}_B f\bigr)(x) = \left(\prod_{j=1}^{t-1} 1_{\bar{B}}(x \cdot a_1 \cdots a_j)\right) 1_B(x \cdot w) \, f(x \cdot w).$$
   - In a word-emitting system:
     $$\bigl([w]\,\mathcal{U}_B f\bigr)(x) = \mathbf{1}_{\varepsilon(x)\cdots\varepsilon(T^{t-1}x) = w} \cdot \mathbf{1}_{\tau_B(x) = t} \cdot f(T^t x),$$
     where $\tau_B(x) := \inf\{t \ge 1 : T^t x \in B\} \in \mathbb{Z}_{\ge 1} \cup \{\infty\}$. In particular, for $f \equiv 1_B$, $\mathcal{U}_B(1_B)(x) = w_B(x)$ is the exact emitted return word from $x$ (or $0$ if $x$ never returns to $B$).

*Proof.* Since $P_{\bar{B}} \mathcal{U}$ has zero constant term (every coefficient has word length $1$), $\sum_{m \ge 0} (P_{\bar{B}} \mathcal{U})^m$ converges in the $\Sigma$-adic topology and is the two-sided inverse of $I - P_{\bar{B}} \mathcal{U}$. Expanding:
- The $m = 0$ term is $P_B \mathcal{U} P_B = \mathcal{U}_{BB}$.
- For $m \ge 1$, inserting the idempotent relation $P_{\bar{B}} = P_{\bar{B}}^2$ gives
  $$P_B \mathcal{U} (P_{\bar{B}} \mathcal{U})^m P_B = (P_B \mathcal{U} P_{\bar{B}}) (P_{\bar{B}} \mathcal{U} P_{\bar{B}})^{m-1} (P_{\bar{B}} \mathcal{U} P_B) = \mathcal{U}_{B\bar{B}} \, \mathcal{U}_{\bar{B}\bar{B}}^{m-1} \, \mathcal{U}_{\bar{B}B}.$$
Summing over $m \ge 1$ yields $\mathcal{U}_{B\bar{B}} (I_{\bar{B}} - \mathcal{U}_{\bar{B}\bar{B}})^{-1} \mathcal{U}_{\bar{B}B}$, and $I_B - \mathcal{U}_B = (I_B - \mathcal{U}_{BB}) - (-\mathcal{U}_{B\bar{B}})(I_{\bar{B}} - \mathcal{U}_{\bar{B}\bar{B}})^{-1}(-\mathcal{U}_{\bar{B}B})$ is by definition the Schur complement of the $\bar{B}\bar{B}$-block in $I - \mathcal{U}$.

For the coefficient of $w = a_1 \cdots a_t$, the $m = t - 1$ summand gives
$$[w]\,\mathcal{U}_B f = P_B U_{a_1} P_{\bar{B}} U_{a_2} P_{\bar{B}} \cdots P_{\bar{B}} U_{a_t} P_B f.$$
Evaluating from right to left at $x \in B$: applying $U_{a_t} P_B f$ evaluates $1_B f$ after stepping by $a_t$, multiplying by $P_{\bar{B}}$ imposes $1_{\bar{B}}$ at step $t - 1$, and induction on $t$ yields the displayed product of intermediate $1_{\bar{B}}$ guards, the terminal $1_B$ guard, and $f$ at the landing state. $\square$

## 3. Existence Conditions and Boundary Cases

| Case | Formal series $\mathcal{U}_B$ in $\operatorname{End}\langle\langle\Sigma\rangle\rangle$ | Scalar specialisation $U_{T_B}$ ($a \mapsto 1$) |
|---|---|---|
| $B = \emptyset$ | $\mathcal{U}_\emptyset = 0$ (on $0$-dimensional space) | $0$ |
| $B = X$ ($\bar{B} = \emptyset$) | $\mathcal{U}_X = \mathcal{U}$ | $U_{T_X} = U$ |
| Unary recurrent ($T$ hits $B$ from all $\bar{B}$ in $\le R$ steps) | Polynomial in $a$ of degree $\le R$ | $(U_{\bar{B}\bar{B}})^R = 0$; $U_{T_B} = U_{BB} + U_{B\bar{B}} \sum_{j=0}^{R-1} U_{\bar{B}\bar{B}}^j U_{\bar{B}B}$ exact |
| Non-recurrent / wandering orbit trapped in $\bar{B}$ | Still well-defined and exact; trapped excursions contribute $0$ | $I_{\bar{B}} - U_{\bar{B}\bar{B}}$ is **singular** (eigenvalue $1$ on any trapped cycle in $\bar{B}$); scalar inversion fails unless restricted to orbits meeting $B$ |
| Multi-letter with cycles in $\bar{B}$ | Well-defined formal series summing all first-return words | Scalar evaluation diverges unless $\sum_{a} U_{a,\bar{B}\bar{B}}$ has spectral radius $< 1$ (or nilpotent) |

## 4. Nested-Return Associativity (Crabtree–Haynsworth Quotient Law)

**Proposition O2 (Nested first return as Schur-complement quotient; `independently-proved`).**
Let $B' \subseteq B \subseteq X$ be nested sections. Then in $\operatorname{End}_K(\operatorname{Fun}(B', K))\langle\langle \Sigma \rangle\rangle$:
$$(\mathcal{U}_B)_{B'} = \mathcal{U}_{B'}.$$

*Proof.* Partition $X = B' \sqcup C \sqcup \bar{B}$ where $C := B \setminus B'$ and $\bar{B}' = C \sqcup \bar{B}$. Write $\mathcal{M} := I - \mathcal{U}$ as a $3 \times 3$ block matrix on $B' \oplus C \oplus \bar{B}$:
$$\mathcal{M} = \begin{pmatrix} M_{11} & M_{12} & M_{13} \\ M_{21} & M_{22} & M_{23} \\ M_{31} & M_{32} & M_{33} \end{pmatrix}.$$
Every diagonal block $M_{33} = I_{\bar{B}} - \mathcal{U}_{\bar{B}\bar{B}}$, $M_{22} - M_{23} M_{33}^{-1} M_{32} = I_C - (\mathcal{U}_B)_{CC}$, and the lower-right $2 \times 2$ block $M_{\bar{B}'\bar{B}'} = I_{\bar{B}'} - \mathcal{U}_{\bar{B}'\bar{B}'}$ is invertible in $\operatorname{End}\langle\langle\Sigma\rangle\rangle$ because its non-identity part has zero constant term. Consider the block linear system $\mathcal{M}(v_1, v_2, v_3)^\top = (y_1, 0, 0)^\top$ with $v_1 \in \operatorname{Fun}(B', K)\langle\langle\Sigma\rangle\rangle$.
- Eliminating $v_3 = -M_{33}^{-1}(M_{31} v_1 + M_{32} v_2)$ yields $(I_B - \mathcal{U}_B)(v_1, v_2)^\top = (y_1, 0)^\top$. Eliminating $v_2$ next yields $\bigl(I_{B'} - (\mathcal{U}_B)_{B'}\bigr) v_1 = y_1$.
- Eliminating $(v_2, v_3)^\top = -M_{\bar{B}'\bar{B}'}^{-1} M_{\bar{B}' B'} v_1$ in one step directly yields $(I_{B'} - \mathcal{U}_{B'}) v_1 = y_1$.
Since $v_1$ is arbitrary and $y_1$ is uniquely determined by $v_1$ in both eliminations, $I_{B'} - (\mathcal{U}_B)_{B'} = I_{B'} - \mathcal{U}_{B'}$, hence $(\mathcal{U}_B)_{B'} = \mathcal{U}_{B'}$. (Boundary cases $B' = \emptyset$, $B' = B$, $B = X$ hold trivially by zero-dimensional blocks.) $\square$

## 5. Exact Transfer to Subspaces (Sufficient Condition for Envelope Closure)

**Corollary O3 (Transfer to $(\{U_a\}, P_B)$-invariant subspaces; `independently-proved`).**
Let $W \subseteq \operatorname{Fun}(X, K)$ be a finite-dimensional subspace invariant under both $\{U_a\}_{a \in \Sigma}$ and the section projection $P_B$. Then:
1. $W = W_B \oplus W_{\bar{B}}$ with $W_B := P_B W$ and $W_{\bar{B}} := P_{\bar{B}} W$, and each block $\mathcal{U}_{IJ}$ maps $W_J \to W_I\langle\langle\Sigma\rangle\rangle$.
2. $\mathcal{U}_B$ preserves $W_B\langle\langle\Sigma\rangle\rangle$ and acts on $W_B$ by the finite-dimensional $(\dim W_B) \times (\dim W_B)$ block Schur complement $\mathcal{U}_{BB}|_{W_B} + \mathcal{U}_{B\bar{B}}(I_{W_{\bar{B}}} - \mathcal{U}_{\bar{B}\bar{B}})^{-1} \mathcal{U}_{\bar{B}B}|_{W_B}$.
3. If $T$ is a unary bijection whose orbits all meet $B$, then $U_{T_B}$ restricts to a $K$-linear automorphism of $W_B$.

*Proof.* Since $P_B W \subseteq W$ and $P_{\bar{B}} = I - P_B$, $P_{\bar{B}} W \subseteq W$ as well, giving $W = W_B \oplus W_{\bar{B}}$. Because $W$ is closed under both $P_B, P_{\bar{B}}$ and every $U_a$, every block $P_I U_a P_J$ maps $W_J$ into $W_I$, so every term $\mathcal{U}_{B\bar{B}} \mathcal{U}_{\bar{B}\bar{B}}^m \mathcal{U}_{\bar{B}B}$ maps $W_B$ into $W_B\langle\langle\Sigma\rangle\rangle$. In the recurrent unary bijective case, $U_{T_B}$ is an injective linear map on $\operatorname{Fun}(B, K)$, hence an injective endomorphism of the finite-dimensional space $W_B$, hence an automorphism. $\square$

**Critical delimitation (see [`module-rigidity-and-hankel-return-blowup.md`](../laws/module-rigidity-and-hankel-return-blowup.md)):**
- Closure under $\{U_a\}$ alone does **not** imply closure under $P_B$ or $\mathcal{U}_B$ (guarded selection requires multiplying by $1_B$ and $1_{\bar{B}}$).
- For bijective systems, $(\{U_a\}, P_B)$-invariance is extremely rigid: Theorem L1 proves it forces $W$ to be a $\{U_a\}$-invariant $\mathcal{A}_K$-submodule of dimension $\sum_{\mathcal{O}} |\mathcal{O}| d_{\mathcal{O}}$, which is exponential whenever the itinerary orbits are large.
- Conversely, $(\{U_a\}, P_B)$-invariance is **sufficient but not necessary** for $W_B$ to be $U_{T_B}$-invariant (witnessed by both the $d = 4$ primitive LFSR and the infinite Singer-tower family in Theorem L2).

## 6. Reproducible Verification

Verified in `research/construction-discovery/schur-guarded-return-hankel/verify_envelopes.py` (`V1`):
- 40 random unary bijective systems (including multi-cycle and boundary sections $B' = B$, $B = X$): exact agreement between matrix Schur complement, direct $T_B$, and nested Crabtree–Haynsworth identity $(\mathcal{U}_B)_{B'} = \mathcal{U}_{B'}$ over $\mathbb{F}_{1000003}$.
- 15 random 2-letter non-bijective systems (including $B = \emptyset$ and wandering states): exact agreement between truncated formal Schur complement and exhaustive first-return word enumeration up to length $5$.
- Non-recurrent word-emitting system with a trapped cycle outside $B$: formal Schur complement recovers the exact return-word series `{'abb': [[1]]}` while scalar inversion is singular on the trapped cycle.
