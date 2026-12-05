# Biword commutations and the main algorithm (acow ch. 10)

Append-only investigation log. Claim: `transformations-and-realisations--biword-commutation-algorithm`, mechanism `acow:ch10:biword-main-algorithm`.

## 0. Bounded question, pins and budget (frozen 2026-12-05, before any measurement)

**Question.** Sections 10.5–10.11 of acow build a bijection T(·, Com) on each rearrangement class from a commutation rule on biwords. With the Cartier–Foata rule (φ) and the contextual rule (Ψ), it transports (exc) to (des), and (exc, den) to (des, maj). Which parts of this construction hold as stated, under which hypotheses, and with which arguments? The source omits several proofs: Lemma 10.6.2, Proposition 10.7.1, the invariance half of Theorem 10.10.3, and the identity Theorem 10.11.1. It defers a further identity, Theorem 10.11.2, to the literature. Its bijectivity argument for T (Property 10.9.1) is brief.

**Source pin.** `acow` / representation `acow-ms` (sha256 of `livre.ps.gz` `24d07369…abd8e`, verified locally on 2026-12-05; decompressed `livre.ps` `8b0beed1…c20218`). Chapter 10 starts at manuscript p. 291 (PostScript page 301). The material used is on manuscript pp. 291–292 (10.0) and pp. 301–313 (10.5–10.11). The chapter notes are on manuscript pp. 320–322. Printed 2002 page, theorem and item correspondence: **unknown**. Every locator below is a manuscript locator. The extracted text loses Greek letters, so the map names φ = T(·, Com_CF) and Ψ = T(·, Com_H) in (10.8.1) were checked by rendering manuscript p. 307. The standard circuit Γ and the well-factorised circuit Δ were checked the same way on manuscript p. 302.

**Hypotheses to test (H1–H9).**
- H1 (Lemma 10.6.2): Com is involutive when Q is bi-symmetric. Refinement to test: the exact condition needed.
- H2 (Prop. 10.7.1): Q_H(x,y;z,t) holds iff z and t are both in, or both outside, the cyclic interval ]x,y].
- H3 (Property 10.9.1 with Remark 10.9.2): T and T⁻¹ are mutually inverse bijections of each rearrangement class, for every bi-symmetric Q.
- H4 (10.9 analysis): T = (bottom word) ∘ U ∘ Γ, where U(Γ(b)) = Δ(T(b)); and T⁻¹ builds Δ(β) and then applies SORTB.
- H5 (Thm 10.10.3, invariance half): exc and den are invariant under Com_H on all circuits, and exc is invariant under Com_CF.
- H6 (Thm 10.10.3, second half): (exc, den) = (des, maj) on well-factorised circuits.
- H7 (Thm 10.11.1): maj computed from the maj-coding equals the classical major index.
- H8 (Thm 10.11.2): the circuit definition of den (10.11.1) equals the closed form exc-index + imv(Ex) + inv(Nex) (10.11.3).
- H9 (Thm 10.11.3): exc w = des φ(w) and (exc, den) w = (des, maj) Ψ(w).
- Worked examples 10.5.1, 10.6.3, 10.8.1, 10.10.2 and 10.11.4 are reproduced exactly.

**Decision rules (frozen).**
1. A hypothesis is *computationally supported* only if it holds for every instance in the frozen ranges below. One failure refutes it as stated; the counterexample is then recorded and minimised (shortest word, then smallest alphabet).
2. A statement gets `independently-proved` only with a complete argument written here, located against the source and checked against the computation. Otherwise its standing stays `source-stated` with `computational-evidence`.
3. A finite check never upgrades a general law to proved.

**Frozen ranges (budget).**
- R1: all words over {1..r} of length m, for (r, m) with r ≤ 3 and m ≤ 8; r = 4 and m ≤ 7; r = 5 and m ≤ 6. This covers every rearrangement class with those parameters.
- R2: all permutations of length ≤ 7.
- R3 (generic Q): for r = 3, 200 pseudo-random Boolean functions Q (seed 20261205) from each of three families: (a) bi-symmetric; (b) satisfying only the diagonal symmetry Q(x,y,z,t) = Q(y,x,t,z); (c) unrestricted. Each Q is tested on all words of length ≤ 6.
- R4: H1, H2 and H5's local identities over all quadruples (x,y,z,t) in {1..r}⁴ for r ≤ 7.
- Effort budget: about 3 hours of agent time, CPU under 15 minutes per run.

## 1. Attempts

(Appended below as they happen.)

### Attempt 1: implementation and first run (2026-12-05)

