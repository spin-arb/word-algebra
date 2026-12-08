```toml
id = "synthesis-2026-12-08-cross-record"
kind = "derivation"
notation = "STab(λ) the standard tableaux of shape λ ⊢ m (French convention, rows counted upwards); Rec(t) the recoils of t (i with i+1 in a strictly higher row); maj, comaj the sums of i and of m − i over a descent or recoil set; evac Schützenberger's evacuation; w# the reverse-complement of a word over {1..N}; π(w) the least period; u unbordered; x an infinite word, G_n(x) its factor graph (Rauzy graph), a factor conservative if it has one outgoing edge in G_n(x) and right special otherwise; a factor bispecial if it is both left and right special"
standing = "R1: a reduction of a recalled premise to one recalled theorem, plus exhaustive computation (m ≤ 10, all 13 231 standard tableaux); the theorem Q(w#) = evac Q(w) is recalled, not located in the pinned acow manuscript and not proved here. R2: proved here from a source-stated premise (Holub-Nowotka, via library/laws/ehrenfeucht-silberger-extremal-lengths.md), with exhaustive binary evidence to n = 16 that reproduces that record's counts independently. R3: proved here for every Sturmian word from the factor-graph structure forced by complexity n + 1; exhaustive evidence on five slopes. Observations O1-O4 are pointers to the cited records, not re-checked. No second reader."
statement = "R1: the maj/comaj equidistribution on STab(λ) used in Problem 5.5.1(4) (acow) follows from Problem 5.5.1(1) and the evacuation theorem Q(w#) = evac Q(w): evacuation is an involution of STab(λ) sending Rec(t) to m − Rec(t). R2: acow Problem 8.2.13 is a corollary of the Duval-extension bound, and holds already at length 2n − 1; at length 2n − 2 it fails exactly when n ≥ 6. R3: in a Sturmian word, the length n + c − 1 = 2n − 1 in acow Prop. 1.3.14 is attained (some factor of length 2n − 1 has only conservative length-n factors) iff n − 1 is the length of a bispecial factor; on the Fibonacci word this is n = F_k − 1, which explains the observed 1, 2, 4, 7, 12."
hypotheses = ["R1: standard tableaux; words over a totally ordered finite alphabet with row (Schensted) insertion as in acow ch. 5", "R2: finite words; n ≥ 2 for the length-2n−2 statement", "R3: x Sturmian (complexity n + 1, aperiodic, uniformly recurrent); n ≥ 1; the empty word counts as bispecial"]
sources = [
  "acow; acow-ms (sha256 24d07369…abd8e); manuscript p. 171; ch. 5, Problem 5.5.1 (1), (3), (4), as recorded in library/operators/coplactic-operations.md; the word 'evacuation' does not occur in the pinned manuscript's text layer (searched 2026-12-08 on a working pdftotext copy, not committed)",
  "acow; acow-ms; manuscript p. 271; ch. 8, Problem 8.2.13, as recorded in library/laws/acow8-left-local-period-theorem.md",
  "hn-dlt-2008: Holub-Nowotka, Theorem 2/3 (nontrivial Duval extension has |v| ≤ |u| − 2), as recorded with its pin in library/laws/ehrenfeucht-silberger-extremal-lengths.md",
  "acow; acow-ms; manuscript pp. 18-20; ch. 1, sec. 1.3.4, factor graphs and Proposition 1.3.14, as recorded in library/structures/binoids-infinite-word-monoids.md",
  "Synthesis evidence: research/explore/synthesis-561b16/ (LOG.md, r1_evac.py, r2_duval.py, r3_sturmian.py, mutants.py and their .out files)"
]
dependencies = ["library/operators/coplactic-operations.md", "library/structures/cyclage-charge.md", "library/laws/plactic-schur-littlewood-richardson.md", "library/laws/acow8-left-local-period-theorem.md", "library/laws/ehrenfeucht-silberger-extremal-lengths.md", "library/laws/cow8-critical-factorization-theorem.md", "library/structures/binoids-infinite-word-monoids.md", "library/laws/forbidden-word-automaton-minimality.md", "library/laws/infinite-word-local-period-characterisations.md", "research/explore/synthesis-561b16/LOG.md"]
```

# What tonight's records do together: three compositions and a dictionary

