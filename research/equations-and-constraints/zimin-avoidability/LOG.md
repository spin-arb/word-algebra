# Zimin reduction and avoidability (acow ch. 3, section 3.2)

Investigation `equations-and-constraints--zimin-avoidability`. Source: acow, representation `acow-ms` (sha256 24d07369…, registered in sources/representations.tsv), manuscript pp. 98–118, chapter 3, sections 3.1–3.2. Manuscript page numbers only; printed locators unknown.

## Question and frozen rule (written before any measurement)

Question. The manuscript (p. 102, Theorem 3.2.1) states: a pattern is avoidable iff it is irreducible, where reduction deletes a free set of variables, free relative to the adjacency graph AG(p). Is the construction implementable as stated, and does a brute-force avoidance search over small alphabets agree with it on a frozen pattern family?

Hypotheses. H1: for every pattern in the family, "reducible" (Zimin algorithm) agrees with the search evidence below. H2: a reducible pattern on n variables has length at most 2^n − 1, with equality for Zimin words. H3: deleting only singleton free sets is not enough in general.

Family. All patterns in normal form (variables numbered by first occurrence) with at most 4 variables and length at most 7, including the empty pattern. Pattern p is *avoided* by word w when no non-erasing morphism h from variables to nonempty words has h(p) a factor of w.

Decision rules, frozen:
- Reducible: the recursive search over free-set deletions reaches the empty pattern.
- Evidence "avoidable on k letters": a depth-first search finds an avoiding word of length 60 over k letters (a finite witness, not a proof of avoidability).
- Evidence "unavoidable on k letters": exhaustive extension search terminates with every branch dying before length 60; the maximum avoiding length is recorded. This proves k-unavoidability for that k.
- Alphabets tried: k = 2, 3, 4, 5 in order for irreducible patterns; k = 2, 3 (and 4 where within budget) for reducible ones.
- Budget: 40 min CPU in total; a search exceeding 20 s on one alphabet is recorded `unknown` for it and counted neither way.
- H1 fails on a pattern if a reducible one has a length-60 avoider (would refute Lemma 3.2.2 as implemented). An irreducible pattern with no length-60 avoider on any completed k ≤ 5 is recorded as an obstruction/unknown, not a refutation.

## Deviations and run notes (appended; the frozen rule above is unchanged)

1. Search method. The depth-first search of the frozen rule stalled (backtracking blow-up) on avoidable patterns whose avoiders are sparse, e.g. `aaba` on 3–5 letters. Evidence "avoidable on k letters" therefore uses a randomised-order depth-first search with restarts (`random_search`, node cap 30000 per restart, wall budget 3 s per alphabet for irreducible patterns and 1.5 s for reducible ones). The exhaustive complete search (`search`, no randomness, letters introduced in order, which is exact because avoidance is invariant under letter permutation) is run only when the randomised one finds nothing, and it alone certifies "unavoidable on k". Per-alphabet cap for it: 8 s.
2. Budget. The first launch (patterns up to 4 variables and length 7) was too slow for the 40-minute CPU budget (about 15 minutes of 4-core time covered all patterns up to length 5 and part of length 6). It was stopped. The partial output is kept as `runs/vars4_len6_partial.tsv`; the rows are valid, the family beyond them is `unknown`/not run. The family actually run to completion for the avoidance cross-check is: at most 3 variables and length at most 7 (`runs/v3_*.tsv`). H2 and H3 do not use the avoidance search and run on the larger range (`h2h3.txt`); the reducible-pattern enumeration is exact for up to 5 variables (`enumerate_reducible.py`).
3. A pattern of 4+ variables beyond the stated completed rows is not claimed.
