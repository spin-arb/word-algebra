# Centralizers in free associative algebras: Cohn's and Bergman's theorems

```toml
id = "law:noncommutative-centralizer-theorems"
kind = "law"
notation = "k a commutative field; X an alphabet (set of noncommuting variables), X* the free monoid, 1 the empty word; k<X> noncommutative polynomials, k<<X>> noncommutative formal series; a_w the coefficient of the word w in a; v(a) the X-adic valuation (length of a shortest word with nonzero coefficient; v(0) = ∞); deg a the X-degree; top(a) the highest homogeneous part; Z(a) = {c : ac = ca} the centralizer (in whichever algebra is named); k[t], k[[t]] one-variable polynomials and series; ρ(w) the primitive root of a nonempty word w"
standing = "mixed: Theorems 9.1.1, 9.5.1, Corollary 9.1.3, Theorem 9.3.1, Lemma 9.5.2, the appendix ingredients and their proofs are source-stated (outlines below are re-expressed, not re-derived line by line); the degree law, the monomial centralizer law and its elementary proof are independently-proved; finite checks over F_P are computational-evidence"
statement = "For every nonscalar series a in k<<X>>, Z(a) ≅ k[[t]], topologically, as the series in one element b of Z(a) with v(b) > 0 minimal (Cohn). For every nonscalar polynomial p in k<X>, Z(p) ≅ k[t] (Bergman). Both centralizers are commutative. Consequently Z(p) = k[z] for any z ∈ Z(p) of least positive degree d, the degrees of elements of Z(p) are exactly dℕ, and d divides deg p. For a nonempty word w, Z(w) = k[ρ(w)], by an elementary argument on words."
hypotheses = "k a commutative field (all fields in the chapter are commutative); a, p nonscalar (for a scalar the centralizer is the whole algebra); no finiteness of X is stated in Theorems 9.1.1 and 9.5.1"
sources = ["acow / acow-ms (gzip sha256 24d07369…abd8e), manuscript p. 275, §9.0 introduction (word analogue; plan of the proofs)", "acow / acow-ms, p. 276, §9.1, Theorem 9.1.1 (Cohn); pp. 276-277 its proof; p. 277 Corollary 9.1.3", "acow / acow-ms, pp. 279-281, §9.3, Theorem 9.3.1 (Bergman: Z(p) integrally closed) and Lemma 9.3.2 (idealizer lemma)", "acow / acow-ms, pp. 282-283, §9.5, Theorem 9.5.1 (Bergman) and Lemma 9.5.2", "acow / acow-ms, pp. 285-289, §9.7 appendix: Theorem 9.7.1 (Lüroth), Lemma 9.7.2, Theorem 9.7.3 (Cohn: subalgebras of k[t]), Theorem 9.7.4 a-e (valuation rings; Chevalley; Krull)", "acow / acow-ms, pp. 289-290, Notes (attributions: conjectured by Cohn 1963; proof following Bergman 1969 and Cohn 1985; Theorem 9.3.1 following Melançon 1993; analogues in free monoids, free groups, free Lie algebras; free-field case open in general)", "printed-edition pages: unknown"]
dependencies = ["operator:noncommutative-euclidean-division (library/operators/noncommutative-euclidean-division.md): Lemma 9.1.2, Theorem 9.2.1, Corollary 9.2.2", "construction:omega-maximal-root-homomorphism (library/constructions/omega-maximal-root-homomorphism.md): Theorem 9.4.1", "law:conjugacy-equation-canonical-parametrisation (library/laws/conjugacy-equation.md): commuting words share a primitive root (cow Prop 1.3.2)"]
evidence = ["research/algebra-and-congruences/acow9-centralizers/log.md", "research/algebra-and-congruences/acow9-centralizers/items.tsv", "research/algebra-and-congruences/acow9-centralizers/check.py (V4)", "research/algebra-and-congruences/acow9-centralizers/results.txt"]
```

## The word analogue this generalises

In X*, the words commuting with a nonempty word w are exactly the powers of its primitive root ρ(w) (source: §9.0, p. 275, as a well-known fact; cow Prop 1.3.2, see `law:conjugacy-equation-canonical-parametrisation`). So the centralizer of w in the monoid is the free monoid ρ(w)* ≅ ℕ. The chapter's theorems replace "monoid of words" by "algebra of series" or "algebra of polynomials" and ℕ by k[[t]] or k[t]. The stated consequence has the same shape: two commuting nonscalar polynomials (series) are both polynomials (series) in a third one.

## Cohn's theorem for series (source-stated, Theorem 9.1.1, p. 276)

**Statement.** Let a ∈ k<<X>> be nonscalar. There is b ∈ Z(a) with v(b) > 0 such that every c ∈ Z(a) has a unique expansion c = Σ_{n≥0} γ_n bⁿ with γ_n ∈ k. Hence Z(a) ≅ k[[t]] via b ↦ t, continuously for the X-adic and t-adic topologies.

