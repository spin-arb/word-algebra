```toml
id = "biword-sorting-coherence"
kind = "law"
notation = "C_i, DB, N_Q, I(h), sorting paths"
standing = "independently-proved; finite classification computational-evidence"
statement = "Strict-descent biword sorting is confluent on all finite biwords iff the descending-triple braid law holds. Every pair of sorting paths is constructively connected by disjoint squares and descending hexagons. Involutivity alone does not imply this law."
hypotheses = ["Totally ordered top alphabet", "Arbitrary bottom alphabet", "Fixed Boolean local keep/swap rule Q; no involutivity assumption for directed confluence"]
sources = ["Independent derivation from the biword definition in library/constructions/biword-commutation-algorithm.md at df39ac1a877cd2e870253b4a07203eedd16c7003; no new primary-source locator claimed"]
dependencies = ["library/constructions/biword-commutation-algorithm.md"]
evidence = ["research/transformations-and-realisations/biword-sorting-coherence/log.md", "research/transformations-and-realisations/biword-sorting-coherence/check.py", "research/transformations-and-realisations/biword-sorting-coherence/results.txt"]
```

# Exactly when biword sorting schedules agree

## Objects and the three-column test

A biword is `(h,b)`, two words of equal finite length. Index positions from zero.
The operation `C_i` always exchanges `h_i,h_(i+1)`; it keeps the two bottom
letters if `Q(h_i,h_(i+1),b_i,b_(i+1))` is true and exchanges them otherwise.
Q depends on these four letters only. A **sorting step** permits `C_i` only
when `h_i>h_(i+1)`. A sorting path is a sequence of permitted indices ending
with a nondecreasing top word. Evaluation below reads index words left to right.

Define **DB**, the descending braid condition: for every `x>y>z` and every
bottom triple `(a,b,c)`, the two paths `010` and `101`, started at
`((x,y,z),(a,b,c))`, end at the same biword. This is an equality of the actual
bottom words, not merely their multisets or a quotient invariant. It is a
finite, executable test when both alphabets are finite. Values of Q at equal
tops never enter this test or any strict sorting step.

**Theorem 1.** The following are equivalent:

1. DB holds.
2. Every finite biword has a unique result under all sorting paths.
3. The directed sorting relation is confluent: any two descendants of a
   biword admit a common descendant.

These conditions do not require `C_i` to be invertible.

**Proof.** Let `I(h)` count pairs `p<q` with `h_p>h_q`. Every permitted step
reduces it by exactly one. Thus all paths terminate, after at most `I(h)`
steps; a terminal top word is precisely a nondecreasing one.

Consider two different permitted first steps. If their supports are disjoint,
each reads and changes letters untouched by the other, so doing both in either
order gives the same biword. If the positions are adjacent, both are descents
exactly when the three top letters are `x>y>z`. Each branch can make its next
two sorting steps, and DB says the resulting three-step endpoints agree.
These cases exhaust the local branching possibilities.

For completeness, induction on `I(h)` turns these local joins into unique
terminal results. For two first steps, use their local common descendant `v`.
Each first-step successor has smaller inversion count, so its terminal result
equals the terminal result reached through `v`. Consequently the original two
paths have the same terminal result. Any two partial descendants can finish to
that result, proving confluence. Conversely, apply either uniqueness or
confluence to a three-letter descending top. The paths `010` and `101` already
end in terminal states; a common descendant forces these states to coincide.
This is exactly DB. ∎

The resulting operation `N_Q(h,b)` is the unique sorted biword. It preserves
the multiset of each row and is idempotent. `canonical_path` followed by
`evaluate` implements it using leftmost descents. Without DB this still gives
a deterministic result, but the schedule is part of its definition. Sorting
as a map on all biwords need not be injective: it forgets the original top
order. Given that top order and an involutive rule, reversing its canonical
sorting path reconstructs the original bottom.

## Constructive coherence of sorting paths

**Theorem 2.** For a fixed top word, any two sorting paths are connected by
finitely many replacements of these forms inside a common prefix and suffix:

* `ij ↔ ji` when `|i-j|>1` (a square);
* `i(i+1)i ↔ (i+1)i(i+1)` on a strictly descending top triple (a hexagon).

Every intermediate path is a legal sorting path. This statement concerns
the top words and holds independently of Q. Under DB every replacement also
preserves the full biword endpoint.

**Constructive proof.** For paths `p,q` with the same first index, remove that
index and recurse at its successor, whose inversion count is smaller. If the
first indices differ, complete them to the square or hexagon prefixes `u,v`
described in Theorem 1. Their top endpoints agree. Choose the leftmost-descent
tail `t` from that endpoint. Recursively connect `p` to `ut`, replace `u` by
`v`, and recursively connect `vt` to `q`. Each recursive comparison shares
its first step, so strips it and decreases inversion count before branching
again. The zero-inversion case has only the empty path. This terminates and
constructs the desired chain. `homotopy` implements this proof. ∎

Thus one obtains a certificate for rearranging **sorting schedules**, not just
a claim that their evaluated endpoints agree. The construction is deliberately
an exact reference operation; no polynomial output-size bound is asserted.
No statement here identifies different chains of squares and hexagons with
one another. Such equality between proofs of path equivalence is a further,
higher coherence question.

## Which laws are different?

