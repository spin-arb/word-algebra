# Zero automata of linear numeration systems: carry states, the Fibonacci window, minimality and normalisation

```toml
id = "construction:linear-numeration-zero-automaton"
kind = "construction"
notation = "U = (u_n) linear numeration system, u_0 = 1, recurrence of order m; words msd first, w = d_k…d_0, U(w) = Σ d_i u_i; Z(U,d) = {w ∈ {-d..d}* : U(w) = 0}; F Fibonacci system u_0 = 1, u_1 = 2, u_{n+2} = u_{n+1} + u_n; β = (1+√5)/2, β' = -1/β; π(f) = Σ f_j β^j (f_0 the last digit), π'(f) its Galois conjugate"
standing = "mixed: recognisability of Z(U,d) and normalisation by transducer source-stated (acow Prop 7.3.11, Thm 7.3.9); carry construction, Fibonacci window theorem, minimality, size asymptotics, normaliser correctness and the two non-recognisability counterexamples independently-proved; all corroborated by computational-evidence"
statement = "For d ≥ 1 the minimal trim DFA of Z(F,d) is the carry automaton on S_d = {(x,y) ∈ Z² : |y - βx| < d, |y - β'x| < β³d}, start (0,0), (x,y) -a-> (y+a, x+y+2a), final states {(0,y) : |y| < d}. Hence it has |S_d| = (4β³/√5) d² + O(d) states (5, 29, 65, 121, 189, … for d = 1, 2, 3, 4, 5, …)."
hypotheses = "Theorems 1–3: the Fibonacci system F. Construction 0 and Lemma 0: any linear U. Counterexamples: stated U outside the Pisot/minimal-polynomial hypothesis."
sources = ["acow / acow-ms (livre.ps sha256 8b0beed1…20218), manuscript pp. 219–226, ch. 7 §7.3: Example 7.3.2, Lemma 7.3.3, Props 7.3.4–7.3.6, §7.3.3 Thm 7.3.9, Props 7.3.10–7.3.11 (with proof), Cor 7.3.12, Figs 7.3–7.4; printed pages unknown", "acow / acow-ms, manuscript pp. 235–236, ch. 7 Notes (Frougny 1992; Frougny–Solomyak 1996; Bruyère–Hansel 1997 named only, not read)"]
dependencies = ["acow Lemma 7.3.3 and Example 7.3.2 (L(F) = words over {0,1} without 11 and not beginning with 0)", "acow Prop 7.3.4 (normal representation is radix-greatest)"]
evidence = ["research/transformations-and-realisations/numeration-zero-automata/log.md", "research/transformations-and-realisations/numeration-zero-automata/zero_automata.py", "research/transformations-and-realisations/numeration-zero-automata/verify_all.py", "research/transformations-and-realisations/numeration-zero-automata/results.txt"]
```

## What the source states

Lothaire, *Algebraic Combinatorics on Words*, ch. 7 §7.3.3 (manuscript `acow-ms` pp. 222–226;
standing **source-stated**). If the characteristic polynomial of U is the minimal polynomial of a
Pisot number, then Z(U, d) is recognisable (Prop 7.3.11). The proof shows that the right
congruence f ~ g ⇔ U(f0ⁿ) = U(g0ⁿ) for 0 ≤ n < m has finite index on prefixes of Z, by bounding
these values. It gives no state set, size or minimality statement. Normalisation on any finite
alphabet of nonnegative digits is then a rational function (Prop 7.3.10, Thm 7.3.9), and
addition is the case of digits {0..2K} (Cor 7.3.12). Figures 7.3 (Z(F, 1)) and 7.4 (normalisation
on {0, 1}) do not survive the text conversion of the pinned representation. Their state counts are
**unknown** here and are not compared with the results below.

## Construction 0: the carry automaton (any linear U; independently-proved)

