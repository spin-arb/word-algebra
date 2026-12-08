# sturmian-bispecial-thresholds: investigation log (append-only)

Claim: `explore--sturmian-bispecial-thresholds` (entry `explore`; draws on idea claim
`sturmian-bispecial-thresholds` and `library/derivations/2026-12-08-explore--synthesis-561b16.md`,
both at master 466adcfe). Mechanism `sturmian:bispecial-threshold-laws`.

## Frozen before any computation (2026-12-08, session start)

Conventions. Sturmian word: one-sided, aperiodic, complexity n + 1. Characteristic word
c_alpha from standard words s_{-1} = b, s_0 = a, s_k = s_{k-1}^{d_k} s_{k-2} (as
r3_sturmian.py of synthesis-561b16). Central square, rho_2(x, j), internal/external:
exactly the window criterion and `central()` of
research/factorisation-and-periodicity/acow8-infinite-words-local-periods/lp.py
(position j: left part x_0..x_j; internal iff j - h + 1 >= 0). Bispecial lengths B(x):
lengths of factors both left and right special; 0 in B. R(n): recurrence function
(least m such that every length-m factor contains every length-n factor).

Slopes (continued-fraction tails; Fibonacci included), as in r3: 
S1 [1,1,1,...] Fibonacci; S2 [2,1,1,...]; S3 [1,2,1,2,...]; S4 [3,3,3,...];
S5 [1,1,2,3,1,4,1,1,...]; plus S6 [2,2,2,...] and S7 [5,1,5,1,...] (large partial quotients,
so intermediate bispecials are frequent). Prefix length 60 000 letters; a position or
length counts as determined only when every letter the test reads lies in the prefix and
every factor count used equals k + 1 (saturation).

Generalisations tested (each settled by proof or by a failing slope/shift; else evidence
with its range):

T1 (Prop 8.3.2, external minimal squares at F_n - 2 with rho_2 = F_n).
  G1a: on c_alpha, the minimal central square at j is (left) external iff j in B(c_alpha),
       and then rho_2(c_alpha, j) = j + 2.
  G1b: on a non-characteristic Sturmian word (shifts T^m c_alpha, m = 1..40 for each slope),
       some law in terms of bispecial factors. No candidate frozen: if G1a holds, a candidate
       for G1b is formulated from shifts m = 1..20 and accepted only if it then holds on the
       held-out shifts m = 21..40 and on all positions determined; else recorded as unknown
       or refuted.
  Positions: every determined j < 3000.

T2 (Fine-Wilf extremal length p + q - 2 for consecutive Fibonacci periods).
  G2a: in every Sturmian x, the bispecial factor of each length n in B(x) has two coprime
       periods p < q with p + q = n + 2 (and is not constant unless it is a^n or b^n, where
       p = 1); its least period is p.
  G2b: its two return words have lengths p and q.
  G2c (converse): every factor of x of length n having coprime periods p, q with
       p + q = n + 2 is bispecial in x.
  Lengths n <= 400, slopes S1-S7, shifts m = 0, 7, 33 (G2 is shift-invariant in language,
  so shifts only check the computation).

T3 (Problem 8.3.9; recurrence quotient approaching 2 + phi).
  G3a: R(n) - n + 1 equals the largest return-word length, over length-n factors u, and
       this equals the larger period q(w) of the bispecial factor w obtained by extending u
       uniquely on both sides while it is not left/right special (its bispecial closure).
  G3b: the jumps of R(n) - n occur at n = b + 2 for b in B(x); to be stated exactly
       (which b) from S1-S5 and held out on S6-S7.
  G3c: sup over n of R(n)/n on each constancy interval is attained at its left end.
  Lengths n <= 400.

Proof obligations: a law is proved only by a written argument from the factor-graph /
central-word structure cited (library/constructions/central-words.md,
library/laws/fine-wilf.md, synthesis R3); computation can refute or evidence only.
Budget: one session; at most three changed formulations per threshold.

