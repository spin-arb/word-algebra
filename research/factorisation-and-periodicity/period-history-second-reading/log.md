# Second reading: period-history observation bases

## Frozen entry, 2026-12-06T15:40Z

Question: do the proofs in `library/constructions/period-history-observation-bases.md`
hold under their stated hypotheses, and which standings may be raised, repaired or
delimited? This is an independent second reading; the reviewer did not author the
record or its code.

Reviewed pins (master `88edcfa1d20f6848250c9e857fb626fcf32c0472`):

| file | sha256 |
|---|---|
| `library/constructions/period-history-observation-bases.md` | `3b2d58dffe6d5ed79c01c4e6fb8955d3b74ffa588ce54ca8468f5d108dec195a` |
| `research/factorisation-and-periodicity/period-history-observation-bases/check.py` | `b839555b50fc5ba030191ce4c80bd88133f862843a0a349d236a279835a0df4e` |
| `research/factorisation-and-periodicity/period-history-observation-bases/observations.py` | `9c3ec8b96ee8453e862376c015e6798f1ff37af7e2683ad8b4b87243fdcba2fc` |

Hypotheses under review (as stated by the record): finite binary words of known length;
identification up to letter exchange (normalised by w_1 = 0); observations are complete
positive period sets P_i at selected prefix lengths.

Assertions to be read, numbered for this review:

- A1 diagonal rule i−1 ∈ P_i ⇔ w_i = w_1 (i ≥ 2); information optimality of n−1 bits.
- A2 fibre bound 2^e, attained with no nontrivial observation.
- A3 decoder soundness/completeness, survival update, O(n² 2^e) work, O(n²) DFS space.
- A4 three-condition single-flip criterion (both directions).
- A5 one-erasure recoverability criterion and the two-candidate alternative.
- A6 present-period sufficient certificate; A7 bound p > max(k−1, i−k) and border form.
- A8 deletion procedure: basis, inclusion-minimality, private rival certificates.
- A9 example `010011`: bases {5,6}, {2,4,6}, the five stated rivals, and the two deletion orders.
- A10 transversal characterisation via D(w,v); nonemptiness of D.
- A11 universal indispensability of every length 2..n (two-run pairs, unborderedness proof).
- A12 constant word fixed by its final period set.
- A13 promise family T_n: threshold semantics, unique minimal certificates, adaptive
  ⌈log₂ n⌉ upper and lower bounds.

Decision rules (frozen before running anything):

1. A proof is *accepted* only if each step follows from the stated hypotheses and
   previously accepted steps, with every boundary case (n = 0, 1, 2; k = 2, k = n;
   i = k; neighbours out of range; r = 1, r = n) either covered by the argument or
   explicitly excluded by a hypothesis. A gap that a short argument repairs is recorded
   as a repair with that argument; a false step is an objection with a counterexample.
2. Finite checks are recorded as computational evidence only; they never substitute
   for an accepted proof. A finite check that disagrees with a statement is an
   objection regardless of the proof.
3. The independent checker must not import or copy the original `observations.py` or
   `check.py`; period sets are computed by the definition (all j with x_j = x_{j+p}).
4. Ranges (finite budget): exhaustive fibres over every normalised word and every
   S ⊆ {2..n} for n ≤ 10; single-flip criterion for every (w, k, i, p) for n ≤ 12;
   one-erasure criterion for every (w, k) for n ≤ 14; exhaustive minimal-transversal
   enumeration (all inclusion-minimal bases) for n ≤ 9 against the deletion procedure;
   promise family by exhaustive decision-tree depth for n ≤ 40 and the balanced
   search for n ≤ 1024. Rerun the frozen original `check.py` unchanged.
5. Standing outcome: if every assertion's proof is accepted, the record's universal
   statements may be marked checked by this second reader for the reviewed pin;
   any repaired or wording-delimited statement is recorded with its repair. Any new
   consequence found by the reviewer is labelled independently-proved by the reviewer
   (not checked), with its own evidence.

Budget: at most three hours of work, one review log, one independent checker and its
output, and edits confined to the record's standing/notes plus a delta.

## Review verdicts (recorded after reading; frozen rules above unchanged)

Author of the reviewed record: `codex` (claim `factorisation-and-periodicity--period-history-observation-bases`).
Second reader: `claude`, this investigation. Proof reading was done line by line before
the independent checker was run; the checker never disagreed with the reading.

