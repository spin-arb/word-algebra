# Lothaire II ch. 1, secs. 1.1-1.4: semigroups, words, binoids, automata, transducers, generating series

Investigation `algebra-and-congruences--acow1-monoids-automata-series` (session 808780d3a3d1), entered 2026-12-08 from master 99b5977. acow-1 stood at 46% with pp. 1-22 (except 3 and 11) and p. 36 unrecorded (frontier/surface.tsv). Secs. 1.5-1.6 are covered by research/word-structures/acow1-finite-infinite-words/; this pass takes the rest of the chapter.

Source: acow, representation `acow-ms` (livre.ps.gz, sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e, matching sources/representations.tsv; downloaded 2026-12-08 over plain HTTP). Manuscript page = PostScript ordinal - 10. Text via Ghostscript `pdfwrite` (ordinals 11-50) + `pdftotext -layout`; pp. 8, 15, 16, 17, 19, 21, 22, 35, 36 also read on 100 dpi renders, because the text layer drops ligatures, stars, minus signs and figure labels. Neither conversion is committed. Manuscript page numbers only; printed locators unknown. No source prose is transcribed; identifiers, formula shapes, and the printed digit strings of Example 1.2.9/1.2.10 and Problem 1.3.3 (mathematical data, needed for comparison) are the only quoted material.

## Range and question (frozen before any computation)

Range: manuscript pp. 1-22 (sec. 1.0 introduction; 1.1 Semigroups; 1.2 Words: 1.2.1 finite, 1.2.2 infinite and binoids, 1.2.3 two-sided; 1.3 Automata: 1.3.1 definitions, recognisability, minimal and syntactic structures, 1.3.2 Büchi automata, 1.3.3 transducers, 1.3.4 factor graphs; 1.4 Generating series) and the problems on secs. 1.1-1.3 (Problems 1.1.1, 1.2.1-1.2.5, 1.3.1-1.3.4; pp. 35-37). Problems printed under "Section 1.4" concern sec. 1.5 (observation of the earlier investigation) and stay with it.

Question: which constructions and results of this range are reusable beyond it, especially those about congruences and quotients (syntactic congruence, right-regular equivalences, transition semigroups, the bicyclic monoid as a quotient of a free monoid), and are the finite or computable statements correct as printed?

Completeness rule: every numbered item in the range (Proposition, Theorem, Lemma, Corollary, Example, Figure that carries a claim, and each problem) gets a row in `items.tsv` with manuscript page, standing and evidence, or an explicit `not-recorded` with a reason. Unnumbered claims in running text are recorded where they are checkable.

Accuracy rule: a statement is `verified (finite)` only for the exact finite instance(s) checked; general statements checked on a finite family are `computational-evidence` for that family, never proof. A disagreement with the printed text is recorded as a located defect only if the smallest counterexample is exhibited, re-read on the page render, and confirmed by a second computation written separately from the first (a different procedure, not a re-run). A proof gap whose conclusion survives is recorded as a gap with its repair, not as a false statement.

Families and procedures, fixed now (`check.py`, one section per item group):
- C1 bicyclic monoid: associativity and neutral element on [0,7]^2 triples; the morphism {p,q}* -> N x N against the rewriting pq -> 1 on all words of length <= 12; syntactic equivalence of the Dyck language (contexts of total length <= 8) against equality of images on words of length <= 6.
- C2 finite words: conjugacy class size (p if p | n else n), Problem 1.2.1, palindrome forms, radix index (Fig. 1.2), exhaustive over binary words of length <= 14 and ternary <= 8.
- C3 morphic words: printed prefixes of Thue-Morse and Fibonacci, the decomposition of Eq. (1.2.2) for Thue-Morse, Prop. 1.2.8 (1)-(3) on all prolongable nonerasing morphisms of {a,b} with images of length <= 3, uniqueness of the fixed point on a prefix of length 200.
- C4 quotients: the identities (vw)^{-1}X = w^{-1}(v^{-1}X) and a^{-1}(XY) = (a^{-1}X)Y u (X n eps)a^{-1}Y on 2000 random finite sets of words of length <= 4 (seeded).
- C5 recognisability: 400 random NFAs (<= 4 states, binary, seeded): subset construction (Prop. 1.3.2), residual automaton A(X) (Prop. 1.3.3), relation-semigroup recogniser (Prop. 1.3.4), Problem 1.3.1 (state map onto Q(X)), Problem 1.3.2 (transition semigroup of A(X) vs syntactic equivalence by brute-force contexts); languages compared on all words of length <= 10.
- C6 Prop. 1.3.3 proof wording: whether every residual u^{-1}X is a union of classes of a right-regular equivalence saturating X; candidate X = b*a; second computation by exhaustive search over minimal DFAs with <= 3 states.
- C7 Prop. 1.3.5: the state-elimination recursion evaluated as length-count series; equality with the language's counts (lengths <= 14) certifies unambiguity on each instance; 300 random DFAs.
- C8 Büchi automata of Fig. 1.4: acceptance of every lasso word u v^omega with |u| <= 4, 1 <= |v| <= 4 by product-graph search, against the predicates "infinitely many a" and "finitely many a".
- C9 transducers: Fig. 1.6 against R on all (a^n, w), n <= 10, w in {b,c}^{<= 10}; Example 1.3.9 prefix property; Fig. 1.7 against binary successor on all words of length <= 14.
- C10 Problem 1.3.3: f(X) in X for all words of X of length <= 10, the printed iterates, left and right subsequential transducers against f.
- C11 factor graphs: Fig. 1.9 against G_3 of a Thue-Morse prefix of length 4096; Thm. 1.3.13 on all binary u v^omega with |u| <= 5, 1 <= |v| <= 5 and on four aperiodic words (Thue-Morse, Fibonacci, period-doubling, binary Champernowne) for n <= 30; Prop. 1.3.14 and the sharpness of its length n + c on the same words; Problem 1.3.4 Euler circuits for q <= 3, q^(n+1) <= 729.
- C12 series: Prop. 1.4.1 on random finite codes; Example 1.4.2 to n = 30; Example 1.4.6 (D enumerated to length 18, binomial identity exact to n = 40, f_X(1/2)); Example 1.4.8 (prefix code, F(X) = A* to length 8, coefficients); Prop. 1.4.7 printed inequality on X = (ab)* and on random DFAs, and the corrected inequality; Problem 1.2.2 spectral radius of the avoiders of every w of length <= 5 (k = 2) and <= 3 (k = 3).
- C13 Problem 1.2.5: realisability of a Gauss word decided twice. Decider G1: genus of the ribbon graph (a normal curve has 4-valent transverse crossings; choose one of the two transverse rotations at each crossing; realisable iff some choice gives n + 2 faces). Decider G2, written separately: Rosenstiehl's interlacement criterion as stated by de Fraysseix and Ossona de Mendez (every interlacement degree even; non-interlaced pairs share an even number of interlaced symbols; the interlaced pairs sharing an even number form a cocycle of the interlacement graph). G1 and G2 compared on every double-occurrence word with n <= 6 symbols up to relabelling; the hint word then decided by both.

