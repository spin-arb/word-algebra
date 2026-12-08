```toml
id = "episturmian-bwt-run-count-closure"
kind = "law"
notation = "As in library/laws/episturmian-bwt-run-count.md: A finite alphabet (k = |A|), < an arbitrary total order, delta = x_1 ... x_m a directive word, sigma_delta(s) = mu_{x_1} o ... o mu_{x_m}(s); r(v) the number of maximal equal-letter runs, ch(v) the number of adjacent unequal pairs, chc(v) its cyclic version (0 for empty v), v|S the subsequence on the letters of S. For a primitive seed s: B = BWT_<(s); lo_i, hi_i the least and greatest letters of {x_j : j > i} union alph(s); Lw(delta, s) = (x_i : x_i > lo_i), i ascending; Rw(delta, s) = (x_i : x_i < hi_i), i descending. For a periodic directive word u^N p: m, M the least and greatest letters of alph(u p) union alph(s); X = u|{> m}; Y = the reversal of u|{< M}; T = Lw(u p, s) . B . Rw(u p, s)."
standing = "independently-proved"
statement = "(C3) For every directive word delta and primitive seed s: r(BWT_<(sigma_delta s)) = r(Lw . B . Rw) = r(Lw) + r(B) + r(Rw) - [Lw nonempty, last(Lw) = first(B)] - [Rw nonempty, first(Rw) = last(B)]. (C1) For N >= 1: r(u^N p, s) = r(T) + (N - 1)(chc(X) + chc(Y)) + [N >= 2] D, where D = D_X + D_Y, D_X = [last X != first T] - [last X != first X] (0 if X is empty), D_Y = [last T != first Y] - [last Y != first Y] (0 if Y is empty). D_X != 0 only if u = m^e v with e >= 1 and m not in alph(v p) union alph(s); D_Y != 0 only if u = M^e v with M not in alph(v p) union alph(s); so at most one of them is nonzero and D is in {-1, 0, 1}; D = 0 whenever u does not begin with m or m occurs in p s, and u does not begin with M or M occurs in p s. (C2) Over directive words of length m with alph(delta) = A (every letter used), all letter seeds and orders: max r = 2 for k = 2 (m >= 2); floor(4(m+1)/3) for k = 3 (m >= 3), the same as without the restriction; 2m - 1 for k >= 4 (m >= k), one less than the unrestricted 2m."
hypotheses = ["A finite, k >= 2, any total order", "C3: s any primitive nonempty word; delta any finite word over A", "C1: u nonempty, p any word, s primitive; N >= 1", "C2: letter seed z; delta of length m with every letter of A occurring in delta"]
sources = [
  "No source states C1-C3; they extend library/laws/episturmian-bwt-run-count.md (R1, R3, R5) and rest on S3 of library/laws/episturmian-bwt-shells.md, whose pinned sources (Ferenczi-Zamboni arXiv:2305.18986v1; Fici-Romana-Sciortino-Urbina CPM 2023) fix the conventions; literature status unknown (the run-count law's search found no run-count formula; none repeated here)"
]
dependencies = ["library/laws/episturmian-bwt-run-count.md", "library/laws/episturmian-bwt-shells.md"]
evidence = [
  "research/transformations-and-realisations/episturmian-bwt-run-count-closure/LOG.md",
  "research/transformations-and-realisations/episturmian-bwt-run-count-closure/check.py",
  "research/transformations-and-realisations/episturmian-bwt-run-count-closure/check.out",
  "research/transformations-and-realisations/episturmian-bwt-run-count-closure/defect_range.py",
  "research/transformations-and-realisations/episturmian-bwt-run-count-closure/defect_range.out",
  "research/transformations-and-realisations/episturmian-bwt-run-count-closure/findings.tsv"
]
```

# Closing the episturmian run-count law: any seed, the first period, and every letter used

## What this says

[episturmian-bwt-run-count](episturmian-bwt-run-count.md) counts the BWT runs of a standard episturmian word from its directive word, and left three questions open. All three have short answers.

