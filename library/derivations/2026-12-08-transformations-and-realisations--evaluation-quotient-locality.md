```toml
id = "evaluation-quotient-floor-locality"
kind = "derivation"
notation = "Notation of library/derivations/2026-12-08-explore--synthesis-51c970.md: word w over a totally ordered alphabet A with largest letter z; rows sorted by rotation, ties by start index; L the last column, T = LF; B = [lo, hi) a base row interval. Floor k: the exterior rows y = T^k b (b in B, not yet returned). The past of y is u = L[T^{k-1} b] ... L[b], read text-forward, so u[0] is the most recently acquired letter. An evaluation is any function phi on words (typically a monoid homomorphism, whose kernel ~_phi is then a congruence); its floor-k classes are {y in floor k : phi(past y) = x}. Floor runs: maximal runs of equal phi-value in the floor's row order. succ: the lexicographic successor in A^k. R_phi(k): the number of runs of phi along A^k in lexicographic order. Delta_phi = {u in A^+ : u != z^{|u|}, phi(u) != phi(succ u)}, the change language."
standing = "Lemma 1, Theorem 2, Theorem 3, Proposition 4, Proposition 5 and Proposition 6: proved here, no second reader. The density dichotomy and the slender characterisation used in Theorem 3 are cited results (bibliographic and secondary descriptions; no theorem or page number read). The 13:19Z conjecture of lmmx/mibz2 docs/journal/2026-12-08-routing-and-spelling, as literally stated, is refuted by an exhibited witness; its corrected form is Theorem 3(a). The RLE1 finite tag is transcribed from the description in lmmx/mibz2 research/synthesis/cut-cocycle-decoder/README.md section 1, not from mibz2 code. Evidence: research/transformations-and-realisations/evaluation-quotient-locality/ (LOG.md, check.py, check.out, check_growth.py, check_growth.out), 0 failures on every gated law, every predicted failure witnessed."
statement = "On the forward LF wavefront from a base interval, each floor is the lexicographically sorted list of its realised pasts, each an interval (Lemma 1), and every set of equal-length words is the past set of some floor (separator construction). Hence the worst-case fragmentation of an evaluation quotient on floor k, over all words and base intervals, is exactly R_phi(k), the number of runs of phi along A^k in lexicographic order, which is 1 plus the number of length-k words of the change language Delta_phi (Theorem 2). For phi computed by a finite automaton reading text-forward, Delta_phi is regular, so R_phi(k) is either bounded, or Theta(k^r) for an integer r >= 1, or exponential; it is bounded iff Delta_phi is slender, iff Delta_phi is a finite union of languages x y* z (Theorem 3). The conjecture offered by mibz2 (bounded text-forward prefix dependence implies classes are unions of adjacent equal-past intervals) holds only in the corrected form: bounded m-prefix dependence, plus quantities constant on a floor, bounds each floor to at most |A|^m runs in total, attained, but classes are contiguous only if the tag's fibres are lexicographically convex (witness: first-letter tag with f(a) = f(c) != f(b), w = #a#b#c, B = F_#); and bounded prefix is not necessary (the indicator of a* has R = 2). The RLE1 summary's head tag (b, m mod 5) is not a bounded-prefix tag: R = 2k + (q - 2)(2k - 1) over q letters, linear in floor depth (Proposition 5). Its full finite tag also carries the five exit states, which depend on the oldest letters, and R >= 2^(k-2) over two letters (Proposition 6): an RLE1 tag quotient keeps no bounded interval geometry in the worst case."
hypotheses = ["Finite words; stable LF map with ties by start index; B a contiguous row interval", "Adjacency is within the floor's own row order: a floor is not in general an interval of all rows (even the length quotient needs 819,198 all-row intervals for 714,483 floors in the checked range)", "Worst-case statements range over all words and base intervals with pasts over A; realising A^k needs one letter outside A (the separator), which a byte alphabet supplies whenever a text uses fewer than 256 bytes; for pasts over the text's full alphabet, R_phi over that alphabet is an upper bound", "Theorem 3 needs phi to be finite-valued and computable by a finite automaton reading the past text-forward (a homomorphism into a finite monoid suffices); counters carried per class (RLE1's N and D) are payloads, not part of the quotient", "Nothing here measures the mibz2 corpus; the realised fragmentation there is unknown"]
sources = [
  "lmmx/mibz2 docs/journal/2026-12-08-routing-and-spelling/README.md, section 13:19Z (mibz2 origin/master 6e1ef14; owner's repository): the evaluation quotient, the conjecture, and its three predictions",
  "lmmx/mibz2 research/synthesis/cut-cocycle-decoder/README.md section 1 (mibz2 #2774; owner's repository): RLE1 head run, break and two tracks; the finite tag (b, m mod 5, A, B)",
  "library/derivations/2026-12-08-explore--synthesis-51c970.md (Theorem 4: past classes are row intervals; Proposition 6: letter-block bases)",
  "A. Szilard, S. Yu, K. Zhang and J. Shallit, Characterizing regular languages with polynomial densities, MFCS 1992, LNCS 629, 494-503, doi:10.1007/3-540-55808-X_48 (bibliographic; the density of a regular language is polynomial of integer degree or exponential, as described secondarily in P. Domosi, C. Martin-Vide and V. Mitrana, Publ. Math. Debrecen 2005, https://publi.math.unideb.hu/paper/992/download/10_5486_PMD_2005_2520.pdf)",
  "G. Paun and A. Salomaa, Thin and slender languages, Discrete Applied Mathematics 61 (1995); J. Shallit, Numeration systems, linear recurrences, and regular sets, Information and Computation 113 (1994); M. Kunze, H. J. Shyr and G. Thierrin (bibliographic and secondary: slender regular languages are exactly finite unions of single loops x y* z)",
  "Evidence: research/transformations-and-realisations/evaluation-quotient-locality/"
]
dependencies = ["library/derivations/2026-12-08-explore--synthesis-51c970.md", "library/laws/multi-letter-local-cyclic-compatibility.md"]
```

