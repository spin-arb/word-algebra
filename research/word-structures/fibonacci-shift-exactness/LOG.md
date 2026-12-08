# Exactness of the last forced phrase of the Fibonacci shifts

Investigation `word-structures--fibonacci-shift-exactness`, mechanism `fibonacci-shift-last-forced-phrase-exactness`, session 913e49b0d226, opened 2026-12-08T13:31Z, run 20261208T133013Z-98ca0d. Draws on `research/word-structures/fibonacci-shift-forced-phrases` at c0c494a1 and on `library/laws/sturmian-copy-factorisations.md` at the same commit (Theorem 8, Lemmas A, C, D, F, P, (T1), (Alt)).

## Frozen on claiming (2026-12-08T13:31Z)

**Question.** Conjecture 9: for every k >= 2, is the last forced phrase of T^k f exactly at F_{M+1} - 2 - k? Prove it, or find the least counterexample.

**Accuracy rule.** As in the drawn-on investigation: a step is proved only if every index range and inequality is written out for every k in range; base cases outside the general argument are named and covered by exact computation that a proved lemma makes complete. Computation never upgrades a general claim.

**Budget.** About 2 h wall time; no computation over 10 minutes. Stop on budget with an exact handoff.

## Exploration (13:31Z-13:38Z)

Phrase starts of T^k f in f-coordinates for k < 60, printed with the labels B(m) and A(m) = F_{m-1} + F_{m-4} - 2 (exploration scripts not kept; every fact used below is re-checked by `check.py`). Observations:
- For every k < 3000 the phrases at A(M-2), A(M-1), A(M) exist and [A(M), B(M+1)) is the synchronising phrase, forced.
- The earliest occurrence of v_m = f[A(m), A(m+1)] in f is B(m-4), and A(m) is the next (m = 6..25). Since B(m-4) < k for m < M, this suggested a cap at A(m+1).
- The phrase entering the A-chain lies, for every k < 3000, in the window J_{M-2} defined below. No phrase ever starts in W_{M-2}.

## Results (13:38Z-13:45Z)

**Proved (Theorem 10 in the law record).** Lemma R: w_n = f[B(n), B(n+1)] = pair_n . P'_{n-1}, and it recurs below B(n+2) + F_n only at B(n+2). The proof moves each candidate occurrence of P'_{n-1} into (0, F_n) by a period from Lemma A, uses Lemma P there, and rejects the survivors by the two letters in front (the pairs f[F_i - 2, F_i) alternate ab, ba). Lemma S (cap): a phrase starting at X <= B(n-1) with X < k + F_{n-2} ends by A(n), since f[B(n-1), A(n)] = w_{n-3}. Lemma T: with Lemma F's run, a phrase starting in J_n ends exactly at A(n). Step 1 of the theorem is the covering argument of Theorem 8's main step one level lower: the phrase containing B(M-3) starts in J_{M-2}, and the one bad sub-case (start F_{M-4} + j, j < k - F_{M-5}) is excluded because its suffix w_{M-6} would have to occur at B(M-4), forcing a source before k. Then A(M-2) -> A(M-1) -> A(M) by Lemma T, and the phrase at A(M) is in W_M and longer than A(M) - k, so forced.

Index requirements: Lemma R needs n >= 5, Lemma S and T n >= 8, Step 1 M - 3 >= 8, so the proof covers k >= 7; k = 2..6 rest on the exact computation of Theorem 8's check (k < 20 000), and Q6 below re-checks them.

**Checked** (`check.py` -> `check.out`, 17 s): Q1-Q4 pairs, decomposition, Lemma R, identities and run; Q5 Lemma S in the stronger form its proof gives, exhaustively for n = 8..16 and every X; Q6 every clause of Theorem 10 and of Step 1 on T^k f for 2 <= k < 5000. 0 failures.

**Not done.** The chain phrases [A(M-2), A(M-1)) and [A(M-1), A(M)) are observed forced (exploration), but this is not proved and not needed. The full transient before J_{M-2} (which depends on the Zeckendorf digits of k, visible in the exploration table) is not described. Conjecture 6 for other intercepts and slopes is untouched. The proof has not been second-read.