`biword.py` implements Γ, the increasing factorisation, Δ, Com_Q, SORTB, T, T⁻¹ and the statistics. It was written from the definitions in manuscript §§10.5–10.11. `check.py` runs the frozen ranges, and its output is in `results.txt` (deterministic, about 15 s).

Two discrepancies appeared in the first run. Both were resolved against rendered manuscript pages, not the text extraction:

1. **My error, corrected.** The extraction drops the relation symbol in imv (10.11.2). I had guessed `x_i ≤ x_j`. The rendered manuscript p. 312 shows imv w = #{i < j : x_i ≥ x_j}, the weak inversions, and the reading `+` in (10.11.3) is confirmed there. With the correct imv, Example 10.11.4 reproduces exactly: den b = 11 + 0 + 4 = 15.
2. **Source inconsistency, recorded.** Example 10.10.2 (manuscript pp. 310–311) says the circuit "has an excedance at places 2, 5, 8, so that exc α = 4". Recomputation gives excedances exactly at places 2, 5 and 8, so exc α = 3. The value 3 is the only one consistent with the chapter's own results. That circuit is Δ(Ψ(b)) for the word b of Example 10.11.4, where the source itself gets des Ψ(b) = 3 = exc b. Its stated den α = 15 is correct. The author's errata (`acow-errata`, sha256 `6c43cd6e…cc7d4`, verified) contain no chapter 10 entry. Whether the printed edition has the same text is **unknown**.

My first guess at the exact involutivity condition (Q(x,y,z,t) = Q(y,x,t,z) for z ≠ t) was wrong; the run's own assertion refuted it. The corrected condition (Proof P1 below) was then asserted over all 800 sampled rules and held. Family (b) "bi-symmetric off the diagonal z = t" was added at that point. The three originally frozen families were kept and reported unchanged.

**Result over the frozen ranges (decision rule 1):** none of H1–H9 has any failure. There were 51,737 words in R1 (every rearrangement class with those parameters, 1,011 classes) and 5,914 permutations in R2. R3: all 400 involutive rules (bi-symmetric, or bi-symmetric off the diagonal) give mutually inverse bijections. All 400 non-involutive rules make T non-injective on some class. The smallest failure found for a two-letter non-involutive rule is in the class of 1122.

### Attempt 2: independent proofs (2026-12-05)

Notation. [P] is 1 if P holds, else 0. The cyclic interval ]u,v] on 1..r is (u,v] if u < v, {a > u} ∪ {a ≤ v} if u > v, and ∅ if u = v. The convention ]u,∞] = {a > u} is the one the source uses for x_{m+1}. Both cases follow from the **indicator identity**

  (I)  [a ∈ ]u,v]] = [a ≤ v] − [a ≤ u] + [u > v]   (with [a ≤ ∞] = 1 and [u > ∞] = 0),

which is immediate from the three cases. It was also checked exhaustively for r ≤ 7.

**P1 (Lemma 10.6.2, sharpened).** Com_Q is involutive **iff** Q is bi-symmetric on all quadruples with z ≠ t. Values of Q with z = t never affect Com, because swapping two equal bottom letters does nothing. *Proof.* Apply Com at place i to the biletters x over z and y over t. If Q(x,y,z,t) holds, the result is y over z and x over t. The second application evaluates Q(y,x,z,t), and it returns to the start iff that value is true or z = t. If Q(x,y,z,t) fails, the result is y over t and x over z. The second application evaluates Q(y,x,t,z), and it returns iff that value is false or z = t. So involutivity says: for z ≠ t, Q(x,y,z,t) ⇒ Q(y,x,z,t), and ¬Q(x,y,z,t) ⇒ ¬Q(y,x,t,z). Apply the first implication to (y,x,z,t) too: Q is symmetric in {x,y} when z ≠ t. The second implication then reads ¬Q(x,y,z,t) ⇒ ¬Q(x,y,t,z), and applied to (x,y,t,z) it gives symmetry in {z,t}. The converse is the same computation. ∎ The source's sufficient condition (bi-symmetry) is therefore also necessary, up to irrelevant values.

**P2 (Prop. 10.7.1).** By (I), [z ∈ ]x,y]] = [z > x] − [z > y] + [x > y]. Hence the condition "z and t are both in or both out of ]x,y]" is equivalent to [z>x] − [z>y] = [t>x] − [t>y]. Each side lies in {0, sgn(y−x)}. Equality of the two sides is therefore equivalent to ([z>x] ⊕ [z>y]) = ([t>x] ⊕ [t>y]). Now (z − x⁺)(z − y⁺) < 0 iff exactly one of z > x and z > y holds, so the latter condition is Q_H. ∎ A corollary used below: for x ≠ y, Q_H(x,y,z,t) says that z and t lie on the same side of the *linear* interval (min(x,y), max(x,y)]. For x = y, Q_H is always true.