For a prefix f let s(f) = (U(f), U(f0), …, U(f0^{m−1})) ∈ Z^m. If u_n = a₁u_{n−1} + … + a_m u_{n−m}
for n ≥ m, then u_{j+n} obeys the same recurrence whenever j + n ≥ m. So U(f0^m) = Σᵢ aᵢ U(f0^{m−i}),
and

  s(fa) = shift(s(f)) + a·(u₀, …, u_{m−1}),  shift(t₀, …, t_{m−1}) = (t₁, …, t_{m−1}, Σᵢ aᵢ t_{m−i}).

**Lemma 0.** The deterministic automaton on Z^m with start 0, these transitions and final states
{t₀ = 0} recognises exactly Z(U, d) over the digits {−d..d}. *Proof.* s(w)₀ = U(w). ∎

The automaton is infinite. Its trim part (accessible and co-accessible states) recognises the same
language, and is finite exactly when Z(U, d) is recognised by a carry automaton of this kind. For
F (m = 2) the step is (x, y) –a→ (y + a, x + y + 2a), because U(f00) = U(f0) + U(f) and u₁ = 2.

The reference `carry_automaton` explores from 0 and prunes only states proved not co-accessible.
A non-co-accessible state has only non-co-accessible successors, so pruning loses no trim state.
`fibonacci_prune_factory` and `generic_prune_factory` state their bounds. The pruned exploration is
then trimmed exactly by backward search.

## The Fibonacci coordinates (independently-proved)

Put vⱼ = u_{j+1} − βuⱼ and wⱼ = u_{j+1} − β'uⱼ. Since β + β' = 1 and ββ' = −1, these satisfy
v_{j+1} = β'vⱼ, w_{j+1} = βwⱼ, v₀ = 2 − β = β'² and w₀ = 2 − β' = β². Summing against the
digits of f, with (x, y) = s(f):

  y − β'x = β² π(f),  y − βx = β'² π'(f),  x = (β²π(f) − β'²π'(f))/√5.

Since {1, β'} is a Z-basis of Z[β] and β² is a unit, z = (y − β'x)/β² is a bijection Z² → Z[β].
In this coordinate the step is z ↦ βz + a, and its conjugate is z' ↦ β'z' + a. Reading a digit
expands z and contracts z'. The final states are those with β²z = β'²z'.

## Theorem 1 (the window; independently-proved)

For d ≥ 1 the trim part of the carry automaton of Z(F, d) has state set

  S_d = {(x, y) ∈ Z² : |y − βx| < d and |y − β'x| < β³d} = {z ∈ Z[β] : |z| < βd, |z'| < β²d}.

Its final states are {(0, y) : |y| < d}. There are 2d − 1 of them.

*Proof.* Write z, z' for the coordinates of a state.

1. *Accessible ⇒ |z'| < β²d.* For an accessible state, |π'(f)| ≤ d Σ_{j<|f|} |β'|^j < d/(1 − |β'|) = β²d.
2. *Accessible and co-accessible ⇒ |z| < βd.* Let fh ∈ Z with |h| = n. From x(fh) = 0,
   |π(fh)| = β^{−4}|π'(fh)| < d/β². Also π(fh) = βⁿπ(f) + π(h) and |π(h)| ≤ dβ(βⁿ − 1).
   Hence |π(f)| < dβ − dβ^{−n}(β − β^{−2}) < dβ.