# Evaluation quotients on BWT floors: when they keep their geometry

## The question

lmmx/mibz2's journal for 8 December 2026 (13:19Z) separates three objects on the forward LF
wavefront: the history trie (every distinct past), the **evaluation quotient** (every distinct
consequence, h1 ~ h2 iff phi(h1) = phi(h2) for a monoid homomorphism phi, a congruence), and the
acquisition schedule. Past classes are row intervals (Theorem 4 of the synthesis record). It
offers word-algebra a conjecture: an evaluation quotient keeps interval geometry, each class a
union of adjacent equal-past intervals, when its finite part depends only on a bounded prefix of
the text-forward word plus quantities constant on a floor. It predicts length is maximally local,
the RLE1 tag `(b, m mod 5)` contiguous, and deep-history evaluations scattered.

The answer: locality is governed by one regular language, the change language of phi, and the
conjecture is right in direction but wrong in two details. Bounded prefix gives bounded
fragmentation, not contiguity; and the RLE1 tag is not a bounded-prefix tag.

## Lemma 1. A floor is its pasts in lexicographic order

On floor k, if u < v (both of length k), every row of C_u precedes every row of C_v.

*Proof.* The rotation of y = T^k b begins with u, because each T step prepends L of the current
row. Excursions return within n steps, so k < n and u and v first differ at a position below n,
where the rotations first differ. ∎

With Theorem 4 of the synthesis record, floor k is the concatenation of the intervals C_u in
lex order of u. Floor-contiguity of a quotient is therefore a property of phi on the sorted list
of realised pasts. Adjacent C_u on a floor need not be adjacent among all rows: rows of other
floors, base rows or unvisited rows can lie between them (observed: 819,198 all-row intervals
for the length quotient over 714,483 floors).

## Theorem 2. Worst-case fragmentation is the lexicographic run count R_phi(k)

(a) *Realisability.* Let # be a letter not in A, v_1, ..., v_s words over A with |v_i| >= k,
w = # v_1 # v_2 ... # v_s and B = F_#. The past set of floor k is exactly the set of last k
letters of the v_i. So every subset of A^k is the past set of a floor.