| Law | What it says in this setting | What it does not say |
|---|---|---|
| Involutivity | `C_i C_i = id` on every biword | Arbitrary schedules agree |
| Distant commutation | `C_i C_j = C_j C_i` for disjoint supports | Adjacent generators commute |
| Interchange | Applying independent maps to two fixed-length word blocks composes componentwise | Overlapping blocks are independent |
| DB | The adjacent hexagon agrees on descending top triples | Any equal-top operation behaves well |
| Full braid | `C_i C_(i+1) C_i = C_(i+1) C_i C_(i+1)` on all biwords | Involutivity, or equality of every path sharing endpoints |
| Directed confluence | Every branching sorting computation can be joined | All reversible paths are equivalent by a specified set of cells |
| Sorting-path coherence | Theorem 2 explicitly connects paths by squares and hexagons | Higher coherence among those certificates |

Here interchange is literal: for maps on separate fixed-length factors,
`(f'⊗g')∘(f⊗g)=(f'∘f)⊗(g'∘g)`, since each output component is computed
independently. The distant square is its special case. No commutativity of
the operations on a single factor follows.

**A sufficient extension to full braid.** Suppose additionally that all C_i
are involutions and act identically whenever the two top letters agree. Then
DB implies full braid. For three distinct top letters, the six top orders form
a hexagon, each edge a bijection on bottoms. DB identifies its two opposite
routes from the decreasing to the increasing order. Reverse edges and cancel
them: the hexagon loop is identity, and conjugating this loop to each vertex
proves all other braid instances. If two top letters agree, the edge that
exchanges them is identity; the two routes either consist of the same two
unequal-top moves or reduce by involutivity to identity. If all three agree,
all moves are identity. This proves the claim without an enumeration.

In this extension, involution, distant commutation and full braid are the
usual adjacent-transposition relations. They ensure that index words
representing the same permutation induce the same operator (the standard
presentation of the symmetric group). They do not say that different
permutations cannot act identically on a particular biword, especially with
repeated letters. Theorem 2 does not need this presentation theorem.

## Small separating witnesses

1. **Involutive, but not sorting-confluent.** The existing contextual rule
   `Q_H(x,y,a,b)=[(2a-2x-1)(2a-2y-1)(2b-2x-1)(2b-2y-1)>0]`
   is bi-symmetric and hence involutive. On the circuit with top `321` and
   bottom `123`, path `010` yields `(123,213)` while `101` yields `(123,312)`.
   Both are fully sorted. This is already a length-three circuit witness;
   lengths below three cannot branch at overlapping descents. Consequently
   there is no all-biword confluence theorem justifying arbitrary sorting in
   the existing Q_H bijection. Its canonical trace-reversal proof remains
   valid. This witness is not in the image of Δ: Δ(123) has top 123. Whether
   all sorting schedules agree on Δ's image is not settled here; no failure
   was found there through ternary length four. The initial draft inferred
   that this witness itself prohibited changing the inverse's schedule;
   that stronger inference is withdrawn (investigation log correction).
2. **Confluent strict sorting, but not full braid.** On `{1,2}`, set
   `Q(x,y,a,b)=[x≠y]` when `a≠b` (values when `a=b` are irrelevant).
   Each C_i is involutive. DB is vacuous because there is no decreasing
   triple of distinct top letters, so sorting is confluent at every length.
   At `(112,112)`, `010` yields `(211,112)` and `101` yields `(211,121)`.
   The equal-top identity hypothesis in the extension cannot simply be dropped.
3. **Confluence without involutivity.** Still on `{1,2}`, let Q be true except
   at `(x,y,a,b)=(1,2,1,2)`. Binary sorting is confluent by the same vacuity.
   From `(21,12)`, applying `C_0` twice gives `(21,21)`, not the input.
4. **Braid does not mean adjacent commutation.** With Q always false, whole
   columns exchange, so involutivity and full braid hold. From `(321,123)`,
   `01` yields `(213,231)` and `10` yields `(132,312)`. These differ.

## Finite classification and reference checks

On `{1,2,3}`, restrict Q to be symmetric in the two top letters and separately
in the two bottom letters. Off both diagonals there are nine independent
Boolean values: three unordered top pairs times three unordered bottom pairs.
Thus there are 512 **effective sorting rules**, independent of their equal-top
extensions. The checker exhausts all 27 bottom triples for top `321` for each
rule. Exactly **44** satisfy DB. This number is computational evidence; the
theorem, not a larger enumeration, extends each accepted rule to every length.

The checker also uses the equal-top identity extension and verifies its full
braid law on all 729 top/bottom triples for every rule, agreeing exactly with
DB. It checks every sorting path on all ternary biwords of lengths 0–4 for
the 44 accepted rules (324,764 rule/state pairs), and constructs 157 path
certificates containing 57 nontrivial cells. The exact masks, bit order,
witnesses and command are in the linked investigation and results.

Empty words and length-one words have only the empty path. With fewer than
three top letters DB is vacuous; repeated letters cause no omitted critical
overlap because simultaneous adjacent descents force strict inequalities.

## Relation to existing word mathematics

The [biword construction](../constructions/biword-commutation-algorithm.md)
uses involutivity to reverse one prescribed trace. It needs no arbitrary-path
coherence, and witness 1 explains why that distinction is essential.
The [plactic cross-section](knuth-equivalence-cross-section.md) supplies a
canonical tableau for a word congruence; a unique representative by itself
does not present all relations among transformation paths. Likewise, the
[conjugacy-equation normal form](conjugacy-equation.md) chooses a canonical
parameterisation of solutions, not equations among witnesses of rewriting.
The contribution here separates canonical objects from certificates comparing
their local construction paths. No plactic or conjugacy path-coherence theorem
is asserted.