| item | verdict | notes |
|---|---|---|
| A1 | accepted | Shift i−1 has the single comparison edge 1 — i. Optimality: 2^{n−1} normalised words need n−1 bits (n ≥ 1). |
| A2 | accepted | Letters at S∖{1} are pinned by A1; w_1 = 0. With S ⊆ {1}, P_1 = {1} is uninformative, so the whole 2^{n−1} class is one fibre. "One erasure ⇒ ≤ 2" means one erased length in {2..n}. |
| A3 | accepted | Survival update: p < i is a period of the length-i prefix iff p ≤ i−1 is a period of the length-(i−1) prefix (i−1 itself included) and w_{i−p} = w_i. Soundness/completeness by induction on depth; leaves are distinct letter paths. Work: depth i has ≤ 2^{e} nodes, each O(i), total O(n² 2^e). DFS stores Σ_i |P_i| = O(n²). Bound is an upper bound; no tightness is claimed and none is needed. |
| A4 | accepted | All four cases (failing non-incident edge; no incident edge; two neighbours of different letters; all neighbours agree) are covered, giving both directions. k = 1 and i = k are included (only one neighbour). |
| A5 | accepted | Only candidates are w and flip_k(w) (k ≥ 2 keeps normalisation). For observed i < k prefixes coincide; for i > k, P_i changes iff some p < i meets A4; p = i is always present. When k = n no later prefix exists, so the last observation is never recoverable from the others (see R1). |
| A6 | accepted | A present p satisfies conditions 2 and 3; touching k is condition 1. |
| A7 | accepted | Present in both ⇒ (by A6) k has no shift-p neighbour ⇒ k−p < 1 and k+p > i. Border form i−p < min(k, i−k+1) is the same inequality. The converse (present in w and p > max(k−1, i−k) ⇒ present in both) also holds and was checked. |
| A8 | accepted | Invariant: current set is a basis. A retained i's rival agrees on the then-current set minus i, a superset of the final set minus i; it must disagree at i since the final set is a basis. Inclusion-minimality follows because each proper subset lies inside some final∖{i}. |
| A9 | accepted, delimited | {5,6} and {2,4,6} are inclusion-minimal bases of 010011 and all five stated rivals are valid; increasing order gives {5,6}, decreasing gives {2,4,6}. **Precision:** these are not all the minimal bases. Exhaustive enumeration gives exactly three: {2,4,6}, {3,4,6}, {5,6}. The record's sentence is true as written ("has … bases"), but should not be read as a complete list. |
| A10 | accepted | v ≠ w normalised differ at some j ≥ 2, and the diagonal bit at j differs. Basis ⇔ transversal; minimal bases ⇔ minimal transversals; universal schedules use all pairs. |
| A11 | accepted | Unborderedness of 0^a1^b (a, b ≥ 1): a proper suffix of length ℓ > a has max(0, ℓ−b) < a zeros. For k = 2, u = 01^{n−1}; for k = n, v = 0^n — both covered. |
| A12 | accepted | Period 1 at length n forces a constant word; normalisation gives 0^n. |
| A13 | accepted, wording nit | Threshold semantics follow from A11's unborderedness. Certificates: excluding r−1 needs query r, excluding r+1 needs query r+1, and those suffice; edge cases r = 1, r = n, n = 1 as stated. Adaptive: balanced halving gives ⌈log₂ n⌉ and the binary decision-tree bound is tight. **Nit:** T_n contains the one-run word 0^n (r = n), so "two-run" means "at most two runs". |

No objection or counterexample. Hidden assumptions surfaced: (i) the promise
certificates in A13 are relative to the promised family, not observation bases in the
unrestricted sense of A8 (for r = 1 < n the promised certificate {2} omits n, while
every unrestricted basis contains n by R1); (ii) the decoder treats an observation at
length 1 like any other (it rejects P_1 ≠ {1}). Neither changes a statement.

Dependence on outside results: none beyond the elementary survival update, which the
record cites from `binary-period-transitions` and which this review re-proved (A3).

## Reviewer consequence R1 (independently-proved by this reviewer; not second-read)

**Proposition.** Let n ≥ 2 and w normalised. An observation k ∈ {2..n} lies in every
observation basis of w (equivalently, in the intersection of all inclusion-minimal
bases) if and only if flipping w_k changes no P_i with i ≠ k, i.e. no i > k and
1 ≤ p < i satisfy the three conditions of A4. In particular n lies in every basis.

*Proof.* If D(w,v) = {k} for some v, every transversal contains k. Conversely, if no
D(w,v) equals {k}, each D(w,v) — nonempty by A10 — has an element other than k, so
{2..n}∖{k} is a basis, and some inclusion-minimal basis inside it omits k. Now, by A1,
D(w,v) contains every position (≥ 2) at which v and w differ. Hence D(w,v) = {k}
forces v = flip_k(w). For that v the prefixes agree below k, so D(w, flip_k w) ⊆
{k..n} and contains k; it equals {k} exactly when no later P_i changes, which A4
characterises. For k = n there is no later prefix. ∎

Consequences: every basis has at least |core(w)| members; the core is computed in
polynomial time (naively O(n⁴) comparisons) without searching; w has a unique
inclusion-minimal basis iff its core is itself a basis. Example: core(010011) = {6}.

Evidence: `independent_check.py` asserts core = ⋂ minimal bases and n ∈ core for every
normalised word, n ≤ 9. Exploratory tally (`core_tally.txt`, not frozen, n ≤ 12):
unique minimal basis for every word when n ≤ 4, then 14/16, 20/32, …, 533/2048 at
n = 12; core size n−1 occurs for two normalised words at n = 3, 4 and for exactly one at each 5 ≤ n ≤ 12.

## Validation

- Frozen original `check.py` rerun unchanged at the reviewed pin: PASS (same counts as
  its log: 8,455 fibres; 512 certificates; 9,217 flips; 8,255 adaptive searches).
- `independent_check.py` (no code shared with the original): PASS; output in
  `independent_check.txt`. Ranges exactly as frozen in decision rule 4.

## Standing outcome

Under decision rule 5: A1–A8 and A10–A13 accepted; A9 accepted with the completeness
delimitation; A13 with the wording nit. The record's universal statements are marked
**checked by a second reader** at the reviewed pin, with the two clarifications folded
into the record. R1 is added to the record as independently-proved by this reviewer,
explicitly not second-read. The open adaptive-complexity question remains unknown.
