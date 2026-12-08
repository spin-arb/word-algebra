# Coplactic operations: e_i, f_i, σ_i on words, and the crystal graph of coplactic classes

```toml
id = "coplactic-operations"
kind = "operator"
notation = "A = {1 < … < n}; for 1 ≤ i < n, e_i, f_i: A* → A* ∪ {0}, σ_i: A* → A*; Q recording tableau, P insertion tableau; γ(x_1 x_2 … x_m) = x_2 … x_m x_1 cyclic shift; Yamanouchi: every suffix v has |v|_1 ≥ … ≥ |v|_n"
standing = "source-stated (acow sec. 5.5: definition p. 160, Theorem 5.5.1, Proposition 5.5.2; sec. 5.6: Proposition 5.6.1, Theorem 5.6.3, Corollary 5.6.4; Problem 5.5.1); independently-proved here: the parenthesis description, Yamanouchi = highest weight, the action on concatenations, Proposition 5.5.2 given Theorem 5.5.1, Proposition 5.6.1 (full case analysis); computational-evidence: checks S9-S11 and S15 of research/algebra-and-congruences/acow5-taquin-schur-cyclage/ (exhaustive over n ≤ 4 letters, n^m ≤ 70 000)"
statement = "The operators e_i, f_i, σ_i act on a word through its restriction to {i, i+1}, after cancelling the factors (i+1) i. They preserve Q, so they act on each coplactic class {w : Q(w) = t}. Their effect on P depends only on P, so they commute with the plactic quotient. The coloured graph of f_i-arrows has the coplactic classes as connected components. Two classes are isomorphic exactly when their tableaux have the same shape. The σ_i satisfy the Coxeter relations of S_n and commute with the cyclic shift γ."
hypotheses = ["A finite totally ordered; i and i+1 consecutive letters", "f_i, e_i partial (value 0 when undefined); σ_i total"]
sources = ["acow / acow-ms ms pp. 160-162, sec. 5.5: definition of e_i, f_i, σ_i with the worked example p. 160, Theorem 5.5.1, the graph Γ, Proposition 5.5.2, Figure 5.1 p. 163", "acow-ms ms pp. 162-164, sec. 5.6: Proposition 5.6.1, Lemma 5.6.2, Theorem 5.6.3, Corollary 5.6.4", "acow-ms ms pp. 170-171, Problem 5.5.1", "acow-ms ms p. 172, Notes (Lascoux-Schützenberger 1988; Kashiwara crystal bases)", "printed 2002 locators unknown"]
dependencies = ["library/structures/plactic-monoid.md", "library/derivations/robinson-schensted/robinson-schensted.md", "library/laws/knuth-equivalence-cross-section.md", "library/laws/plactic-schur-littlewood-richardson.md", "library/structures/cyclage-charge.md", "research/algebra-and-congruences/acow5-taquin-schur-cyclage/"]
```

## Construction

Fix `i < n` and write `a = i`, `b = i+1`. Letters other than `a` and `b` are inert. In `w|_{a,b}`, repeatedly bracket adjacent factors `b a` and delete them, until none is left (ms p. 160). The result is the same as a parenthesis matching with `b` as an opening bracket and `a` as a closing one. A closer `a` is matched with the nearest unmatched opener `b` to its left, scanning left to right. The unmatched letters always read `a^r b^s`, with every unmatched `a` to the left of every unmatched `b`. Then:

- `e_i` turns the **leftmost unmatched `b`** into `a`. Its value is 0 if `s = 0`.
- `f_i` turns the **rightmost unmatched `a`** into `b`. Its value is 0 if `r = 0`.
- `σ_i` rewrites the unmatched positions from `a^r b^s` to `a^s b^r`. It never takes the value 0.

Matched letters and other letters are untouched. Equivalently, `σ_i w = f_i^{r−s} w` if `r ≥ s` and `e_i^{s−r} w` if `s > r`. The worked example on ms p. 160, `w = 21112211112` with `i = 1`, is reproduced exactly for `e_1`, `f_1` and `σ_1` (check S9(ex)). A mutation that brackets `a b` instead of `b a` fails every S9 check.

Elementary properties, proved from the description:

- `e_i f_i w = w` when `f_i w ≠ 0`, and `f_i e_i w = w` when `e_i w ≠ 0`. Changing the rightmost unmatched `a` into `b` creates a new unmatched opener. That opener is the leftmost unmatched `b`, since all other unmatched `b`'s lie to its right, and the matching of every other letter is unchanged. So each vertex has at most one incoming and at most one outgoing `i`-arrow, and the `i`-coloured graph is a disjoint union of strings (ms p. 162).
- `σ_i` is an involution on words. It changes the evaluation by exchanging the multiplicities of `i` and `i+1`.
- *Concatenation (tensor rule).* `f_i(w'w'')` is `w' f_i(w'')` when `w''` keeps an unmatched `a` after `w'`'s leftover openers have consumed the leftmost unmatched `a`'s of `w''`. Otherwise it is `f_i(w') w''`. Dually, `e_i(w'w'')` acts on `w'` if `w'` keeps an unmatched `b`, and on `w''` otherwise. The argument is given in library/laws/plactic-schur-littlewood-richardson.md (proof of Theorem 5.4.5, step 1).
- *Yamanouchi = highest weight.* `e_i w = 0` for all `i` if and only if `w` is Yamanouchi. An opener is unmatched exactly when some suffix contains more openers than closers.