3. *S_d ⊆ accessible (backward greedy walk).* Predecessors by digit a are z₁ = (z − a)/β, with
   |z₁'| = β|z' − a|. Take a = round(z') if |z'| ≤ d + ½, and a = sign(z')·d otherwise. Then
   |a| ≤ d and |z₁| ≤ (|z| + d)/β < βd, using 1 + 1/β = β.
   - In the second case |z₁'| = β(|z'| − d) < |z'|, because |z'| < β²d = βd/(β − 1).
   - In the first case |z₁'| ≤ β/2. After that, every later step is of the first case with
     |a| ≤ 1.

   The walk stays in the finite set S_d, and the second case strictly decreases |z'|. Once the
   walk is in the first case, |z₁| ≤ (|z| + 1)/β. On the eventual cycle, M = max|z| satisfies
   M ≤ (M + 1)/β, so M ≤ β. The cycle therefore lies in E_acc = {|z| ≤ β, |z'| ≤ β/2} ∩ Z[β].
   This set is {0, ±β}, that is, the states (0, 0) and ±(2, 3). Each is accessible: β = π(10).
   Reversing the walk gives a path from a cycle state to the given state.
4. *S_d ⊆ co-accessible (forward greedy walk).* Successors are z₁ = βz + a and z₁' = β'z' + a, so
   |z₁'| ≤ |z'|/β + d < β²d. Take a = −round(βz) if |βz| ≤ d + ½, and a = −sign(z)·d otherwise.
   - The second case gives |z₁| = β|z| − d < |z|, strictly decreasing.
   - The first case gives |z₁| ≤ ½. Thereafter |a| ≤ 1 and |z₁'| ≤ |z'|/β + 1.

   Unless a final state is met earlier, the cycle satisfies M' ≤ M'/β + 1, that is, |z'| ≤ β².
   It then lies in E_co = {|z| ≤ ½, |z'| ≤ β²} ∩ Z[β] = {(0, 0), (0, ±1)}, which are final.

Finally, x = 0 in S_d forces |y| < d. ∎

The sets E_acc and E_co do not depend on d. Steps 3–4 bound |x| ≤ 3 and |y| ≤ 5 on them, and
`verify_all.py` §3 enumerates them in a larger box. Both walks are also replayed on every window
point for d ≤ 12.

## Theorem 2 (minimality; independently-proved)

The carry automaton on S_d is the minimal trim DFA of Z(F, d). The complete minimal DFA has
|S_d| + 1 states, counting the sink.

*Proof.*
- From a final state (0, y), the digit a = −y (allowed, since |y| < d) leads to the final state
  (0, −y). So every useful state accepts continuations of infinitely many lengths.
- Let z₁ ≠ z₂ and put D = z₁ − z₂ ≠ 0. After a common word of length n the x-coordinates differ
  by (β^{n+2}D − β'^{n+2}D')/√5. Since D' ≠ 0 and |β/β'| > 1, this vanishes for at most one n.
- Choose a continuation accepted from z₁ whose length avoids that n. It ends at x ≠ 0 from z₂.

Hence distinct states are Nerode-inequivalent. ∎

## Theorem 3 (size; independently-proved)

The substitution (p, q) = (y − βx, y − β'x) has Jacobian √5. So S_d counts the lattice points in
an open parallelogram of area (2d)(2β³d)/√5, with O(d) columns, and

  |S_d| = (4β³/√5) d² + O(d) = (4 + 8/√5) d² + O(d) ≈ 7.5777 d².

The exact values for d = 1..30 are 5, 29, 65, 121, 189, 269, 369, 481, 613, 757, 917, 1089, 1281,
1485, 1701, 1937, 2185, 2453, 2733, 3029, 3337, 3665, 4005, 4365, 4737, 5121, 5525, 5941, 6373,
6817 (computational-evidence; `results.txt` §2). At d = 30 the ratio |S_d|/d² is 7.5744. No closed
form is claimed. The count is a Beatty-type sum Σₓ #(ℤ ∩ (βx − d, βx + d) ∩ (β'x − β³d, β'x + β³d)).

## Normalisation and addition (independently-proved construction; source-stated existence)

Let c ≥ 1 and let w ∈ {0..c}^L.
- Pad w on the left with t zeros, where u_{L+t} > c·u_{L+1}. This suffices because
  U(w) ≤ c(u_{L+1} − 2).
- Read pairs (a, b), with input a ∈ {0..c} and output b ∈ {0, 1}, in the product of the carry
  automaton on S_c (fed a − b ∈ {−1..c}) with the two-state automaton of {0,1}-words without the
  factor 11.
- Accept at a final carry state.

*Correctness.*
- An accepted output g has no factor 11 and has value U(w). Stripped of leading zeros it is
  therefore ⟨U(w)⟩_F, by Example 7.3.2 and the uniqueness of normal representations.
- Conversely, ⟨U(w)⟩_F has length at most L + t, and the padded pair is accepted. Every state on
  an accepting path is useful, so the trim automaton keeps it.

The transducer is letter-to-letter on the padded input. It is not left-sequential. The reference
`normalise_fib` reads off the unique accepted output. The case c = 2 adds two normal
representations digitwise, as in Cor 7.3.12.

The trim product has 5, 20, 43, 73, 111 and 160 states for c = 1..6, with 9, 53, 156, 336, 617
and 1021 transitions (computational-evidence). Minimality of these transducers is **not**
claimed.

## Delimiting counterexamples (independently-proved)

Prop 7.3.11 cannot drop "characteristic polynomial = minimal polynomial of a Pisot number":

1. **u_n = n + 1**, with characteristic polynomial (X − 1)².
   - For k ≥ 1 let f_k put +1 at weights 4ⁱ and 2·4ⁱ and −1 at weight 3·4ⁱ, for i < k. These
     triples are disjoint, so U(f_k) = 0 and the digit sum is σ(f_k) = k. Then
     U(f_k0ⁿ) = U(f_k) + nσ(f_k) = nk.
   - The values of {−1,0,1}-words of length n are all integers in [−n(n+1)/2, n(n+1)/2]. So for
     n ≥ 2k − 1 some h of length n has U(h) = −nk, and f_kh ∈ Z.
   - For the same h, f_lh has value n(l − k) ≠ 0 when l ≠ k.

   So the f_k are pairwise Nerode-inequivalent, and Z(U, 1) is not recognisable.
2. **u_n = 2F_n − 1** (1, 3, 5, 9, 15, …), with characteristic polynomial (X − 1)(X² − X − 1).
   Here the dominant root β is Pisot, but the polynomial is not minimal.
   - Every word satisfies U(w) = 2U_F(w) − σ(w). For f_k = (1, −1, −1)^k we have π(f_k) = 0,
     hence π'(f_k) = 0, U_F(f_k0ⁿ) = 0 and U(f_k0ⁿ) = −σ(f_k) = k for all n.
   - Since u_i ≤ 2(u₀ + … + u_{i−1}) + 1, the signed {−1,0,1}-values of length n fill an integer
     interval. So some h has U(h) = −k: f_k is co-accessible.
   - The same h gives f_lh the value l − k.

   Hence Z(U, 1) is not recognisable.

In both cases the dominant (β-) part of the carry state stays bounded. A non-contracting
eigen-direction (the root 1) carries an unbounded invariant, the digit sum, that separates
classes. The co-accessible carry-state counts within total length L grow accordingly (`results.txt`
§6). The Notes' Perron non-Pisot obstruction (Frougny–Solomyak) was not read and is not used.

## Transport and further systems

- **Tribonacci** (u = 1, 2, 4, 7, …; X³ − X² − X − 1 minimal, Pisot). The trim carry automaton
  has 7 states for d = 1 and 91 for d = 2. It agrees with brute force and is Moore-minimal
  (computational-evidence only). The minimality proof above uses only that the difference
  sequence is a nonzero recurrence with a simple dominant root, plus infinitely many accepted
  lengths from every useful state. The second ingredient is open for general U.
- **Erasure and boundary cases.** Lemma 0 includes the empty word: U(ε) = 0, so ε ∈ Z. Every
  0^k ∈ Z. The start state is final.

## Information

The state of a prefix is exactly π(f) ∈ Z[β]. The automaton forgets the digits and keeps this
algebraic integer. The window records which algebraic integers can still be cancelled. The
contracting coordinate bounds what can have been written, and the expanding coordinate bounds
what can still be cancelled. The representation-count series in
[numeration-representation-counts](../laws/numeration-representation-counts.md) reuses these
states as the index set of an ℕ-linear representation.