The 37 investigations merged on the night of 7-8 December 2026 (PRs #75-#115) were written independently, each on its own chapter. Read together, several of them answer each other's open items. This record states three such compositions with their arguments and checks, and collects the cross-volume identifications that the deltas found one at a time. Each relation names the records it composes; their own locators and standings are not repeated.

## R1. Evacuation closes the maj/comaj step of Problem 5.5.1

**Records composed.** [coplactic-operations](../operators/coplactic-operations.md) solves Problem 5.5.1(3) and finds that the printed product gives `comaj`, not `maj`. For part (4), it says the commutative image is unaffected *because* `maj` and `comaj` are equidistributed on each `STab(λ)`, and that this "rests on the recalled (not pinned, not proved here) fact that evacuation sends recoil sets D to m − D". The jeu de taquin needed to build evacuation is already in [plactic-schur-littlewood-richardson](../laws/plactic-schur-littlewood-richardson.md).

**Construction.** For `t ∈ STab(λ)` with `m` cells, repeat for `k = 1, …, m`: delete the entry in the corner cell, slide the hole outwards (each step moves the smaller of the right and upper neighbours into the hole), and write `m + 1 − k` into the cell that the hole finally leaves in a tableau of shape λ. The result is `evac(t)`.

**Reduction.** Let `w#` be the reverse-complement of a word `w` of length `m` over `{1, …, N}`, `w#_i = N + 1 − w_{m+1−i}`. Then `i ∈ Des(w)` iff `m − i ∈ Des(w#)`, immediately. Problem 5.5.1(1) gives `Des(w) = Rec(Q(w))` (checked in the cited record). If `Q(w#) = evac Q(w)` (Schützenberger's theorem, *recalled*), then

`Rec(evac Q(w)) = Rec(Q(w#)) = Des(w#) = m − Des(w) = m − Rec(Q(w))`,

and every standard tableau is `Q(w)` for some permutation `w`. So evacuation, a bijection of `STab(λ)`, carries `maj` to `comaj`, and the two are equidistributed. The recalled premise of the coplactic record is thereby reduced to the single recalled theorem `Q(w#) = evac Q(w)`.

**Checks (r1_evac.py).** For all 13 231 standard tableaux with `m ≤ 10`: `evac` preserves shape, is an involution, and sends `Rec` to `m − Rec`, and `maj` and `comaj` have the same distribution on every `STab(λ)`. For all 87 380 words over four letters of length `≤ 8`: `Q(w#) = evac Q(w)`, and `Des(w) = Rec(Q(w))` (calibration of the recoil convention). Zero failures. A mutant that labels the vacated cells `k` instead of `m + 1 − k` is caught. For `m ≤ 10` the equidistribution is therefore established by exhaustion; beyond that it rests on the recalled theorem.

**Consequence.** Problem 5.5.1(4)'s commutative identity, `Σ_{t ∈ STab(λ)} q^{maj t} = (q)_m s_λ(1, q, q², …)`, now has the same standing whether the product of part (3) is read with `maj` or with `comaj`. That is the sense in which the coplactic record's "unaffected" holds.

## R2. Problem 8.2.13 is the slack case of the Duval-extension bound

**Records composed.** [acow8-left-local-period-theorem](../laws/acow8-left-local-period-theorem.md) records Problem 8.2.13 as stated open in the manuscript and checks it (binary `n ≤ 12`). [ehrenfeucht-silberger-extremal-lengths](../laws/ehrenfeucht-silberger-extremal-lengths.md) records the Holub-Nowotka bound for Duval extensions and its attainment. Each delta asked for a cross-link to the other.

**Statement and proof.** Let `w = uv` with `u` unbordered, `|u| = n`, and every unbordered factor of `w` of length `≤ n`; this is a Duval extension. If `|v| ≥ n − 1`, then `w` has period `n`; in particular a word of length `2n` satisfying the hypotheses of Problem 8.2.13 is the square `uu`.

*Proof.* `|v| > n − 2 = |u| − 2`, so by Holub-Nowotka the extension is trivial: `π(w) ≤ n`. If `π(w) = p < n`, then `u`, a factor of length `n > p` of a word with period `p`, has period `p < |u|` and so a border of length `n − p`, contrary to `u` unbordered. So `π(w) = n`. ∎

**Sharpness.** At `|v| = n − 2` the conclusion fails exactly when nontrivial maximum Duval extensions exist, which the Ehrenfeucht-Silberger record observes for `|u| ≥ 6` and not for `|u| ≤ 5`.

**Checks (r2_duval.py).** A depth-first search from every binary unbordered `u` (up to exchanging the letters), keeping only extensions whose every unbordered factor ending at the new letter has length `≤ n`. For `n ≤ 16`, every survivor of length `2n − 1` has period exactly `n`. At length `2n − 2`, survivors with period `> n` exist iff `n ≥ 6`, and their numbers for `n = 6, …, 16` are 1, 1, 4, 6, 10, 17, 31, 42, 72, 117, 179. Those are the maximum-extension counts that the Ehrenfeucht-Silberger record computed by a different search (its duval.c), so the two computations corroborate each other. The frozen range was `n ≤ 11`; the run to 16 is additional. A mutant that admits unbordered factors of length `n + 1` is caught.

**Consequence.** The manuscript's open problem is already a consequence of a published theorem, with one unit of length to spare. Anyone citing Problem 8.2.13 can use the length-`2n − 1` form.

## R3. Where acow Prop. 1.3.14 is sharp on Sturmian words: one past a bispecial factor

**Records composed.** [binoids-infinite-word-monoids](../structures/binoids-infinite-word-monoids.md) observes that on the Fibonacci word the length `n + c` of Prop. 1.3.14 (here `c = n`) cannot be lowered to `2n − 1` for `n = 1, 2, 4, 7, 12`, "one less than Fibonacci numbers", for `n ≤ 12`. The Sturmian records of acow ch. 2 identify central (bispecial) words. The forbidden-word minimality record ([forbidden-word-automaton-minimality](../laws/forbidden-word-automaton-minimality.md), Theorem C) counts states through left-special factors.

**Statement.** Let `x` be Sturmian and `n ≥ 1`. Some factor of `x` of length `2n − 1` has all of its `n` factors of length `n` conservative iff `x` has a bispecial factor of length `n − 1`.

*Proof.* Complexity `n + 1` and `n + 2` make `G_n(x)` a graph on `n + 1` vertices and `n + 2` edges with exactly one right-special vertex `r` (out-degree 2), exactly one left-special vertex `l` (in-degree 2), and every other vertex of in- and out-degree 1. Because `x` is uniformly recurrent, its path in `G_n(x)` is strongly connected and uses every edge. Hence `G_n(x)` is two circuits through the unique path `P` from `l` to `r`, which they share; write `c'` for the number of vertices of `P` and `ℓ₁ ≤ ℓ₂` for the circuit lengths, so `ℓ₁ + ℓ₂ − c' = n + 1`. Between two consecutive visits to `r` the path of `x` runs once round one circuit and meets `ℓ − 1` conservative vertices. A factor of length `2n − 1` with only conservative length-`n` factors is a run of `n` consecutive conservative vertices, so it exists iff `ℓ₂ − 1 ≥ n`, that is iff `ℓ₁ ≤ c'`. Each circuit contains `P`, so `ℓ₁ ≥ c'`, with equality iff that circuit is `P` closed by one edge `r → l`. An edge `r → l` means `r = aq`, `l = qb` and `aqb` a factor, with `|q| = n − 1`. Then `q` is a suffix of a right-special factor and a prefix of a left-special factor, so it is bispecial. Conversely, let `q` of length `n − 1` be bispecial. The suffix of length `n − 1` of `r` is right special, and in a Sturmian word the right-special factor of each length is unique, so `r = aq` for a letter `a`; likewise `l = qb`. Since `r = aq` is right special, both `aqb` and `aqb'` are factors, and the first is the edge `r → l`. ∎

**Checks (r3_sturmian.py).** The characteristic words with continued-fraction tails [1, 1, 1, …] (Fibonacci, `n ≤ 200`), [2, 1, 1, …], [1, 2, 1, 2, …], [3, 3, 3, …] and [1, 1, 2, 3, 1, 4, 1, 1, …] (each `n ≤ 120`), on 30 000-letter prefixes. Every factor count used equals the Sturmian `k + 1`, so the prefixes are saturated and no hash collision occurred. The set of `n` admitting the factor equals the set of `(bispecial length) + 1` in all five, for example 1, 2, 4, 7, 12, 20, 33, 54, 88, 143 for Fibonacci. A mutant that predicts from bispecial length `n` instead of `n − 1` is caught.

**Consequence.** In every Sturmian word Prop. 1.3.14 is sharp for infinitely many `n` and not sharp for all others, and the sharp lengths are read off the central words of acow ch. 2. For Fibonacci the bispecial factors have lengths `F_k − 2`, the same lengths at which [infinite-word-local-period-characterisations](../laws/infinite-word-local-period-characterisations.md) places the external minimal squares, and the Fine-Wilf extremal length `p + q − 2` of cow ch. 1 for consecutive Fibonacci periods. Whether those other Fibonacci thresholds are also bispecial-length phenomena for every Sturmian word is not shown here; see the idea claim `sturmian-bispecial-thresholds`.

## Observations: a cross-volume dictionary (pointers, not re-checked)

These identifications were each found by one investigation tonight. They are collected here because every one of them is a place where two volumes use one name for two things, or two names for one thing.

| what | identification | found in |
|---|---|---|
| sequential transducer | Lothaire II's *subsequential* transducer is Lothaire III ch. 3's *sequential* transducer; II's *sequential* is narrower | frontier/deltas/2026-12-08-algebra-and-congruences--acow1-monoids-automata-series.md |
| Ziv-Lempel | Lothaire III uses the name for LZ78 (ms p. 82) and for LZ77 (ms pp. 410-411) | frontier/deltas/2026-12-08-word-structures--copy-and-factor-complexity.md |
| Cartier-Foata | Lothaire I's `ŵ` (ch. 10) is Lothaire II ch. 10's `φ = T(·, Com_CF)` on 31 686 words, so cow Thm 10.5.2 is the Cartier-Foata member of the `Com_Q` family; cow's permutation first fundamental transformation is acow ch. 11's convention applied to the inverse permutation | frontier/deltas/2026-12-08-transformations-and-realisations--cow10-rearrangements.md |
| critical factorisation | Lothaire I (1983)'s virtual period is Lothaire II's central local period, so "critical" means the same thing in both | library/laws/cow8-critical-factorization-theorem.md |
| maj and comaj | the printed product of acow Problem 5.5.1(3) gives `comaj`; part (4) matches the cocharge normalisation, not the charge normalisation of Thm 5.6.8 | library/operators/coplactic-operations.md, library/structures/cyclage-charge.md; R1 above |
| Lemma 3.3.1 table | the count for `aab` is 15, not 13, found independently by two investigations | frontier/deltas/2026-12-08-word-structures--acow3-binary-patterns.md, frontier/deltas/2026-12-08-equations-and-constraints--acow3-ternary-pattern-indices.md |

**O1. Multi-pattern formulas fail at the interaction terms in both statistical chapters.** In Lothaire III ch. 6 the competing-renewal rates need a Kronecker delta and a length shift `l_s − l_r + p` (two independent readings agree), and in ch. 7 the variance of Theorem 7.5.1(ii) needs the containment of one pattern inside another counted among the overlaps. In both chapters the single-pattern case is exact. Whether one corrected multi-pattern correlation matrix yields both repairs is not checked here; the brute-force rates in the ch. 6 investigation and the Markov transfer matrices of the ch. 7 investigation are the exact oracles a test would need.

**O2. The Fibonacci word is the common extremal witness.** Tonight it attains or refutes a threshold in at least six records: Prop. 1.3.14 (R3), the external minimal squares at `F_n − 2` (acow 8.3), Problem 8.3.9 (recurrence quotients approaching `2 + φ` from below), Fine-Wilf sharpness (cow 1), `δ = γ = 2` against `z_s = log_φ n + O(1)` (copy complexity), and Theorem C's `2n + 1` automaton states (forbidden-word minimality). R3 shows the first is governed by bispecial factors in every Sturmian word.

## What is not shown

- `Q(w#) = evac Q(w)` is not proved in the library and not located in the pinned sources.
- R3's general Sturmian statement is proved; nothing is claimed for episturmian or Arnoux-Rauzy words, where the right-special vertex is no longer unique.
- O1 and O2 are pointers only.
