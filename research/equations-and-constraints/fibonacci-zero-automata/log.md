# Fibonacci zero automata and normalisation — investigation log

Claim: `equations-and-constraints--fibonacci-zero-automata` (mechanism `acow:ch7:fibonacci-zero-automaton-and-normalisation`).
Append-only. Session lease a99c6ea758b0, opened 2026-12-06.

## Question (frozen at claim)

For Fibonacci (Zeckendorf) numeration with signed digits {-c..c}: give the explicit state
construction of the zero automaton Z(F,c), prove an exact characterisation of its trim states
and its minimality, compute exact minimal state counts with a proved formula or bounds in c,
derive the normalisation/addition transducer with its inverse value map, decide sequentiality,
and give a counterexample showing that the minimal-polynomial hypothesis of ACW Theorem 7.3.9
cannot be dropped.

Why: numeration systems (ACW chapter 7) had no record, investigation or evidence row on master
at 82c3c3a (`frontier.py evidence numeration zeckendorf fibonacci transducer` returned 0 lines;
`grep -ri numeration research library` found only the word "enumeration"). ACW states finiteness
of Z(U,c) (Prop. 7.3.11) and rationality of normalisation (Thm 7.3.9) but gives no state sets,
sizes, minimality or sequentiality statements for any c beyond the single figure for c = 1.

## Sources and pins

- `acow` / `acow-ms` (sha256 of livre.ps.gz 24d07369…0b00e matched the registry pin on retrieval,
  2026-12-06), chapter 7 "Numeration systems" (C. Frougny), manuscript pp. 203–236. Read:
  7.1.1 (Lemma 7.1.1, Prop. 7.1.3–7.1.6), 7.2.1–7.2.3 (definitions, Thm 7.2.9, 7.2.13, 7.2.15),
  7.3.1–7.3.3 (Example 7.3.2, Lemma 7.3.3, Props 7.3.4–7.3.7, Thm 7.3.8, Thm 7.3.9,
  Props 7.3.10–7.3.11, Cor. 7.3.12, Figures 7.3 and 7.4 on manuscript p. 226).
  Figures were inspected on a local 110-dpi rendering of manuscript p. 226 (PS ordinal 236).
  Printed-page correspondence: unknown.
- No other source was used. Literature leads mentioned in records are bibliographic only and
  their content is marked unknown unless stated.

## Frozen accuracy rule and budget

1. A general statement (all c, all m) needs a written proof in the record; exhaustive finite
   checks are computational evidence only and are labelled as such.
2. Every comparison involving phi is exact (sign test in Q(sqrt5)); no floating point decides
   a membership, floor or count in a reported number.
3. The automaton built by search (`zero_automaton`) must not use the window; the window must be
   checked against it independently; minimality is checked by an independent Moore refinement.
4. Every transducer must agree with brute-force normalisation on all inputs up to the stated
   length; any disagreement is a failure of the construction, recorded, not tuned away.
5. Budget: one session (about four hours of agent time), CPU for any single run under 10 min.

Honest ordering note: the first exploratory probes (scratch, not committed) preceded writing this
rule down; they found and corrected one error of mine (the co-reachability bound was first taken as
c·phi^2 instead of c·phi^3, from mis-indexing u_n = F_{n+2}; the mismatch with the searched automaton
exposed it). The committed `fibzero.py` run (`run-full.txt`) was made under this rule.

## Attempts

### A1. State map and window (succeeded)

