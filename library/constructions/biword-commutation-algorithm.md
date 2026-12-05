```toml
id = "biword-commutation-algorithm"
kind = "construction"
notation = "Gamma, Delta, Com_Q, SORTB, T(-, Com_Q), T^{-1}(-, Com_Q); phi = T(-, Com_CF), Psi = T(-, Com_H)"
standing = "independently-proved"   # bijectivity, structure, exact involutivity criterion; see 'Standing by part'
statement = "For every commutation rule Q that is bi-symmetric on quadruples with z != t, the main algorithm T(-, Com_Q) is a bijection of each rearrangement class R(c), with inverse T^{-1}(-, Com_Q) = bottom o SORTB o Delta; T depends only on Q restricted to x != y, z != t."
hypotheses = ["X = {1..r} totally ordered", "Q : X^4 -> Bool bi-symmetric on {z != t} (necessary and sufficient for Com_Q to be involutive)"]
sources = ["acow / acow-ms, manuscript pp. 301-309, sections 10.5-10.9: Definition 10.6.1, Lemma 10.6.2, Algorithm SORTB, section 10.7 (Q_CF, Q_H), section 10.8 (algorithm T, (10.8.1)), section 10.9 (T^{-1}, (10.9.1), (10.9.2), Property 10.9.1, Remark 10.9.2); printed 2002 locators unknown"]
dependencies = ["library/laws/maj-den-equidistribution.md"]
evidence = ["research/transformations-and-realisations/biword-commutation-algorithm/README.md", "research/transformations-and-realisations/biword-commutation-algorithm/results.txt", "research/transformations-and-realisations/biword-commutation-algorithm/results_family.txt"]
```

# The biword commutation algorithm T(·, Com_Q)

## Objects

- **Alphabet and classes.** Let X = {1, …, r} with its usual order. For a word b over X, R(b) is its *rearrangement class*: all words with the same letter multiset as b.
- **Biwords and circuits.** A *biword* is a pair (h, b) of equal-length words: the top h and the bottom b. Its *biletters* are the columns, each a top letter over a bottom letter. A *circuit* is a biword whose top is a rearrangement of its bottom.
- **Γ(b), the standard circuit.** The sorted rearrangement of b on top, b on the bottom.
- **Increasing factorisation.** A nonempty word u is *dominated* if its first letter is strictly larger than each of its other letters. Every word factorises uniquely as u¹u²⋯, a product of dominated words whose first letters are nondecreasing. A new factor starts exactly at each left-to-right weak maximum, that is, at each letter at least as large as every earlier letter.
- **Δ(b), the well-factorised circuit.** Replace each factor u by the *dominated cycle* with u on the bottom and its left rotation on top. (The left rotation moves the first letter to the end.) Both Γ and Δ are injective. A word is recovered from either circuit as its bottom.
- **Com_Q, commutation at place i.** Let Q be a Boolean function on X⁴. At place i the top letters h_i and h_{i+1} always swap. The bottom letters b_i, b_{i+1} stay in place if Q(h_i, h_{i+1}, b_i, b_{i+1}) holds, and swap otherwise.
  - Q ≡ false swaps whole biletters.
  - Q_CF(x,y,z,t) = [x = y] is the Cartier–Foata rule.
  - Q_H(x,y,z,t) = [(z − x⁺)(z − y⁺)(t − x⁺)(t − y⁺) > 0], with x⁺ = x + ½, is the contextual rule. Equivalently, z and t are both in or both out of the cyclic interval ]x, y]. For x ≠ y, this says z and t lie on the same side of the linear interval (min(x,y), max(x,y)].
- **SORTB.** While the top word is not sorted, commute at its smallest strict descent.
- **T(b, Com_Q).** Start from Γ(b). Repeatedly take D, the rightmost place not yet in a finished cycle, and M = h_D. Then follow bottoms:
  - Let B be the bottom at D.
  - If B = M, the places from D to the cycle's start form a finished cycle.
  - Otherwise, take the rightmost place j < D whose top is B. Commute at j, j+1, …, D−2, which brings B to the top at D−1. Then set D := D−1.
  
  The output is the final bottom word.
- **T⁻¹(β, Com_Q)** = bottom(SORTB(Δ(β))).

## Theorem (bijection), with proof outline