(b) The maximum, over all w and B whose floor-k pasts lie in A^k, of the number of floor runs of
phi is R_phi(k) = 1 + |Delta_phi ∩ A^k|.

*Proof.* (a) A row of B is a rotation beginning with #. Its excursion reads backwards the letters
of the v_i preceding that #, and returns when it reads the previous #, after |v_i| + 1 steps. So
after k <= |v_i| steps the row is exterior with past the last k letters of v_i. (b) Deleting
terms from a sequence never adds a change of value (a change between consecutive kept terms
implies one between them in the full sequence). By Lemma 1 the floor's values are a subsequence
of phi along A^k, so at most R_phi(k) runs; (a) with {v_i} = A^k attains it. Runs along A^k are
1 plus the changes between u and succ(u). ∎

In particular every class is contiguous on every floor of every (w, B) iff R_phi(k) =
|phi(A^k)| for every k, iff the fibres of phi on each A^k are lexicographic intervals.

## Theorem 3. Bounded, polynomial or exponential; and the corrected conjecture

Let phi be computed by a deterministic finite automaton reading text-forward, with states q,
transition q.x and output lambda (a homomorphism into a finite monoid with lambda = identity is
the case at hand).

(a) *Bounded prefix.* If phi(u) = f(u[:m], |u|) then R_phi(k) <= |A|^m, and on each floor the
total number of runs is at most the number of distinct m-prefixes realised there.

(b) *Regularity.* Delta_phi is regular, so R_phi(k) - 1 is the counting function of a regular
language: either bounded, or Theta(k^r) for an integer r >= 1, or exponential (Szilard, Yu,
Zhang and Shallit 1992). It is bounded iff Delta_phi is slender, iff Delta_phi is a finite union
of languages x y* z (Kunze, Shyr and Thierrin; Shallit 1994; Paun and Salomaa 1995).

(c) The conjecture's literal form fails: bounded prefix does not give contiguity, and bounded
prefix is not necessary for contiguity.

