# The conjugacy equation xz = zy: canonical parametrisation

```toml
id = "law:conjugacy-equation-canonical-parametrisation"
kind = "law"
notation = "A alphabet, q = Card(A); A* free monoid, ε empty word; |w| length; w^ω the infinite power; rev(w) reversal; p* = {p^i : i ≥ 0}"
standing = "mixed: existence source-stated; canonical form, inverse, counting, coset law and transport independently-proved; all corroborated by computational-evidence"
statement = "Φ(u,v,k) = (uv, vu, (uv)^k u) is a bijection from A* × A⁺ × ℕ onto the solutions (x,y,z) of xz = zy with x ≠ ε. The inverse takes k = ⌊|z|/|x|⌋ and u = the prefix of x of length |z| − k|x|."
hypotheses = "x ≠ ε (for x = ε see Boundary cases)"
sources = ["cow / cow-ch1-ms, manuscript p. 8, ch. 1 §1.3, Proposition 1.3.4 and Eqs. (1.3.2)-(1.3.5); printed page unknown", "cow / cow-ch1-ms, p. 8, Proposition 1.3.3 (unique pair for primitive conjugates)", "cow / cow-ch1-ms, p. 7, Propositions 1.3.1-1.3.2 (primitive root, commutation)"]
dependencies = ["cow Prop. 1.3.1 (unique primitive root)", "cow Prop. 1.3.2 (commutation)", "cow Prop. 1.3.3 (conjugates of primitive words)"]
evidence = ["research/equations-and-constraints/conjugacy-equation/README.md", "research/equations-and-constraints/conjugacy-equation/check.py"]
```

## What the source states

Lothaire, *Combinatorics on Words*, §1.3, Proposition 1.3.4 (manuscript `cow-ch1-ms`, p. 8;
standing **source-stated**). Two words x, y ∈ A⁺ are conjugate iff xz = zy for some z ∈ A*.
More precisely, xz = zy holds iff there are u, v ∈ A* with x = uv, y = vu and z ∈ u(vu)*.

The proposition asserts existence only. Its proof picks n with n|x| ≥ |z| ≥ (n−1)|x|. When |z|
is a multiple of |x| two values of n satisfy this, so the proof yields two decompositions:
(u, v) = (x, ε) and (u, v) = (ε, x). The canonical form below removes this ambiguity.

## The canonical parametrisation (independently-proved)

Let S = {(x, y, z) ∈ A⁺ × A* × A* : xz = zy} and T = A* × A⁺ × ℕ.

- **Forward.** Φ(u, v, k) = (uv, vu, (uv)ᵏu).
- **Inverse.** Ψ(x, y, z) = (x[0, r), x[r, |x|), k), where k = ⌊|z|/|x|⌋ and r = |z| − k|x|.
  Here x[0, r) is the prefix of x of length r and x[r, |x|) is the remaining suffix.

**Theorem.** Φ maps T into S, and Φ and Ψ are mutually inverse bijections T ⇄ S.

*Lemma (prefix lemma).* If xz = zy and x ≠ ε, then z is a prefix of x^ω.
Proof by induction on |z|. Since z is a prefix of zy = xz, if |z| ≤ |x| then z is a prefix of x.
If |z| > |x|, write z = xz′. Then xxz′ = xz′y, so xz′ = z′y with |z′| < |z|. By induction z′ is
a prefix of x^ω, and so is z = xz′. ∎

*Proof of the theorem.*

- *Φ lands in S.* uv·(uv)ᵏu = (uv)ᵏu·vu, and uv ≠ ε because v ≠ ε.
- *Ψ∘Φ = id.* With x = uv we have |z| = k|x| + |u|, and 0 ≤ |u| < |x| because v ≠ ε. So
  ⌊|z|/|x|⌋ = k, r = |u|, and the length-|u| prefix of uv is u.
- *Φ∘Ψ = id on S.* By the lemma, z = xᵏu where u = x[0, r). Put v = x[r, |x|), which is
  nonempty since r < |x|. Then xz = zy reads (uv)ᵏ⁺¹u = (uv)ᵏu·y, and (uv)ᵏ⁺¹u = (uv)ᵏu·vu.
  Cancelling (uv)ᵏu on the left gives y = vu. ∎

Ψ needs only the lengths of x and z and a prefix of x. Solving and verifying are linear in
|x| + |z|.

## Consequences (independently-proved)

1. **One solution per length.** For every x ∈ A⁺ and every m ≥ 0 there is exactly one pair
   (y, z) with |z| = m and xz = zy. In it, z is the length-m prefix of x^ω and y is x rotated by
   m mod |x|: y = x[r, |x|)·x[0, r) with r = m mod |x|. This follows from the theorem because Ψ
   depends only on x and |z|. Hence S has exactly qⁿ elements with |x| = n and |z| = m. The
   number does not depend on m.