- **Any primitive seed (C3).** The BWT of sigma_delta(s) is the BWT of s wrapped in the same nested shells as for a letter seed, so its run count is the runs of Lw . BWT(s) . Rw, where the left and right words are read off the directive word exactly as before, except that the seed now contributes all its letters to the "later letters" of every position. Only the first and last letters of BWT(s) meet the shells.
- **The first period (C1).** For u^N p the run count is the N = 1 count plus a constant per extra period, plus a one-time junction defect D in {-1, 0, 1}. D is nonzero only when u begins with the extreme letter (least or greatest) and that letter occurs nowhere after this leading block except in later copies of u. Then the first copy's leading block sits in a different phase from the rest. The run-count law's witness u = ab, seed c is the smallest case, with D = +1.
- **Every letter used (C2).** Requiring every letter of the alphabet to occur in the directive word changes nothing over three letters, where Tribonacci-like words are already extremal, and costs exactly one run from four letters on: the maximum is 2m - 1, not 2m.

| Part | Statement | Standing |
|---|---|---|
| C3 | erase-extreme formula for every primitive seed | independently proved; 1,192,656 (delta, seed, order) cases against a naive BWT (k = 3: |delta| <= 6, seeds every primitive necklace of length <= 4; k = 4: |delta| <= 5, length <= 3), 0 failures |
| C1 | exact run count of u^N p for all N >= 1, defect D in {-1, 0, 1} | independently proved; 470,880 naive cases (k = 3, 4; N = 1, 2, 3; seeds of length <= 2), 0 failures; the support condition never failed there; D_X, D_Y never both nonzero on 2,240,627 further formula cases (k = 3, 4, 5) |
| C2 | Arnoux-Rauzy maximum: 2, floor(4(m+1)/3), 2m - 1 | independently proved; exhaustive via R1 for k = 2 (m <= 10), 3 (m <= 12), 4 (m <= 8), 5 (m <= 7); extremal family checked against a naive BWT for k = 4..7, m = k..k+5 |

No second reader. Finite checks are evidence only; the general statements rest on the arguments below.

## C3. Any primitive seed

S3 of [episturmian-bwt-shells](episturmian-bwt-shells.md) gives BWT(sigma_delta s) = x_1^{alpha_1} ... x_m^{alpha_m} . B . x_m^{beta_m} ... x_1^{beta_1} with alpha_i = |w_i|_{<x_i}, beta_i = |w_i|_{>x_i} and w_i = sigma_{x_{i+1} ... x_m}(s). Since mu_x only inserts the letter x, alph(w_i) = alph(s) union {x_j : j > i}. So alpha_i > 0 iff lo_i < x_i and beta_i > 0 iff hi_i > x_i. Dropping zero exponents leaves Lw, B and Rw, letter by letter with positive exponents, and exponents do not change runs. Runs of a concatenation are the sum of the runs less one for each equal junction, which gives the split form. ∎

With s = z a letter, B = z and this is R1. In general the seed enters through two letters, first(B) and last(B), and through alph(s): a seed with more letters can only enlarge Lw and Rw, because every position then has more letters below and above it later on. For example, if alph(s) contains both the least and the greatest letter, every x_i strictly between them is in both Lw and Rw.

## C1. The first period

Positions in any copy of u other than the last are followed by a full copy of u and then p and s, so their lo and hi are m and M. Their entries in Lw are therefore X, in order, and in Rw the reversal of u|{<M}, which is Y. The last copy of u, p and s have the same suffixes as in u p. So

Lw(u^N p, s) . B . Rw(u^N p, s) = X^{N-1} . T . Y^{N-1}.

Counting changes for nonempty X and Y and N >= 2: inside the X copies, (N - 1) ch(X); between consecutive copies, (N - 2) [last X != first X]; at the junction with T, [last X != first T]; and symmetrically on the right. Since chc(X) = ch(X) + [last X != first X], this is (N - 1) chc(X) + D_X, and the same for Y. An empty X or Y contributes nothing. For N >= 2 the increment per period is chc(X) + chc(Y), which is R3; the step from N = 1 to N = 2 is that plus D. ∎