State of a prefix f = (U(f), U(f0)). Transition (x,y) --a--> (y+a, x+y+2a). Coordinates
xi = y - phi' x and its conjugate. Reachable states: |conj xi| < c (proved via the model-set
identity P_c = {eta in Z[phi] : |conj eta| < c phi^2}, induction on c by density of Z[phi'] in R).
Co-reachable: |xi| < c phi^3 (exact boundary analysis: the boundary points ±(2c,3c) are not
co-reachable). Trim = window W_c. Minimality via the "no two consecutive zeros" property of a
nonzero Fibonacci-recurrent difference sequence.

An attempted backward greedy proof of reachability (choose the digit by rounding the conjugate)
failed: it cycles (e.g. eta = -phi is fixed for digit 1). Kept here as a failed method; the
induction-on-c proof replaced it.

### A2. Counting (succeeded, with an open asymptotic)

Row-by-row count in x gives an exact finite formula with Beatty floors (record). Checked against
the direct exact window count for c <= 80. N(1..12) = 5, 29, 65, 121, 189, 269, 369, 481, 613,
757, 917, 1089. Observed: E(c) = N(c) - (4 phi^3/sqrt5) c^2 lies in (-8, 4) for 1 <= c <= 1200
(scratch run with 50-digit decimals; min -7.97 at some c in [100,1000], max 3.79); second
differences N(c) - 2N(c-1) + N(c-2) lie in {12, 16, 20} for 3 <= c <= 1200 (19 at c = 2 only).
O(log c) growth of E(c) is conjectured, not proved.

### A3. Normaliser, fibres and sequentiality (succeeded)

Explicit letter-to-letter product (zero-automaton state, last output digit), trimmed.
K = 1: 5 trim states, 4 after Moore minimisation over pair letters — the same number of states
as Figure 7.4 (comparison of counts only; the figure's labelled edges were not matched edge by
edge). K = 2 (addition): 20 -> 19. K = 3: 43 -> 41. Fibre counts are an N-rational series with
the transition counts as linear representation; R_1 has minimal dimension 4 (Hankel rank).
Non-sequentiality in both reading directions proved with explicit families.

### A4. Hypothesis necessity (succeeded)

U_n = 2^{n+1} - 1 is the canonical system of beta = 2 (ACW Thm 7.3.8 recurrence with
d_2(1) = 2). Characteristic polynomial (X-1)(X-2) is not the minimal polynomial X - 2 of the
Pisot number 2. Z(U,1) = 0*, but Z(U,2) has infinitely many Nerode classes (explicit family).
Whether normalisation on {0,1,2} in this system is a rational function: open (conjecture: no;
evidence only — the normal forms of 2^k carry an encoding of k in their low digits).

## Outputs

- `fibzero.py` — exact reference implementation and all checks; `run-full.txt` — its output.
- `library/laws/fibonacci-zero-automaton-states.md`
- `library/constructions/fibonacci-zero-automata/` (README, normaliser, skew-binary counterexample)
- `findings.tsv`

## Next eligible actions (not obligations)

- Prove or refute E(c) = O(log c) (Ostrowski discrepancy for floor sums with slope phi).
- Generalise the window theorem to quadratic Pisot units (e.g. 1 + sqrt2) and to the
  tribonacci system (window becomes a Rauzy-fractal-type set; exact state counts then need the
  fractal boundary, a genuinely harder question).
- Decide rationality of skew-binary normalisation on {0,1,2}.
- Second reader: re-derive Lemma 3 boundary case and the count formula row analysis.

### Scratch data quoted by records (2026-12-06)

Skew-binary normal forms of the value of 2^k (digits all 2, length k), k = 1..12:
2, 101, 1100, 11020, 111012, 1111011, 11111010, 111111002, 1111111001, 11111111000,
111111110200, 1111111110120; k = 26: 111111111111111111111102000.

### Collision with a parallel investigation, and re-scoping (2026-12-06, after first push)

At my first push, origin/master had advanced to 88edcfa (PR #32, claim
`transformations-and-realisations--numeration-zero-automata`, mechanism
`acow:ch7:linear-numeration-zero-automaton-and-normalisation`). It was claimed and merged in parallel
under a different programme and mechanism, so neither claim was refused. Its records prove the same
window theorem, minimality and asymptotic, the normaliser and the count series. I read them only after
my derivation was complete. Decision: no duplicate statements in the library. My records now cite #32
and keep only (a) the model-set identity, a different proof route; (b) the exact count formula; (c) the
figure readings, which settle #32's open item (e); (d) minimal normaliser sizes; (e) two-sided
non-sequentiality with proof; (f) the canonical skew-binary counterexample. They also record a
second-reader verdict on #32: agreement, with no corrections. #32's `verify_all.py` was rerun at
88edcfa: all checks pass, 24.8 s.

Correction to A1 above: I called the backward greedy walk "a failed method". It fails only as a way to
reach (0,0). #32 uses the same walk correctly: the eventual cycle lies in {0, ±phi} (in eta
coordinates), and every point there is accessible, so the walk proves accessibility. The A1 entry
stands as written (append-only); this note supersedes its judgement.
