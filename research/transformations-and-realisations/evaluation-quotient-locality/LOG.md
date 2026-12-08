# transformations-and-realisations--evaluation-quotient-locality

Append-only investigation log. Run 20261208T133013Z-98ca0d.

## 0. Frozen before any check (2026-12-08T13:45Z)

**Source of the question.** lmmx/mibz2 `docs/journal/2026-12-08-routing-and-spelling/README.md`,
section "13:19Z: evaluation quotients, and when they keep their geometry" (mibz2 origin/master
`6e1ef14`), offers word-algebra this conjecture:

> an evaluation quotient keeps interval geometry, with each class a union of adjacent equal-past
> intervals, when its finite part depends only on a bounded prefix of the text-forward word, plus
> quantities constant across a floor.

It predicts: length is maximally local; the RLE1 summary's finite tag (head run `(b, m mod 5)`,
lmmx/mibz2 #2774, `research/synthesis/cut-cocycle-decoder/README.md` section 1) has contiguous
classes; a deep-history evaluation scatters.

**Setting** (notation of library/derivations/2026-12-08-explore--synthesis-51c970.md). Word w,
rows sorted by rotation with ties by start index, L the last column, T = LF, B = [lo, hi) a base
interval. Floor k is the set of exterior rows y = T^k b (b in B, not yet returned). Its past
u = L[T^{k-1} b] ... L[b] is read text-forward, so u[0] is the most recently acquired letter.
For an evaluation phi on words, the floor-k classes are {y in floor k : phi(past y) = x}. A class
is *floor-contiguous* if it is one run in the floor's row order; *floor runs* counts maximal runs.

**Hypotheses.**

- H1 (floor order is lex order). On floor k, all rows of C_u precede all rows of C_v when u < v
  (equal length). So the floor is the lex-sorted list of its realised pasts, each an interval
  (Thm 4 of the synthesis record), and floor-contiguity of phi is a property of phi on the
  lex-sorted realised pasts alone.
- H2 (realisability). For the separator construction w = # v_1 # v_2 ... # v_s (# not in the v_i,
  |v_i| >= k) and B = F_#, floor k's past set is exactly {last k letters of v_i}; so every set of
  length-k words over A is a floor past set.
- H3 (bounded prefix bounds fragmentation). If phi(u) = f(u[:m], |u|), every floor has at most as
  many floor runs, summed over classes, as it has distinct realised m-prefixes (so <= |A|^m).
- H4 (the conjecture as literally stated). Bounded-prefix dependence implies every class is
  floor-contiguous. **Predicted false:** f(first letter) with f(a) = f(c) != f(b) over {a, b, c}.
- H5 (not necessary). The indicator of a* is floor-contiguous on every floor (a^k is the least
  word of length k), though it depends on unboundedly many letters.
- H6 (RLE1 head tag). The head tag (u[0], m mod 5), m the length of u's first run, is not
  bounded-prefix, and its classes fragment without bound: on the separator family with pasts
  a^m b a^(k-m-1), floor k has k runs over at most 5 classes.
- H7 (RLE1 finite tag). The full finite tag (first letter, m mod 5, exit states of the five
  entering cases), transcribed from the cut-cocycle README section 1 (not from mibz2 code), also
  fragments; its exit part depends on the oldest letters of u.
- H8 (deep evaluations scatter). The last letter of u (= L[b], the first letter acquired) and the
  parity of the number of a's fragment on floors; reported, no bound predicted.
- Observed only, no hypothesis: the same classes counted as maximal intervals of *all* rows.

**Range and budget.** Every binary word of length 1..10 and ternary word of length 1..7, every
base interval; 1,000 random run-heavy words of length 10..200 over {a, b, c, d} (seed 98), one
random base interval each; H2 on every nonempty subset of {a,b}^k (k <= 3) and of {a,b,c}^2, the
v_i padded on the left with the subset's words prefixed by a fixed filler; H6 for k = 2..40. One
session, standard library, under ten CPU minutes.

**Decision rule.** A law stands only with 0 failures in range and a written proof. A predicted
failure stands only with an exhibited witness. Every failure is recorded and kept.

## 1. check.py results (check.out), first run

176,398 cases, 714,483 floors. H1: 0 floors out of lex order. H2: 784 past sets, all realised
exactly. H3: 0 failures for length, first, prefix2, first_ge_b, first_nonmono. H4 is false as
predicted: first_nonmono is non-contiguous on 2,591 of 250,707 ternary floors (witness
`w = aabacb`, B = [1, 4), floor 1, pasts a, b, c), and on the separator word `#a#b#c`. H5:
a_star contiguous on every floor. H6: on the separator family the head tag has k + 1 floor runs
over 6 classes for k = 6..40 (linear growth); the full tag likewise. H8: last letter and parity
of a's are non-contiguous on about 2,600 floors each. RLE1 head tag non-contiguous on 239 floors,
full tag on 25, on the random run-heavy words (witnesses in check.out).

Observed: counted as maximal intervals of *all* rows, even length (one class per floor) needs
819,198 intervals for 714,483 floors, so a floor is not in general an interval of all rows; the
conjecture's "adjacent" can only mean adjacent within the floor.

## 2. Frozen before check_growth.py (2026-12-08T14:10Z)

Since deleting elements from a sequence never adds a change of value, and H2 realises A^k
itself, the worst-case floor-k fragmentation of phi over all (w, B) with pasts over A is
R_phi(k), the number of runs of phi along A^k in lex order. Hypotheses:

- G1. R_phi(k) is bounded for length, first, prefix2 (<= |A|^2), a_star (= 2 for k >= 2).
- G2. R_phi(k) grows linearly for the RLE1 head tag (prediction: 2k over {a, b}).
- G3. R_phi(k) grows exponentially for last letter (= |A|^k), parity of a's, and the full RLE1
  tag (its exit part depends on the oldest letters).
- G4 (independent recount). R_phi(k) computed by direct enumeration equals 1 + the number of
  u in A^k other than z^k (z the largest letter) with phi(u) != phi(succ u), succ the lex
  successor, for every eval and range below.

Range: {a, b}^k for k = 1..16 and {a, b, c}^k for k = 1..9. Decision rule as in section 0.

## 3. check_growth.py results (check_growth.out)

G1-G3 hold as predicted: length 1; first |A|; prefix2 |A|^2 (attained); a_star 2; rle_head 2k
over {a, b} and 4k - 1 over {a, b, c}; last |A|^k; parity_a 2, 3, 6, 11, 22, 43, ...; rle_tag
2, 4, 8, ..., 64, 126, 248, ..., 62,604 at k = 16 (exponential, below 2^k from k = 7). G4: 0
recount disagreements. Proofs (Theorem 2, Theorem 3, Propositions 4-6) are in
library/derivations/2026-12-08-transformations-and-realisations--evaluation-quotient-locality.md.
Literature for the density dichotomy and slender languages read from bibliographic records and
secondary descriptions only. Investigation complete within budget; no failure was fixed.
