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
