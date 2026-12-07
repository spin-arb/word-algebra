# The free hull, computed: flattening, hull factorisation and transport

```toml
id = "construction:free-hull-flattening"
kind = "construction"
notation = "A alphabet; A* free monoid, 1 empty word; X ⊆ A⁺ finite; H(X) the free hull (smallest free submonoid of A* containing X); base(M) minimal generating set; Lg(X) = Σ|x|; Alph(X) letters used; Y ∘_φ Z composition of codes (acow §6.2.4); r(X) = Card base H(X)"
standing = "mixed: hull definition, stability criterion, defect theorem, First_Y(X) = Y and composition source-stated; flattening algorithm, certificates, step bound, hull factorisation with uniqueness, transport laws and conjugacy hull independently-proved and second-reader checked (research/equations-and-constraints/free-hull-second-reading/log.md); all corroborated by computational-evidence"
statement = "Flattening (replace y' = yw by w whenever w Y* ∩ Y* ≠ ∅) terminates after at most Lg(X) − Card Alph(X) steps, whatever the choices, at the base Y of H(X); each step carries a finite relation as certificate. Every finite X ⊆ A⁺ factors uniquely (up to renaming B) as X = Y ∘_φ Z with Y a code and Z ⊆ B⁺ hull-full (H(Z) = B*). For every morphism θ, H(θX) = H(θ(H X)); for injective θ, H(θX) = θ(H X)."
hypotheses = "X finite, 1 ∉ X (for a morphic image the empty word is discarded)"
sources = ["cow / cow-ch1-ms (sha256 8b0490eb…4cb076), manuscript pp. 5–7, §1.2: Prop 1.2.1, Example 1.2.2, Prop 1.2.3 (stability), Cor 1.2.4, free-hull definition, Theorem 1.2.5 (defect) and proof, Cor 1.2.6; p. 14 Problem 1.2.4; printed pages unknown", "acow / acow-ms (gzip sha256 24d07369…abd8e), manuscript pp. 179–183, §6.2: Theorem 6.2.1, Prop 6.2.2, Prop 6.2.3, Example 6.1.1 (continued), Example 6.2.8, §6.2.4, Props 6.2.10–6.2.11; printed pages unknown"]
dependencies = ["cow Prop 1.2.3 (a submonoid is free iff stable)", "acow Prop 6.2.2 (First_Y(X) = Y)", "acow Prop 6.2.11 (X = Y ∘ Z when Alph_Y(X) = Y)", "law:conjugacy-equation-canonical-parametrisation (library/laws/conjugacy-equation.md)", "law:defect-graph-bound-refinement (library/laws/defect-theorem-graph-bound.md)"]
evidence = ["research/equations-and-constraints/defect-theorem-free-hull/README.md", "research/equations-and-constraints/defect-theorem-free-hull/hull.py", "research/equations-and-constraints/defect-theorem-free-hull/check.py", "research/equations-and-constraints/defect-theorem-free-hull/results.txt", "research/equations-and-constraints/free-hull-second-reading/log.md"]
```

## What the sources state

Both volumes define H(X) as the intersection of all free submonoids containing X (cow p. 6;
acow §6.2.1). That intersection is free because a submonoid P is free iff it is *stable*:
p, q, pw, wq ∈ P imply w ∈ P (cow Prop 1.2.3). The defect theorem (cow Thm 1.2.5; acow Thm
6.2.1) says Card Y ≤ Card X − 1 when X is not a code. Its proof shows that the first-factor map
α: X → Y is onto and, when X is not a code, not injective (acow Prop 6.2.2: First_Y(X) = Y).
acow Prop 6.2.11 writes X = Y ∘ Z when X ⊆ Y* and Alph_Y(X) = Y. Neither volume, in the pages
read, says how to compute H(X).

## Operation 1: the certified step (independently-proved)

**Lemma (step).** Let Y ⊆ A⁺ be finite. Y is not a code iff there are y ≠ y' in Y with y' = yw
(w ≠ 1) and q, r ∈ Y* with wq = r. In that case w lies in every free submonoid containing Y.

*Proof.* A nontrivial relation over Y can be shortened until its first factors differ:
y·r = y'·q with y ≠ y'. Both sides are the same word, so one first factor is a prefix of the
other, say y' = yw with w ≠ 1. Cancelling y gives wq = r. Conversely y·r = y'·q is a relation
whose first factors differ, so it is nontrivial. If P is free and contains Y, then p = y,
pw = y', q and wq = r lie in P. Stability gives w ∈ P. ∎

