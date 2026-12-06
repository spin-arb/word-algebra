# Fibonacci zero automata: signed phi-polynomials as a model set, a second proof of the window, and the exact state count

```toml
id = "fibonacci-zero-automaton-states"
kind = "law"
notation = "u_0=1, u_1=2, u_{n+2}=u_{n+1}+u_n; U(d_k...d_0)=sum d_i u_i; Z(F,c) = words over {-c..c} of value 0; phi=(1+sqrt5)/2, phi'=(1-sqrt5)/2; P_c = finite sums sum b_k phi^k with |b_k|<=c"
standing = "independently-proved (Theorem 1 model-set identity, Theorem 2 sharp co-reachability, Theorem 4 exact count; Theorems 1-3 re-derive construction:linear-numeration-zero-automaton by a different route); computational-evidence (checks); conjecture (asymptotic error)"
statement = "P_c = {eta in Z[phi] : |eta*| < c phi^2}; hence a second, induction-on-c proof that the trim states of Z(F,c) are the window |phi x - y| < c, |y - phi' x| < c phi^3 (with exact boundary), agreeing with PR #32; and N(c) = |window| has an exact Beatty-floor formula, N(c) = (4 phi^3/sqrt5) c^2 + E(c), E(c) in (-8,4) for c <= 1200."
hypotheses = "c >= 1 an integer; Fibonacci numeration of ACW Example 7.3.2"
sources = ["acow / acow-ms, manuscript pp. 219-226, section 7.3: Example 7.3.2, Lemma 7.3.3, Theorem 7.3.9, Propositions 7.3.10 and 7.3.11, Figure 7.3 (p. 226)"]
dependencies = ["library/constructions/numeration-zero-automata.md (construction:linear-numeration-zero-automaton: carry automaton, window Theorem 1, minimality Theorem 2, size Theorem 3)", "library/constructions/fibonacci-zero-automata/README.md"]
evidence = ["research/equations-and-constraints/fibonacci-zero-automata/fibzero.py", "research/equations-and-constraints/fibonacci-zero-automata/run-full.txt"]
```

## Relation to the integrated record