**Argument (outline, re-expressed).**

1. *Series Levi lemma* (Lemma 9.1.2): if ab′ = ba′ with all four nonzero and v(a) ≥ v(b), then b left-divides a in k<<X>>. Proof idea: when b′ is invertible take q = a′b′⁻¹. Otherwise let m be a shortest word of b′. Every word of a′ is at least as long as m. Levi's lemma for words then cuts the common suffix m off every contributing term, giving aB = bA with B invertible (constant term b′_m ≠ 0). Recorded with the division operator.
2. *Divisibility inside the centralizer:* subtract the constant term so v(a) > 0. If c₁, c₂ ∈ Z(a) are nonzero with v(c₂) ≥ v(c₁), then c₂ = c₁d with d ∈ Z(a). Take n with v(aⁿ) ≥ v(c₂). Lemma 9.1.2 applied to aⁿc₂ = c₂aⁿ gives aⁿ = c₂q. Applied again to c₂q·c₁ = c₁·aⁿ it gives c₂ = c₁d. Cancelling c₁ in c₁ad = c₁da shows d ∈ Z(a).
3. *Expansion:* choose b ∈ Z(a) with least positive valuation. Peel off constants inductively: after subtracting γ₀ + … + γ_n bⁿ, the remainder has valuation at least (n+1)v(b), so it equals b^{n+1}d by step 2, and the next constant is the constant term of d. Uniqueness holds because v(Σ_{n≥m} γ_n bⁿ) = m·v(b) when γ_m ≠ 0.

**Corollary 9.1.3** (p. 277): the centralizer of a nonscalar element of k<<X>> or k<X> is commutative. For polynomials this holds because Z_{k<X>}(p) ⊆ Z_{k<<X>>}(p) ≅ k[[t]].

## Bergman's theorem for polynomials (source-stated, Theorem 9.5.1, p. 282)

**Statement.** For nonscalar p ∈ k<X>, Z(p) ≅ k[t].

**Proof architecture** (re-expressed; the source calls the proof indirect, p. 275, and the Notes, p. 289, call a simpler proof a real challenge):

| step | ingredient | location | role |
|---|---|---|---|
| 1 | Z(p) is commutative | Cor 9.1.3, p. 277 | lets Z(p) be treated as a commutative domain |
| 2 | Z(p) is a finitely generated algebra and a finitely generated k[p]-module | Lemma 9.5.2, pp. 282-283 | gives transcendence degree 1 and finite generation |
| 3 | every finitely generated subalgebra of k<X> has a nontrivial homomorphism to k[t] | Thm 9.4.1, pp. 281-282 | an injective map Z(p) → k[t] |
| 4 | Z(p) is integrally closed in its field of fractions | Thm 9.3.1, p. 279 | the image is integrally closed |
| 5 | an integrally closed subalgebra of k[t] is k or ≅ k[t] | Thm 9.7.3, p. 286 | concludes |

- *Step 2 (Lemma 9.5.2).* First the homogeneous case. For homogeneous nonscalar p there is a homogeneous q such that every homogeneous element commuting with p is a scalar multiple of a power of q. Here q is the lowest homogeneous part of Cohn's generator s of Z_{k<<X>>}(p). For general p of degree n, the top parts of elements of Z(p) commute with top(p), so they are scalar multiples of powers of the corresponding q. For each residue i mod n that occurs, let p_i be an element of least degree in that class. Subtracting a scalar multiple of p_i·p^l lowers the degree, so the p_i p^l span Z(p) over k.
- *Step 3 → injectivity.* A nontrivial f : Z(p) → k[t] has image ≠ k. Z(p) has transcendence degree 1 over k by step 2. A non-injective homomorphism would lower the transcendence degree to 0, which forces the image to be k, because no nonscalar polynomial is algebraic over k. So f is injective.
- *Step 4 (Theorem 9.3.1).* For a subring C of the fraction field that is a finitely generated Z-module, take a common denominator z₀. Then I = z₀C is an ideal of Z, and I·k<X> = r·k<X> is principal (Cor 9.2.2, since any two elements of the commutative Z have a common right multiple). Conjugation by r gives embeddings Z → k<X> and then C → k<X> extending the identity on Z. The idealizer lemma (Lemma 9.3.2: with R = {a : ra ∈ k<X>r}, a, ab ∈ R and a ≠ 0 imply b ∈ R) is proved with a Gauss-lemma argument in A<X>, A = k[t]. It shows the image lands back in k<X>. Maximal commutativity of a centralizer then forces C = Z.
- *Step 5 (Theorem 9.7.3).* This step is pure commutative algebra. Krull: an integrally closed domain is an intersection of valuation rings. Every proper valuation subalgebra of k(t) is a local ring R_p at an irreducible p or the degree ring D. Lüroth: a subfield of k(t) properly containing k is k(x). These together identify the integrally closed R as k[x] or k[y] with y = 1/(x − α).

