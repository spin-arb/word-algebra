# Second reading: free hull flattening, certified hull rewriting, hull rank chain, dependency-graph bound

Claim `equations-and-constraints--free-hull-second-reading` (append-only log).

Records read (master 88edcfa): `library/constructions/free-hull.md`, `library/laws/defect-theorem-graph-bound.md`
(integrated by #28 at f0a8b98), `library/constructions/certified-free-hull.md`, `library/laws/hull-rank-chain.md`
(integrated by #30 at aef2fcf). Evidence dirs: `../defect-theorem-free-hull/`, `../certified-free-hulls/`.

## Frozen rule (written before any extended computation, 2026-12-06T15:5xZ)

Question: does each proof in the four records establish its stated claim under the stated hypotheses, and are
the finite-evidence statements accurate?

Decision rule:
1. Every proof labelled independently-proved is read line by line against its hypotheses. A proof passes if
   each inference follows from the stated hypotheses, earlier results, or a cited source result (source results
   are taken as stated; I do not re-read the manuscripts, so their correctness is not re-certified here). A local
   gap that I can close in a sentence is recorded as a repair, not a failure; a false statement is an objection
   with a counterexample.
2. Finite claims (counts, minimal examples, "exactly four") are rerun from the frozen scripts (byte-identical
   output required) and re-derived with independently written code (`indep.py`), whose hull oracle uses a
   different method (unions of factorisations, no cardinality bound, no rewriting) and its own SP-set tests.
3. Extended domain for the independent oracle vs the recorded implementations: all binary sets of 1-4 distinct
   words of length <= 4; all ternary sets of 1-3 distinct words of length <= 3; all four modes, plus the
   combinatorial rank. Any disagreement is a failure to be explained, not tolerated.
4. Budget: this session (hold until 19:34Z); no more than ~1 h of CPU for the exhaustive reruns.
5. Standing outcome: a record whose proofs pass gets "second-reader checked" for the proofs read; finite
   verification is reported separately and never substitutes for a proof check.

## Reruns of the frozen checks (rule 2)

- `../defect-theorem-free-hull/check.py`: output byte-identical to its `results.txt` (8.6 s).
- `../certified-free-hulls/verify_all.py`: output byte-identical to its `results.txt` (17 s).

## Proof reading (rule 1): verdicts per proof

Notation as in the records. "Pass" means every inference checked; source results taken as stated.

### construction:free-hull-flattening (library/constructions/free-hull.md)

| item | verdict | notes |
|---|---|---|
| Step lemma (non-code iff a step exists; w in every free P ⊇ Y) | pass | shortening to differing first factors; stability with p = y, q, pw = y', wq = r |
| Completion search, state bound 2(\|w\| + Lg Y) | pass | every dangling word is a nonempty suffix of w or of an element of Y |
| Flattening theorem (termination ≤ Lg X − Card Alph X; output = base H(X), any choices) | pass with a one-line repair | (iii) justifies Alph(Y_k) ⊆ Alph(X) by "words of Y_k are factors of words of X by (ii) and the definition of H": (ii) gives Y_k ⊆ H(X), whose elements are not factors of X in general. Repair: H(X) ⊆ Alph(X)* because Alph(X)* is free and contains X; or, by induction, each new w is a suffix of an element of Y_k. Conclusion unchanged. |
| Hull factorisation 1–4 (existence, uniqueness up to renaming, converse, hull-full code = alphabet) | pass | uses acow Prop 6.2.2, 6.2.11 and the injective transport; Alph(Z) = B follows from H(Z) ⊆ Alph(Z)* |
| Transport H(θX∖1) = H(θ(HX)∖1); injective case | pass | θ⁻¹(P) stable for any submonoid P (no finiteness needed; cow Prop 1.2.3 is general); θ injective ⇒ θ(Y) a code |
| Counterexamples (θ(a)=aa, θ(b)=aaa; erasing θ) | pass | checked by hand and by `misc.py` |
| Conjugacy-solution hull, both cases | pass | k = 0 case of the first stability use is trivial (z = u); commuting case needs "P ∩ t* is free", which holds because intersections of free submonoids are free |

### law:defect-graph-bound-refinement (library/laws/defect-theorem-graph-bound.md)

| item | verdict | notes |
|---|---|---|
| Monotonicity c(Y') ≤ c(Y) along a flattening step; c(Y_end) = r(X) | pass | (a) needs f(u), f(v) ∈ Y' (true: y ∈ Y ∖ {y'}); (b) needs r ≠ 1 (true: r = wq, w ≠ 1); a code has no edges |
| r = 1 ⇔ c = 1; r = c when c ≤ 2 or Card X ≤ 3 | pass | X = ∅ (c = r = 0) is outside "r ≥ 1" but satisfies r = c trivially |
| Minimal strict example has Lg 7 over {a,b} | pass (argument), but the list is wrong | Lg ≤ 6 forces profile (1,1,2,2) ⇒ a, b ∈ X ⇒ c = 2; the argument is sound. The record then says "the least strict examples are {a, ab, ba, bb}, {b, aa, ab, ba} and {a, ab, ba, bba}". **Objection:** {a, ab, ba, bba} has Lg 8. Exactly two strict sets have Lg 7 (`graph.py`, and by hand: the profile (1,2,2,2) with one letter gives four candidates per letter, of which only {a,ab,ba,bb} and its a↔b image are strict). The three-element list is the first three entries of check.py's `minimal by Lg` print, which is truncated, not the Lg-7 class. |
| Subadditivity; non-monotone and non-submodular witnesses | pass | witnesses recomputed with the oracle |

### construction:certified-hull-rewriting (library/constructions/certified-free-hull.md)

| item | verdict | notes |
|---|---|---|
| Finite witness; code iff no meeting reachable | pass | |
| Infinite witness from a reachable cycle | pass | s c = c' s with \|c\| = \|c'\| > 0 (each cycle step appends a nonempty word to the side behind), so s c^ω = c'^ω |
| ω-code test (code and no reachable cycle) and the SP-set form | pass | uses "ω-code ⇒ code" (u = v gives u^ω two factorisations) |
| Certified-hull theorem (≤ Lg X − 1 steps, Card non-increasing, output = base of H_m) | pass | the mirrored ζ-step uses stability of M̃ on the reversed witness; for ru, "base of a right-unitary submonoid is a prefix code" (acow Problem 6.2.4(a), an exercise) has a two-line proof: b, bw in the base with w ≠ 1 gives w ∈ M and bw ∈ (M∖1)². Independence of the witness choices also holds for ru (same argument (iv)); the record states it only for free, ω, ζ. |
| Ultimately-periodic equality test (max preperiod + lcm of periods) | pass | standard |
| Consequence 2 (Problem 6.2.1(a), M_n = H_f for n ≥ K) | pass | monotonicity M_n ⊆ M_{n+1} holds for every n (p = 1), not only n = 0 as written |
| Consequence 3 (no defect for ru; Alph_{Y_u}(X) = Y_u) | pass; wording | the parenthesis "observed in 1211 of 6293 sets" attaches to the Alph statement but 1211 is the count of First_{Y_u}(X) ≠ Y_u (`results.txt`: ru-first-not-surjective) |
| Consequence 4 (two words: subtractive Euclid, Σ partial quotients − 1 steps) | pass | |
| Consequence 5 (conjugacy triple hull) | pass | each step uses the relation x·z' = z'·y with z' = (uv)^j u, a conjugacy identity |
| Boundary "X ⊆ z*: every hull is {ρ} with ρ the primitive root of the gcd power" | **objection** | X = {aa}: every hull is {aa}, not {a} (`misc.py`). Correct statement: with z = t^e, t primitive, X = {t^{n_1}, …}, every hull is {t^g}, g = gcd(n_i). |

### law:hull-rank-chain (library/laws/hull-rank-chain.md)

| item | verdict | notes |
|---|---|---|
| Lemma 1 (nesting), Lemma 2, chain theorem incl. r_ζ ≤ r_ω | pass | |
| Rank-one collapse; Card ≥ 6 for full strictness | pass | |
| Disjoint-alphabet additivity | pass with a gloss | for the binoid hulls the intersection is with A_i^∞; a free finitary binoid Y^∞ meets A_i^∞ in (Y ∩ A_i⁺)^∞ because a factorisation of a word over A_i uses only words over A_i |
| Transport under coding morphisms (r_f, r_ω, r_u) | pass | r_u: both images and preimages of right-unitary submonoids are right-unitary when φ(B) is a prefix code |
| Card 2 boundary | pass | |
| Thm 6.3.4 sharpness ("the shortest … is {aa, ab, bb, aab}") | pass; precision | four sets attain Lg 9: {aa,ab,bb,aab}, {aa,ab,bb,abb}, {aa,ba,bb,baa}, {aa,ba,bb,bba} (images under reversal and a↔b); none shorter (`misc.py`) |

No proof in the four records fails. Three statements are wrong as written (two finite-statement errors and
one boundary misstatement), and three proofs need the one-line repairs above. None changes a theorem.

## Independent computation (rule 3) — finite verification, not proof verification

| check | domain | result |
|---|---|---|
| `compare.py`: indep.py oracle vs hulls.py `hull` (+ its certificate checker) for free/ω/ζ/ru, vs hull.py `free_hull`, and both combinatorial-rank computations | all binary 1–4 sets of words of length ≤ 4 and ternary 1–3 sets of length ≤ 3: 41 849 sets (the frozen domains were 5 526 and 6 293) | 0 disagreements (77 s) |
| `random_ternary.py`: rewrite.py (own rewriting) vs oracle | 3 000 random ternary sets, Card ≤ 5, length ≤ 5 | 0 disagreements |
| `chain17.py`: fully strict chain, all binary 6-sets with Lg ≤ 16 / ≤ 17, own code | 120 039 / 415 431 sets (same counts as the record) | 0 / exactly the four recorded sets, ranks (2,3,4,5,6) confirmed by the oracle |
| `graph.py`: r ≤ c, r = c when c ≤ 2, c non-increasing along **every** flattening sequence (all choices, not one trace), all choices reach one base | frozen range (5 526 sets, 1 286 non-codes) and all 26 404 binary 4-sets with a word of length 4 | 0 failures; 148 strict in the frozen range (as recorded); exactly two strict at Lg 7; 1 714 strict in the extension |
| `stepbound.py`: longest flattening sequence vs Lg X − Card Alph X | frozen range, all choices | never exceeded; **never attained** (sharpness of the step bound is open) |
| `misc.py`: rank vectors, incomparability witnesses, strict-example hull bases, Thm 6.3.4 cases, Card-2 pairs (binary, length ≤ 5), conjugacy hulls, power sets | as listed | all as recorded except the two objections above |

The oracle's correctness rests on: a type (code, ω-code, ζ-code, prefix code) is closed under subsets, so the
base Y of an m-hull uses every element in factorising X (else Y ∖ {y} would give a smaller hull); hence Y is a
union of one factorisation per element of X, and it is the unique candidate W with W ⊆ V* for all candidates V.
It uses no cardinality bound and no rewriting.

## Outcome

Standing: the independently-proved parts of all four records are second-reader checked (proofs read in full by
a different participant; repairs and objections above applied to the records in the same change). Computational
claims are reproduced by independent code. Not re-certified: the source-stated results themselves (manuscripts
not re-read).
