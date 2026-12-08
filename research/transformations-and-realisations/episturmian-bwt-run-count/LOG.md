# episturmian-bwt-run-count: the run count of a standard episturmian BWT from its directive word

Investigation `transformations-and-realisations--episturmian-bwt-run-count`, opened 2026-12-08 at master b1dc934.
Draws on `library/laws/episturmian-bwt-shells.md` (open item 1; Theorems S1-S4) and derived-BWT campaign leads 10, 13.

## Frozen before work (2026-12-08T03:50Z)

**Question.** For a directive word delta = x_1 ... x_m over a finite totally ordered alphabet and a letter seed z,
give r(BWT_<(sigma_delta z)) in closed form from delta, z and <; give the per-period growth for periodic
directive words; and determine the largest possible growth rate of r per directive letter for each alphabet size.

**Notation.** W = delta.z = W_1 ... W_{m+1}; lo_i = min{W_j : j > i}, hi_i = max{W_j : j > i}. For a word v,
ch(v) = number of adjacent unequal pairs, chc(v) = cyclic version (ch(v) + [last != first]; 0 for empty v).
For a set of letters S, v|S is the subsequence of letters in S.

**Hypotheses frozen.**
- R1 (erase-extreme formula). r = runs(Lw . z . Rw) with Lw = (x_i : x_i > lo_i, i ascending),
  Rw = (x_i : x_i < hi_i, i descending). Equivalently r = 1 + ch(Lw z) + ch(z Rw') where Rw' = Rw.
- R2 (invariances). r is unchanged by collapsing x^e to x in delta (including a trailing block equal to z), and depends on the order only through which letters lie below/above each x_i.
- R3 (periodic increment). For delta = u^N p and N >= 1: r(u^{N+1} p, z) - r(u^N p, z) = chc(u|{>m}) + chc(u|{<M}),
  with m = min alph(u p z), M = max alph(u p z). (N >= 1 conjectured sufficient; N >= 2 if not.)
- R4 (rates). Let g(u) = [chc(u|{>m}) + chc(u|{<M})]/|u| with m, M the min and max of alph(u) (Arnoux-Rauzy regime: every letter recurs).
  k = 2: g = 0. k = 3: g <= 4/3, with equality iff n_a = n_b = n_c and both restrictions alternate (Tribonacci abc is extremal).
  k >= 4: g <= 2 - 2/|u| < 2, sup g = 2.
- R5 (max over finite words). max over delta of length m (letter seed, fixed order) of r, exhaustively for k = 3, 4 small m; compare with 2m+1 (S2 bound).

**Accuracy and proof obligations.** R1 is S3 of episturmian-bwt-shells read off letter by letter; proved in the record.
R3, R4 proved or labelled computational. Every finite check compares with a naive BWT (sorted rotations) of the materialised word.

**Budget.** About 2 hours wall clock, a few CPU-minutes: all (delta, z, order) with |delta| <= 9 over 3 letters and <= 7 over 4
letters for R1/R2 against naive BWT; periodic u up to length 8 over 3 and 4 letters with N up to 4 for R3; exhaustive max for R4/R5.
Stop when R1-R5 are each proved, refuted or bounded.

**Literature.** One standard web search (2026-12-08) for a closed run-count formula for Arnoux-Rauzy/episturmian BWT found none;
literature status unknown. Pins as in episturmian-bwt-shells (FZ arXiv:2305.18986v1; Fici-Romana-Sciortino-Urbina CPM 2023).

## Run 1 (2026-12-08T03:55Z-04:15Z)

- `check.py` (2 min 2 s; library part copied verbatim to `check_lib.py` for reuse): R1 and R2 pass on 2,661,316 naive cases,
  0 failures. R3 holds for N = 2, 3 (910,248 cases each) and **fails for N = 1** (46,860 cases): hypothesis R3 as frozen
  ("N >= 1 conjectured; N >= 2 if not") is refuted at N = 1 and holds from N >= 2. The proof explains why: the first old copy
  must itself be followed by a full period. R4 exhaustive maxima: k = 3 gives 2 floor(2n/3) (rate 4/3 only for 3 | n);
  k = 4, 5 give 2n - 2. Frozen R4 for k = 3 said "equality iff n_a = n_b = n_c and both restrictions alternate"; the data show
  the 4/3 rate needs 3 | n, consistent with that, and the exact maximum for other n is now stated. R5 maxima: k = 3
  floor(4(m+1)/3), k = 4 2m.
- `extra.py` (1 min 12 s): smallest N = 1 witness u = ab, z = c; k = 3 extremal family to m = 300; k = 4..7 family r = 2m;
  order-reversal invariance (701,394 cases); exhaustive k = 3 maxima for m = 10..13 over all seeds and orders.
- `derive.py`: corollary r(T) - 2 <= r(D_{x_1} T) <= r(T), 701,280 naive cases, 0 failures.
- Proofs written in `library/laws/episturmian-bwt-run-count.md` (R1-R5). Verdicts: R1, R2 proved; R3 proved for N >= 2, refuted
  for N = 1; R4 proved (k = 3 exact maximum 2 floor(2n/3); k >= 4 exact maximum 2n - 2); R5 proved (k = 3 floor(4(m+1)/3),
  k >= 4 2m, k = 2 2). Budget held (about 30 minutes, under 5 CPU-minutes). No second reader.