**Deciding wY* ∩ Y* ≠ ∅ with a witness.** Search the states "one side is ahead by the word d".
Start with the left side wq ahead by w. The side that is behind appends some y ∈ Y. Either it
stays behind (y is a proper prefix of d, new d = y⁻¹d) or it overtakes (d is a prefix of y, new
d = d⁻¹y, sides swap). It ties when y = d. Every d is a suffix of w or of a word of Y. The search
is therefore finite, at most 2(|w| + Lg(Y)) states. Parent pointers return explicit q and r
(`completion` in hull.py). This is the Sardinas–Patterson idea, run from one dangling suffix.

## Operation 2: flattening (independently-proved)

Start with Y₀ = X. While a step (y, y', w, q, r) exists, set Y_{k+1} = (Y_k ∖ {y'}) ∪ {w}. The
set union merges w with an existing element when w ∈ Y_k.

**Theorem.** Flattening stops after at most Lg(X) − Card Alph(X) steps. The final Y is the base
of H(X), whichever steps were chosen.

*Proof.* (i) *X ⊆ Y_k\* for all k:* y' = y·w ∈ Y_{k+1}\*, so Y_k ⊆ Y_{k+1}\*. (ii) *Y_k ⊆ H(X):*
by induction with the step lemma applied to P = H(X), which is free and contains Y_k.
(iii) *Termination:* Lg drops by at least |y| ≥ 1 per step. Alph(Y_k) = Alph(X): "⊆" because
Y_k ⊆ H(X) by (ii) and H(X) ⊆ Alph(X)\* (a free submonoid containing X), and "⊇" because
X ⊆ Y_k\* by (i). (Second-reader repair: the first version justified "⊆" by calling the words of
Y_k factors of X "by (ii)", which (ii) does not give; the conclusion is unchanged.) Every Y_k
has Lg ≥ Card Alph(X). (iv) At the end Y is a code, so Y\* is free. It contains X by (i), so
H(X) ⊆ Y\*. By (ii), Y\* ⊆ H(X). A free monoid has a unique base, so Y = base H(X). ∎

The trace is a certificate. Each entry is a relation y·r = y'·q over the current set. A reader
can replay it without trusting the search.

*Worked example* (cow Example 1.2.2 / acow Example 6.1.1, extended): X = {a, ab, ba, bb}.
Step 1: (a, ab, w = b; a·(ba) = (ab)·a), giving {a, b, ba, bb}. Step 2: (b, ba, w = a), which
merges, giving {a, b, bb}. Step 3: (b, bb, w = b), which merges. Base {a, b}.

## Operation 3: the hull factorisation (independently-proved)

Call Z ⊆ B⁺ *hull-full* if H(Z) = B\*.

**Theorem.** Let Y = base H(X), B an alphabet and φ: B → Y a bijection, extended to the
(injective) coding morphism φ: B\* → A\*. Set Z = φ⁻¹(X). Then:
1. X = Y ∘_φ Z, and Z is hull-full.
2. *(Uniqueness)* If X = Y' ∘_{φ'} Z' with Y' a code and Z' ⊆ B'⁺ hull-full, then Y' = Y and
   φ'⁻¹φ: B → B' is a renaming carrying Z onto Z'.
3. *(Converse)* For any code Y' and hull-full Z', base H(Y' ∘ Z') = Y'.
4. A hull-full code is an alphabet, Z = B. Hence r(X) = Card X iff X is a code, and
   r(X) = Card Alph(Z) for the hull factor Z.

*Proof.* Alph_Y(X) = Y by acow Prop 6.2.2, so acow Prop 6.2.11 gives X = Y ∘_φ Z. By transport
(Operation 4, injective case), φ(H(Z)) = H(φZ) = H(X) = Y\* = φ(B\*). Since φ is injective,
H(Z) = B\*. For (2) and (3), H(Y' ∘ Z') = φ'(H Z') = φ'(B'\*) = Y'\*, so the base is Y'. If also
X = Y' ∘ Z', then Y'\* = H(X) = Y\* and Y' = Y. Then φ and φ' are coding morphisms of the same
code, so φ'⁻¹φ maps letters to letters bijectively and Z' = φ'⁻¹(X) is the image of Z. For (4), a
code Z is the base of Z\* = H(Z) = B\*, so Z = B. The rank statements follow from the defect
theorem and from r(X) = Card Y = Card B. ∎