*Where D lives.* Suppose D_X != 0. If X is nonempty and some letter of u other than m occurs before the last occurrence of m in u, or m occurs in p or s, then the first such position i of the last copy has lo_i = m < u_i, so the first entry of Lw(u p, s) is first X and first T = first X, giving D_X = [last X != first X] - [last X != first X] = 0. So D_X != 0 forces u = m^e v with e >= 1, v free of m, nonempty (X = v is nonempty), and m absent from p and s. Symmetrically, D_Y != 0 forces u = M^e v' with M absent from v', p and s. Both at once would make u begin with m and with M, so m = M, and then X and Y are empty. Hence at most one of D_X, D_Y is nonzero, and D is in {-1, 0, 1}.

*Reading D.* In the case u = m^e v, write u^N p = m^e (v m^e)^{N-1} v p. The leading block m^e is out of phase with the period v m^e. D_X = +1 when v begins and ends with the same letter but the first entry of T (the first letter of Lw(v p, s), or first B if that is empty) differs from it; D_X = -1 when v begins and ends with different letters and the first entry of T equals its last letter. In the run-count law's witness, u = ab, p empty, s = c, a < b < c: v = b, T = c b a, so D_X = [b != c] - [b != b] = 1, and r = 3, 6, 8, 10 for N = 1..4 (check.out). Smallest D = -1: u = abc, seed b (D_X), and its mirror u = cba, seed a (D_Y) (defect_range.out).

*Closed form.* r(u^N p, s) = r(T) + (N - 1)(chc(X) + chc(Y)) + [N >= 2] D for every N >= 1, with r(T) given by C3. The defect is zero, and R3's increment holds from N = 1, whenever each extreme letter of alph(u p s) either occurs in p s or is not the first letter of u.

## C2. The largest run count when every letter is used

By R1, r - 1 = ch(Lw z Rw) <= |Lw| + |Rw|.

*k >= 4, upper bound 2m - 1.* An occurrence of the least letter is never in Lw (nothing lies below it), and an occurrence of the greatest letter is never in Rw. Every other position contributes at most two entries, and x_m at most one, because its only later letter is z, which is on one side of it. If every letter occurs in delta, the least and greatest letters occur at least once each, so |Lw| + |Rw| <= 2m - 2 and r <= 2m - 1.

*Attainment for every m >= k.* With 1 < 2 < ... < k, take delta = k v 1 and z = k, where v is a word of length m - 2 over the middle letters 2, ..., k - 1 that uses each of them and has no two adjacent equal letters (possible for any length >= k - 2, since there are at least two middle letters). Then x_1 = k sees 1 later, so it is in Lw; every letter of v sees 1 and k later, so it is in both; x_m = 1 sees z = k, so it is in Rw. So Lw z Rw = k v k 1 v^R, which has no two adjacent equal letters and length 2m - 1. Hence r = 2m - 1. Naive BWTs agree for k = 4..7 and m = k..k+5 (check.out).

So the unrestricted extremal family of R5 (v a, seed the greatest letter, which never enters delta) is the only way to reach 2m: insisting that the extreme letters appear in delta costs exactly the run that they cannot contribute.

*k = 3.* R5's upper bound floor(4(m+1)/3) holds a fortiori. R5's extremal families contain all three letters for m = 3q + 2 (q >= 1), m = 3q and m = 3q + 1 (q >= 2), that is, for every m >= 5. For m = 3 and 4, abc with seed a gives 5 and abac with seed b gives 6, both equal to floor(4(m+1)/3). Exhaustive maxima over all directive words using every letter: 5, 6, 8, 9, 10, 12, 13, 14, 16, 17 for m = 3..12 (check.out). The restriction costs nothing.

*k = 2.* r <= 2 for every directive word (R1, binary case), attained by ab with seed a.

## Open

1. C2 with alph(delta) = A replaced by the infinite Arnoux-Rauzy condition on a periodic tail: the maximum of r over delta of length m whose last j letters use every letter, as j varies.
2. Seeds s that are not primitive, or eBWTs of multisets of seeds, where S1 still applies letter by letter but B is an eBWT.
