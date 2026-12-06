# Independent-letter swaps: normal forms and path coherence

```toml
id = "law:trace-swap-path-coherence"
kind = "law"
notation = "A finite totally ordered alphabet; I symmetric irreflexive independence; D = (A × A) minus I; s_i swaps positions i,i+1 when their letters are independent"
standing = "independently-proved; computational-evidence in the linked investigation; not independently reviewed"
statement = "A trace class is the linear-extension set of its dependence-occurrence poset. Relative to any target extension, inversion-decreasing legal swaps converge. All parallel reversible swap paths agree modulo backtrack cancellation, disjoint squares and independent-triple hexagons."
hypotheses = "Finite words; context-independent symmetric irreflexive independence; paths retain occurrence identity; only legal partial swaps are edges"
sources = ["Independent reconstruction; no primary-source theorem locator or novelty claim", "Context: pinned existing biword, plactic and conjugacy investigations, listed in research/algebra-and-congruences/trace-poset-path-coherence/log.md"]
dependencies = []
evidence = ["research/algebra-and-congruences/trace-poset-path-coherence/trace_paths.py", "research/algebra-and-congruences/trace-poset-path-coherence/check.py", "research/algebra-and-congruences/trace-poset-path-coherence/results.txt"]
```

All general assertions below have the standing **independently-proved** by the
arguments supplied; counts have **computational-evidence** standing. No theorem
is attributed to an unread source. These are word-mathematical constructions,
with no decoder requirement or performance claim.

## 1. Objects, meaning and the local laws

Put `uabv ≡ ubav` whenever `(a,b) ∈ I`, and close under equivalence and contexts.
The quotient `M(A,I) = A*/≡` is the trace monoid; a trace is an equivalence class,
not a recorded history of swaps. Concatenation descends because a swap remains
legal after adjoining either context. Empty words give the identity.

There are three different equality questions:

1. **Object equality:** do two words represent the same trace?
2. **Transport equality:** if each legal swap acts invertibly on some additional
   data, do two paths with the same word endpoints induce the same map?
3. **Equality between proofs of transport equality:** can two diagrams built
   from local path identities themselves be identified by higher relations?

The theorem answers the first two. It makes no uniqueness claim at the third
level. A specified semantic map `E:A*→B` is preserved by these swaps exactly
when `E(uabv)=E(ubav)` for every independent pair and context. For a monoid
morphism `E`, this is equivalent to `E(a)E(b)=E(b)E(a)` for `(a,b)∈I`: necessity
uses empty contexts, sufficiency uses the morphism law and each generating
swap. Thus an application must choose its meaning and check this condition.
In the free monoid, independent distinct letters are still unequal as ordered
products: `ab ≠ ba` literally. The quotient changes the equality being asked.

Paths are written in execution order. The following are *typed* path laws:
all displayed intermediate words must exist and all swaps must be legal.

- **Involutivity / cancellation:** `s_i s_i = id`. Symmetry of `I` supplies the
  reverse edge. It does not assert that another swap commutes with this one.
- **Disjoint commutation:** `s_i s_j = s_j s_i` for `|i-j|>1` when both initial
  swaps are legal. The two affected pairs do not change, so both residual swaps
  exist and give the same word.
- **Interchange:** performing transformations in disjoint word factors respects
  `(f ⊗ id);(id ⊗ g) = (id ⊗ g);(f ⊗ id)`, where `⊗` is concatenation and
  `;` is path composition. With fixed length-preserving swaps this is exactly
  the preceding square. It uses support and residual positions, not a blanket
  claim that arbitrary neighbouring transformations commute.
- **Braid / hexagon:** `s_i s_(i+1) s_i = s_(i+1) s_i s_(i+1)` when the three
  letters are pairwise independent. Each side reverses their order, crossing
  every pair once. Conversely, either full three-step path requires those three
  independent pairs. These are conditional path identities, not identities of
  everywhere-defined operators with failed guards silently ignored.

## 2. Occurrence poset and its inverse