## Theorem 5.5.1 (source-stated; exhaustive evidence)

Let `h` be any of `e_i`, `f_i`, `σ_i` (ms pp. 160–161).

- **(i)** If `h(w) ≠ 0` then `Q(h(w)) = Q(w)`.
- **(ii)** If `w ≡ w'` then `h(w) ≡ h(w')`.

*Source's route, paraphrased.* For (i) on two letters, the source writes `w = u a v` with `u` and `v` in the plactic classes forced by the bracketing. It shows that inserting `v` after `u a` or after `u b` produces the same sequence of shapes. For a general alphabet it reduces to two letters through standardisation and the inverse correspondence (Corollary 5.3.7). For (ii) it follows the changed letter through a single Knuth move. The only delicate case is `x y x ≡ y x x` with `x = a`, `y = b`, where the images `b b a` and `b a b` are again congruent.

*Evidence.* Check S9 covers every word over `n ≤ 4` letters with `n^m ≤ 70 000` (`m ≤ 14, 10, 8` for `n = 2, 3, 4`) and every `i` and `h`: 1 096 896 applications. Statement (i) holds in all of them. For (ii), every Knuth neighbour `u` of `w` has `P(h(u)) = P(h(w))`, and in addition `h(u) = 0` exactly when `h(w) = 0`. The source's statement leaves this nullity condition implicit.

**Consequence: the operators act on both sides of Robinson–Schensted.** By (i) and (ii), in coordinates `w ↔ (P(w), Q(w))` the operator `h` acts as `(p, q) ↦ (h̄(p), q)`, where `h̄(p) = P(h(reading(p)))` is an operator on tableaux. So `e_i`, `f_i`, `σ_i` are *coplactic*: they move a word within its coplactic class. They also descend to `Pl(A)`, where they act on the P-coordinate.

## Proposition 5.5.2: components and isomorphism types

Let `Γ` be the graph on `A*` with an `i`-coloured arrow `w → f_i w` (ms p. 162).

**(i) The connected components of `Γ` are the coplactic classes.** *Proof.* By 5.5.1(i), arrows stay inside a class. Conversely, from any word apply some `e_i ≠ 0` while one exists. Each step moves weight from `i+1` to `i`, so `Σ_k k·|w|_k` decreases strictly and the process stops at a highest-weight word, which is Yamanouchi. A class `{Q = t}` of shape `λ` contains exactly one Yamanouchi word. Its Yamanouchi words are those with `P = y_ν` for some `ν` (Lemma 5.4.7). The shape of `y_ν` is `ν`, and `P` and `Q` share a shape, so `ν = λ`. Robinson–Schensted then gives exactly one word, the one with `(P, Q) = (y_λ, t)`. Every word in the class is therefore connected to that word. ∎

**(ii) Two classes are isomorphic as coloured graphs if and only if their tableaux have the same shape.** *Proof.* If `t` and `t̃` have the same shape, the map `(p, t) ↦ (p, t̃)` is a bijection between the two classes. By the consequence of Theorem 5.5.1 it commutes with each `f_i`, including the value 0. If the shapes differ, compare the highest-weight vertices, which are the unique vertices with no incoming arrow. For a Yamanouchi word of evaluation `λ`, no `i+1` is unmatched, so the unmatched part is `a^{λ_i − λ_{i+1}}`. Hence its outgoing `i`-string has length `λ_i − λ_{i+1}`. These lengths, together with `|λ|`, determine `λ`. ∎

*Evidence.* Check S10, over n ≤ 4 and n^m ≤ 20 000: highest weights are exactly the Yamanouchi words; the string lengths are `λ_i − λ_{i+1}`; the union-find components of `Γ` are exactly the Q-fibres; and the map `(p, t) ↦ (p, t̃)` commutes with `f_i` on 148 323 edge instances. Figure 5.1 (the class of `t = 2211`, ms p. 163) is a picture of one such component; it was not transcribed or compared.

## The symmetric-group action (sec. 5.6)

**Proposition 5.6.1: `σ_i ∘ γ = γ ∘ σ_i`** (ms p. 163). *Proof, independently written.* If the first letter `x` is neither `a` nor `b`, the restriction to `{a, b}` is unchanged in order and there is nothing to prove. Otherwise write `w = x u`, and suppose the unmatched part of `u` is `a^{r'} b^{s'}`.

