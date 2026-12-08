# sturmian-bispecial-followons: investigation log (append-only)

Claim: `explore--sturmian-bispecial-followons` (entry `explore`), mechanism
`sturmian-e-cuts-and-recurrence-closed-form`. Draws on
fbaa3904:library/laws/sturmian-bispecial-thresholds.md (#133), whose delta names two
follow-on proofs: "external iff j in E" on c_alpha, and the closed form of R from the
circuit lemma L1. This investigation takes both, plus E + 2 = {|s_k|}, on which the
closed form's Morse-Hedlund shape depends.

## Frozen before any computation (2026-12-08, session start)

Conventions: exactly those of research/explore/sturmian-bispecial-thresholds/LOG.md
(c_alpha from s_{-1} = b, s_0 = a, s_k = s_{k-1}^{d_k} s_{k-2}; central squares, rho_2,
internal/external by the window criterion of lp.py; B, E, R(n) as in the #133 record).
Directive sequences with d_1 >= 1 are the main case; d_1 = 0 is the letter exchange.

Statements to prove (written proof from L1, L2, L4 and source-stated facts recorded in the
library; computation can only refute or evidence):
  P1  For d_1 >= 1: B = {m|s_k| + |s_{k-1}| - 2 : k >= 0, 1 <= m <= d_{k+1}}, with return
      words (R, I) = (s_k, s_k^{m-1} s_{k-1}) at that level, and E + 2 = {|s_k| : k >= 1}.
      For d_1 = 0: E + 2 = {|s_k| : k >= 2}.
  P2  R(n) = n - 1 + |s_k| + |s_{k+1}| for |s_k| <= n < |s_{k+1}|, k >= 0 (n >= 1);
      equivalently the #133 form n + e_k + e_{k+1} + 3 with e_0 = -1.
  P3  On c_alpha: the minimal central square at cut j is external iff j in E, and then
      rho_2 = j + 2.

Checks (check.py): slopes S1-S7 of #133 plus S8 [0,2,3,1,...] (d_1 = 0) and S9
[1,4,1,1,2,...]; prefix 60 000 letters; brute force only (factors, occurrences,
squares read from the prefix, no Sturmian theory in the computation).
  C1  B and E by brute force vs P1, lengths < 3000.
  C2  At each bispecial prefix (length < 3000): returns, which loop is never repeated,
      return words vs P1, min and max R-run, y_0 = R.
  C3  R(n) by brute force vs P2, n <= 300 (S1-S9).
  C4  P3 at every cut j < 3000, with lp.central as the square oracle; also the proof's
      two steps: c[j] != c[j+1] for j in E, and c[j+2 ..] agrees with c on >= j+1 letters.
Mutants that must be caught (each on at least one slope): M1 E + 2 = {|s_k| : k >= 0};
M2 R(n) jumps at n = e + 1 instead of e + 2; M3 external at all of B; M4 (R, I) labels
swapped in P1.
Decision: any C1-C4 failure inside determined ranges refutes the statement as frozen;
a surviving mutant means the check is too weak and is reported.
Budget: one session; at most two reformulations per statement.

## Entry 2 (after the first run of check.py)

First run: 15 C4 "failures", all at j in E near the top of the range (e.g. S1 j = 985 =
F_16 - 2). Cause: E was computed from bispecial lengths < 2000, so E-membership of b_i needs
b_{i+2} < 2000 and was undetermined for the last two. Check defect, not a refutation. Repair:
bispecial prefixes are read to length 5000 (BMAX) and the check asserts at least two bispecial lengths >= 2000, so E
is determined at every cut tested. No statement changed.

Mutant M1 as frozen (E + 2 = {|s_k| : k >= 0}) survived. It is vacuous: |s_0| - 2 = -1 and
(for d_1 = 0) |s_1| - 2 = -1 are not lengths, so after discarding negatives M1 is P1 itself.
Added post hoc, flagged as such: M1' (E = the m = 1 levels |s_k| + |s_{k-1}| - 2). M1 is
reported, not counted as a failure.