For `w=a_0…a_(n-1)`, retain occurrences `0,…,n-1`, labelled by their letters.
Let `P_w` be the transitive closure of

`i <_P j` if `i<j` in the input and `(a_i,a_j)∈D`.

This is a poset since each generating relation increases the input index.
Equal-letter occurrences form a chain because `I` is irreflexive. Equivalently,
identify an occurrence by `(letter, its one-based occurrence number)`.

**Theorem 1.** The words equivalent to `w` are in bijection with the linear
extensions of `P_w`; read an extension's labels for the forward map. The inverse
matches the kth copy of each letter to its kth occurrence in `w`.

*Proof.* Swapping adjacent independent letters changes the relative order of
just that pair; all dependent-pair orders are unchanged. Thus every reached
ordering is an extension of `P_w`. Conversely, two adjacent incomparable
occurrences have independent labels: a dependent pair is comparable by its
input order. Swapping an adjacent incomparable pair preserves a linear
extension. To reach a chosen target extension from any extension, take the
first target occurrence, move it left to the first position, and recurse on
the remaining suffix. Every crossed occurrence is after it in the target but
before it in the current extension, hence incomparable. The swaps are legal.
Equal-letter occurrences cannot cross, so label-reading is injective and the
stated kth-occurrence matching is the inverse. ∎

In particular, *adjacent* occurrences with independent labels in an extension
are incomparable. If comparable, a dependence-chain witnessing their order
would either be a direct dependent pair or have an intermediate occurrence
between them, both impossible. Independence alone does not imply that distant
occurrences are incomparable: in `abc` with only `a I c`, the chain `a<b<c`
forces `a<c` through the intervening dependent letter.

**Constructive complete invariant.** Store each letter count and, for each
unordered dependent pair of distinct letters `{a,b}`, the projection onto
`{a,b}`. Two words have equal records iff they are trace equivalent. These
records specify precisely the generating orders between kth occurrences,
including the within-letter chains. Hence they give identical labelled posets;
Theorem 1 gives the converse. The empty independence graph recovers literal
word equality. Complete independence on distinct letters retains only counts.

**Multiplication of posets.** Take disjoint copies of `P_u` and `P_v`, put every
occurrence of `u` before every dependent-labelled occurrence of `v`, and take
transitive closure. This is `P_(uv)`. Kth-occurrence identifiers in the second
factor receive the first factor's count offsets. This constructs quotient
multiplication without choosing a representative, and associativity follows
because three factors impose exactly the same within-factor and ordered
cross-factor dependent relations under either bracketing.

## 3. Canonical words and a convergent orientation

Repeatedly remove the available minimal occurrence with smallest letter,
breaking ties by occurrence number. This finite topological sort gives an
extension `t`, and its label word `N(w)` is lexicographically least in the trace
class: at the first differing position, any extension must choose an available
occurrence, so a smaller available letter is always the better choice. Same-letter
available ties actually cannot occur because those occurrences form a chain.
The poset invariant implies `N(u)=N(v) iff u≡v`, and

`N(N(u) N(v)) = N(uv)`.

This is a canonical normal-form *function*. It need not be the output of
orienting the defining commutations alphabetically.

Fix **any** target extension `t`, rank its occurrences `0,…,n-1`, and let
`h_t(p)` count inverted rank-pairs in another extension `p`. Orient a legal
adjacent swap downward when its ranks are decreasing. Every adjacent inversion
is an incomparable pair: comparable occurrences have the same order in every
extension, including `t`. Hence it is legal. Unless `p=t`, its rank sequence has
an adjacent inversion. Every descending swap decreases `h_t` by exactly one,
so every descending run ends at `t`, after exactly `h_t(p)` steps. This proves
termination, confluence and a constructive sorting path, with at most
`n(n-1)/2` swaps. The target-rank orientation depends on the whole class and
chosen target, not just the two visible letter values.

**Small separating example.** Let `a<b<c`, with `a I b`, `b I c`, but not
`a I c`. Alphabet-decreasing adjacent swaps give