Budget: 3 hours wall clock for code and runs; 10 CPU-minutes per family. A family that does not finish is recorded as not run.

## Run notes (appended; the frozen rules above are unchanged)

1. C11, first run: the aperiodic-word check of Thm. 1.3.13 failed only on the binary Champernowne word at n >= 25. That is a measurement artifact: a prefix of length 15000 has at most 15000 - n + 1 factors of length n, so P computed from the prefix saturates and then falls (P = 2047, 3727, 6052, 8352 at n = 11-14 against the true 2^n). Thue-Morse, Fibonacci and period-doubling passed for all n <= 30. The Champernowne range is cut to n <= 20, where the prefix count is still strictly increasing; it is a lower bound for the true P, so the inequality P >= n + k - 1 remains a valid check. Both runs are kept in `check-output.txt` (first run excerpt below).
   First-run line: `[C11] FAIL Thm. 1.3.13: on four aperiodic words P(x,n) is strictly increasing and >= n + k - 1 for n <= 30`; diagnosis: TM [], Fib [], PD [], Champernowne-2 failing n = [25, 26, 27, 28, 29, ...].
2. C8 FAIL is the located defect of Fig. 1.4 (right automaton), not a code failure: see Results.
3. C5 ran separately (it is the slowest family, about 3 CPU-minutes); all families are within budget.

## Results

All 13 families ran within budget (`check-output.txt`: 60 PASS lines, 1 FAIL line, which is the located defect of Fig. 1.4). Item inventory: `items.tsv` (every numbered item of pp. 1-22 and Problems 1.1.1-1.3.4).

Located defects, each with its smallest witness re-read on the page render and confirmed by a second, separately written computation:
1. p. 15, Example 1.3.6 / Fig. 1.4 right: the automaton does not recognise the words with finitely many a; it rejects b^omega and recognises exactly A*ab^omega (second computation: exact characterisation on all 930 lassos). Repair: add 1 -b-> 2.
2. p. 22, proof of Prop. 1.4.7: the inequality b_n <= a_n + ... + a_{n+k+l} is false (X = {ab}: b_1 = 2 > 1; X = (ab)*: fails at all odd n <= 9). Repair: b_n <= sum over (p, q) of a_{n+|u_q|+|v_p|}; conclusion rho_X = rho_F(X) intact.
3. p. 13, proof of Prop. 1.3.3: the clause that residuals are unions of classes of a right-regular equivalence is false (X = b*a, eps ~ b; second computation: 1928 minimal DFAs with <= 3 states). The finiteness conclusion is intact.
4. p. 35, hint to Problem 1.2.2: rho_X > 1/(k-1) should be >= (X = (A - w)* attains equality; the closed form needs no computation beyond its coefficient count).

Slips and gaps with conclusions intact: the identity Y^inf = Y_*Y u Y in the proof of Prop. 1.2.6 (repaired proof in the binoid record); index ranges in the proofs of Thm. 1.3.13 and Prop. 1.3.14; the summation index of Example 1.4.8; the empty / {eps} subexpressions in the induction of Lemma 1.4.5.

New consequences recorded: the bicyclic monoid of Problem 1.1.1 is {p, q}*/(pq = 1) and the syntactic monoid of the Dyck language (proof plus C1); the transition semigroup of A(X) is the syntactic semigroup (Problem 1.3.2); Prop. 1.3.14's length n + c is sharp on the Fibonacci word for n = 1, 2, 4, 7, 12; Gauss-code parity first fails to be sufficient at n = 5 labels (15 realisable of 17 even-interlaced classes), with two independent deciders agreeing on all 658 classes with n <= 6; Lothaire II's "sequential" is Lothaire III's ch. 3 notion without terminal output (terminology shift recorded).

Coverage under the rule of research/explore/surface-page-denominators/LOG.md: pp. 1-22 now cited as read, plus p. 36 (Problems 1.2.5-1.3.3). With pp. 23-35 and 37-39 from the earlier pass, acow-1 is 39 of 39 pages.

Not done: no second reader; no check of Problems 1.2.3-1.2.4, König, compactness or Prop. 1.3.12 (general topological statements with proofs in the source); syntactic semigroup checked in one direction only; Gauss parity necessity proved by sketch and checked only to n <= 6.