## Run 1 (t1.py 300 -> t1_300.out; t23.py 200 -> t23_200.out)

- G1a as frozen is REFUTED: on S2-S7 the external cuts of c_alpha are a proper subset of B
  (S4: B = 0,1,2,3,7,11,15,28,41,54,...; externals 2,11,41,140). Wherever external,
  rho_2 = j + 2. On S1 (Fibonacci) every bispecial is external, which is why Prop 8.3.2
  sees all of B.
- Reformulation 1 (from S1-S5, m = 0): j external on c_alpha iff j = b_i in B with
  b_{i+2} = b_{i+1} + b_i + 2 (call this set E); equivalently b_i + 2 is a standard-word
  length |s_k|, k >= 1. Held-out S6, S7 at m = 0 agree (S6: 1,5,15,39,97,237; S7: 4,5,39,46,279).
- Shifts: externals are not at E - m in general (sporadic small ones), but every external
  rho_2 satisfies rho_2 - 2 in B (any bispecial, intermediate ones included), checked by eye
  on S4 m = 1..40; made a frozen check in final.py.
- G2a, G2b PASS (n <= 200, 7 slopes, shifts 0/7/33). G2c REFUTED on Fibonacci:
  aabaa (n = 5, periods 3, 4) is a factor, Fine-Wilf extremal and not bispecial (B has no 5).
- G3a PASS. R(n) - n jumps exactly at n = e + 2, e in E (all seven slopes, n <= 200): the same
  subset as T1. Values match R(n) = n - 1 + |s_k| + |s_{k+1}| for |s_k| <= n < |s_{k+1}|
  (Morse-Hedlund form, recalled, not located); made a frozen check in final.py.
- Proof found (written in the record): the circuit-update lemma for G_{|w|} -> G_{|w|+1} at a
  bispecial w; it gives G2b, the return/period chain (every return length of a bispecial is 1
  or |w'| + 2 for a shorter bispecial w'), the E-recursion, and rho_2 - 2 in B at external cuts.

## Frozen before final.py (reformulations, count 1 per threshold)

F1: on c_alpha, j < 600: external iff j in E, then rho_2 = j + 2. All Sturmian (shifts m <= 40,
    j < 600): external iff no internal central square at j; then rho_2 = first return of x_0..x_j
    and rho_2 - 2 in B.
F2: G2a, G2b as before; every return length of a bispecial is 1 or |w'| + 2, w' a shorter
    bispecial; G2c refuted (witness recorded).
F3: E + 2 = {|s_k| : k >= 1} up to 600; R(n) = n + e_k + e_{k+1} + 3 on e_k + 2 <= n < e_{k+1} + 2
    and R(n) = n + e_1 + 2 for n < e_1 + 2, for all n <= 250. Mutants: predicting T1 externals
    at all of B; predicting R jumps at all of B + 2.

## final.py -> final.out (frozen F1-F3)

TOTAL FAILS 0 on all seven slopes. Harness corrections before the reported run (not changes of
rule): B was first computed only to n = 602, which truncated E near the top and made large
shifted rho_2 look outside B; the fix reads bispecial lengths beyond the brute-force range as
palindromic prefix lengths of c_alpha (source-stated) after checking the two agree on n <= 602.
The two mutant checks cannot fire on Fibonacci, where E = B; they are reported n/a there and
caught on the other six slopes.

Outcome: T2 settled (L2 proved; converse refuted by aabaa); T1 proved for every Sturmian word in
the form L4 (rho_2 - 2 in B), with "external iff j in E" on c_alpha as evidence; T3 reduced to
bispecial closures (proved), the closed form via E as evidence, and the 2 + phi consequence proved
given it. Record: library/laws/sturmian-bispecial-thresholds.md. Open: prove T1 on c_alpha and
the closed form of R from L1.