**P3 (structure of T; H4).** *Invariant.* Whenever step (3c) is reached with current D, the top letters at places 1..D−1 form a nondecreasing word. This holds at the start, because h is sorted. Step (3c) removes one letter B from that prefix and reinserts it at place D−1, and D then decreases, so the new prefix 1..D−2 is the old prefix minus one letter. Closing a cycle at (3b) only shortens the prefix. *Consequences.*
(i) In (3c), j is the greatest place with h_j = B in a nondecreasing prefix, so every letter passed over (places j+1..D−1) is strictly greater than B. Hence **every commutation T performs has distinct top letters**.
(ii) Each closed cycle occupies consecutive places, and its top word is the left rotation of its bottom word. Its first bottom letter is M, the greatest letter not yet used (it is h_D, by the invariant). Every other bottom letter in the cycle is a value B ≠ M taken from the remaining multiset, so it is less than M. The cycle is therefore dominated.
(iii) Cycles are prepended with nonincreasing M, so read left to right their first letters are nondecreasing.
(iv) Commutations at places < D never touch bottoms at places ≥ D.
So the final biword is a product of dominated cycles with nondecreasing first letters over the output β. Since the increasing factorisation is unique, the final biword is Δ(β). Uniqueness: a factor must start exactly at each left-to-right weak maximum. The first letter of a factor is at least every earlier letter, because earlier factors are dominated by first letters no larger than it. Every other position is smaller than its factor's first letter. The top word built in T⁻¹ step (2) is exactly the top of Δ(β); this was also checked.

**P4 (Property 10.9.1 for every involutive Q; H3).** By P3(i), the top-word evolution of T consists of moves "carry B rightward from j to D−1 over strictly larger letters, with the prefix before it nondecreasing". Undo the moves in reverse order. At each intermediate state the letters left of B's current place are nondecreasing, and the letter immediately left of B is larger than B until B is back at j. So the smallest strict descent of the whole top word is always immediately left of B. Places ≥ D, which are untouched by this move, only contain descents to the right of it. These are exactly SORTB's choices. Once a move is undone, the state is the one before that move, where the invariant holds again. SORTB stops only when the top word is sorted, which is the start of T. Hence **the commutation sequence SORTB applies to Δ(T(b)) is exactly the reverse of the sequence T applied** ("trace lemma", checked on all of R1 for both rules). The top words depend only on positions, not on Q. Each commutation is involutive (P1), so SORTB applied to Δ(T(b)) returns Γ(b). Therefore T⁻¹ ∘ T = id. T maps each finite class R(c) into itself, so T is a bijection of R(c) with inverse T⁻¹. ∎ This makes precise the brief argument after (10.9.2). It needs only the involutivity of P1, which Remark 10.9.2 asserts as bi-symmetry.

**P5 (relevance).** By P3(i), and because SORTB only commutes at strict descents, **T and T⁻¹ depend only on Q restricted to x ≠ y and z ≠ t**. In particular Q_CF agrees with Q_false on that domain, so **φ = T(·, Q_CF) = T(·, Q_false)**: the Cartier–Foata map is the "swap the whole biletter" rule (checked: 51,737/51,737). Q_true never moves a bottom letter, so T(·, Q_true) is the identity (checked).

**P6 (Thm 10.10.3 invariance half, a short proof; H5).** Commute at place i on a biword. Let P be the multiset of bottoms at places < i, and let x over z, y over t be the two biletters. Places outside {i, i+1} keep their den-contribution: the multiset of earlier bottoms is unchanged for every later place. Put Δ = [z>y] + [t>x] − [z>x] − [t>y].
*Q_H true (bottoms stay; new biletters y over z, x over t).* exc changes by Δ. Use (I) for each a in P: [a∈]z,y]] + [a∈]t,x]] − [a∈]z,x]] − [a∈]t,y]] = Δ, because the [a ≤ ·] terms cancel. The internal term changes by [z∈]t,x]] − [z∈]t,y]] = Δ, also by (I). So den changes by (|P|+1)·Δ. From P2, for x < y, Δ = [t ∈ (x,y]] − [z ∈ (x,y]], and symmetrically for x > y. So Q_H true gives Δ = 0.
*Q_H false (whole biletters swap).* exc is unchanged. The P-contributions move with their biletters. Only the internal term changes, from [z ∈ ]t,y]] to [t ∈ ]z,x]]. By (I), with z ≠ t, the difference is 1 − 2[z ≤ t] + c − a, where a = [z>x]+[z>y] and c = [t>x]+[t>y]. Q_H false means a and c have different parity. Monotonicity gives c − a ∈ {1, 2} when z < t, so c − a = 1, and c − a ∈ {−1, −2} when z > t, so c − a = −1. Either way the difference is 0.
So (exc, den) is invariant under every Com_H on every biword, not only on circuits. exc is invariant under Com_CF trivially: biletters swap when x ≠ y, and nothing changes when x = y. ∎ The source omits this proof as "lengthy but easy".