**Theorem.** Suppose Com_Q is involutive. Then T(·, Com_Q) maps each class R(c) bijectively onto itself, and T⁻¹(·, Com_Q) is its inverse. Com_Q is involutive exactly when Q is bi-symmetric, meaning symmetric in {x,y} and in {z,t}, on all quadruples with z ≠ t. Values with z = t never matter.

The full arguments are proofs P1, P3 and P4 in the [investigation log](../../research/transformations-and-realisations/biword-commutation-algorithm/README.md).

1. **Prefix invariant.** Whenever T reaches its "carry B" step with current D, the top letters at places 1…D−1 are sorted. Consequently every letter that B passes over is strictly greater than B. *Every commutation inside T has distinct top letters.* The same holds for SORTB, which only commutes at strict descents.
2. **Shape of the result.** Each finished cycle is dominated, and its first bottom letter is the largest letter still unused. Cycles are added right to left with nonincreasing first letters. By uniqueness of the increasing factorisation, the final circuit is Δ(T(b)).
3. **Trace reversal.** On Δ(T(b)), SORTB performs exactly the commutations T performed, at the same places in reverse order. This depends only on top words, so it holds for every Q. Since each commutation is involutive, SORTB returns Γ(b). So T⁻¹ ∘ T = id, and T is a bijection of the finite set R(c).

**Corollaries.**
- *Relevance.* T and T⁻¹ depend only on Q restricted to x ≠ y and z ≠ t. In particular, φ = T(·, Com_CF) equals T(·, Q ≡ false), and T(·, Q ≡ true) is the identity.
- *Family.* Suppose Q ⇒ Q_H on x ≠ y, z ≠ t. Then exc is invariant under Com_Q, so exc w = des T(w, Com_Q) by the argument of the [law record](../laws/maj-den-equidistribution.md). Q_H is the largest such rule and Q ≡ false (= Q_CF in effect) the smallest. For r = 3 there are 2¹² = 4096 such rules on the relevant domain. Whether they give pairwise distinct maps was **not checked**.

## Boundary and empty cases

- **Empty word.** T(ε) = ε.
- **Length 1, or r = 1.** There are no commutations, and T is the identity.
- **Rule Q ≡ true.** T is the identity for every word.
- **Fixed points.** Words whose increasing factorisation has only one-letter factors are exactly the nondecreasing words. For these Γ(b) = Δ(b), no commutation occurs, and T(b) = b for every Q.

## Transport

- **Preserved.** T preserves the letter multiset, so it acts inside each class R(c). It is equivariant under no letter permutation in general, since the order of X is used throughout.
- **What T forgets.** T keeps all information: it is a bijection of each class. The intermediate circuit records the cycle structure of the output's increasing factorisation.
- **What SORTB forgets.** SORTB alone forgets the commutation history. Only its reversal on Δ(T(b)) is canonical.

## Standing by part

| part | standing | evidence |
|---|---|---|
| Com_Q involutive ⇔ Q bi-symmetric on z ≠ t | independently-proved (sharpens Lemma 10.6.2, whose proof the source omits) | P1; 800 sampled rules, r = 3 |
| Prop. 10.7.1 (cyclic-interval form of Q_H) | independently-proved | P2; exhaustive for r ≤ 7 |
| T bijective with inverse T⁻¹, for every involutive Q | independently-proved (the source's argument is brief; Property 10.9.1) | P3, P4; all 51,737 words of R1, both rules; 400 involutive random rules |
| Non-involutive rules | computational-evidence: all 400 sampled non-involutive rules made T non-injective. That non-involutivity always breaks bijectivity is **unknown** | R3 |
| φ = T(·, Q ≡ false), T(·, Q ≡ true) = id | independently-proved | P5; F2, F7 |
| Worked examples 10.5.1, 10.6.3, 10.8.1 | reproduced exactly | `results.txt` |

## Source notes

- Manuscript locators only. The pinned representation is a pre-publication manuscript dated 30 May 2001, and its correspondence with the printed pages is unknown.
- The step "Com(h, c; j, j+1, …, D−2)" on manuscript p. 307 was read from the rendered page.
- The chapter notes credit the common biword-commutation frame to Foata and Han 1998, and φ to Foata 1965. They credit the Denert-transporting bijection for words to Han 1994. These attributions are bibliographical provenance only; the papers were not consulted.