`cba → bca` and `cba → cab`.

Both outputs are irreducible in that orientation and distinct. The orientation
terminates (lexicographic decrease on fixed-length words over a finite alphabet)
but is not confluent. The trace has canonical word `bca`; target-rank sorting
of `cab` runs `cab → cba → bca`, initially *increasing* the alphabet word.
Length three is the first possible local branching for these length-two rules.

## 4. A constructive path-coherence theorem

Let `G_w` have the extensions of `P_w` as vertices and legal swaps as undirected
edges. Identify paths under backtrack deletion/insertion and replacement of
either boundary of each disjoint square or independent-triple hexagon.

**Theorem 2 (one-dimensional path coherence).** Every two finite paths in
`G_w` with the same endpoints are equal under these identifications.

*Local peak lemma.* At a vertex `z`, consider two distinct downward swaps
relative to target `t`. If disjoint, their results descend once more to a common
vertex, giving the lower boundary of a square. If adjacent, the three ranks
are strictly decreasing. Every pair is reversed relative to `t`, so every
pair of occurrences is incomparable, hence all three letters are independent.
Both three-swap sides of the hexagon are legal and downward. In either case,
the opposite boundary of the peak uses only vertices of height `<h_t(z)`.
If the two swaps agree, the peak is a backtrack and disappears. ∎

*Loop contraction and termination.* Take a nonempty closed edge path based at
`t`. Its endpoints have height zero; choose an internal vertex of maximum
height. Both neighbours have height one less, because every edge changes
inversion height by one. Replace this peak using the lemma. The multiset of
heights of path vertices strictly decreases: one maximum vertex disappears,
and every new vertex has smaller height. More concretely, the finite tuple
`(number at height H, …, number at height 1)` decreases lexicographically, with
`H≤n(n-1)/2` fixed. Such a sequence terminates by induction on the number of
coordinates. A nonconstant remaining loop would have another positive peak,
so the final path is the constant vertex `t`. Each step is an explicit allowed
path identity. ∎

For arbitrary parallel paths `p,q:x→y`, choose a legal path `r:t→x` by sorting
`x` to `t` and reversing it. Contract `r;p;q⁻¹;r⁻¹`. Cancellation gives `p=q`.
This also constructs an executable certificate for their equality. In
particular, the presented path groupoid is **thin** on each trace class: one
arrow between each pair of objects. Coherence does not say that all paths
literally have the same swap sequence, nor that diagrams between paths are
unique.

**Transport criterion.** Attach a set `F_v` to each vertex and an invertible map
to each oriented edge. These maps depend only on endpoints exactly when they
respect cancellation, every disjoint square and every independent-triple
hexagon. Necessity follows by comparing the parallel boundaries. Sufficiency
follows by replaying the contraction proof and applying each local map identity.
This criterion allows state-dependent transport; letter-level scalar
commutativity is not a substitute for its typed square and hexagon equations.

## 5. Why the hypotheses and distinctions matter

- **Braid is not pairwise commutation.** With three distinct fully independent
  letters, `abc --s_0 s_1--> bca` and `abc --s_1 s_0--> cab` differ, although
  the three-step braid holds and both swaps are involutions.
- **Involutions need not satisfy braid.** Give only `a I b` on `{a,b,c}` and
  totalise a forbidden swap to the identity. On `abc`, execution `s_0 s_1 s_0`
  returns `abc`, whereas `s_1 s_0 s_1` gives `bac`. Each total operator is an
  involution; disjoint operators commute. The three-step guarded paths of
  Theorem 2 simply do not exist here. Totalisation changes the asserted law.
- **Squares cannot replace hexagons.** With three distinct fully independent
  letters, the graph has six vertices and is a hexagon, with no disjoint square.
  Give each vertex fibre `ℤ`, one oriented edge transport `k↦k+1`, its reverse
  `k↦k−1`, and all other edges the identity. Cancellation and all available
  square laws hold, but transport around the hexagon adds one. Thus endpoint
  equality and those weaker laws do not imply transport coherence.
