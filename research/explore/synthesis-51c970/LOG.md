# explore--synthesis-51c970: the forward/backward asymmetry of fibre prefixes

Append-only investigation log. Run 20261208T124645Z-51c970.

## 0. Frozen before any check (2026-12-08T12:55Z)

**Question.** lmmx/mibz2 `docs/journal/2026-12-08-forward-fibre-evaluation/README.md` (pinned at
mibz2 origin/master `db77c3a`) evaluates monoid-valued prefixes of the excursions of the LF map of
a BWT column from a base row interval B, forwards, with one payload per "sub-piece" (a row interval
inside one run of L reached from consecutive base rows). Backward evaluation of suffixes fragments.
Does this asymmetry have a known name in word algebra, and what exactly is the lemma?

**Hypotheses to test (H1-H5), all on the stable LF map of the BWT column of a word (ties by index).**

- H1 (left-concatenation convexity). If L is constant (= c) on a row interval I, then LF(I) is a
  row interval and LF|I is a translation. Consequently each sub-piece of the forward wavefront is a
  row interval with constant letter history, and the payload rule P' = h(c)P is exact.
- H2 (backward fragmentation). The LF-preimage of a row interval J inside the F-block of c is the
  set of c-rows of L with c-rank in a range; it is a union of as many maximal row intervals as runs
  of c it meets. Same-future classes are therefore not row intervals in general.
- H3 (leaf bound). The returning sub-pieces (leaves) number at most
  (r - 1) + [lo > 0] + [hi < n] + 1 <= r + 2, where r is the number of runs of L. Discrete analogue
  of the s + 2 bound for an interval exchange induced on a subinterval.
- H4 (tree versus trie). Sub-pieces map onto the prefix trie of return words; the map is
  surjective but not injective in general (sibling sub-pieces in different runs of the same letter).
- H5 (letter-block base). For B the F-block of a letter r, the return words are exactly r u_i for
  the cyclic factors u_i between consecutive occurrences of r (the setting of
  library/laws/multi-letter-local-cyclic-compatibility.md, Law 1).

**Range and budget.** Every binary word of length 1..9 and ternary word of length 1..6, every
contiguous base interval; 2,000 random words of length 10..300 over an 11-letter alphabet (seed 1),
matching the mibz2 reference check. Mutants: payload appended instead of prepended; no split at run
ends; leaf bound r instead of r + 2. One session; no further ranges.

**Decision rule.** A hypothesis stated as a law stands only with 0 failures in range and a written
proof. A failure is recorded and kept. Literature identifications are cited with their bibliographic
data; no page or theorem number is given unless read.

## 1. check.py results (check.out, mutants.out)

59,842 cases. K1 (wavefront = direct LF walk) 0 failures; H1 0; H2 0 (all F-block preimage
intervals, words to length 7); H3 0 violations, equality in 3,798 cases; H5 0. H4 confirmed: the
sub-piece tree is non-injective on the trie in 5,065 cases (first witness `aaabab`, B = [0,3)).

Unplanned observation: the classes of exterior rows with equal *past* were convex in the order of
exterior rows in every case (0 of 422,111 classes non-convex), while classes with equal *future*
were non-convex in 21,059 of 405,085 (first witness `aaabab`, B = [3,6)). Sub-pieces total 459,779
against 422,111 past classes: 8.2% of the wavefront's payloads duplicate a prefix.

Mutants: appending instead of prepending (55,092 mismatches), not splitting at run ends (38,608
mismatches, 40,776 H1 failures) and the bound r instead of r + 2 (2,856 violations, witness `abab`
with B = [0,3)) are all caught.

## 2. Frozen before check2.py (2026-12-08T13:20Z)

H6 (past classes are row intervals). For every base interval B and every word u, the set of
exterior rows whose past from their base is u is an interval of *all* rows (no base row, no row of
another class and no unvisited row lies between two of its rows). Proof attempted in the record
(injectivity squeeze). Range: binary words to length 11, ternary to 7, quaternary to 5, every base
interval, plus the 2,000 random words of check.py. Decision rule as in section 0. Also report the
counts trie nodes (distinct pasts), sub-pieces and leaves against r + 2.

## 3. check2.py result (check2.out)

330,922 cases, 0 non-interval past classes. H6 stands with the proof in the record (Theorem 4).
Trie nodes 1,772,160 against sub-pieces 1,854,510 (4.6% excess). Literature identifications made
from abstracts and secondary descriptions only (record sources). Record written:
library/derivations/2026-12-08-explore--synthesis-51c970.md.
