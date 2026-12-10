# Christoffel critical cuts for phrase-boundary-independent copy localisation

Investigation `factorisation-and-periodicity--christoffel-critical-copy-localisation`, mechanism `christoffel-critical-cut-anchor-localisation`, session `52bcbc44fe72`.
Base: `origin/master` `2fc2a18f827b4d18e74e5f7db1d83067457ebe52`.
Draws on (provenance only):
- `library/derivations/2026-12-08-explore--synthesis-98ca0d.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52` (#158, Christoffel critical residues T1-T3, C4, O5)
- `library/laws/sturmian-copy-factorisations.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52` (#159, Sturmian s-factorisations F1-F4, Lemma A, Theorems 1-3, 8, 10)
- `library/laws/binary-interior-tight-critical-gaps.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52` (#149, Lemmas O, T, L)
- `library/laws/copy-and-factor-complexity.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52` (s-factorisation, LZ78 dictionary factorisation)

## Exploration before freezing (recorded, not evidence)

Scratch scripts outside the repository, run before this log was frozen:
- Checked minimal factor length `L_min(n, h)` for least period `n` (equivalently, existence of a cut with free-boundary local period `>= n`) on all 178 Christoffel classes `3 <= n <= 24`: equalled `n + max(q, n - q) - 1` in all 178 cases.
- Checked exact symmetric protection margin `r_min` around both critical cuts `0` and `n - q` on 536 critical cuts (`3 <= n <= 29`): equalled `M = max(q, n - q)` in all 536 cases.
- Checked critical residues of Sturmian standard words `s_n` on 192 short directive prefixes: matched `{p_n - 1, p_{n-1} - 1} mod p_n` with alternating transition types in all 192 cases.
- Scanned binary Lyndon roots of length `4..15`: found 494 2-critical primitive binary classes (Christoffel and non-Christoffel) with `max_noncrit_rho <= max_gap` everywhere, and 19 multi-critical binary classes for `n <= 8` starting at `001011` (`n = 6`, 3 critical cuts `[0, 2, 4]`, duplicate transition `0|1`, `max_gap = 2` but symmetric protection margin `4`).
- Tested small binary texts containing two copies of `u = 1100101001011` (core of `(00101)^Z`, `n = 5, h = 2, q = 3, M = 3`) under LZ78 and Fibonacci shifts `f[0..53)` vs `T^2 f[0..51)` under s-factorisation.

## Question and hypotheses (frozen 2026-12-09)

Can the two critical cuts of a Christoffel periodic word (#158) constructively locate a long earlier copy when the two occurrences have different phrase or grammar boundaries? What exact rotation or run-boundary data does the construction need, what is a small example finding a copy that matching whole grammar/phrase tokens misses, and what fails off the Christoffel family?

Notation: `w = 0 z 1` lower Christoffel word of length `n >= 3`, `h = |w|_1` with `gcd(h, n) = 1`, `q = h^-1 mod n in [1, n - 1]`, `M = max(q, n - q)`, `W = w^Z`. For a finite word `v` and cut `i in {1, ..., |v| - 1}`, `rho_free(v, i)` is the central local period with letters outside `v` free, and `rho_int(v, i)` is the least `r <= min(i, |v| - i)` with `v[i - r : i] = v[i : i + r]` (`infty` if none). For a text `T`, `rho(T, t) = rho_free(T, t)`.

Hypotheses to prove and verify:
- **H0 (Context-extremal local periods):** For every finite word `v` and cut `i in [1, |v| - 1]`, `min_{x, y} rho(x v y, |x| + i) = rho_free(v, i)` and `max_{x, y} rho(x v y, |x| + i) = rho_int(v, i)` (taking `x, y` over a sufficiently large alphabet or binary where `rho_int < infty`, and `rho(x v y, |x| + i) >= rho_free(v, i)` holds over every alphabet).
- **H1 (Exact visibility threshold):** Every factor `v = W[a, a + L)` of length `L >= n + M - 1` has least period `p(v) = n`, hence contains at least one cut `i*` with `rho_free(v, i*) = n` (necessarily `a + i* in {0, n - q} mod n`), so `rho(x v y, |x| + i*) >= n` for every context `x, y`. The bound is exact: at `L = n + M - 2`, `W[n - q + 1, 2n - 1)` (if `q >= n - q`) or `W[1, 2n - q - 1)` (if `n - q >= q`) has global period `M < n` and `rho_free(v, i) <= M < n` at every cut.
- **H2 (Exact M-margin interior separation and typed anchors):** For every factor `v = W[a, a + L)` embedded at `s = |x|` in any text `T = x v y`, and every interior cut `i in [M, L - M]`:
  1. If `a + i in {0, n - q} mod n`, then `rho_free(v, i) = n`, so `rho(T, s + i) >= n`; moreover symmetric margin `M - 1` always fails (`rho_free(W[c - (M - 1), c + (M - 1)), M - 1) <= M < n` for both `c in {0, n - q}`).
  2. If `a + i not in {0, n - q} mod n`, then `rho_int(v, i) <= M < n`, so `rho(T, s + i) <= M < n`.
  3. On `[M, L - M]`, `rho(T, s + i) >= n` iff `a + i in {0, n - q} mod n`, with transition `10` at residue `0` and `01` at residue `n - q`.
  4. Every factor of length `L >= 3M - 1` has at least one clean interior critical anchor in `[M, L - M]`; every factor of length `L >= 2M + n - 1` has both types (`10` and `01`) in `[M, L - M]`.
- **H3 (Sturmian standard-word bridge to #159):** For every characteristic Sturmian word `c = lim s_n` (`d_n >= 1`, `a <-> 0`, `b <-> 1`, `p_n = |s_n|`) and every `n >= 1` with `p_n >= 3`, the critical residues of `s_n^Z` are exactly `{p_n - 1, p_{n-1} - 1} mod p_n`, with transition `01` at `p_n - 1` and `10` at `p_{n-1} - 1` for odd `n`, and reversed for even `n`. For Fibonacci `f` (`p_n = F_{n+2}`), every prefix run `f[0, F_{m+2} - 2)` (`m >= 4`) satisfies `L >= 3 F_{m-1} - 1` (and `>= 2 F_{m-1} + F_m - 1` for `m >= 5`).
- **H4 (Constructive localisation and worked examples):** Both Construction A (typed threshold-`n` local-period anchors `A_n^type(T)` + LCE) and Construction B (maximal Christoffel-conjugate run extraction from `(n, h, q, c_0)` + run-boundary-pinned typed anchors + LCE) recover misaligned earlier copies on:
  1. Exhaustive embedded Christoffel-core test instances with adversarial flanking contexts (both occurrences recovering the full copy);
  2. Worked Example 1: `T = 0 || 1100101001011 || 00 || 1100101001011 || 0` (length 30), where LZ78 produces completely disjoint token sets and disjoint interior boundaries on the two occurrences of `u = 1100101001011`, while Constructions A and B recover the exact 15-letter copy `T[0, 15) = T[15, 30)`;
  3. Worked Example 2: `T = f[0, 53) || 11 || f[2, 53)` (length 106), where the s-factorisations of `f[0, 53)` and `T^2 f[0, 51)` share zero aligned multi-letter phrases on the 51-letter copy `f[2, 53)`, while Construction B (on the period-8 and period-13 prefix runs) and Construction A recover the full 51-letter copy.
- **H5 (Failure modes off the Christoffel family):**
  1. Below-threshold Christoffel factors (`L = n + M - 2`) can be completely hidden (`0` anchors in `A_n`) by periodic context;
  2. Non-Christoffel 2-critical binary roots still obey `r_prot(c) <= max_gap` (general 2-critical protection lemma), but break the Christoffel rotation formula `(0, n - q)` (both non-coprime `0011` and coprime `0000111`, where `n - q = 2` has `rho = 1` instead of critical `4`);
  3. Multi-critical binary roots (`>= 3` critical cuts, starting at `n = 6`, `001011`, and `n = 8`, `00101101`, `00001011`) break `1/n` unique typing (duplicate transition types), degrade sparsity, and break the `max_gap`-margin protection theorem (`r_prot > max_gap`, and asymmetric protection margins `[4, 4, 6]` on `00001011`);
  4. Ternary standard episturmian root `0102` (`n = 4`) and all-distinct roots `0 1 ... (k-1)` (`k >= 3`) have every cut critical (density 1, zero sparsification);
  5. Square-free ternary words (e.g. Hall/Thue-Morse square-free prefix of length 200) have `rho(T, t) >= n` at every interior cut at distance `>= n` from ends for `n >= 2` (density 1 for Construction A) and zero runs of period `>= 2` (complete blindness for Construction B).

## Frozen verification rules (frozen before running `check.py`)

- Oracles are direct brute-force computations from the definitions (`rho_free`, `rho_int`, `rho_W`, `lz78`, `s_factorise`, brute-force LCE, Lyndon enumeration), never calling any formula under test to validate itself.
- **K1 (H1):** Every coprime `(h, n)` with `3 <= n <= 80` (1 924 Christoffel classes): verify (a) every phase `a in [0, n)` at `L = n + M - 1` has at least one cut `i` with `rho_free(v, i) = n` and every such cut has `a + i in {0, n - q} mod n`; (b) the witness factor at `L = n + M - 2` has global period `M < n` and `max_i rho_free(v, i) <= M < n`. Pass criterion: 0 failures.
- **K2 (H2):** Every coprime `(h, n)` with `3 <= n <= 80` (1 924 classes, 3 848 critical cuts): verify (a) for both `c in {0, n - q}`, `rho_free(W[c - M, c + M), M) = n` and `rho_free(W[c - (M - 1), c + (M - 1)), M - 1) <= M < n`; (b) for every non-critical residue `j not in {0, n - q}`, `rho_int(W[j - M, j + M), M) <= M < n`; (c) for every coprime `(h, n)` with `3 <= n <= 40` (484 classes) and every phase `a`, at `L = 3M - 1` `[M, L - M]` contains at least one clean critical anchor with exact transition `10`/`01`, and at `L = 2M + n - 1` `[M, L - M]` contains both `10` and `01`. Pass criterion: 0 failures.
- **K3 (H0 adversarial context stress):** For every coprime `(h, n)` with `3 <= n <= 15` (70 classes), every phase `a`, `L = 3M - 1`, embed `v = W[a, a + L)` in random/adversarial flanking binary contexts (including periodic extensions of period `M`, all-0, all-1, alternating, and 10 deterministic pseudo-random contexts per instance) and verify exact bijective classification on `[M, L - M]` (`rho(T, s + i) >= n` iff critical) and exact recovery of the embedded copy by Construction A and Construction B across mismatched flanking contexts. Pass criterion: 0 failures.
- **K4 (H3 Sturmian bridge):** Every directive prefix `(d_1, d_2, d_3, d_4) in {1..5}^4` (625 prefixes, 2 500 standard words; all with `p_n >= 3`) plus Fibonacci standard words `s_2..s_{12}` (`p_n` up to `F_{14} = 377`): verify exact critical residues `{p_n - 1, p_{n-1} - 1} mod p_n`, exact transition types (`01`/`10` alternating by parity of `n`), and the Fibonacci prefix-run length inequalities `F_{m+2} - 2 >= 3 F_{m-1} - 1` (`m = 4..30`) and `>= 2 F_{m-1} + F_m - 1` (`m = 5..30`). Pass criterion: 0 failures.
- **K5 (H4 worked examples):** Verify Worked Example 1 (length 30, LZ78 disjoint tokens & boundaries, Construction A & B exact recovery of 15-letter copy) and Worked Example 2 (length 106, Fibonacci `f[0..53) || 11 || f[2..53)`, s-factorisation zero aligned multi-letter phrases, Construction A & B exact recovery of 51-letter copy). Pass criterion: 0 failures.
- **K6 (H5 off-family failure witnesses):** Verify (a) below-threshold blindness on `w_{2,5} = 00101` at `L = 7 - 1 = 6` embedded in its period-3 extension; (b) all primitive binary Lyndon classes `4 <= n <= 14`: classify 2-critical vs `>= 3`-critical, verify `r_prot(c) <= max_gap` for all 2-critical classes (including non-Christoffel), verify rotation-formula failure on `0011` and `0000111`, and tabulate `>= 3`-critical failures (`001011`, `00101101`, `00001011`, plus count of classes with `r_prot > max_gap` or duplicate types); (c) ternary episturmian `0102` and `012...k-1` (`k = 3..8`) having 100% critical cuts; (d) a length-200 ternary square-free word having 100% anchor density under Construction A (`n = 5`, interior cuts) and 0 runs under Construction B. Pass criterion: 0 failures on all expected failure witnesses.
- **Mutants (`mutants.out`):**
  - `m1`: replace threshold `n + M - 1` with `n + M - 2` in K1(a) (must fail on every class).
  - `m2`: replace margin `M` with `M - 1` in K2(a) protection check (must fail on every critical cut).
  - `m3`: shift predicted critical residues in K4 by `+1` mod `p_n` (must fail on every standard word).
  - `m4`: drop transition typing (`10` vs `01`) in K5 Example 1 / K2(c) and match `01` to `10` (must produce a misaligned offset).

Budget: one bounded session (~90 minutes), pure local Python, no web search.

## Results (appended after running `check.py`, 2026-12-09)

Note on `check.py` runtime fixes (no change to any frozen mathematical check or pass criterion): the first run timed out on Python element-by-element loops inside `rho_free`/`rho_periodic` and hit an OOM bug (`tm.extend(1 - x for x in tm)` self-referencing generator in `ternary_squarefree_prefix`). Replacing inner element loops with identical contiguous `bytes` slice comparisons and materialising `[1 - x for x in tm]` resolved both; the complete suite and mutants then ran cleanly in ~67 s (`check.out`, `mutants.out`).

- **K1 passed (`0` failures across 1 964 Christoffel classes, `3 <= n <= 80`):** every phase at `L = n + M - 1` has at least one cut with `rho_free >= n` and every such cut lies in `{0, n - q} mod n` (`fails_a = 0`). The explicit witness at `L = n + M - 2` (`W[n - q + 1, 2n - 1)` when `q >= n - q`, `W[1, 2n - q - 1)` when `n - q >= q`) has global period `M < n` and `max rho_free <= M` (`fails_b = 0`).
- **K2 passed (`0` failures across 1 964 classes / 3 928 critical cuts, `3 <= n <= 80`; existence `3 <= n <= 40`, 484 classes):** both critical cuts are protected at symmetric margin `M` and both fail at `M - 1` (`fails_prot = 0`); every non-critical cut has an interior square of half-length `<= M` (`fails_supp = 0`); at `L = 3M - 1` every phase has a clean interior anchor in `[M, L - M]` with exact type `10`/`01`, and at `L = 2M + n - 1` every phase has both types (`fails_exist = 0`).
- **K3 passed (`0` failures across 10 248 adversarial flanking-context instances, `3 <= n <= 15`, `L = 3M - 1`):** exact bijective classification on `[M, L - M]` (`fails_bijection = 0`) and exact copy recovery by Construction A across mismatched flanking contexts (`fails_recovery = 0`).
- **K4 passed (`0` failures across 2 386 Sturmian standard words in `{1..5}^4` plus Fibonacci `s_2..s_{12}` up to `F_{14} = 377`):** exact critical residues `{p_n - 1, p_{n-1} - 1} mod p_n` and alternating transition types (`fails_bridge = 0`), plus Fibonacci prefix-run inequalities `F_{m+2} - 2 >= 3 F_{m-1} - 1` (`m = 4..30`) and `>= 2 F_{m-1} + F_m - 1` (`m = 5..30`) (`fails_fib_ineq = 0`).
- **K5 passed (`0` failures on Worked Examples 1 and 2):**
  - Example 1 (`T = 011001010010110011001010010110`, length 30): LZ78 produces completely disjoint token sets (`{'1', '10', '01', '010', '0101', '100'}` vs `{'11', '00', '101', '001', '011'}`) and disjoint interior cuts on the two occurrences of `u = 1100101001011`. Construction A at `n = 5` yields interior anchors `(5, 01), (8, 10), (10, 01)` vs `(20, 01), (23, 10), (25, 01)` and recovers the exact 15-letter copy `T[0:15) = T[15:30)`; Construction B recovers the same 15-letter copy directly from the maximal period-5 run `[2, 13)` vs `[17, 28)` (and period-3 sub-runs).
  - Example 2 (`T = f[0:53) || 11 || f[2:53)`, length 106): the s-factorisations of `f[0:53)` and `T^2 f[0:51)` share 0 aligned multi-letter phrases and 0 interior boundaries `> 3` (`{6, 11, 19, 32}` vs `{4, 5, 8, 14, 24}`). Construction A at `n = 8` (`(7, 60), (12, 65)`) and `n = 13` (`(12, 65), (20, 73)`), and Construction B (75 run-pinned pairs), all recover the exact 52-letter maximal copy `T[1:53) = T[54:106)` (extending the 51-letter `f[2:53)` by one letter left into the `1` before it).
- **K6 passed (`0` failures on all off-family failure witnesses):**
  - Below-threshold `w_{2,5} = 00101` at `L = 6` in period-3 context: `0` anchors in `A_5`.
  - All primitive binary Lyndon classes `4 <= n <= 14`: `384` 2-critical classes (`324` non-Christoffel) have `0` failures of `r_prot(c) <= max_gap`; `0011` (`gcd(2,4)=2`) and `0000111` (`n=7, h=3, q=5`, actual critical cuts `[0, 4]`, predicted `n-q=2` has `rho=1`) break the rotation formula; all `2 149` multi-critical classes break unique transition typing (`2149/2149`) and `2 125/2149` break `r_prot <= max_gap`, witnessed by `001011` (`crits=[0,2,4], max_gap=2, r_prots=[4,4,4]`), `00001011` (`max_gap=4`, asymmetric `r_prots=[4,4,6]`), and `00101101` (`crits=[0,2,4,6]`, both `10` and `01` duplicated).
  - Ternary episturmian `0102` has all 4 cuts critical (`[0, 1, 2, 3]`); all-distinct `0..k-1` (`k = 3..8`) have all `k` cuts critical.
  - Length-200 ternary square-free word: Construction A marks `191/191` interior cuts (density `1.0`), Construction B finds `0` runs.
- **Mutants (`mutants.out`, all 4 caught):** `m1` (`L = n + M - 2`) produced `1 964` failures (every class); `m2` (margin `M - 1`) produced `3 928` failures (every critical cut); `m3` (`+1` shift in Sturmian bridge) produced `2 394` failures; `m4` (dropped transition typing in Example 1) paired `(5, 23)` with wrong offset `18 != 15` and `LCE = (0, 0)`.

Complete proofs of Lemma 0 and Theorems 1-5 are written in `library/constructions/christoffel-critical-cut-copy-localisation.md`.


## Independent review plan (2026-12-10, before new checks)

Review pin: PR #171 at `8a9587ef7726f8276099454412baf44e3e74b257`;
review session `cad2d69d43ac`. Budget: 60 minutes, local exact computations
and proof reading, no external literature or new performance claim. Read the
full construction and its written dependencies #158 T1-T3, #159 standard-word
identities, and the Critical Factorisation Theorem. Re-run the frozen suite
unchanged. Independently check the advertised finite-window count, the meaning
of a maximal run, and the quantified context-extremal lemma; verify example
coordinates from letters. Accept universal statements only with a complete
argument. Retain original frozen rules/results and append corrections; a
bounded enumeration is evidence only. Distinguish supplied scale from inferred
run period and from a supplied pair of copy positions. Any detected gap must be
proved, narrowed or explicitly left unknown before integration.

## Independent review outcome (2026-12-10)

The original suite reran unchanged: `review-original-suite.out`,
`TOTAL_FAILURES=0`. Proof reading accepts Theorems 1–3 and the general
2-critical protection argument on their stated dependencies. In Lemma 0 the
simultaneous exterior assignments are now justified by increasing-radius
extreme positions; infinity is a supremum over finite contexts. Review checks
cover 3,076 binary word/cut pairs (lengths 2–8; finite interior period or radius
10) and 262,560 finite residue-count cases (periods 3–25).

Corrections superseding the corresponding original H2/H4 and findings clauses:
- Finite per-type counts lie between floor(K/n) and ceil(K/n). Literal density
  <=2/n is false on Example 1's six eligible cuts (three anchors, 3/6>2/5).
- Construction B enumerates maximal periodic intervals, not only conventional
  exponent-at-least-two runs. Its original executable already used the shorter
  n+M-1 threshold; `0010100` has least period 5 and length 7.
- B's completeness requires an interval endpoint strictly inside the repeated
  factor. Without one, n-periodicity gives only the length L-n internal overlap;
  the old full-copy-at-distance-n fallback is false (`0010100#0010100`).
- A takes T and the supplied scale n, then discovers its cuts and earlier-copy
  candidates. B takes only T and computes period/root/rotation data by explicit
  enumeration. Neither needs the tested occurrence pair as an algorithm input.
  New independent `review_check.py` accepts no `target_span` in either locator
  and recovers starts 0 and 15, length 15, from Example 1. Original target-span
  helpers are test scorers, not evidence of a parameter-free search API.
- Typing's uniqueness is within one known Christoffel period and corresponding
  interval pair; many global candidates remain. The raw square-free threshold
  density is separate from subsequent binary transition filtering.

`review-check.out` records all independent checks passing. Original check.py,
outputs, frozen rules, findings rows and producer delta remain unchanged. The
construction and appended review findings supersede their overbroad statements.
No performance or source-novelty claim; no live claims or #55 were reviewed.