2. **Coset law for a fixed pair.** Let x, y ∈ A⁺ be conjugate, with primitive roots p and q.
   By Prop. 1.3.3 there is exactly one pair (u₀, v₀) with v₀ ≠ ε, p = u₀v₀ and q = v₀u₀. Then
   Z(x, y) = {z : xz = zy} = p*u₀ = u₀q*.
   Proof:
   - pu₀ = u₀v₀u₀ = u₀q, so p*u₀ = u₀q*.
   - ⊇: write x = pᵉ. By Prop. 1.3.3, y = qᵉ. Then x·pⁱu₀ = pⁱu₀·qᵉ.
   - ⊆: take z ∈ Z(x, y) with Ψ(x, y, z) = (u, v, k). Since u is a prefix of x = pᵉ, write
     u = pʲu₁ with |u₁| < |p|. Then y = vu is the rotation of pᵉ by |u₁|, which equals
     (p[|u₁|, |p|)·u₁)ᵉ with u₁ = p[0, |u₁|). The primitive root is unique (Prop. 1.3.1), so
     q = p[|u₁|, |p|)·u₁. Uniqueness of the pair (u₀, v₀) then gives u₁ = u₀, and
     z = xᵏu = p^{ek+j}u₀. ∎

   So Z(x, y) contains a word of length m iff m ≡ |u₀| (mod |p|), and then exactly one. If y is
   not a conjugate of x, Z(x, y) = ∅. Z(x, x) = p* recovers Prop. 1.3.2. Ψ alone keeps the
   fixed-pair picture hidden: it fixes x but lets y vary with |z|.
3. **Commutation case.** x = y iff uv = vu, iff u and v are powers of one word (Prop. 1.3.2).
   In the canonical form, x = y iff |u| is a multiple of |p|.

## Transport

- **Nonerasing morphisms (natural).** Let h : A* → B* be a morphism with h(A⁺) ⊆ B⁺. Then
  Ψ(h(x), h(y), h(z)) = (h(u), h(v), k), where (u, v, k) = Ψ(x, y, z). Proof: (h(x), h(y), h(z))
  = Φ(h(u), h(v), k), and h(v) ≠ ε, so (h(u), h(v), k) ∈ T. Ψ∘Φ = id then gives the identity.
  So Ψ is a natural transformation between the functors S and T on the category of free
  monoids with nonerasing morphisms, where a morphism h acts on T by h × h × id. The exponent
  k is invariant.
- **Erasing morphisms (fails).** Take h(a) = a and h(b) = ε. The solution (ab, ba, a) has
  parameters (a, b, 0). Its image (a, a, a) has canonical parameters (ε, a, 1), not the
  image (a, ε, 0), which lies outside T. An erasing morphism can also send x to ε, and then
  the image leaves S altogether (see the boundary x = ε). Both behaviours occur in the recorded
  run of check.py.
- **Reversal (an anti-automorphism).** (x, y, z) ∈ S iff (rev y, rev x, rev z) ∈ S. The
  parameters (u, v, k) correspond to (rev u, rev v, k): rev y = rev u·rev v, and
  rev z = (rev u·rev v)ᵏ rev u.

## Boundary cases

- **x = ε.** Comparing lengths forces y = ε, and then every z ∈ A* is a solution. The family is
  outside S. Read literally with u = v = ε, Eq. (1.3.3) would allow only z = ε. The source
  takes x, y ∈ A⁺ throughout the proposition and its proof, so this is not a discrepancy.
- **z = ε.** k = 0, u = ε, v = x, y = x.
- **|z| a multiple of |x|.** u = ε, v = x, y = x, z = xᵏ. This is where the source's proof
  admits two decompositions.

## Information

Φ is a bijection and forgets nothing. The triple (x, |z|) already determines the whole solution:
the map (x, m) ↦ (x, y, z) is a bijection from A⁺ × ℕ onto S. It is the composite of Φ with
(x, m) ↦ (x[0, m mod |x|), x[m mod |x|, |x|), ⌊m/|x|⌋).

## Computational evidence

[check.py](../../research/equations-and-constraints/conjugacy-equation/check.py) runs with the
Python standard library only, and the recorded run passes.

- All claims were checked exhaustively over {a, b} with |x| ≤ 7 and |z| ≤ 9, and over
  {a, b, c} with |x| ≤ 4 and |z| ≤ 6.
- The coset law was checked over {a, b} with |x| ≤ 6, |z| ≤ 8, and over {a, b, c} with
  |x| ≤ 3, |z| ≤ 6.
- Transport was checked on 200 seeded random morphisms {a, b, c}* → {a, b}*.

These checks corroborate the proofs above. They do not replace them.

## Open

- The free-group analogue (cow Problem 1.3.1). x = gyg⁻¹ is solved by a coset of the
  centraliser of x, which is the cyclic group generated by its primitive root. How does that
  coset restrict to the coset law above inside A*?
- Simultaneous conjugacy xᵢz = zyᵢ.
- Whether acow or appcw states the canonical form: unknown, not searched.