So every finite set is "a code applied to a hull-full set". The defect of X is visible
letterwise in Z: Card Z − Card Alph(Z) = Card X − r(X). Inverse map: given (Y, φ, Z), X = φ(Z).
Given X, `hull_factorisation` returns (Y, φ, Z) with B named by the shortlex order of Y.

## Operation 4: transport along morphisms (independently-proved)

**Theorem.** Let θ: A\* → C\* be any morphism, possibly erasing. Then H(θX ∖ 1) = H(θ(H X) ∖ 1).
If θ is injective, H(θX) = θ(H X), with base θ(Y).

*Proof.* "⊆" holds because X ⊆ H(X) and H is monotone. For "⊇", let P = H(θX). Then θ⁻¹(P) is a
stable submonoid: if p, q, pw, wq ∈ θ⁻¹(P), then θp, θq, θp·θw and θw·θq lie in P, and stability
of P gives θw ∈ P. So θ⁻¹(P) is free (cow Prop 1.2.3; this is cow Problem 1.2.4) and contains X.
Hence it contains H(X), and θ(H X) ⊆ P. For injective θ, θ(Y\*) = θ(Y)\* is free with base θ(Y)
and contains θX, so H(θX) ⊆ θ(H X). ∎

*Use.* To compute the hull of a morphic image it is enough to flatten θ(Y), which is no larger
than θ(X).

*Counterexample outside the injective case.* X = {a, b} is its own hull. θ(a) = aa and
θ(b) = aaa give θ(H X) = {aa, aaa}\*, which is not free, while H(θX) = a\*. An erasing instance
found by random search: θ(a) = 1, θ(b) = aa with X = {ab, abb, baa}. There θ(Y) = {aa, aaaa} but
H(θX) has base {aa}.

## Corollary: the hull of a conjugacy solution (independently-proved)

Write a solution of xz = zy (x ≠ 1) canonically as x = uv, y = vu, z = (uv)ᵏu with v ≠ 1
(library/laws/conjugacy-equation.md). Let X = {x, y, z} ∖ {1}.
- If uv ≠ vu, then base H(X) = {u, v}.
- If uv = vu, then u = tⁱ and v = tʲ for a primitive t, and base H(X) = {t^gcd(i,j)}, with
  gcd(0, j) = j.

*Proof.* Suppose uv ≠ vu. Then u, v ≠ 1 and {u, v} is a code (cow Cor 1.2.6), so H(X) ⊆ {u,v}\*.
Conversely let P be free and contain X. With p = (uv)ᵏ ∈ P, w = u and q = (vu)ᵏ ∈ P we
have pw = (uv)ᵏu = z ∈ P and wq = u(vu)ᵏ = z ∈ P, so stability gives u ∈ P. Then
p = u, w = v, q = u give pw = uv and wq = vu, so v ∈ P.

Suppose uv = vu. Then every element of X is a power of t, with exponents i+j and k(i+j)+i. A free
submonoid of t\* is (tᵐ)\*, because two powers of t commute. The smallest one containing X has
m = gcd(i+j, k(i+j)+i) = gcd(i, j). ∎

So the conjugacy equation has defect exactly one in the generic case, and its hull recovers the
canonical pair (u, v) as a set. The frozen first expectation for the commuting case ("primitive
root of x") was wrong. It is kept in the log, together with the witness u = v = aa.

## Boundaries and evidence

X = ∅ has hull {1} with base ∅. A singleton is a code. H is a closure operator (extensive,
monotone, idempotent) and H(X ∪ X') = H(H X ∪ H X'). check.py compares the flattening output with
an independent brute force: among codes made of factors of X with at most Card X elements and
containing X in their star, it takes the unique least one, and it decides codes by the classical
Sardinas–Patterson set iteration. The two agree on all 5 526 sets in the exhaustive binary range
and on 2 000 random sets over {a, b, c}. Certificates replay, the step bound holds, the hull
factor is hull-full every time, and transport holds for 300 random morphisms. results.txt has
the recorded run.
