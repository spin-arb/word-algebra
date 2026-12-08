# Minimality of the forbidden-word trie automaton

Investigation `construction-discovery--forbidden-word-automaton-minimality`,
claimed 2026-12-08 from master 9cc450d. Draws on
`library/constructions/avoidance-automaton-from-forbidden-words.md`
(Construction 3 and its open Observation).

## Entry 1 (2026-12-08, before any computation): question, hypotheses, rules

**Question.** For a factorial language L over a finite alphabet A, let MF(L)
be its minimal forbidden words and A(L) the trimmed failure-completed trie of
MF(L) (Construction 2 of the record, bad states deleted). When is A(L) the
minimal (partial) deterministic automaton of L? The record proved
Av(MF(L)) = L and observed, on finite ranges only, that A(L) is minimal when
L = Fact(y) for a finite word y; the non-suffix case of the proof was open.

**Notation.** For w in L, fut(w) = w^{-1}L. For nonempty w, w' denotes w
with its first letter deleted. S(L) = {epsilon} ∪ {w in L nonempty :
fut(w) ≠ fut(w')} ("future-shrinking" words; fut(w) ⊆ fut(w') always since L
is factorial).

**Hypotheses, stated before computing.**
- H1 (state characterisation). The states of A(L) are exactly S(L): the
  proper prefixes of words of MF(L) are the future-shrinking words.
- H2 (quotient). w ↦ fut(w) maps A(L) onto the minimal automaton of L as an
  automaton morphism; hence A(L) is minimal iff fut is injective on S(L).
- H3 (finite words). For L = Fact(y), y finite, fut is injective on S(L).
  Planned argument: equal futures force equal first end positions, so the
  two words are suffixes of one prefix of y, and the suffix case closes.
- H4 (boundary). Injectivity fails for Fact(X) with X a finite set of two or
  more words, for Fact of an eventually periodic but not purely periodic
  infinite word, and for some subshifts of finite type.
- H5 (infinite words). For an aperiodic minimal subshift with finitely many
  infinite left-special words (e.g. bounded first difference of complexity),
  fut is injective on S(L). Planned argument: equal futures of incomparable
  s = ..au, t = ..bu make every follower y give a left-special infinite
  word uy; the followers are uncountable, the left-special words finite.

**Frozen accuracy rules.**
- R1. Proofs are written out in full in the law record; a proof claim is not
  a review receipt (no second reader here).
- R2. Finite checks: for a finite word y, futures are compared exactly
  (fut(w) is a finite set). For infinite morphic words, distinctness is
  certified by an explicit witness z (wz in L, w'z not, or the reverse) with
  membership decided on a factor set computed from a prefix long enough to
  contain every factor of the needed length (checked by saturation: factor
  counts equal at two prefix lengths differing by a factor 2 or more, and
  equal to the known complexity where one is published in the record set).
  A failure to find a witness up to a bound is reported as "no witness up to
  m", never as equality.
- R3. A counterexample must be exact: two distinct states with provably equal
  futures (finite language, or a regular language where futures are compared
  as minimal automata).
- R4. No literature is assumed. Any published precedent is cited only as a
  pointer unless a freely available copy is read.

**Budget.** At most 30 CPU minutes of checks in total; one web search pass
for precedents; four hours of lease.

**Ranges (frozen).** Finite words: all words up to renaming over exactly 1,
2, 3, 4 letters to lengths 18, 14, 10, 8, ambient alphabet = alph(y).
Finite sets: all sets of two words of length <= 5 over {a,b}. Infinite
words: Fibonacci, Thue-Morse, period-doubling, Tribonacci, regular
paperfolding, Chacon (prefix length 2^16 or more), S(L) up to length 12,
witnesses up to length 64.

## Entry 2 (2026-12-08, before computing): precedent search (one pass, rule R4)

Freely available author copies read (HAL, fetched 2026-12-08; not vendored):
- Crochemore, Mignosi, Restivo, "Automata and forbidden words", IPL 67(3)
  (1998) 111-117, hal-00619578, PDF sha256
  5a8a69f0405fe2a9c382092b5747f7bbfdb0bf649c116579e0fe44f3a4b890aa.
  Its Theorem 7 (sec. 3) states that A(MF(F(v))) without sink states is the
  minimal automaton of F(v), with a proof by first-occurrence end positions
  (case (i)) and the suffix case (ii). So H3 is a published theorem; the
  record's "open" non-suffix case is settled there. It remarks that the
  minimality "seems to be exceptional" and gives M = {aa, ba} (L = b* + ab*,
  3 states vs 2) as a non-minimal case.
- Fici, Restivo, Rizzo, "Minimal forbidden factors of circular words",
  arXiv:1707.04450, PDF sha256
  288b180096ea7026ba704891d32f562c0e80cd1f08f6c7cb675927233ac3083b: Theorem 4
  extends minimality to the factors F_{w*} of a primitive circular word.
- The MFCS 1998 version (hal-00619990, sha256
  0c794d28...) has the same title result; not read further.

Consequence for scope (decided now, before computing): H3 is re-proved only
as a corollary of the general criterion, credited to CMR Theorem 7. The new
content sought is H1, H2 (a general criterion: a quotient morphism whose
injectivity on S(L) is minimality), H5 reformulated to cover both the
circular case of Fici-Restivo-Rizzo and aperiodic minimal subshifts by one
argument (left-special infinite words versus follower sets), and the
boundary H4. Whether H1/H2/H5 are published is `unknown` beyond these two
papers.

## Entry 3 (2026-12-08): results against the frozen hypotheses

- H1: proved (Theorem A1). No failure on any check (`runs/check.txt`).
- H2: proved (Theorem A2). "Minimal iff injective on S" never failed in 1891
  two-word factor languages and the finite-word range.
- H3: published (CMR 1998 Thm 7); recorded as Corollary 1 with their
  argument in this notation. The full frozen range has no failure (25.7 s).
- H4: confirmed exactly: Fact{a,b} and 1443 of 1891 pairs; {aa,ba};
  Av{acb,bcb}. The ab^w case, being not bi-extendable, is replaced in the
  record by the two-sided orbit closure of ^w b a b^w, which is
  bi-extendable and shows that condition (*) is sharp in kind.
- H5: reformulated before writing as condition (*) |C(s)| > |LS_inf|
  (Theorem B), which covers the circular case (LS_inf empty) as well as the
  aperiodic minimal case. Proved; consistent with all six morphic words.
- New, found from the computed level counts (not hypothesised in entry 1):
  |S ∩ A^n| equalled the sum of left valences of left-special factors of
  length n-1 in every bi-extendable example. Proved as Theorem C (inclusion
  always, equality under (*)), then checked as an exact set equality at
  lengths <= 12 (`runs/check_infinite.txt`, M = 64; stable at M = 160).
- Paperfolding needs witnesses of length 64 to separate some pairs; the
  M = 160 rerun gives the same S sets, so the M = 64 run missed nothing in
  that range.
- Budget: about 40 s CPU in total, well under the frozen 30 minutes.

Open: whether (*) can be weakened to a topological condition (LS_inf with
empty interior in each C(s)); a characterisation of minimality for SFTs;
whether Theorems A-C appear in the literature (only two papers were read).
No second reader.