- *`x = a`.* A leading closer is unmatched, so `w` has unmatched part `a^{r'+1} b^{s'}`. In `γ(w) = u a`, the final `a` closes the last unmatched `b` of `u` if `s' ≥ 1`, and is unmatched otherwise. If `s' = 0`, both sides turn every unmatched `a` (those of `u` and `x`) into `b`. If `s' ≥ 1`, then `σ_i(w)` keeps `x = a` and writes `a^{s'−1} b^{r'}` over the other unmatched positions of `u`. The last of these positions, the last unmatched `b` of `u`, receives `b` because `r' + 1 ≥ 1`. On the other side, `σ_i(u a)` leaves that `b` and the final `a` matched. It writes `a^{s'−1} b^{r'}` over the remaining positions of `u`, the same positions with the same letters.
- *`x = b`, unmatched in `w`* (`r' = 0`). The unmatched part of `w` is `b^{s'+1}`, and every unmatched `b` becomes `a`. In `u b`, the unmatched part is `b^{s'+1}` with the same positions in `u`, and the same rewriting results.
- *`x = b`, matched in `w`* (`r' ≥ 1`). `x` closes against the first unmatched `a` of `u`, at position `q`. The rest of `w` is unmatched as `a^{r'−1} b^{s'}`, and `σ_i(w)` writes `a^{s'} b^{r'−1}` over it. In `u b`, the positions are `q`, then those `r'−1 + s'` positions, then the final `b`. They are rewritten `a^{s'+1} b^{r'}`, so `q` keeps `a`, the middle receives `a^{s'} b^{r'−1}`, and the final letter keeps `b`. The middle is the same as before.

In every case `γ(σ_i w) = σ_i(γ w)`. ∎ (The source lists the same four cases as immediate. Check S11a covers the full S9 range.) The operators `e_i` and `f_i` do not commute with `γ` in general. The proof uses the symmetric shape of the rewriting `a^r b^s ↦ a^s b^r`.

**Theorem 5.6.3: `σ_i² = 1`, `σ_iσ_j = σ_jσ_i` for `|i − j| > 1`, and `σ_iσ_{i+1}σ_i = σ_{i+1}σ_iσ_{i+1}`**, so `s_i ↦ σ_i` defines an action of `S_n` on `A*` and a linear representation on `Z⟨A⟩` (ms p. 164). The first two relations follow at once from the construction. The braid relation is source-stated. The source reduces it, through Theorem 5.5.1 and the cyclage Lemma 5.6.2, to tableaux whose letters `1, …, k+1` all lie in the bottom row, and finally to a single row, where `σ_i` permutes the letters only. Check S11b covers all three relations on the full S9 range.

**Corollary 5.6.4.** Each free Schur function `S_t` is invariant under this `S_n`-action. Hence the commutative `s_λ` are symmetric polynomials. This closes the gap left open at Definition 5.4.1, ms p. 155. *Proof.* `σ_i` is a bijection that preserves `Q` (5.5.1(i)), so it permutes each coplactic class. Taking the commutative image, `σ_i` exchanges the multiplicities of `i` and `i+1`. ∎ Check S11c verifies that `σ_i` maps each Q-fibre onto itself, for n^m ≤ 20 000.

## Problem 5.5.1 (statements source-stated; checks only)

- (1) `Des(w) = Rec(Q(w))`. A descent at `i` (`w_i > w_{i+1}`) corresponds to a *recoil* of `Q(w)`, meaning that `i+1` lies in a higher row than `i`. Check S15 covers n^m ≤ 20 000.
- (2b) `w ↦ Q(w)` is a bijection from the Yamanouchi words of evaluation `λ` onto `STab(λ)`. Check S15 covers |λ| ≤ 7. This is also immediate from Lemma 5.4.7 and Robinson–Schensted, as used in the proof of 5.5.2(i).
- (4) The problem asks to show that `Σ_{t ∈ STab(λ)} q^{maj(t)} = (q)_m s_λ(1, q, q², …)`, with `maj(t)` the sum of recoils, and that "this is equal to the Kostka polynomial `K_{λ,1^m}(q)`". **The finite data match the cocharge form `q^{m(m−1)/2} K_{λ,1^m}(1/q)` for every `λ ⊢ m ≤ 7`.** They do not match `K_{λ,1^m}(q)` as Theorem 5.6.8 of the same chapter defines it, through charge. The smallest instance is `λ = (2)`, `m = 2`: `Σ q^{maj} = 1`, while `K_{(2),(1,1)}(q) = q`. Check S15 computed `K` independently with Lusztig's formula (see library/structures/cyclage-charge.md). This is a difference of normalisation between the problem's last sentence and Theorem 5.6.8, and both conventions occur in the literature. It does not refute the major-index identity. Parts (2a), (2c) and (3) are not checked here (`unknown`).

## Transport and boundaries

- On the empty word and on one-letter alphabets every operator is trivial. `e_i` and `f_i` are 0 on words that avoid `{i, i+1}`, and `σ_i` fixes them.
- When `|w|_i = |w|_{i+1}`, the unmatched part has `r = s`, so `σ_i w = w`. This fact makes cocharge well defined (library/structures/cyclage-charge.md).
- What is forgotten: `σ_i` keeps `Q` and the shape and permutes the evaluation. Under it the plactic class moves (`P` changes) while the coplactic class stays fixed. This is the reverse of the Knuth congruence, under which `P` stays fixed and `Q` moves.