[construction:linear-numeration-zero-automaton](../constructions/numeration-zero-automata.md) (merged in
PR #32 while this investigation ran in parallel) already states and proves the window theorem, minimality
and the O(d) asymptotic, by two greedy walks onto d-independent finite sets. This record was derived
independently of it and adds:

- **Theorem 1**: the identity "finite signed phi-polynomials = one-sided model set", proved by induction on
  c through density of conjugates. It is stronger than accessibility of the window: it describes *all*
  reachable states, including the non-co-reachable ones.
- **Theorem 2**: co-reachability as an exact equivalence with the boundary points ±(2c,3c) identified,
  via a completeness lemma for signed-digit values.
- **Theorem 4**: an exact finite formula for the count, where #32 claims no closed form.
- An edge-for-edge match of the c = 1 automaton with ACW Figure 7.3, which #32 records as unknown.

As a second reading of #32's Theorems 1-3 (reached by a different argument and different code): the state
sets, minimality and counts agree; this code's counts agree with #32's for every c <= 30 and extend
to c <= 80 by a direct exact count and to c <= 1200 by the formula.

## Setting

Words are read most significant digit first. The Fibonacci system is the one of ACW Example 7.3.2
(source-stated: normal representation of 15 is 100010, so u_0 = 1, u_1 = 2). ACW Proposition 7.3.11
(source-stated) proves that Z(U,c) is recognisable whenever the characteristic polynomial of U is the
minimal polynomial of a Pisot number, by showing that the right congruence
f ~ g iff U(f0^n) = U(g0^n) for 0 <= n < m has finite index on prefixes of Z(U,c). It gives no state set,
size or minimality statement; Figure 7.3 (manuscript p. 226) draws the automaton for c = 1 with five states.

Write `S_n = u_0 + ... + u_{n-1}`. Then `S_n = u_{n+1} - 2` (induction: S_0 = 0 = u_1 - 2 and
S_{n+1} = u_{n+1} - 2 + u_n = u_{n+2} - 2).

## Construction (independently-proved; it is the carry automaton of #32, Lemma 0, for m = 2)

For a word f over the integers put `s_n(f) = U(f 0^n)`. Since every index is non-negative,
`u_{j+n+2} = u_{j+n+1} + u_{j+n}` gives `s_{n+2} = s_{n+1} + s_n` for all n >= 0, so the sequence is
determined by `sigma(f) = (U(f), U(f0)) = (x, y)`. For a further word h, `U(fh) = s_{|h|}(f) + U(h)`.
Hence

```
sigma(empty) = (0,0),    sigma(fa) = (y + a, x + y + 2a),    f in Z(F,c)  iff  x = 0,
```

which is a deterministic automaton on Z^2 recognising Z(F,c). Put `xi = y - phi' x` and its Galois
conjugate `xi* = y - phi x` (both in Z[phi] since x,y are integers). Then

```
s_n = (xi phi^n - xi* phi'^n) / sqrt5,     xi  -> phi xi + phi^2 a,     xi* -> phi' xi* + phi'^2 a.
```

(Check at n = 0, 1 directly; the transition formula follows from phi xi = x + phi y and
2 - phi' = phi^2.) After a word a_1 ... a_n from (0,0): `xi = phi^2 (a_1 phi^{n-1} + ... + a_n)`.

## Theorem 1 (reachable states) — independently-proved

(x,y) is reachable from (0,0) by a word over {-c..c} iff `|phi x - y| < c`, i.e. `|xi*| < c`.

*Only if.* `xi* = sum_j a_j phi'^{n-j+2}`, so `|xi*| <= c sum_{k>=2} |phi'|^k`, a strict inequality for a
finite word with c >= 1; the full series is `c phi'^2/(1 - |phi'|) = c`, because `|phi'| = 1/phi` and
`1 - 1/phi = 1/phi^2`.

*If.* Since phi is a unit of Z[phi], reachable states correspond to `eta = xi/phi^2` in
`P_c = { b_0 + b_1 phi + ... + b_{n-1} phi^{n-1} : |b_k| <= c }`, and `|xi*| < c` iff `|eta*| < c phi^2`
(as `phi'^2 = 1/phi^2`). Let `M_c = { eta in Z[phi] : |eta*| < c phi^2 }`. We show `M_c ⊆ P_c`.

(a) c = 1. Let eta in M_1 with |eta| > phi. Choose b = 0 if |eta*| < phi, otherwise b = sign(eta*)
(then |eta*| in [phi, phi+1) and |eta* - b| < phi). Put `eta_1 = (eta - b)/phi` in Z[phi]. Then
`|eta_1*| = phi |eta* - b| < phi^2`, so eta_1 in M_1, and `|eta_1| <= (|eta| + 1)/phi < |eta|`
because |eta| > phi = 1/(phi - 1). The set of points of M_1 with real embedding at most |eta| is finite
(Z[phi] is a lattice in its Minkowski embedding), so after finitely many steps we reach
`K_1 = { eta in M_1 : |eta| <= phi }`. Writing eta = p + q phi, `|q| sqrt5 = |eta - eta*| < phi + phi^2`
forces |q| <= 1, and direct inspection gives `K_1 = {0, ±1, ±phi, ±(phi - 1)}`, each in P_1
(digit words 1, 10 and 1(-1) read with b_0 last). As `eta = b + phi eta_1`, digits prepend, so M_1 ⊆ P_1.

(b) c >= 2. Given eta in M_c, the open intervals `(eta* - (c-1)phi^2, eta* + (c-1)phi^2)` and
`(-phi^2, phi^2)` intersect because |eta*| < c phi^2. The conjugates of Z[phi] form Z[phi'], which is
dense in R, so some g in Z[phi] has g* in the intersection: g in M_1 and eta - g in M_{c-1}. By
induction both are in P_1 and P_{c-1}; padding with high zero digits and adding digitwise gives
eta in P_c. Conversely P_c ⊆ M_c by the bound in "only if". So `P_c = M_c`.

## Theorem 2 (co-reachable states) — independently-proved

A state is co-reachable (some extension has value 0) iff `|y - phi' x| < c phi^3`, i.e. `|xi| < c phi^3`.

*Completeness lemma.* For n >= 0 the values of words of length n over {-c..c} are exactly the integers in
`[-c S_n, c S_n]`. For digits {0..d}, d >= 1, the values are all of [0, d S_n] by induction, since the new
weight satisfies `u_n <= S_n + 1` (u_0 = 1 = S_0 + 1 and u_n <= u_{n+1} - 1 = S_n + 1 for n >= 1); the
signed case is the shift by c in every digit with d = 2c.

Hence (x,y) is co-reachable iff `|s_n| <= c S_n` for some n. If it holds for n_0 it holds for every
n >= n_0 (a completion h of length n_0 gives completions h 0^k, and `|U(h0^k)| <= c S_{n_0+k}`).
Now `c S_n - |s_n| >= (phi^n (c phi^3 - |xi|) - c|phi'|^{n+3} - |xi*| |phi'|^n)/sqrt5 - 2c`, using
`u_{n+1} = (phi^{n+3} - phi'^{n+3})/sqrt5`. If `|xi| < c phi^3` this tends to +infinity, so the state is
co-reachable. If `|xi| > c phi^3` it tends to -infinity, so the inequality fails for all large n and
therefore (by monotonicity) for all n. If `|xi| = c phi^3 = c(2 + sqrt5)` then (x,y) = ±(2c, 3c), for
which `s_n = ±c u_{n+1}` and `|s_n| = c S_n + 2c > c S_n` for every n: not co-reachable.

## Theorem 3 (trim states and minimality) — independently-proved; same statement as #32 Theorems 1-2, different proof

The trim part of the automaton has state set

```
W_c = { (x,y) in Z^2 : |phi x - y| < c  and  |y - phi' x| < c phi^3 },
```

and `W_c ∪ {sink}` is the minimal complete DFA of Z(F,c); its Nerode index is `N(c) + 1`, N(c) = |W_c|.
Accepting states are (0,y) with |y| <= c - 1.

*Proof.* W_c is reachable ∩ co-reachable by Theorems 1 and 2. Let sigma ≠ tau in W_c with sequences
(s_n), (t_n). The difference d_n = s_n - t_n satisfies the Fibonacci recurrence and (d_0,d_1) ≠ (0,0), so
it never vanishes at two consecutive indices. Let h_0 complete sigma, |h_0| = n_0. Every h_0 0^k completes
sigma, and completes tau iff d_{n_0+k} = 0; for k = 0 or k = 1 it does not, so sigma and tau are
Nerode-inequivalent. Each trim state differs from the sink, which has no completion. The sink class is
non-empty for every c >= 1: by Theorem 1 reachable states have unbounded |xi| (reading the digit c
repeatedly from (0,0) gives xi = c(phi^2 + ... + phi^{n+1}), which exceeds c phi^3 once n >= 3), and such
states are not co-reachable by Theorem 2.

*Source agreement (observed).* For c = 1, W_1 = {(0,0), (1,2), (1,1), (-1,-2), (-1,-1)} with edges
(0,0)-1->(1,2)-(-1)->(1,1)-0->(1,2), (1,1)-(-1)->(0,0), (0,0)-0->(0,0) and the negatives; this is the
five-state automaton of ACW Figure 7.3 (manuscript p. 226), edge for edge, with (0,0) initial and final.

## Theorem 4 (exact count) — independently-proved

Let `X1 = floor(c + c/sqrt5)` (= floor(2c phi/sqrt5)), `X2 = floor(c + 3c/sqrt5)` (= floor(2c phi^2/sqrt5)),
and for X1 < x <= X2 let

```
g(x) = 2c + x + floor((2c - x) phi) - floor(x phi) - [x = 2c].
```

Then `N(c) = (2c - 1) + 4c X1 + 2 sum_{x = X1+1}^{X2} g(x)`.

*Proof.* Count by rows x; (x,y) -> (-x,-y) preserves W_c. Row x = 0: y in (-c, c), 2c - 1 points.
Row x > 0: y lies in `(phi x - c, phi x + c) ∩ (phi' x - c phi^3, phi' x + c phi^3)`. The lower end is
`phi x - c` (the difference of the lower ends is `sqrt5 x + c(phi^3 - 1) > 0`). The upper end is
`phi x + c` iff `sqrt5 x <= c(phi^3 - 1) = 2c phi`, i.e. x <= X1 (2c phi/sqrt5 is irrational); then the row
is an open interval of length 2c with irrational ends: 2c points. For x > X1 the row is
`(phi x - c, (x + c) + (2c - x) phi)` (as phi' = 1 - phi and phi^3 = 2 phi + 1); it is non-empty iff
`sqrt5 x < c(phi^3 + 1) = 2c phi^2`, i.e. x <= X2. With irrational ends the number of integers is
`floor(right) - floor(left) = g(x)`; at x = 2c the right end is the integer 3c, excluded, hence the
correction term.

Values (exact, checked against the direct exact lattice count for c <= 80): N(1..12) =
5, 29, 65, 121, 189, 269, 369, 481, 613, 757, 917, 1089. The minimal complete DFA of Z(F,2) therefore
has 30 states.

*Asymptotics.* The area of W_c in the (x,y)-plane is `(2c)(2c phi^3)/sqrt5`, so
`N(c) = (4 phi^3/sqrt5) c^2 + E(c)` with `4 phi^3/sqrt5 = 7.5777...`. Computational evidence:
-8 < E(c) < 4 for 1 <= c <= 1200, and N(c) - 2N(c-1) + N(c-2) ∈ {12, 16, 20} for 3 <= c <= 1200.
**Conjecture:** E(c) = O(log c) (expected from the bounded-type discrepancy of floor sums with slope
phi, which the formula of Theorem 4 reduces to; not proved here).

## Consequences and relations

- With #32, an exact form of ACW Proposition 7.3.11 for the Fibonacci system: the abstract right
  congruence there has exactly N(c) + 1 classes on all words (N(c) on prefixes of Z(F,c)), and N(c) is now
  given by a finite formula.
- The trim state set is a two-dimensional cut-and-project (model) set: the lattice Z[phi] in its
  Minkowski embedding, cut by the box |xi| < c phi^3, |xi*| < c. Reachability alone is the
  one-sided model set |xi*| < c (Theorem 1), co-reachability alone the strip |xi| < c phi^3
  (Theorem 2): the two halves of the window come from the contracting and expanding embeddings
  respectively.
- Feeds the normaliser and fibre series in
  [fibonacci-zero-automata/normaliser.md](../constructions/fibonacci-zero-automata/normaliser.md),
  and is contrasted with a canonical system where the conclusion fails in
  [skew-binary-counterexample.md](../constructions/fibonacci-zero-automata/skew-binary-counterexample.md).

## Boundary and empty cases

The theorems are stated for c >= 1. For c = 0, Z(F,0) = 0* and the automaton has the single state (0,0)
(the strict window inequalities would wrongly give the empty set). The empty word is in Z(F,c) and its
state (0,0) is initial and accepting. Leading zeros are allowed and change nothing (0 from (0,0) is a loop).
Z(F,c) is not closed under appending 0: an accepting state (0,y) with y ≠ 0 (for c >= 2) goes to (y, y),
which is not accepting; for instance (-1) 2 (-1) has value -3 + 4 - 1 = 0 and state (0,-1), while
(-1) 2 (-1) 0 has value -1 (c = 2; checked).
