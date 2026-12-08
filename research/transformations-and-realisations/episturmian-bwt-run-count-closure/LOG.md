# episturmian-bwt-run-count-closure: the three open items of the episturmian run-count law

Investigation `transformations-and-realisations--episturmian-bwt-run-count-closure`, opened 2026-12-08 at master 0c7c0e4.
Draws on `library/laws/episturmian-bwt-run-count.md` (R1-R5 and its Open list) and `library/laws/episturmian-bwt-shells.md` (S1-S3), both at 0c7c0e4.

## Frozen before work (2026-12-08T12:49Z)

**Question.** Close the three open items of episturmian-bwt-run-count: (1) the N = 1 junction defect of periodic directive
words in closed form; (2) the largest BWT run count over directive words of length m that use every letter (the
Arnoux-Rauzy regime), for every alphabet size; (3) the erase-extreme formula for an arbitrary primitive seed s.

**Notation** as in the run-count law. For a primitive seed s put B = BWT_<(s), and for position i of delta let
lo_i, hi_i be the least and greatest letters of {x_j : j > i} union alph(s). Lw(delta, s) = (x_i : x_i > lo_i), i ascending;
Rw(delta, s) = (x_i : x_i < hi_i), i descending.

**Hypotheses frozen.**
- C3 (general seed). r(BWT_<(sigma_delta s)) = r(Lw . B . Rw) for every primitive s; equivalently
  r = r(Lw) + r(B) + r(Rw) - [Lw nonempty and last(Lw) = first(B)] - [Rw nonempty and first(Rw) = last(B)].
- C1 (junction defect). For delta = u^N p and seed s, let m, M be the least and greatest letters of alph(u p) union alph(s),
  X = u|{>m}, Y = reverse(u|{<M}), T = Lw(u p, s) . B . Rw(u p, s) (the N = 1 word of C3). Then
  r(u^2 p, s) - r(u p, s) = chc(X) + chc(Y) + D, with
  D = ([last X != first T] - [last X != first X]) + ([last T != first Y] - [last Y != first Y]),
  each bracket pair present only when X (resp. Y) is nonempty; so D is in {-2, ..., 2}. D = 0 whenever m and M both occur in
  alph(p) union alph(s). Closed form for all N >= 1: r(u^N p, s) = r(T) + (N-1)(chc(X) + chc(Y)) + [N >= 2] D.
- C2 (Arnoux-Rauzy maximum). Over delta of length m with alph(delta) = A (|A| = k), all letter seeds z and orders:
  k = 2: max r = 2 (m >= 2); k >= 4: max r = 2m - 1 for every m >= k; k = 3: max r = floor(4(m+1)/3) for m large enough,
  exact small-m values to be measured. (The unrestricted maximum is 2m for k >= 4, from R5.)

**Accuracy and proof obligations.** Each of C1-C3 is proved in the record or labelled computational / refuted. Finite checks
compare with a naive BWT (sorted rotations of the materialised word, check_lib.py of the run-count investigation, imported
unmodified by path).

**Budget.** About 90 minutes wall clock, under 10 CPU-minutes. Naive checks: C3 for all directive words of length <= 6 over
3 letters and <= 5 over 4 letters, all orders, seeds every primitive word of length <= 4 (3 letters) / <= 3 (4 letters);
C1 for all u of length <= 4, p of length <= 2 over 3 letters (<= 3, <= 1 over 4), all orders, N = 1..3, letter and short
seeds; C2 exhaustively (via R1, itself proved) for k = 3, m <= 12; k = 4, m <= 8; k = 5, m <= 7; naive confirmation for
the extremal families at small m. Stop when C1-C3 are each proved, refuted or bounded.

## Run 1 (2026-12-08T12:50Z-13:20Z)

- `check.py` (236 s): C2 exhaustive maxima k = 2 (m <= 10): 2; k = 3 (m = 3..12): 5, 6, 8, 9, 10, 12, 13, 14, 16, 17 = floor(4(m+1)/3);
  k = 4 (m = 4..8) and k = 5 (m = 5..7): 2m - 1; family delta = k v 1, z = k matches 2m - 1 against a naive BWT for k = 4..7.
  C1: 470,880 naive cases, 0 failures; D histogram only {-1, 0, 1}; D = 0 whenever m and M occur in p s. C3: 1,192,656 naive
  cases, 0 failures.
- First `defect_range.py` run imported the run-count investigation's `check.py` by module-name collision (it ran that
  script's R1/R2 loop instead); killed, import fixed to load this directory's `check.py` by path, rerun. No result of the
  aborted run is used.
- `defect_range.py`: D_X, D_Y never both nonzero on 2,240,627 formula cases (k = 3, 4, 5); smallest examples recorded.
- Verdicts against the frozen hypotheses: C3 proved as frozen. C1 proved as frozen and sharpened: D is in {-1, 0, 1}, not
  {-2, ..., 2}, with the support condition (u = m^e v, m absent from v p s) proved. C2 proved: k = 2 and k >= 4 as frozen; k = 3
  equals floor(4(m+1)/3) for every m >= 3 (the frozen "m large enough" holds from m = 3).
- Proofs in `library/laws/episturmian-bwt-run-count-closure.md`. Budget held (about 35 minutes, under 6 CPU-minutes). No second reader.
