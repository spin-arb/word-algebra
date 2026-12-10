# Investigation log: periodic-local-period-spectral-gap

- **Investigation ID:** `factorisation-and-periodicity--periodic-local-period-spectral-gap`
- **Mechanism:** `universal-half-period-spectral-gap-dyadic-anchoring`
- **Base commit (origin/master):** `2fc2a18f827b4d18e74e5f7db1d83067457ebe52`
- **Date:** 2026-12-09
- **Drawn-on records (pinned to base):**
  - `library/derivations/2026-12-08-explore--synthesis-98ca0d.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52` (#158)
  - `library/laws/sturmian-copy-factorisations.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52` (#159)
  - `library/laws/binary-interior-tight-critical-gaps.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52` (#149)
  - `library/laws/copy-and-factor-complexity.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52`
  - `library/constructions/central-words.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52`
  - `library/constructions/standard-sturmian-words.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52`

## Bounded question

1. **Universal half-period spectral gap:** For any bi-infinite periodic word $W = r^{\mathbb{Z}}$ with primitive root $r$ of length $n \ge 2$ over any finite alphabet $\Sigma$, does every non-critical cut $i$ satisfy $\rho(W, i) \le \lfloor (n - 1) / 2 \rfloor$, and is this bound attained for every $n \ge 3$ over $\{0, 1\}$?
2. **Exact Christoffel non-critical maximum & standard factorisation at cut $q$:** For every lower Christoffel word $w_{h,n} = 0 z_{h,n} 1$ ($n \ge 3$, $\gcd(h, n) = 1$, $q = h^{-1} \bmod n$, $m = \min(q, n - q)$, $M = \max(q, n - q) = n - m$), does cut $q$ give the standard factorisation $w_{h,n} = w_{a,q} w_{b,n-q}$ (closing the open item of #158), and does the non-critical local-period maximum satisfy $\max_{i \notin \{0, n - q\}} \rho(W, i) = \rho(W, q) = \rho(W, n - 2q \bmod n) = m$, with every cut in the short open arc satisfying $\rho(W, i) \le M \bmod m < m$?
3. **Parameter-free dyadic windowed critical-cut copy locator:** Using the universal half-period gap, does the parameter-free dyadic windowed anchor family $\mathcal{A}_{2^k}(T) = \{i \in [2^k, |T| - 2^k] : \rho_{2^k}(T, i) = \infty\}$ (requiring no prior knowledge of $n, h, q$, run boundaries or phrase boundaries) extract the exact critical residues of every periodic factor of period $n \ge 2$ at a dyadic level $2^k \in [\max(1, \rho_{\max}(W)), n - 1]$, locate any cross-boundary copy of length $L \ge 2r + G(W) - 1$ (sharp to a single letter; $L \ge n + m - 1$ at $r = m$ and $L < \frac{5}{2} n$ at $r = 2^{\lceil \log_2 m \rceil}$ on Christoffel factors), and recover $(n, q, h)$ from any 3 consecutive anchors ($L \ge 2r + 2n - m - 1$)?
4. **Small cross-phrase example and exact failure modes off the families:** Construct an explicit small binary text containing two occurrences of a Christoffel/Fibonacci factor with completely misaligned whole-grammar and s-factorisation phrase boundaries (missed by whole-token matching) where $\mathcal{A}_{2^k}$ locates the full copy; and classify exact failure modes: (i) finite-word boundary truncation violating $\rho \le \lfloor (p-1)/2 \rfloor$ up to $p - 1$, (ii) off-Christoffel sparsity and single-bit disambiguation failure despite the surviving spectral gap, and (iii) off-periodic (square-free and binary Thue-Morse) behaviour, plus direct behaviour on Fibonacci shifts $T^k f$ (#159).

## Hypotheses (frozen before checks run)

- **H1 (Universal half-period spectral gap & tightness):** For every primitive root $r$ of length $n \ge 2$ over any alphabet, every non-critical cut of $W = r^{\mathbb{Z}}$ satisfies $\rho(W, i) \le \lfloor (n - 1) / 2 \rfloor$ via Euclidean reduction of any square of half-length $p > n/2$ against period $n$ (and impossibility of $p = n/2$ by primitivity). Tightness is attained for every $n \ge 3$ over $\{0, 1\}$: by $w_{2, 2k+1}$ for odd $n = 2k + 1$, by $0001$ for $n = 4$, and by $(0^{k-2} 1)^2 1 0$ for even $n = 2k \ge 6$.
- **H2 (Standard factorisation at cut $q$ & Christoffel reflection symmetry):** For $w_{h,n}$ ($n \ge 3$, $q = h^{-1} \bmod n$, $qh - an = 1$, $b = h - a$), $w_{h,n}[0..q) = w_{a,q}$ and $w_{h,n}[q..n) = w_{b,n-q}$ (lower Christoffel words, with single letters $w_{0,1} = 0$, $w_{1,1} = 1$). Moreover, $W[n - q - 1 - j] = W[j]$ for all $j \in \mathbb{Z}$, so cut reflection $i \mapsto (n - q) - i \pmod n$ preserves $\rho(W, \cdot)$ and exchanges $0 \leftrightarrow n - q$ and $q \leftrightarrow (n - 2q) \bmod n$.
- **H3 (Exact Christoffel non-critical maximum & short-arc bound):** For $W = w_{h,n}^{\mathbb{Z}}$ ($n \ge 3$), every cut in the long open arc has $\rho(W, i) \le m = \min(q, n - q)$; every cut in the short open arc has $\rho(W, i) \le M \bmod m < m$ (vacuous when $m = 1$); and $\max_{i \notin \{0, n - q\}} \rho(W, i) = \rho(W, q) = \rho(W, (n - 2q) \bmod n) = m$. Over all coprime $h$, $\max_h \rho_{\max}(w_{h,n})$ equals $\lfloor (n-1)/2 \rfloor$ for $n \not\equiv 2 \pmod 4$ and $n/2 - 2$ for $n \equiv 2 \pmod 4$ ($n \ge 6$).
- **H4 (Dyadic operating window, sharp length thresholds & rotation recovery):** For every $n \ge 2$, $r^* = 2^{\lfloor \log_2(n-1) \rfloor}$ lies in $[\max(1, \rho_{\max}(W)), n - 1]$; for Christoffel words ($n \ge 3$), $r_{\mathrm{dyad}} = 2^{\lceil \log_2 m \rceil}$ also lies in $[m, n - 1]$. For any $r$ in the operating window, $\mathcal{A}_r(T) \cap [p + r, p + L - r]$ equals the critical residues of $W$; $L = 2r + G(W) - 1$ is the exact sharp minimum length guaranteeing at least one interior anchor across all conjugates (strictly fails at $L - 1$ for some conjugate); and on Christoffel runs $L = 2r + 2n - m - 1$ is the exact sharp minimum length guaranteeing $\ge 3$ interior anchors, from which $(n, q, h)$ are uniquely reconstructed.
- **H5 (Small worked example missed by whole-token matching):** An explicit binary word containing two occurrences of a Christoffel factor (from $w_{3,8} = 00100101$, $n = 8, q = 3, m = 3$, length $L = 16$) whose two occurrences have completely disjoint boundaries under both s-factorisation and a simple straight-line grammar (SLP) / block parse, so whole-token matching misses the copy completely, while $\mathcal{A}_4(T)$ (dyadic $r = 4 \in [3, 7]$) locates the exact maximal copy via left/right extension; and similarly on a Fibonacci shift misalignment $f$ vs $T^k f$ (#159) before $B(M + 1)$.
- **H6 (Exact failure modes):**
  - (O1) For every $p \ge 4$, the finite word $w_p = 0^{p-1} 1 0^{p-2}$ has least period $p$ and central local period $\rho(w_p, p) = p - 1 > \lfloor (p - 1)/2 \rfloor$, proving Theorem 1 fails without interiority/margin.
  - (O2) Off-Christoffel binary periodic words retain the spectral gap but can exceed 2 critical cuts (density up to $1/2$ observed) and break single-bit phase disambiguation (smallest $n = 6$); ternary periodic words (`0102` and all-critical families) reach critical density $1$.
  - (O3) Square-free ternary words give density $1$ for $\mathcal{A}_r$ at every $r \ge 1$; binary Thue-Morse (overlap-free) has no periodic gap structure (anchor density measured across dyadic $r = 1, 2, 4, 8, 16, 32, 64$ as an observation).

## Proof obligations & finite effort budget

- **Proof obligations:** Complete, self-contained mathematical proofs for H1, H2, H3, H4, and H6(O1), plus explicit verified constructions for H5 and H6(O2)-(O3). Every proof must check boundary cases ($n = 2, 3, 4$; $h = 1, n - 1$; $m = 1$; composite $n$ where $(n - p) \mid p$; empty short arc).
- **Effort budget:** Single Python verification script `check.py` running in $< 15$ seconds (no external dependencies beyond stdlib).

## Frozen verification rules (frozen prior to running `check.py`)

- **K1 (Universal half-period spectral gap, exhaustive):**
  - All primitive binary necklaces of length $2 \le n \le 15$;
  - All primitive ternary necklaces of length $2 \le n \le 9$;
  - All primitive quaternary necklaces of length $2 \le n \le 7$;
  - Verify $\rho(W, i) \le \lfloor (n - 1)/2 \rfloor$ for every non-critical cut $i$, and verify the explicit Euclidean-reduction square (half-length $r'$ or $q'$) for every pair $(W, i, p)$ with $p \in (\lfloor n/2 \rfloor, n)$ where a centred square of half-length $p$ exists (note: also check whether any such $p$ exists in $W$ when testing the reduction lemma directly on squares of half-length $p$).
  - Verify tightness family: $w_{2, 2k+1}$ for odd $n = 3..101$, $0001$ for $n = 4$, and $(0^{k-2} 1)^2 1 0$ for even $n = 6..100$ are primitive of length $n$ and attain $\max_{\text{non-crit}} \rho(W, i) = \lfloor (n - 1)/2 \rfloor$.
  - Pass criterion: 0 failures.
- **K2 (Standard factorisation at cut $q$ & reflection symmetry):**
  - All coprime $(h, n)$ with $3 \le n \le 150$: verify $w_{h,n}[0..q) = w_{a,q}$, $w_{h,n}[q..n) = w_{b,n-q}$ (with $qh - an = 1$, $b = h - a$), and $W[n - q - 1 - j] = W[j]$ for all $0 \le j < n$.
  - Pass criterion: 0 failures.
- **K3 (Exact Christoffel non-critical maximum & short-arc bound):**
  - All coprime $(h, n)$ with $3 \le n \le 150$: verify
    1. every cut in the long open arc has $\rho(W, i) \le m = \min(q, n - q)$,
    2. every cut in the short open arc has $\rho(W, i) \le M \bmod m < m$ (when $m \ge 2$),
    3. $\max_{i \notin \{0, n - q\}} \rho(W, i) = \rho(W, q) = \rho(W, (n - 2q) \bmod n) = m$,
    4. over all coprime $h$, $\max_h \rho_{\max}(w_{h,n})$ equals $\lfloor (n-1)/2 \rfloor$ for $n \not\equiv 2 \pmod 4$ and $n/2 - 2$ for $n \equiv 2 \pmod 4$ ($n \ge 6$).
  - Pass criterion: 0 failures.
- **K4 (Dyadic operating window, sharp length thresholds & rotation recovery):**
  - All coprime $(h, n)$ with $3 \le n \le 80$ (plus $n = 2$ for $r^*$):
    1. $r^* = 2^{\lfloor \log_2(n-1) \rfloor}$ and $r_{\mathrm{dyad}} = 2^{\lceil \log_2 m \rceil}$ both lie in $[m, n - 1]$;
    2. For $r \in \{m, r_{\mathrm{dyad}}, r^*\}$ and every conjugate shift $s \in \{0, \dots, n - 1\}$:
       - At $L = 2r + (n - m) - 1$, $\mathcal{A}_r$ on the factor $W[s..s+L)$ equals the exact critical residues in $[r, L - r]$ and is non-empty for every $s$;
       - At $L - 1 = 2r + (n - m) - 2$, at least one shift $s$ yields an empty interior anchor set (exact sharpness);
    3. At $L_3 = 2r + 2n - m - 1$, every shift $s$ yields $\ge 3$ interior anchors whose consecutive gaps and transition bits uniquely reconstruct $(n, q, h)$; and at $L_3 - 1$, at least one shift $s$ yields $\le 2$ interior anchors (exact sharpness).
  - Also verify universal $r^* \in [\max(1, \rho_{\max}(W)), n - 1]$ and exact critical-cut extraction on all primitive binary necklaces $2 \le n \le 13$ and ternary $2 \le n \le 8$.
  - Pass criterion: 0 failures.
- **K5 (Small cross-phrase worked examples missed by whole-token matching):**
  - Example A (Christoffel $w_{3,8} = 00100101$, $n=8, q=3, m=3$): verify an explicit short binary text $T$ containing two occurrences of a length-16 factor $u$ whose s-factorisation phrases (and an explicit SLP/grammar tokenisation) have 0 aligned phrase boundaries inside the two occurrences and 0 matching whole tokens covering $> 1$ letter of the copy (or exact count reported), while $\mathcal{A}_4(T)$ (dyadic $r = 4$) finds the shared critical anchors and LCE recovers the exact maximal copy of length $\ge 16$.
  - Example B (Fibonacci shift $T^k f$ vs $f$ from #159, e.g. $k = 7$, $M = 11$, $B(12) = 142$): verify that inside the pre-synchronisation interval $[A(9), B(12)) = [24, 142)$ where $T^7 f$'s s-phrase boundaries ($24, 40, 66, 142$) and $f$'s s-phrase boundaries ($32, 53, 87, 142$) share no interior boundary, $\mathcal{A}_r$ at dyadic $r = 8$ (and $r = 4, 16$) produces identical interior anchor offsets in both $f[7..142)$ and $T^7 f[0..135)$ and recovers the full copy via LCE.
  - Pass criterion: 0 failures.
- **K6 (Exact failure modes O1, O2, O3):**
  - O1: For $4 \le p \le 60$, verify $w_p = 0^{p-1} 1 0^{p-2}$ has least period $p$ and central local period $\rho(w_p, p) = p - 1$.
  - O2: Over all primitive binary necklaces $3 \le n \le 15$, record max critical-cut count per period, smallest binary example with $\ge 3$ critical cuts and single-bit collision; over ternary $3 \le n \le 9$, confirm `0102` and all-critical examples have density $1$ and single-bit collisions.
  - O3: On ternary square-free Thue-Morse prefix (length 2000), confirm $\mathcal{A}_r$ has density $1.0$ for all $r \in \{1, 2, 4, 8, 16, 32\}$; on binary Thue-Morse prefix (length 4096), measure and report exact $\mathcal{A}_r$ densities for $r \in \{1, 2, 4, 8, 16, 32, 64\}$ (observational).
  - Pass criterion: 0 failures on asserted clauses.
- **K7 (Mutant tests on the checker):**
  - M1: Replace $\lfloor (n - 1)/2 \rfloor$ in K1 by $\lfloor (n - 1)/2 \rfloor - 1$ — must fail.
  - M2: Replace cut $q$ in K2/K3 by $q + 1 \bmod n$ — must fail.
  - M3: Replace threshold $L = 2r + (n - m) - 1$ in K4 by $L - 1$ — must fail.
  - Pass criterion: all 3 mutants caught.

## Run log

### Run 1 (`check.run1.out`)
- Command: `python3 research/factorisation-and-periodicity/periodic-local-period-spectral-gap/check.py`
- Result: `TOTAL_FAILURES=1`
  - **K1:** 0 failures (11,517 primitive necklaces: binary $2 \le n \le 15$, ternary $2 \le n \le 9$, quaternary $2 \le n \le 7$; 116,294 cuts; 780 direct Euclidean-reduction instances; 99 tightness witnesses $n = 3..101$).
  - **K2:** 0 failures (6,856 Christoffel cases $3 \le n \le 150$).
  - **K3:** 0 failures (6,856 Christoffel cases $3 \le n \le 150$).
  - **K4:** 0 failures (1,964 Christoffel cases $3 \le n \le 80$ + $n = 2$; 2,690 universal primitive necklaces).
  - **K5:** 1 failure (ExB passed completely; ExA failed because leading prefix `"0"` before $u$ caused the greedy codebook `["001", ...]` to consume `"0"` as a 1-letter token and land right at $p_1 = 1$, matching $p_2 = 20$'s alignment so `b1 = b2 = [3, 6, 9, 12, 15]`).
  - **K6:** 0 failures. Observational O3 on binary Thue-Morse ($|t| = 4096$) revealed exact anchor count $2048 - r$ at every $r \in \{2, 4, 8, 16, 32, 64\}$, leading to an exact closed-form proof (Theorem 5 in the law record): every even cut $2k \ge 2$ has $\rho(t, 2k) \le 2$ and every odd cut $2k + 1$ has $\rho(t, 2k + 1) = \infty$, so $\mathcal{A}_r(t)$ is the exact set of all odd cuts in $[r, |t| - r]$ for every $r \ge 2$.
  - **K7:** 0 failures (all 3 mutants caught: `1298, 5904, 9968`).

### Run 2 (`check.run2.out`)
- Changes: archived `check.run1.out`; switched periodic square comparisons to `w3` slicing; fixed ExA prefix to `"10"` + `u` + `"111"` + `u` + `"1"` (giving disjoint `b1 = [1, 4, 7, 10, 13]` and `b2 = [3, 6, 9, 12, 15]`, `aligned_whole_tokens = []`); added labelled post-run-1 check **K6b** testing the exact binary Thue-Morse odd-cut theorem for $r \in \{2, 4, 8, 16, 32, 64, 128\}$ and all even cuts $2k \in [2, 4094]$.
- Result: `TOTAL_FAILURES=1` (K1–K4, K6, K6b, K7 all 0 failures; ExB 0 failures). ExA failed one strict equality assertion because the trailing `"1"` matched the first `"1"` of the separator `"111"`, so LCE correctly recovered length 17 (`(2, 19) = (21, 38)`) instead of exact length 16.

### Run 3 (`check.out`, final)
- Changes: archived `check.run2.out`; changed ExA trailing letter from `"1"` to `"0"` so the exact maximal copy is `[2, 18) = [21, 37)` of length 16; precomputed the exact shift-invariant anchor bitmap on `buf1`/`buf3` in K4 (with direct cross-check against `windowed_anchors` for $n \le 20$).
- Result: **`EXIT=0`, `TOTAL_FAILURES=0`** (17.4s CPU, 36.2s wall):
  - **K1:** `failures=0`, `necklaces=11517`, `cuts=116294`, `reduction_instances=780`, `tightness_n=99`
  - **K2:** `failures=0`, `christoffel_cases=6856`
  - **K3:** `failures=0`, `christoffel_cases=6856`
  - **K4:** `failures=0`, `christoffel_cases=1964`, `universal_necklaces=2690`
  - **K5:** `failures=0` (ExA: `len_T=38`, `b1=[1,4,7,10,13]`, `b2=[3,6,9,12,15]`, `aligned_whole_tokens=[]`, `anc_occ1=[7,10]`, `anc_occ2=[26,29]`, `rel_offsets=[5,8]`, recovered `(2,18)=(21,37)` len 16; ExB: $k=7$, `[24,142)` boundaries `[32,53,87,142]` vs `[24,40,66,142]`, identical dyadic anchors at $r=4,8,16$ recovering `(7,160)`).
  - **K6 & K6b:** `failures=0`, `K6b_failures=0` (O1 `4..60`, O2 binary collision at $n=6$ `001011`, ternary all-critical `0102`/`010212`/`01021012`, O3 square-free density `1.0`, K6b Thue-Morse exact odd-cut theorem for $r=2..128$ and all even cuts).
  - **K7:** `failures=0`, `mutant_failures=(174, 336, 912)`.


## Independent review, 2026-12-10: frozen follow-up rule

Reviewed input head: `3ae04a2521f3107b60b1e364a192bc5af58751a5` (PR #169).
The existing investigation was reacquired through the programme handoff path;
`take-review --recover` could not find a standalone claim card on master.
The original K1–K7/K6b script was rerun unchanged and reported
`TOTAL_FAILURES=0`. No prior verdict is superseded.

Follow-up question: do the written proofs justify their universal statements,
and what data turns the anchor consistency theorem into a copy finder?
Review scope: Theorems 1–5, their cited #158 rotation/critical-cut arguments,
and Examples A–B. Finite budget: one proof reading plus one independent stdlib
checker (at most 20 minutes of further work, at most 30 seconds execution).
Acceptance rule, frozen before the new checker: independently enumerate primitive
binary roots through length 10 and ternary roots through length 6; verify the
half-period gap and critical extraction at the universal dyadic radius; implement
raw-text anchor-pair enumeration without supplied occurrences, offset, period or
phase; recover Example A's maximal duplicate; check the wrong-scale triple
`000101` as a counterexample to unconditional parameter inference. Preserve any
failure. Clarifications must retain the original evidence and distinguish a
finder, a conditional anchor theorem, and parameter recovery under a promise.

Post-check scope clarification: inspection of frozen K5 shows Example A requested
s-factorisation evidence as well as a codebook parse, while its implementation
only checks the codebook parse. A single direct s-parse of the already fixed
38-letter text will record the missing counts, under K5's original "or exact
count reported" clause; no search for a replacement example and no relaxed rule.

## Independent review verdict, 2026-12-10

Theorems 1–5 pass second reading, with finite-density and input-contract
qualifications appended to the law. The Euclidean descent uses only the periodic
square equality; its two remainder cases and even half-period exclusion are
valid. The floor identities in Theorem 2 respect both one-letter factors.
Theorem 3's lower bound correctly transfers a hypothetical short square to the
critical cut of the shorter Christoffel factor. Theorem 4's two thresholds count
integer cuts, with the inclusive endpoint accounting for the minus one. Its
parameter inference is conditional on the Christoffel/interiority/scale promise.
Theorem 5's finite boundary example and Thue–Morse parity argument are valid,
assuming classical overlap-freeness for the latter.

The appendix provides an explicit exhaustive finder, instead of treating the
known-offset equality in Theorem 4(3) as a search algorithm. The independent
checker reports `REVIEW_FAILURES=0`: 3,002 roots, 23,530 cuts, every rotation's
critical extraction, 62 valid maximal duplicate outputs on Example A including
(2,18,21,37), and the wrong-scale triple counterexample. No input intervals,
period, phase or offset are passed to its finder.

Original-budget discrepancy retained: the original under-15-second target was
missed by the recorded 17.4-second CPU/36.2-second wall run. Original K5 omitted
s-parsing Example A; direct calculation supplies the missing boundary evidence
without changing the example or accepting a different rule. Full s-parse:
(0,1), (1,2), (2,4), (4,7), (7,9), (9,14), (14,18), (18,21), (21,37), (37,38).
Relative interior boundaries are {2,5,7,12} and {}, hence zero shared interior
boundaries and zero aligned whole phrases. The law now explicitly distinguishes
this from inability of the s-parser to find the copy.