*Proof.* (a) If u[:m] = succ(u)[:m] then phi(u) = phi(succ u), since the lengths agree. A word
whose successor changes its first m letters is p z^(k-m) with |p| = m, so at most |A|^m - 1
changes. On a floor, by Lemma 1 the pasts with a common m-prefix are consecutive, so each prefix
contributes one run. (b) succ(p c z^j) = p c' a^j, with c' the letter after c and a the least
letter. So Delta_phi is the union over states q and letters c < z of L_q c z^J(q, c), where
L_q = {p : 1.p = q} is regular and J(q, c) = {j : lambda(q.c z^j) != lambda(q.c' a^j)} is
ultimately periodic because q.c z^j and q.c' a^j are. A finite union of regular languages is
regular. (c) Over {a, b, c} let f(a) = f(c) != f(b): then w = #a#b#c with B = F_# has floor 1 with
pasts a, b, c and three runs over two classes. The indicator of a* is not a function of any
bounded prefix, but a^k is the least word of A^k, so R = 2 and both classes are contiguous on
every floor. ∎

The corrected conjecture is therefore: **an evaluation quotient has uniformly bounded floor
geometry, each class a union of at most R adjacent past intervals, iff its change language is
slender; a bounded text-forward prefix (plus floor constants) suffices, with R <= |A|^m; exact
contiguity needs, in addition, lexicographically convex fibres.** Length (R = 1), the first
letter, and the first m letters (R = |A|^m, attained) are the bounded cases.

## Proposition 4. Deep-history evaluations are exponential

The last letter of u (the letter L[b] read first) has R = |A|^k, since succ always changes the last
letter. The parity of the number of a's has R = 2, 3, 6, 11, 22, 43, ... over {a, b} (checked to
k = 16), exponential because Delta contains p a b and p b a for every p. These are the "future-like"
distinctions of Lemma 3 of the synthesis record: they separate rows that agree on the most
significant sort keys.

## Proposition 5. The RLE1 head tag is polynomial, not bounded

The head tag (u[0], m mod 5), with m the length of u's first run, has
R(k) = 2k + (q - 2)(2k - 1) over q >= 2 letters (2k over two letters, 4k - 1 over three).

*Proof.* The words of A^k beginning with c^m d (d != c) form the cylinder c^m d A^(k-m-1). In lex
order, within the words beginning with c, the cylinders with d < c come in increasing m, then
c^k, then those with d > c in decreasing m, and the cylinders with equal m on one side of c are
adjacent. So letter c contributes k - 1 blocks per side that exists (none below the least letter,
none above the largest) plus c^k. Neighbouring blocks have m differing by one, hence different
residues mod 5, or different letters. Summing gives k + k + (q - 2)(2(k - 1) + 1). ∎

So the conjecture's placement of the RLE1 tag fails: m mod 5 depends on the whole head run, which
is unbounded, and the residue classes interleave in lex order. On the separator family with pasts
a^m b a^(k-m-1) a floor has k + 1 runs over at most 6 classes (checked for k up to 40). Capping the
dependence at a bounded prefix would require the tag to forget m beyond a bound, which the
five-case theorem forbids (the five exit phases never synchronise on a run).

## Proposition 6. The full RLE1 finite tag is exponential

The finite tag (first letter, m mod 5, exit states of the five entering cases) has
R(k) >= 2^(k-2) over {a, b}.

*Proof.* For each p in {a, b}^(k-2), p a b and p b a are lex neighbours. From the idle case, the
exit state after p a b is (b, 1) unless the state before the final b is (a, 4), when it is I;
after p b a it is (a, 1) unless the state before the final a is (b, 4). Both exceptions together
would need p to end with aaa and with bbb, so the idle-case exits differ.
Every p therefore gives a change. ∎

The exit states depend on the oldest letters: after the two tracks of the cut-cocycle normal form
merge, the state is fixed by the remainder of u, which is its earliest-acquired part. They are
cheap to acquire (the tag of c u' is the tag of u' acted on by c, as for any homomorphism), but
grouping a floor by them is the scattering the journal anticipated. Checked: R = 2, 4, 8, 16, 32,
64, 126, 248, ..., 62,604 at k = 16 over two letters.

## Checks

In research/transformations-and-realisations/evaluation-quotient-locality/, hypotheses frozen in
LOG.md before each run:

- **check.py.** Every binary word to length 10 and ternary to length 7 with every base interval,
  plus 1,000 random run-heavy words over four letters: 176,398 cases, 714,483 floors.
  - Lemma 1: 0 floors out of lex order.
  - Theorem 2(a): 784 past sets, all realised exactly.
  - Theorem 3(a): 0 floors above the prefix bound, for five bounded-prefix tags.
  - Non-contiguity: the non-monotone first-letter tag on 2,591 floors; the RLE1 head tag on 239,
    the full tag on 25, last letter on 2,600, parity of a's on 2,578 (witnesses in check.out);
    a* never.
- **check_growth.py.** R_phi(k) on {a, b}^k to k = 16 and {a, b, c}^k to k = 9 for eight
  evaluations, recounted independently as 1 + |Delta_phi ∩ A^k|: 0 disagreements; every value
  matches Propositions 4 to 6 and Theorem 3(a).

## Consequences for the mibz2 builder

- The quotient that is free is the bounded-prefix one: a payload per (floor, m-prefix) costs at
  most |A|^m adjacent groups, and length costs one group per floor (but a floor is a list of
  intervals of all rows, not one).
- An RLE1-tag quotient has no worst-case geometry: grouping by head tag costs up to linearly many
  runs in floor depth, and by exit states exponentially many, capped by the number of past
  classes. The realised figure on real blocks is unknown and is the measurement that decides
  whether merging by tag is worth its grouping cost.

## Open

- A direct algebraic description of the finite monoids (or automata) whose change language is
  slender, beyond the bounded-prefix and a* examples.
- Whether the realised floor past sets of real texts make the RLE1 head-tag fragmentation
  effectively bounded (long runs are rare after RLE1's own encoding).
