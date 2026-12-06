+++
id = "construction.zimin-reduction"
kind = "construction"
notation = "E: set of variables; a pattern is a word p over E; alph(p) its variables; delta_F(p): p with every occurrence of a letter of F deleted; AG(p): adjacency graph; L_x, R_x the two copies of x"
standing = "source-stated (definitions, Theorem 3.2.1, Lemma 3.2.2); independently-proved (the free-set characterisation, isolation lemma and subset-closure below); computational-evidence (implementation agrees with the source's worked examples; agrees with brute-force avoidance search on a finite family)"
statement = "The adjacency graph AG(p) is bipartite on two copies of alph(p), with an edge between x^L and y^R exactly when xy is a factor of p. A nonempty F in alph(p) is free when no path of AG(p) joins x^L to y^R for any x, y in F (x = y allowed). Deleting a free set is one reduction step; p is reducible when some sequence of steps ends at the empty pattern. Theorem 3.2.1 (source-stated): a pattern is avoidable if and only if it is irreducible. Deciding it is the Zimin algorithm: a search over all sequences of free-set deletions."
hypotheses = ["patterns are words over a countable set of variables; morphisms are non-erasing", "avoidable: some infinite word over some finite alphabet has no factor h(p) for a non-erasing morphism h"]
sources = [
  "acow; acow-ms; manuscript p. 102; ch. 3, sec. 3.2.1; adjacency graph, free set, reduction, Theorem 3.2.1",
  "acow; acow-ms; manuscript p. 103; ch. 3, sec. 3.2.1 and 3.2.2; worked examples and Lemma 3.2.2",
  "acow; acow-ms; manuscript p. 101; ch. 3, sec. 3.1.3; Proposition 3.1.2 (pattern x y x) and p. 102, Propositions 3.1.3, 3.1.4 (Zimin words)",
]
dependencies = ["library/laws/reducible-pattern-length-bound.md"]
evidence = ["research/equations-and-constraints/zimin-avoidability/LOG.md", "research/equations-and-constraints/zimin-avoidability/zimin.py"]
+++

# The Zimin reduction of a pattern

Printed-edition locators are unknown. Manuscript pages are the manuscript's running-head numbers.

## The construction (source-stated)

A *pattern* is a finite word over variables. A word w *encounters* p when h(p) is a factor of w for some non-erasing morphism h from variables to nonempty words; w *avoids* p otherwise. The pattern is *unavoidable* when every sufficiently long word over each finite alphabet encounters it, *avoidable* otherwise.

AG(p) has vertices x^L and x^R for each variable x of p, and an edge x^L – y^R whenever the two-letter word xy is a factor of p. A nonempty set F of variables is *free* when AG(p) has no path from x^L to y^R with x, y in F. Write c_L(x), c_R(x) for the components of x^L and x^R. The reduction step p → delta_F(p) deletes all occurrences of the letters of F. p is *reducible* if repeated steps reach the empty pattern; the empty pattern is reducible. The source proves, with reducible ⇒ unavoidable in Lemma 3.2.2 and the converse through a construction of infinite words (Lemma 3.2.8, Corollary 3.2.9):

**Theorem 3.2.1 (source-stated, manuscript p. 102).** A pattern is avoidable if and only if it is irreducible.

Reduction is not confluent: for p = αβαγβα (source example, manuscript p. 103) deleting {α} gives βγβ, which reduces to γ and then ε; deleting {β} gives ααγα, which is irreducible. The algorithm therefore searches every sequence of free-set deletions. The source notes the search is not efficient.

## Local characterisation of free sets (independently proved)

Let n be the number of variables. The variable x is *eligible* when c_L(x) ≠ c_R(x). Then F is free exactly when

1. every x in F is eligible, and
2. c_L(x) ≠ c_R(y) for all x ≠ y in F.

*Proof.* The definition with x = y gives (1); with x ≠ y gives (2). Components are computed by union–find on the 2n vertices in time linear in |p|. ∎

**Subset closure.** Any nonempty subset of a free set is free (the defining condition only quantifies over pairs from F). The free sets therefore form a simplicial complex on the eligible variables, without the empty face; only maximal faces need be listed for enumeration of the possible steps, but reducibility is not monotone in F (see the example above and the next paragraph).

**Isolation lemma.** If F is free for p then no two letters of F are adjacent in p, including a letter followed by itself: if xy is a factor with x, y in F then x^L – y^R is an edge, a path from x^L to y^R. Hence each gap of delta_F(p) (positions before, between and after its letters) receives at most one occurrence of an F-letter. This is the fact the length bound in `library/laws/reducible-pattern-length-bound.md` uses.

## Singleton deletions: enough up to 4 variables, not enough at 5

The source states on manuscript p. 103 that sometimes a free set of more than one variable must be deleted, for p = αβαγα′βαδαβα′γα′βα′ (length 15, five variables). In the implementation (a = α, b = β, c = γ, d = α′, e = δ; word abacdbaeabdcdbd) all five singleton deletions give irreducible patterns, whereas deleting {α, α′} gives a reducible pattern. The computation lists every free set and the verdict for each.

**Exact result (computational-evidence over an exactly enumerated set; see the enumeration in `library/laws/reducible-pattern-length-bound.md`).** Every reducible pattern with at most 4 variables is reducible by singleton deletions alone (0 exceptions among the 1, 1, 2, 14, 438 reducible patterns with 0 to 4 variables). With 5 variables 814 of the 55572 reducible patterns are not; the shortest have length 10, twelve of them, for example abacbdebec, whose free sets are {a}, {b}, {e}, {a, e} and only {a, e} leads to a reducible pattern (deleting it gives bcbdbc). So the source's example is not minimal in length, and 5 variables is the least number for which pair deletions are needed. The enumeration is exact only for the reducibility notion defined here; it relies on no avoidance search.

## Zimin words (source-stated)

With variables α_0, α_1, …, Z_0 = ε and Z_{n+1} = Z_n α_n Z_n; Z_n has length 2^n − 1 and is unavoidable (Proposition 3.1.4, manuscript p. 102). Z_n is reducible: delete {α_0}, which is free because α_0 and the others alternate, leaving a copy of Z_{n−1} on shifted variables. For the pattern αβα the tight bound is that every word of length at least 2k + 1 over k letters encounters it and the word a_1a_1a_2a_2…a_ka_k of length 2k avoids it (Proposition 3.1.2, manuscript p. 101).

## Evidence

Computational evidence is recorded in the investigation: the exhaustive search over words of length up to 2k reproduces Proposition 3.1.2's bound for k ≤ 4; the free-set definition reproduces both worked examples on manuscript p. 103; the cross-check of "reducible" against brute-force avoidance (all binary patterns of length at most 7; all patterns with at most 3 variables and length at most 5; part of the 3-variable length-6 patterns) is in `research/equations-and-constraints/zimin-avoidability/` (LOG.md results, findings.tsv, runs/). It agrees with the source's Theorem 3.3.3 count of binary patterns by avoidability index (7 unavoidable including the empty pattern, 22 of index 3). One frozen test rule fired on a reducible pattern at 4 letters and is explained in the log as an ill-posed rule, not a counterexample. A finite search does not prove avoidability; "unavoidable on k letters" is proved by exhaustion where the search terminated.

## Not established here

Lemma 3.2.8 (irreducible ⇒ avoidable) is source-stated; this record does not re-prove it. The complexity of deciding reducibility is not stated by the source beyond "not very efficient"; no bound is claimed here.