**P7 (converse: why the contextual rule).** The same computation shows, for z ≠ t and x ≠ y:
- keeping bottoms changes exc by Δ, and Δ ≠ 0 exactly when Q_H fails;
- swapping biletters changes den by ±1 when Q_H holds, since c − a is then even and 1 − 2[z ≤ t] = ±1.
Hence: (a) exc is Com_Q-invariant iff Q ⇒ Q_H on x ≠ y, z ≠ t. (b) den is Com_Q-invariant (even with empty prefix) iff Q = Q_H on x ≠ y, z ≠ t. Combined with P4 and the H6 argument below, (a) gives **a whole family of bijections** with exc w = des T(w, Q): every Q with Q_false ≤ Q ≤ Q_H on that domain. For r = 3 the domain has 12 bi-symmetric orbits (excluding x = y) on which Q_H is true. That gives 2^12 = 4096 distinct rules and, on the relevant domain, distinct maps. Their distinctness as maps is **not checked**. φ is the bottom element.

**H6 (well-factorised circuits; follows the source's route).** Take a dominated cycle with bottoms a_1 … a_k (a_1 the largest) and tops a_2 … a_k a_1. At an interior place, the excedance condition a_i > a_{i+1} is the descent condition, and p_i uses the same interval ]a_i, a_{i+1}] as q_i. At the cycle's last place (bottom a_k, top a_1) there is no excedance, since a_k ≤ a_1. Let b_1 ≥ a_1 be the next cycle's first letter, or ∞ at the very end. There is no descent, since a_k ≤ a_1 ≤ b_1. ]a_k, b_1] is ]a_k, a_1] together with (a_1, b_1]. No earlier letter lies in (a_1, b_1], since every earlier letter is at most its own cycle's first letter, which is at most a_1. So p = q there. At the end, the top is the maximal letter. ∎

**P8 (Thm 10.11.1; H7).** By (I), with x_{m+1} = ∞:
q_i = (i−1)[x_i > x_{i+1}] + L(i, x_{i+1}) − L(i, x_i), where L(i, v) = #{j < i : x_j ≤ v}.
Since L(i, x_{i+1}) = L(i+1, x_{i+1}) − [x_i ≤ x_{i+1}], the sum of the last two terms telescopes to L(m+1, ∞) − L(1, x_1) − #{i ≤ m : x_i ≤ x_{i+1}} = m − 0 − (m − des) = des. So Σ q_i = Σ_{descents i} (i−1) + des = maj. ∎ This is a direct proof rather than the induction the source mentions.

**Not proved here.** H8 (Thm 10.11.2, the closed form of den) stands as source-stated, attributed in the chapter notes to Foata–Zeilberger 1990 for permutations and to Han 1994 for words. Here it has only computational evidence: 51,737 words plus 5,040 permutations of length 7. A reduction found while trying: on the standard circuit, (I) gives den = excindex − exc + Σ_i #{j < i : x_j ≤ y_i} − C(m,2) + inv w. The remaining identity, Σ_i #{j < i : x_j > y_i} = cross(Ex, Nex) − exc − #{equal pairs in Ex}, was **not** completed. Here cross counts inversions between an Ex letter and a Nex letter.

### Attempt 3: the family of rules (R5, R6; frozen in `check_family.py`'s docstring before running)

`results_family.txt`, r = 3, all words of length ≤ 6:
- F1: 300/300 random rules below Q_H give bijections with exc → des. So do Q_false, Q_CF and Q_H.
- F2: T(·, Q_true) = id.
- F3 and F4: the local characterisations of P7 hold for r ≤ 5.
- F5: flipping any single orbit with x ≠ y in Q_H keeps T bijective but **breaks** the (exc, den) → (des, maj) transport somewhere at length ≤ 6. That holds for all 12 such orbits. Flipping an orbit with x = y changes nothing, as predicted by P5.
- F6: no commutation inside T or SORTB has equal top letters (0 of all commutations over R1 × 3 rules).
- F7: T(·, Q_CF) = T(·, Q_false) on all of R1.

Within single flips, Q_H is thus the only rule in its neighbourhood that transports den to maj. Whether *every* rule other than Q_H (off the diagonal) fails the transport is **unknown**: only single flips were tested.