## Independently proved consequences

**Degree law.** Let p ∈ k<X> be nonscalar and d the least positive degree of an element of Z(p).

1. The set of degrees of nonzero elements of Z(p) is exactly dℕ.
2. Z(p) = k[z] for every z ∈ Z(p) with deg z = d.
3. d divides deg p.

*Proof.* By Theorem 9.5.1, Z(p) = k[z₀] for some z₀. Since k<X> is a domain whose top homogeneous parts multiply without cancellation (top(ab) = top(a)top(b) ≠ 0), deg Σ_{i≤n} γ_i z₀ⁱ = n·deg z₀ whenever γ_n ≠ 0. So the degree set is (deg z₀)ℕ and d = deg z₀. An element of degree d is γ₁z₀ + γ₀ with γ₁ ≠ 0, which generates the same algebra. Finally p ∈ Z(p), so deg p ∈ dℕ. ∎

Read with the word analogue: d plays the role of |ρ(w)|, and "d divides deg p" is the analogue of |ρ(w)| dividing |w|.

**Monomial centralizer law (elementary).** For a nonempty word w, Z_{k<X>}(w) = k[ρ(w)], so d = |ρ(w)|.

*Proof (uses only words).* Write ρ = ρ(w).

- *Components commute separately.* w is homogeneous, so wr − rw = 0 holds iff it holds for each homogeneous component of r. It therefore suffices to take r homogeneous of degree e with wr = rw.
- *Shift map.* Compare coefficients. Every word of wr starts with w and every word of rw ends with w. So for each u in the support S of r, the word wu ends with w. Hence wu = σ(u)w for a word σ(u) of length e, and r_u = r_{σ(u)}. The map σ : S → S is injective, because left-cancelling w recovers u.
- *Commutation.* σ is a permutation of the finite set S. If σᵏ(u) = u, then wᵏu = uwᵏ. By cow Prop 1.3.2, u and wᵏ have the same primitive root, which is ρ. So every u ∈ S is a power of ρ of length e, and S has at most one element: r = λρ^{e/|ρ|}.

Summing over components gives Z(w) = k[ρ]. ∎

The argument uses no division in k. It goes through verbatim over any commutative coefficient ring; this extension is noted, not checked.

## Boundary and transport

- **Scalar p:** Z(p) is the whole algebra, which is noncommutative once |X| ≥ 2. Hence the hypothesis.
- **One letter, X = {x}:** k<X> = k[x], and Z(p) = k[x] for every nonscalar p (d = 1).
- **Series versus polynomials:** Z_{k<X>}(p) = Z_{k<<X>>}(p) ∩ k<X> is k[t] inside k[[t]]. The polynomial generator need not have the valuation of Cohn's series generator. The source passes from one to the other only through homogeneous parts (Lemma 9.5.2).
- **Automorphisms:** if φ is an automorphism of k<X>, then Z(φ(p)) = φ(Z(p)). Since φ preserves Z(p) ≅ k[t], the isomorphism type is invariant. The degree d is invariant only under degree-preserving automorphisms, for example letter permutations and the linear substitutions x ↦ Σ α_y y. This transport statement is independently-proved and immediate.

## Computational evidence (V4, over k = F_P, P = 2³¹ − 1)

For each p below, Z_{≤D} = {r : deg r ≤ D, pr = rp} was computed exactly as the nullspace of the commutator map. The basis is commutative in every case. The degrees attained are dℕ ∩ [0, D], dim Z_{≤D} = ⌊D/d⌋ + 1, and the powers of one degree-d element span Z_{≤D}. The cases are:

- the words xyxy, xyy, xxx and xyxyxy (d = |ρ|: 2, 3, 1, 2);
- the homogeneous q³ with q = xy − 2yx, and (xy + yx)²;
- hidden generators z² + 3z with z = x + xy, and z³ with z = xy + y + 5;
- six random polynomials of degree 2-3, with d = 1, 2 or 3;
- two three-letter cases.

These are finite truncations in one field, consistent with Theorem 9.5.1 and the degree law. They are not a proof of either. See results.txt for the run.

## Not established here

- The source's full proofs of Theorems 9.3.1, 9.7.3 and 9.7.4 were read but are recorded as outlines with source standing, not re-derived.
- No printed-page locators.
- No algorithm with a complexity bound for computing the generator z. The linear-algebra method in check.py is exact but exponential in D, because it uses all words up to degree D.
- The free-field centralizer problem is stated as open in general (Notes, p. 290). Its status after 2001 is unknown here.