- **Hexagons cannot replace squares.** For `abcd`, with only `a I b` and
  `c I d`, the class graph is a four-cycle and there is no independent triple.
  The same single-edge translation makes its square transport nontrivial while
  every available hexagon law and cancellation hold. Both cycle claims and
  transports are checked in `check.py`.
- **Confluence does not identify labelled proofs by itself.** A terminating
  rewrite presentation with two separately named rules `r:x→y`, `s:x→y` is
  confluent. Without a cell identifying `r` and `s`, the reversible loop
  `r;s⁻¹` remains a nontrivial proof history. Taking rule histories as data is a
  different semantic choice from taking their common normal object.
- **No stronger dimensional claim.** The theorem contracts edge loops using
  specified two-dimensional cells. It supplies no relations between those
  contractions; a proof of such relations requires additional data. In
  particular, neither confluence nor Theorem 2 establishes unique fillings.

## 6. Transport and connections to existing investigations

Erasing any subalphabet preserves trace equivalence: a generating independent
swap either survives as the same swap or erases to equal words. This yields a
monoid morphism for every subalphabet. An injective relabelling preserving and
reflecting independence gives an isomorphism of the corresponding trace
monoids and occurrence-poset constructions. It preserves canonical lexicographic
words when it also preserves alphabet order. Order matters only for that choice
of representative, not the trace or path-coherence theorem.

These conclusions explain the boundaries of three existing constructions:

- [Biword commutation](../../research/transformations-and-realisations/biword-commutation-algorithm/README.md)
  proves involutivity and reversibility of a specified sorting construction for
  suitable contextual rules. The present proof requires the stronger fixed
  independence-poset model; arbitrary contextual biword rules do not inherit
  its squares or hexagons without separate verification.
- [The plactic cross-section](knuth-equivalence-cross-section.md) supplies a
  complete invariant by tableaux for different, length-three Knuth relations.
  The existence of that canonical object does not itself settle coherence of
  Knuth derivations. In contrast with traces, arbitrary-subalphabet erasure
  can fail for the plactic congruence, as that record's `132≡312` example shows.
- [The conjugacy equation](conjugacy-equation.md) works with literal free-monoid
  equality and a canonical solution parametrisation. Declaring letters
  independent changes which equations hold. Trace equality does not justify
  importing free-monoid cancellation or centraliser arguments without checking
  their hypotheses again.

## 7. Executable operations, costs and finite evidence

`trace_paths.py` provides dependence predecessor sets, lexicographic topological
sort, trace normal words, legal neighbours, target-rank sorting paths, loop
contraction and an independent certificate replay checker. It uses original
indices for occurrences. `contract_loop` requires a legal loop based at its
target; `verify_certificate` checks the poset domain, each edge, each cell and
the strict measure, and rejects an incomplete certificate. For parallel paths,
form the based comparison loop in Theorem 2 first.

Predecessor closure uses sets and takes at most cubic elementary set work in
word length; the simple topological-sort implementation is also polynomial.
Outputting the canonical word does not enumerate its class. Class enumeration
and loop contraction certificates can be large; no polynomial bound on the
latter is claimed. Sorting an individual extension uses at most quadratically
many swaps. Empty and one-letter words have a one-vertex path graph and empty
certificates; repeated letters retain their occurrence chains throughout.

Run:

```sh
python3 research/algebra-and-congruences/trace-poset-path-coherence/check.py
```

The frozen range covers all eight independence graphs on three letters and all
words through length five (2,912 inputs), plus the full four-letter permutation
class. Poset extensions are compared with independent literal-word BFS.
Dependent-pair projection signatures are checked on all 2,912 inputs.
Canonical multiplication is checked at 16,040 splits. Across 1,477 distinct
classes the checker validates 288 local peaks and contracts 1,740 spanning-tree
edge loops, replaying 4,971 cancellations, 343 squares and 76 hexagons. It also
checks the separating examples and rejection of a truncated certificate. These
are finite corroboration; the general theorems rest on Sections 2–4.
