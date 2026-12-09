# Investigation: Locating Misaligned Copies via Christoffel Critical Cuts

Investigation `factorisation-and-periodicity--christoffel-critical-cut-copy-locator`, mechanism `christoffel-critical-cut-copy-anchoring`, session `bab8fc186b3e`.
Base: `origin/master` at `2fc2a18f827b4d18e74e5f7db1d83067457ebe52`.
Draws on:
- `library/derivations/2026-12-08-explore--synthesis-98ca0d.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52` (#158: Christoffel periodic words have exactly two critical residues, `0` and `n - q`; every other cut carries a `q`- or `(n - q)`-square)
- `library/laws/binary-interior-tight-critical-gaps.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52` (#149: Lemma O, Lemma T, Lemma L, Theorem 3)
- `library/laws/sturmian-copy-factorisations.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52` (#159: Fibonacci shift synchronisation and exact forced-phrase end)
- `library/laws/copy-and-factor-complexity.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52` (s-factorisation, LZ, dictionary factorisation, shift lemma, periodicity charge)

## Bounded question (frozen 2026-12-09)

Can the two critical cuts of a Christoffel periodic word (#158, T1-T2, C4) locate a long earlier copy `T[i1, i1 + L) = T[i2, i2 + L) = u` when the two occurrences have different phrase or grammar token boundaries? Specifically:
1. Give exact parse-independent anchor constructions from the minimal rotation or run-boundary data actually needed (three regimes: height-extremum on one period, single-shift LCE mismatch, and ambient local-period / two-square predicates without run boundaries).
2. Prove exact sharp length and margin thresholds for every construction, and prove how they recover misaligned copies even under run-boundary drift.
3. Exhibit a small explicit text and deterministic grammar/phrase parses (LZ78 and SLP/RePair-style) where matching whole grammar tokens misses the long copy while the critical-cut locator finds it exactly.
4. Characterise exactly what still holds and what fails off the Christoffel family (non-Christoffel binary roots with `gcd(h, n) = 1`, binary roots with `gcd(h, n) > 1`, ternary standard episturmian roots, and short/low-exponent non-periodic copies).

## Hypotheses to prove and check (frozen before running code)

Notation: binary alphabet `{0, 1}`; `n >= 2`, `1 <= h <= n - 1`, `gcd(h, n) = 1`, `q = h^-1 mod n in [1, n - 1]`, `M = max(q, n - q)`, `s = min(q, n - q)`; `theta_j = j h mod n`; `W[j] = 1` iff `theta_j >= n - h`, so `w_{h,n} = W[0..n) = 0 z 1`; for any factor `v = W[phi .. phi + L)` of length `L >= n - 1`, define the height function `S_h(k) = n * |v[0..k)|_1 - h * k` for `0 <= k < n`; `C_0` = cuts with `phi + k = 0 (mod n)` (starting `0 z 1`), `C_1` = cuts with `phi + k = n - q (mod n)` (starting `1 z 0`).

- **H1 (Height-extremum anchor and exact Christoffel spread characterisation).**
  - **H1a:** For every Christoffel factor `v = W[phi .. phi + L)` with `L >= n - 1`, `theta_{phi + k} = theta_phi - S_h(k)` holds as an exact integer equality for `0 <= k < n`; `S_h` takes `n` consecutive integers; `k0 = argmax_{0 <= k < n} S_h(k)` is unique and lands on `C_0` (`phi + k0 = 0 mod n`) with `theta_phi = S_h(k0)`; `k1 = argmin_{0 <= k < n} S_h(k)` is unique and lands on `C_1` (`phi + k1 = n - q mod n`) with `S_h(k0) - S_h(k1) = n - 1` and `(k0 - k1) mod n = q`. With `L >= n`, `h = |v[0..n)|_1` is read from `v` so only `n` is needed. Sharpness: `L = n - 2` (`n >= 3`) fails because `z` occurs at phases `1` and `n - q + 1`; without `h`, `L = n - 1` fails whenever two coprime `h` share a length-`(n - 1)` factor (e.g. `n = 3`: `01`; `n = 5`: `0101`).
  - **H1b (IFF characterisation):** A binary word `r` of length `n >= 2` with `h = |r|_1 in [1, n - 1]` is conjugate to `w_{h,n}` iff `max_{0 <= k < n} S_h(k) - min_{0 <= k < n} S_h(k) = n - 1` (which automatically forces `gcd(h, n) = 1`).
- **H2 (Single-shift mismatch / O(1)-LCE anchor and IFF characterisation).**
  - **H2a:** On `v = W[phi .. phi + L)` with `s = min(q, n - q)`: if `L >= n - 1 + s`, then `d = LCE(v, v[s..]) <= n - 2` is guaranteed to hit a mismatch `v[d] != v[d + s]`, and reading `(v[d], v[d + s])` uniquely locates a cut in `C_0` (when `s = n - q`) or `C_1` (when `s = q`) via: for `n - q`, `(1, 0) -> d + 1 in C_0`, `(0, 1) -> d in C_0`; for `q`, `(0, 1) -> d + 1 in C_1`, `(1, 0) -> d in C_1`. Sharpness: for every `(h, n)` (`n >= 2`), at `L = n - 2 + s` there is a phase (`phi = 1` if `s = n - q`, `phi = n - q + 1` if `s = q`) with zero mismatches.
  - **H2b (IFF characterisation):** A primitive binary word `r` of length `n >= 2` has a shift `s in [1, n - 1]` whose mismatch set `D_s = {j mod n : W[j] != W[j + s]}` consists of exactly two adjacent residues `{j0, j0 + 1} mod n` iff `r` is conjugate to a Christoffel word `w_{h,n}` and `s in {q, n - q}`.
- **H3 (Ambient local-period and two-square parse-free anchoring).**
  Let `T[a, b) = W[phi .. phi + l)` be embedded inside an arbitrary word `T` over any alphabet containing `{0, 1}`.
  - **H3a:** For every cut `x in [a + n - 1, b - (n - 1)]`, `rho(T, x) >= n` iff `x in C_0 union C_1`, with `T[x] = 0 iff x in C_0` and `T[x] = 1 iff x in C_1`. For `x in [a + n, b - n]`, `rho(T, x) = n` iff `x in C_0 union C_1`. Guaranteed labelled critical cut in `[a + n - 1, b - (n - 1)]` iff `l >= 2n + M - 3` (sharp: at `l = 2n + M - 4`, some phase has none).
  - **H3b:** Define `P_{q, n-q}(T, x)` to hold iff cut `x` is the centre of neither an internal `q`-square nor an internal `(n - q)`-square in `T`. For every `x in [a + M, b - M]`, `P_{q, n-q}(T, x)` iff `x in C_0 union C_1`, with `T[x] = 0 iff x in C_0`. Guaranteed labelled critical cut in `[a + M, b - M]` iff `l >= 3M - 1` (sharp: at `l = 3M - 2`, some phase has none).
  - **H3c (Margin tightness):** One step closer to the boundary (`margin = n - 2` for `rho >= n`, `margin = M - 1` for `P_{q, n-q}`) admits adversarial ambient letters causing false positives or false negatives.
- **H4 (Copy-locator across misaligned phrase boundaries and run-boundary drift).**
  - **H4a:** Given two occurrences `T[i1, i1 + L) = T[i2, i2 + L) = u` containing a Christoffel factor of length `l >= 2n + M - 3` (resp. `3M - 1`), any labelled anchor hit of H3a (resp. H3b) gives `x2 - x1 = i2 - i1`, and bidirectional LCE recovers all of `u` regardless of the parse.
  - **H4b:** Given two maximal runs `R1 = T[a1, b1)`, `R2 = T[a2, b2)` of the same Christoffel conjugacy class `[w_{h,n}]` with `|R1|, |R2| >= n`, storing `(a, b, c0(R))` recovers the exact longest prefix of `R2` occurring in `R1` via `s1 = a1 + ((c0(R1) + (a2 - c0(R2)) - a1) mod n)` in O(1) arithmetic, even when both run boundaries drift relative to the copy.
- **H5 (Small explicit example missed by whole grammar tokens).**
  Construct a small explicit binary word `T` with deterministic parses (an explicit SLP/grammar parse AND an LZ78 parse) where two occurrences of a copy `u` (length >= 16) have zero aligned whole grammar tokens (and disjoint non-trivial token sets in the SLP), so whole-token matching misses `u`, whereas H1, H2, H3a, H3b and H4b all locate the exact offset `i2 - i1` and recover `u`.
- **H6 (Failure modes off the Christoffel family).**
  - **H6a (Coprime binary extension + `gcd(h, n) > 1` breakdown):** For every binary word `r` of length `n >= 2` with `gcd(|r|_1, n) = 1`, `argmax S_h` and `argmin S_h` are unique and ALWAYS critical cuts of `r^Z`. Off Christoffel with `gcd(h, n) = 1`, spread exceeds `n - 1` (smallest: `00011` at `n = 5`). When `gcd(h, n) > 1`, `S_h` can have tied extrema (smallest: `001011` and `001101` at `n = 6`; both max and min tied at `n = 8`).
  - **H6b:** Off Christoffel, primitive binary roots can have `|D_s| >= 4` for EVERY shift `s in [1, n - 1]` (smallest: `001011` at `n = 6`; smallest coprime: `0001011` at `n = 7`), defeating H2 completely.
  - **H6c:** Off Christoffel, binary roots can have >= 3 critical cuts causing letter-label collision (`001011` has 4; coprime `0001011` has 3, with two `1`-cuts), and even 2-critical-cut non-Christoffel roots (`0011` at `n = 4`, coprime `00011` at `n = 5`) break `P_{q, n-q}` with false positives.
  - **H6d:** Ternary standard episturmian root `0102` has all 4 cuts critical (complete collapse of local-period anchoring); square-free / Thue-Morse prefixes (max exponent 2) have zero runs attaining the ambient threshold `2n + M - 3` (for `n >= 3`) or `3M - 1` (for `M >= 2`).

## Frozen verification rules (frozen before writing or running check.py)

- Oracles are computed directly from the definitions in `check.py` (no reuse of code from #158 or #149).
- **K1 (H1a, H1b):** Check H1a (exact `theta` identity, unique max/min at `0` and `n - q`, spread `n - 1`, `q` recovery, and `L = n - 2` ambiguity witness `z`) on ALL coprime `(h, n)` for `2 <= n <= 120` and ALL `n` phases `phi` (and `L = n - 1` unknown-`h` ambiguity for `n = 3, 5`). Check H1b (spread `= n - 1` iff Christoffel conjugate) exhaustively over ALL non-unary binary words of lengths `2 <= n <= 16` (`131 040` words). Pass criterion: 0 failures.
- **K2 (H2a, H2b):** Check H2a (LCE mismatch locator at `L = n - 1 + s` and exact zero-mismatch sharpness witness at `L = n - 2 + s`) for ALL coprime `(h, n)`, `2 <= n <= 120`, ALL phases `phi`. Check H2b (adjacent two-mismatch shift iff Christoffel conjugate and `s in {q, n - q}`) exhaustively over ALL primitive binary necklaces of lengths `2 <= n <= 16`. Pass criterion: 0 failures.
- **K3 (H3a, H3b, H3c):** Check H3a (`rho(T, x) >= n` on `[a + n - 1, b - (n - 1)]`, `rho(T, x) = n` on `[a + n, b - n]`, guaranteed hit at `2n + M - 3`, sharpness miss at `2n + M - 4`) and H3b (`P_{q, n-q}` on `[a + M, b - M]`, guaranteed hit at `3M - 1`, sharpness miss at `3M - 2`) on ALL coprime `(h, n)` with `2 <= n <= 40`, ALL phases `phi`, with ALL 16 combinations of 2-letter left/right adversarial ambient flankings (and random longer flankings up to length `n` on both sides). Check H3c explicit margin-violation witnesses (false positive at `M - 1` on `w_{2,5}` and false negative at `n - 2` on `w_{1,5}`). Pass criterion: 0 failures.
- **K4 (H4a, H4b):** Test H4a (parse-free copy recovery across misaligned parses with ambient flankings) and H4b (O(1) phase-aligned run copy recovery under arbitrary two-sided run-boundary drift against brute-force longest prefix of `R2` in `R1`) across ALL coprime `(h, n)`, `2 <= n <= 30`, and 2000 drift configurations. Pass criterion: 0 failures.
- **K5 (H5):** Verify the small explicit text `T`, its deterministic SLP/grammar tokenisation and LZ78 tokenisation (0 aligned whole tokens on the two occurrences of `u`, disjoint non-unary SLP tokens), and exact copy recovery by H1, H2, H3a, H3b, H4b. Pass criterion: exact match, 0 failures.
- **K6 (H6a-d):**
  - Check H6a exhaustively on ALL primitive binary necklaces of lengths `2 <= n <= 16`: every coprime necklace has unique `argmax S_h` and `argmin S_h`, BOTH critical cuts of `r^Z`; tabulate minimal non-Christoffel coprime spread (`00011`), minimal tied-extremum `gcd > 1` (`001011`, `001101`, and both-tied at `n = 8`).
  - Check H6b exhaustively on `2 <= n <= 16`: find minimal primitive necklaces with `|D_s| >= 4` for all `s` (overall and coprime).
  - Check H6c exhaustively on `2 <= n <= 16`: confirm minimal >=3-critical-cut necklaces (`001011`, coprime `0001011`) and confirm `P_{q, n-q}` false positives on `00011` and all 2-critical-cut non-Christoffel coprime necklaces `n <= 16`.
  - Check H6d: compute exact local periods on `0102^Z`, and verify that Thue-Morse prefix of length `4096` has zero factors of period `n >= 2` attaining length `2n + M - 3` (for `n >= 3`) or `3M - 1` (for `M >= 2`).
- **Mutants (must fail cleanly):**
  - `m1`: shift `k1` by `+1` in K1 (`n - q + 1`).
  - `m2`: reduce H2a length by 1 (`L = n - 2 + s`) and demand a mismatch at every phase.
  - `m3`: reduce H3b margin by 1 (`M - 1`) under adversarial flankings.
- **Effort budget:** ~60 minutes, single pass with proof + independent exhaustive checks, no external web search required.
- **Standing discipline:** Every proved theorem is proved completely in `library/constructions/christoffel-critical-cut-copy-locator.md` (standing: `independently-proved` with `no second reader`, plus `computational-evidence` from `check.out`). Any failed frozen rule is kept and reported honestly.

## Results (appended after frozen runs, 2026-12-09)

Frozen run 1 (`check.out`, archived unchanged as `check.run1.out`) executed K1, K2, K3, K4a and K4b before asserting on K4b; `check2.py` / `check2.out` archived the complete outputs of K5, K6, mutants m1-m3, and post-frozen K7; `diag.py` / `diag.out` diagnosed K4b, K6d and the spread spectrum.

- **K1 passed (0 failures):**
  - H1a: `351 176` `(h, n, phi)` instances (`2 <= n <= 120`, all coprime `h`, all `n` phases): exact integer identity `theta_{phi+k} = theta_phi - S_h(k)`, unique max at `0 mod n` (`theta_phi = S_h(k0)`), unique min at `n - q mod n`, spread `n - 1`, `q = (k0 - k1) mod n`, `h` recovery at length `n`, `L = n - 2` ambiguity witness `z` (`n >= 3`), and unknown-`h` length-`(n - 1)` ambiguity (`01` at `n = 3`, `0101` at `n = 5`). 0 failures.
  - H1b: `131 038` non-unary binary words (`2 <= n <= 16`, `862` Christoffel conjugates): `max S_h - min S_h == n - 1` iff Christoffel conjugate. 0 failures. (`diag.out` also confirms for `2 <= n <= 14` that every primitive word has spread `>= n - 1`, with `0` primitive words `< n - 1` and `0` non-primitive words `== n - 1`.)
- **K2 passed (0 failures):**
  - H2a: `351 176` `(h, n, phi)` instances (`2 <= n <= 120`): LCE mismatch locator at `L = n - 1 + s` (`s = min(q, n - q)`) hits `d <= n - 2` and outputs the exact critical cut; sharpness witness at `L = n - 2 + s` has 0 mismatches in every class. 0 failures.
  - H2b: `8 798` primitive binary necklaces (`2 <= n <= 16`): adjacent two-mismatch shift iff Christoffel conjugate and `s in {q, n - q}`. 0 failures.
- **K3 passed (0 failures):**
  - H3a: `489` Christoffel classes (`2 <= n <= 40`), `634 020` interior cuts tested across adversarial flankings: `rho(T, x) >= n` on `[a + n - 1, b - (n - 1)]` and `rho(T, x) = n` on `[a + n, b - n]` match `C_0 union C_1` with exact letter disambiguation (`0` vs `1`), guaranteed hit at `2n + M - 3`, sharp miss at `2n + M - 4`. 0 failures.
  - H3b: `634 020` interior cuts for `P_{q, n-q}` on `[a + M, b - M]`: exact match, guaranteed hit at `3M - 1`, sharp miss at `3M - 2`. 0 failures.
  - H3c: explicit margin-violation witnesses pass (false positive for `P_{3,2}` on `w_{2,5}` at exact distance `M - 1 = 2` and at distance `1`; false negative for `rho >= 5` on `w_{1,5}` at exact distance `n - 2 = 3`). 0 failures.
- **K4a passed (0 failures); K4b caught a genuine missing hypothesis in H4b (109 / 2216 failures, kept and repaired):**
  - K4a: `831` end-to-end parse-free copy recoveries (non-periodic `u = X v Y` with arbitrary flankings) recovered by both `rho >= n` and `P_{q, n-q}` with 0 failures.
  - K4b: `109 / 2216` random drift configurations failed the unqualified claim that `s1 = a1 + ((c0(R1) + (a2 - c0(R2)) - a1) mod n)` always gives the longest prefix of `R2` occurring in `R1`.
  - Diagnosis (`diag.py`, `diag.out`): ALL `109` failures occur exclusively when `b1 - s1 <= n - 2` and `bf_best <= n - 2`: an earlier off-phase position in `[a1, s1)` matches a short common factor of length `<= n - 2` (such as a prefix of `z`), which is longer than the short tail `b1 - s1` left at the phase-matched position `s1`. With the exact hypothesis that the longest prefix has length `>= n - 1` (in particular whenever `b1 - s1 >= n - 1`, or unconditionally whenever `|R1| >= 2n - 2`), failures drop from `109` to `0 / 2216` (proved by the uniqueness of length-`(n - 1)` cyclic factors of primitive words). The unqualified frozen H4b is recorded as refined, not silently overwritten.
- **K5 passed (0 failures):**
  - `T = 100001010010100101111010001010010100101101` (length 42), `u = 00010100101001011` (length 17) at `i1 = 2` and `i2 = 23` (offset 21).
  - Explicit SLP parse has `slp_shared_strings = {}` and `slp_aligned_bounds = {}`; deterministic LZ78 parse has `lz_aligned_whole = []` and `lz_shared_strings = {}`.
  - All four locators recover `(2, 19) <-> (23, 40)` exactly: H1 (`c0 = (3, 24)`, `c1 = (5, 26)`), H2 (`s = 2`, `(3, 24)`), H3a (`[(8,'0'),(10,'1'),(13,'0')]` <-> `[(29,'0'),(31,'1'),(34,'0')]`), H3b (`[(8,'0'),(10,'1'),(13,'0'),(15,'1')]` <-> `[(29,'0'),(31,'1'),(34,'0'),(36,'1')]`).
- **K6 passed on H6a-c and corrected three details in our frozen H6b/H6c/H6d text (kept honestly):**
  - H6a: all `4 505 / 4 505` coprime primitive binary necklaces (`2 <= n <= 16`) have unique `argmax S_h` and `argmin S_h` and BOTH are critical cuts (`0` preceded by `1`, `1` preceded by `0`); minimal non-Christoffel coprime spread is `(5, '00011', spread=6)`; minimal tied-extremum `gcd > 1` is `(6, '001011', max=[0], min=[2,4])`; minimal both-tied is `(8, '00101101', max=[0,6], min=[2,4])`.
  - H6b correction: `001011` (`n = 6`) DOES have a 2-mismatch shift (`s = 3`, non-adjacent `{1, 4}`), so the true minimal primitive binary necklace with `|D_s| >= 4` for all `s` is `(7, '0001011')` (also coprime), not `001011`.
  - H6c correction: `001011` has `3` critical cuts `[0, 2, 4]` (not 4); coprime `0001011` has `3` critical cuts `[0, 3, 5]`. All `270 / 270` two-critical-cut non-Christoffel coprime necklaces (`n <= 16`) fail `P_{q, n-q}`.
  - H6d correction (Thue-Morse): `tm_max_exp_gt_2 = 0` on length 4096 (overlap-free), YET `P_{q, p-q}` still hits at `p = 3` (`1024` runs of length 5-6, threshold `3M-1 = 5`) and `p = 5` (`340` runs of length 8, threshold `3M-1 = 8`, exponent `1.6 < 2`!), and `rho >= p` still hits at `p = 3` (`1024` runs, threshold `2p + M - 3 = 5`). Zero `rho >= p` hits occur for `p >= 4` (and provably zero for every `M >= 4`, hence every `p >= 7`, on ANY overlap-free word), and zero `P_{q, p-q}` hits occur for `p >= 6` on Thue-Morse (and provably zero for every skewed Christoffel word with `3M - 1 > 2p` on any overlap-free word, and zero for ALL Christoffel words on any word of critical exponent `< 3/2`).
- **K7 (post-frozen, added after proof emerged, `check2.py` / `check2.out`):**
  - Verified the **Two-Square-Free IFF Theorem** on all `4 505` coprime primitive binary necklaces (`2 <= n <= 16`): exact gap formula `|A_q cap A_{n-q}| = n - sum_t (max(0, g_t - q) + max(0, g_t - (n - q)))` holds with `0` failures; `79 / 79` Christoffel classes have count `2`, and `4 426 / 4 426` non-Christoffel coprime classes have count `>= 5` (proved `>= 4` in general).
- **Mutants caught cleanly (`check2.out`):** `m1` (`k1 + 1`): `351 176` failures; `m2` (`L = n - 2 + s`): `4 386` failures; `m3` (`margin = M - 1`): `8 169` failures.
