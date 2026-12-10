# Investigation log: sturmian-shift-copy-synchronisation

**Claim / Investigation ID:** `word-structures--sturmian-shift-copy-synchronisation`
**Session:** `395836b23894`
**Base commit:** `2fc2a18f827b4d18e74e5f7db1d83067457ebe52`
**Draws on:**
- `library/laws/sturmian-copy-factorisations.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52` (Theorems 1–3, 8, 10; Lemmas A, B, P, P', C, D, E, F; Conjecture 6)
- `library/derivations/2026-12-08-explore--synthesis-98ca0d.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52` (Christoffel two critical cuts T1, T2, C4, O5)
- `library/laws/copy-and-factor-complexity.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52` (s-factorisation, forced phrases, T1–T5)
- `library/laws/fine-wilf.md@2fc2a18f827b4d18e74e5f7db1d83067457ebe52`

## Bounded question

1. Does #159's Fibonacci shift copy-boundary synchronisation (Theorem 8 of `law.sturmian-copy-factorisations`) generalise to **every** characteristic Sturmian word $c = c(d_1, d_2, \dots)$ ($d_n \ge 1$) and every shift $T^k c$ ($k \ge 0$), settling Conjecture 6 for all shifts of all slopes?
2. Can the exact Sturmian copy-boundary chain $i_n = p_n + p_{n-1} - 2$ and interior maximal-run breaks constructively locate a long earlier copy $T[y, y+L) = T[x, x+L)$ when the two occurrences sit under **different phrase or grammar boundaries**? What minimal run-boundary data is needed, and how does this complement #158's periodic Christoffel critical-cut regime?
3. Exhibit a small explicit example where the construction finds a long earlier copy that matching whole grammar tokens (both s-phrases and a straight-line grammar / Re-Pair parse) misses.
4. Determine exact failure modes off Sturmian shifts: (a) boundary-bleeding runs, (b) large partial quotient purely-periodic factors (where run breaks vanish and #158's critical cuts take over), (c) non-shift Sturmian intercepts, (d) standard episturmian (Tribonacci) shifts, (e) overlap-free (Thue-Morse) shifts, and (f) ternary square-free words.

## Effort budget and accuracy obligations

- Pure mathematical proofs for every theorem claimed as `independently-proved`, using only definitions and already-proved lemmas in the pinned records (no unpinned literature dependencies).
- Independent executable verification in Python (fast suffix-automaton s-factoriser cross-checked against quadratic brute force, plus exact maximal-run enumerator and Re-Pair grammar parser).
- Budget: bounded finite checks completing in < 30 s total CPU time; no speculative sweeps.

## Frozen decision rules (frozen BEFORE running checks)

Every check K1–K6 below tests a theorem proved by hand before running code. Pass criterion: **0 failures** on every clause in the stated domain. Any failure is recorded verbatim as a defect or refutation (never silently edited away).

- **K1 (General Lemma P'):** For every directive prefix $(d_1, \dots, d_5) \in \{1, 2, 3, 4\}^5$ (with tail of 1s) and every $n \ge 1$ with $i_{n+1} \le 500$, for EVERY $N \in (i_n, i_{n+1}]$, the exact least period of $c[0, N)$ equals $p_n$.
- **K2 (General Lemma P):** For every directive prefix $(d_1, \dots, d_5) \in \{1, 2, 3, 4\}^5$ (with tail of 1s) and every $n \ge 1$ with $p_{n+1} + p_n \le 2000$, the occurrences of $c[0, p_n - 1)$ at positions $q \in (0, p_{n+1})$ are **exactly** $\{r p_n : 1 \le r \le d_{n+1}\}$.
- **K3 (Extended Window Lemma D' + General Sturmian Shift Synchronisation):**
  Let $m_0(k)$ be the least $m \ge 3$ with $p_{m-2} \ge k + 2$, and set
  $$M_{\text{bound}}(k) = \begin{cases} m_0(k) & \text{if } d_{m_0+1} \ge 2, \\ m_0(k) + 1 & \text{if } d_{m_0+1} = 1. \end{cases}$$
  For a diverse battery of 25 directive sequences (including $(1,1,\dots)$, $(2,1,1,\dots)$, $(1,2,1,2,\dots)$, $(2,2,\dots)$, $(3,1,4,1,5,\dots)$, $(1,1,3,1,1,3,\dots)$, $(4,2,1,3,\dots)$, $(5,1,1,\dots)$, etc.) and all $0 \le k \le 500$:
  1. The suffix-automaton s-factoriser agrees identically with quadratic brute force on a validation subset ($k \le 25$, prefix length 400).
  2. There exists a least $m' \ge 2$ with $p_{m'} \ge k + 2$ such that some s-phrase of $T^k c$ starts in $\widetilde{W}_{m'} = [k + p_{m'}, \; p_{m'+1} - 2]$, and it satisfies $m' \le M_{\text{bound}}(k)$.
  3. That phrase ends **exactly** at $i_{m'+1}$.
  4. Every subsequent s-phrase of $T^k c$ inside the computed prefix is **identically** $\Phi_n = c[i_n, i_{n+1})$ ($n \ge m' + 1$), and is forced in $T^k c$ iff $d_{n+1} \ge 2$.
  5. Every subsequent non-overlapping s-factorisation refinement of $\Phi_n$ ($n \ge m' + 1$) matches $c$'s exact doubling decomposition $p_n, 2p_n, 4p_n, \dots$ truncated at $i_{n+1}$.
- **K4 (Interior Run-Break Invariance & Sturmian Run-Break Copy Locator):**
  For any text $T$ and any pair of occurrences $T[y, y+L) = T[x, x+L) = u$ ($y < x$):
  1. Every maximal run $R_u = [a, b)$ of $u$ with $a \ge 1$ has its left endpoint preserved at $y + a$ and $x + a$ as the left endpoint of a maximal run of the same least period $p$ in $T$; symmetrically, every $b \le L - 1$ has its right endpoint preserved at $y + b$ and $x + b$.
  2. The maximal-run-break anchor-and-extend locator (matching same-period run breaks in $T$ and extending left/right by direct letter comparison) recovers the exact maximal common interval $[y - \ell_L, y + L + \ell_R) = [x - \ell_L, x + L + \ell_R)$ whenever $u$ contains at least one non-spanning maximal run ($a \ge 1$ or $b \le L - 1$).
  3. Verified on 500 random shifted-copy pairs embedded in arbitrary separator/prefix contexts over Sturmian factors across multiple slopes, plus mutant checks (mutating $M_{\text{bound}}$ down by 1 or dropping the interior condition $a \ge 1 \lor b \le L - 1$ must be caught).
- **K5 (Small Explicit Grammar-Token Counterexample):**
  Construct a small explicit binary word $T$ (length $< 80$) built from a Sturmian word and a shifted copy, parse it with both (i) s-factorisation and (ii) a greedy Re-Pair straight-line grammar, and verify directly that:
  - Whole s-phrase matching and whole grammar-token matching miss the long earlier copy (either 0 matching whole tokens or max aligned whole-token span strictly smaller than the copy length),
  - Both the run-break anchor locator (and, above $i_{M^*}$, the synchronised $i_n$-boundary locator) recover the exact full copy with 0 error.
- **K6 (Off-Family Failure Modes — Exploratory + Exact Witnesses):**
  Test and measure empirically (labeled exploratory until proved):
  - E1: Non-shift Sturmian intercepts ($a \cdot f$, $b \cdot f$, and $a \cdot c$, $b \cdot c$ for non-Fibonacci $c$): do they synchronise onto $c$'s $i_n$-chain, or offset by $\pm 1$?
  - E2: Standard episturmian (Tribonacci) shifts $T^k \tau$ ($0 \le k \le 50$): do s-phrase boundaries of $T^k \tau$ synchronise with $\tau$?
  - E3: Thue-Morse shifts $T^k \mathbf{t}$ ($0 \le k \le 50$): do s-phrase boundaries synchronise, and how do runs behave (all runs have exponent $= 2$, zero forced phrases)?
  - E4: Ternary square-free word (Leech / Thue morphism): verify 0 maximal runs exist on prefix of length 5000, so run-break anchoring returns empty on arbitrarily long misaligned copies.
  - E5: Purely periodic Sturmian/Christoffel factor $u$ sitting strictly inside a high-quotient run ($d_{n+1} \ge 3$): verify that no period-$p_n$ run break is interior to $u$ (boundary-bleeding failure of run-break anchoring), while the factor is a Christoffel-conjugate periodic word handled by #158's two critical cuts.

## Frozen Run 1 results (`check.py` -> `check.out`, 2026-12-09)

- **K1 (General Lemma P'):** 1,024 directives, 370,652 prefixes checked, **0 failures** (0.21 s).
- **K2 (General Lemma P):** 8,133 cases checked, **0 failures** (0.04 s).
- **K3 (SAM vs brute-force cross-check):** 260 cases (overlapping + non-overlapping), **0 failures**.
- **K3 (General Sturmian Shift Synchronisation — overlapping):** 12,525 shifts (25 directives $\times$ 501 shifts $0 \le k \le 500$), **0 failures** (`sync_failures = 0`). Bound $M_{\text{bound}}$ is attained tightly on 6,864 shifts, including 33 tight hits at $m^* = m_0$ when $d_{m_0+1} \ge 2$.
- **K3 (Non-overlapping clause — REFUTED AS FROZEN, 269 failures):** `no_failures = 269`. Diagnosis (`diag.py` -> `diag.out`): the frozen K3 clause falsely assumed that the non-overlapping s-factorisation of $T^k c$ shares the overlapping synchronisation boundary $i_{m^*+1}$. On eventually-1 directives with $d_1 \ge 3$ and $1 \le k \le d_1 - 2$ (e.g. $d = (3, 1, 1, \dots), k = 1$), the non-overlapping parse lands at $i_3 - k$ instead of $i_3$ and then propagates as $[i_m - k, i_{m+1} - k)$ **forever** (Theorem 4 below), never hitting $i_m$! On directives with $d_n \ge 2$ occurring later (e.g. $(1, 2, 1, 2, \dots)$), non-overlapping synchronises only after a forced level $d_{n+1} \ge 2$ absorbs the defect, which can occur strictly after $i_{m^*+1}$. Kept as an honest refutation of the frozen non-overlapping sub-clause of K3.
- **K4 (Interior Run-Break Invariance & Locator):** 500 cases (all 500 non-spanning), **0 invariance failures**, **0 locator failures**; boundary-bleeding mutant counterexample $T = \texttt{bababbababa}$ ($u = \texttt{abab}$ at $y = 1, x = 6$) caught (`True`).
- **K5 (Small explicit example):** Fibonacci word ($|T| = 56$, $y = 3, x = 34, L = 22$): **0 shared interior s-phrase boundaries**, **0 aligned Re-Pair top-level tokens** (max aligned interior nonterminal length 8 vs copy length 22), while run-break locator ($p \ge 2$) recovers exact `(3, 34, 22)`.
- **K6 (Exploratory E1–E5):**
  - **E1 (Major discovery — refutation of Conjecture 6 of `law.sturmian-copy-factorisations`!):** While $a \cdot f$ and $b \cdot f$ synchronise onto $f$'s $B$-chain, both $ab \cdot f$ and $ba \cdot f$ (which are Sturmian words of slope $1/\varphi^2$!) jump two levels per phrase (`[B(2r+1), B(2r+3))` and `[B(2r), B(2r+2))`), producing **infinitely many forced s-phrases** on slope $1/\varphi^2$!
  - **E2 (Tribonacci shifts):** 50/50 shifts $T^k \tau$ ($1 \le k \le 50$, prefix 6,000) synchronise onto $\tau$'s overlapping s-factorisation tail (`..., 1103, 2030, 3735, 6871`).
  - **E3 (Thue-Morse shifts):** 0/50 shifts $T^k \mathbf{t}$ synchronise with $\mathbf{t}$ (and in `diag.out`, length 20,000, 0/32 synchronise with $\mathbf{t}$ while 32/32 synchronise with $T^1 \mathbf{t}$); max run exponent $= 2.0$, 0 forced phrases.
  - **E4 (Ternary square-free word):** 0 maximal runs on prefix of length 2,000; 0 copies found on length-50 shifted copy.
  - **E5 (High-quotient periodic regime):** $d = (1, 1, 1, 5, 1, \dots)$, $u = c[2..27)$ (length $25 = 5 p_3$): 0 interior period-5 run breaks (the run spans all of $u$).

## Frozen decision rules for Run 2 (`check2.py`, frozen BEFORE running)

- **K7 (Theorem 3 — Refutation of Conjecture 6 on $ab \cdot f$ and $ba \cdot f$):**
  On prefix length 50,000 of $f$:
  1. $w_+ = ab \cdot f$ has exact overlapping s-phrases `(-2,-1), (-1,0), (0,3)` followed by `[B(2r+1), B(2r+3))` (all forced) for every $r \ge 2$ with $B(2r+3) < 50000$.
  2. $w_- = ba \cdot f$ has exact overlapping s-phrases `(-2,-1), (-1,0), (0,1), (1,6)` followed by `[B(2r), B(2r+2))` (all forced) for every $r \ge 3$ with $B(2r+2) < 50000$.
  3. $\mathcal{L}_n(w_\pm) = \mathcal{L}_n(f)$ and $|\mathcal{L}_n(w_\pm)| = n + 1$ for all $1 \le n \le 40$ on prefixes of length 5,000.
  4. $z_s^{\text{no}}(w_\pm) - z_s(w_\pm)$ matches the exact number of forced phrases verified directly.
- **K8 (Theorem 4 — Permanent non-overlapping phase-shift defect + complete accounting of K3's 269 failures):**
  1. For every $d_1 \in \{3, 4, 5, 6, 7\}$ with $d_n = 1$ ($n \ge 2$) and every $1 \le k \le d_1 - 2$, on prefix length 20,000, the non-overlapping s-factorisation of $T^k c$ hits $i_3 - k$ and then equals $[i_m - k, i_{m+1} - k)$ for EVERY complete level $m \ge 3$ (0 failures).
  2. Re-check all 25 directives $\times$ $0 \le k \le 40$ (same 1,025 pairs as K3's non-overlapping loop): verify that every non-overlapping parse EITHER locks permanently onto $[i_m - r, i_{m+1} - r)$ with constant $r \ge 1$ on an eventually-1 directive, OR synchronises onto $c$'s exact non-overlapping s-factorisation at or after $i_{m^*+1}$ (with 0 unaccounted exceptions).
- **K9 (Small explicit non-Fibonacci Sturmian example):**
  Find and verify a small binary word $T$ ($|T| \le 65$) built from a non-Fibonacci Sturmian word $c$ (e.g. $d = (1, 2, 1, 2, \dots)$ or $(2, 1, 2, 1, \dots)$) containing a shifted copy of length $L \ge 18$ such that:
  1. Interior s-phrase boundaries of $c$ and $u$ are completely disjoint (0 shared interior boundaries);
  2. Greedy Re-Pair produces 0 aligned top-level tokens between the two occurrences;
  3. Run-break anchoring ($p \ge 2$) recovers the exact maximal copy `(y, x, L)`.

## Frozen Run 2 results (`check2.py` -> `check2.out`, 2026-12-09)

- **K7 (Theorem 3, Conjecture 6 refutation on $ab \cdot f$ and $ba \cdot f$):** **0 failures** up to prefix length 50,000 (`ab+f`: 12 overlapping phrases, 10 forced, last end 28,655, non-overlapping gap 9; `ba+f`: 13 overlapping phrases, 10 forced, last end 46,366, non-overlapping gap 9; $\mathcal{L}_n(w_\pm) = \mathcal{L}_n(f)$ and $|\mathcal{L}_n| = n + 1$ for all $1 \le n \le 40$).
- **K8 (Refinements found by frozen check):**
  - P1 had 6 failures because $r$ does not equal $k$ for all $1 \le k \le d_1 - 2$ (it equals $k$ for $k = 1$ on every $d_1 \ge 3$, while e.g. $d_1 = 4, k = 2$ lands at $r = 0$, and $d_1 = 5, k = 3$ lands at $r = 1$).
  - P2 had 2 unaccounted cases (`dir = [1, 3, 1, 3]`, $k = 1, 2$), which revealed the **Mersenne Persistence & Reset Law (Theorem 4)**: persistence of a non-overlapping phase defect $r \ge 1$ holds not only for $d_{n+1} = 1$, but for **every Mersenne partial quotient $d_{n+1} = 2^t - 1$** ($1, 3, 7, 15, \dots$), where the doubling decomposition $p_n, 2p_n, \dots, 2^{t-1} p_n$ is untruncated! Any non-Mersenne partial quotient $d_{n+1} \notin \{2^t - 1\}$ forces truncation at the period break $i_{n+1}$ and resets $r \to 0$ permanently. On `dir = [1, 3, 1, 3]` (constant tail $d_n = 3 = 2^2 - 1$), $k = 1, 2$ stay permanently shifted at $i_n - 2$ and $i_n + p_n - 2$!
- **K9 (Small non-Fibonacci Sturmian examples):** **2/2 found, 0 failures**:
  - $d = (2, 1, 2, 1, \dots)$: $|T| = 44$, $y = 5, x = 26, L = 18$, 0 shared interior s-phrase boundaries, 0 aligned Re-Pair top-level tokens (max aligned interior nonterminal length 7), run-break anchors ($p \ge 2$) recover exact `(5, 26, 18)`.
  - $d = (1, 2, 1, 2, \dots)$: $|T| = 47$, $y = 6, x = 29, L = 18$, 0 shared interior s-phrase boundaries, 0 aligned Re-Pair top-level tokens (max aligned interior nonterminal length 7), run-break anchors ($p \ge 2$) recover exact `(6, 29, 18)`.

## Frozen decision rules for Run 3 (`check3.py`, frozen BEFORE running)

- **K10 (Theorem 4 — Mersenne Persistence & Reset Law, exact verification):**
  1. For every $d_1 \in \{3, 4, 5, 6, 7, 8, 9, 10\}$ with $d_n = 1$ ($n \ge 2$), on $T^1 c$ ($k = 1$, prefix 20,000), the non-overlapping s-factorisation hits $i_3 - 1$ and equals $[i_m - 1, i_{m+1} - 1)$ for every complete level $m \ge 3$ (**0 failures**).
  2. For Mersenne-tail directives $[1, 3, 1, 3]$ ($d_n = 3$ for $n \ge 4$, $k = 1, 2$) and $[3, 7, 1, 7]$ ($d_n = 7$ for $n \ge 4$, $k = 1$), verify exact permanent shifted doubling pieces $[i_m - r + (2^j - 1) p_m, \; i_m - r + (2^{j+1} - 1) p_m)$ for $0 \le j < t$ with constant $r \ge 1$ (**0 failures**).
  3. For non-Mersenne reset witnesses $[3, 1, 1, 2, 1]$ and $[3, 1, 1, 4, 1]$ ($k = 1$): verify that $r = 1$ persists through the $d = 1$ level(s), resets to $r = 0$ at the exact period break $i_m$ of the first non-Mersenne level ($d_4 = 2$ or $4$), and matches $c$'s non-overlapping s-factorisation identically thereafter (**0 failures**).
  4. Re-check all 25 directives $\times$ $0 \le k \le 40$ (1,025 pairs): every pair EITHER synchronises onto $c$'s exact non-overlapping s-factorisation OR (ONLY when the directive tail is Mersenne $d_n \in \{2^t - 1\}$) locks permanently onto shifted doubling pieces with constant $r \ge 1$ (**0 unaccounted cases, 0 non-Mersenne shifts**).

## Frozen Run 3 results (`check3.py` -> `check3.out`, 2026-12-09)

- **K10.1:** 8/8 passed ($d_1 = 3..10$, $d_n = 1$ for $n \ge 2$, $k = 1$: exact permanent $[i_m - 1, i_{m+1} - 1)$ for all $m \ge 3$).
- **K10.2:** `[1, 3, 1, 3]` ($d_n = 3 = 2^2 - 1$ tail) passed at both $k = 1$ and $k = 2$ (5 Mersenne levels with permanent $r = 2$). `[3, 7, 1, 7]` ($k = 1$) failed the guessed $r = 1$ only because $d_2 = 7$ already synchronised $k = 1$ to $r = 0$ at $i_2 = 31$ before level 3 (kept honestly in `check3.out`). Post-run witness `[3, 1, 1, 7]` ($k = 1$, where $d_2 = d_3 = 1$ establishes $r = 1$ at $i_3 - 1 = 11$ before $d_4 = 7$ starts): verified exact shifted 3-piece doubling $[11, 20, 38, 74]$, $[74, 142, 278, 550]$, $[550, 1035, 2005, 3945]$ landing on $i_m - 1$ ($74, 550, 3945$) across three $d = 7$ levels.
- **K10.3:** Both reset witnesses `[3, 1, 1, 2, 1]` and `[3, 1, 1, 4, 1]` ($k = 1$) passed: $r = 1$ at $i_3 - 1 = 11$, exact reset to $r = 0$ at $i_4$ ($30$ and $48$), identical tail thereafter.
- **K10.4:** Complete accounting of all 1,025 pairs (25 directives $\times$ $0 \le k \le 40$, prefix 50,000): `synced = 952`, `mersenne_shifted = 73`, `non_mersenne_shifted = 0`, `unaccounted = 0`.

## Independent review contract (2026-12-10, before new checks)

Review pin: PR #170 at `64ef09cb0173ca01037bb72652c1cb7b0afaaa9f`;
review session `f99a7713d0dd`, independent of original session `395836b23894`.
The scope is a second reading of Theorems 1–5, their declared dependencies at
`2fc2a18f827b4d18e74e5f7db1d83067457ebe52`, and the copy-finding interface.
Budget: at most 60 minutes of review work and 120 seconds of additional finite
checks; preserve every original check and verdict. Accept universal claims only
with a complete argument; finite checks corroborate and may refute them.

New checks: independently enumerate runs and copy pairs in all binary texts of
length at most 9, verifying Theorem 5's interior-endpoint invariance and recovery;
recompute the three printed worked-example anchors by direct comparisons;
inspect the claimed off-origin maximum period-run length against a generated
Fibonacci prefix; rerun the submitted K1–K10 scripts within the remaining CPU
budget if their execution setup is reproducible. Any failure is reported with
its exact scope and a concrete witness, and a corrected statement must have a
separate justification. Distinguish algorithms using T and an enumerated run
table from structural theorems given an already known shift, cut, or period.

## Independent review results (2026-12-10)

**Proof verdict:** Theorems 1–5 agree after full second reading. For 1a,
the period-d reduction is on exactly N-g letters and both Fine–Wilf length
bounds hold; primitivity applies to divisor periods. Theorem 1b reduces the
short return to the two consecutive least-prefix-period ranges. For Theorem 2,
the half-open phrase containing i_m cannot end there; the cap/window cases
therefore exclude Y <= p_m-2, and the remaining j cases establish the stated
level bound. Lemmas D' and E require only the pinned prefix period and distinct
conjugates. For Theorem 3, the increasing occurrences of pair_m followed by an
arbitrarily long Fibonacci prefix prove language equality; translating a
hypothetical longer phrase into a forbidden earlier Phi occurrence proves
exactness. Length exceeding the start coordinate proves forcedness. For
Theorem 4, the least possible congruent source s_0 gives the exact doubling
bound; the non-Mersenne residual ends at the pinned periodicity break. Clarified
that the arithmetic room beyond that break does not assert equal letters there.
For Theorem 5, the interior mismatch prevents one-sided extension, and any
smaller period of the enlarged run would restrict to the original run; pairing
the two surviving breaks therefore includes the correct offset.

**Material correction:** The original section 5 duality claimed that
L > i_(n+1) rules out all period-p_n spanning runs when d_(n+1) is 1 or 2.
This is false away from the origin. The Fibonacci maximal run f[5:14] is
`abaabaaba`, least period 3, length 9, whereas p_2=3 and i_3=6. Replaced the
claim with the actual interior-run-break condition; Lemma A is only a prefix
statement. Critical cuts supply a residue class, not a unique exact offset.

**Input/output contract:** Theorem 5 consumes T with exact letter access and
its complete maximal-run table (computable from T). It enumerates candidate
same-side, same-least-period break pairs and verifies by extension. No target
source y, target x, shift k, or period is supplied; all eligible copies are
included, without a uniqueness or efficiency claim. Theorems 1–4 instead assume
the characteristic directive and (for shifted parses) known k; Theorem 4 also
assumes the boundary and r. The worked 44-letter example pairs left breaks 7
and 28 of least period 4, extends left 2/right 16, and outputs (5,26,18).

**Independent checks:** `review_check.py` imports no producer code. All binary
texts through length 9 give 23,524 equal-factor pairs, 792 interior-break
witnesses, 678 eligible copies, and no failures. It reproduces all three printed
anchors and exact maximal copies. The first new run preserved in
`review_check.run1.out` correctly found [5,14), but its final assertion used a
mistyped expected endpoint 13 and failed; only that expected endpoint was
corrected before the successful run. The final script additionally reproduces
the already-recorded corrected K10 witness [3,1,1,7,7,...], k=1, by direct
non-overlapping factorisation: cuts (11,20,38,74), (74,142,278,550), and
(550,1035,2005,3945), all exact.

**Original-suite reproduction:** `review_check_producer.out`,
`review_check2_producer.out`, and `review_check3_producer.out` reproduce the
historical summaries K1=0, K2=0, K3=269, K4=0; K7=0, K8=8, K9=0; K10=1.
K3/K8 rejected universal non-overlap synchronisation and K10's original guessed
boundary was absent. These historical failures remain; no all-green-suite
claim replaces them. Overlapping synchronisation, the revised conditional
Mersenne theorem, and run-break recovery are independently justified above.
No new literature or changes to frozen producer verdicts were required.
