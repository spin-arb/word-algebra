# Synthesis pass b9716c: when the BWT of a morphic image factors through the BWT of the preimage

Investigation `explore--bwt-marked-morphism-keys` (programme `explore`), mechanism `synthesis:letter-marked-bwt-key-decomposition`. Routine: swarm run 20261208T120029Z-b9716c, "take one with preference for synthesise on an observation-evaluation question: for which morphisms or word families does a transformation's output (for example a BWT image) factor through a coarse observation such as return words or run structure?". The recurring `synthesise` claim and the slug `explore--synthesis-b9716c` were already held by a peer of the same run (mechanism `synthesis:pointwise-vs-collective-standardisation-fibres`, a different question), so this pass enters `explore` under its own slug and does not hold `synthesise`. Base: origin/master 395d133.

## Records read

- library/laws/episturmian-bwt-shells.md (S1 shell law, S3 nested shells, S4 clustering, S5 derivation)
- library/laws/bwt-run-sensitivity-k-letters.md (A order witnesses, B episturmian, C block-sorting criterion, D census and Conjecture N) and its census outputs (screen-n10.out, robust.out, criterionC-covered.txt, order-test.out)
- library/laws/return-derivation-branching-bwt.md (L1 derived-eBWT functoriality, L3 run monotonicity)
- library/laws/episturmian-bwt-run-count.md (R1), deltas of bbwt-ends-and-fixed-points and bijective-bwt-lyndon-composition (read, not pursued)
- G. Fici, G. Romana, M. Sciortino, C. Urbina, CPM 2023, LIPIcs 259 paper 10, open access, PDF sha256 d3b248968605e941a98df410231215ae8f5f97ce2ca0e31ac4b77e31f06f6962 (same pin as the shell record): Lemma 19, Lemma 20 (p. 10:8), Theorem 21.

## Observation that prompted the question

Three records prove BWT(phi(w)) formulas by the same move without saying so: the shell law (mu_x), criterion C (bounded lookahead), and L1 of return-derivation (the x-block of the BWT of a word is the relabelled BWT of its derived word). All three cut phi(w) at a marker and read the rows starting at a marker as the derived word. Criterion C stops at a bound; the shell law covers one image shape. Neither says what the rows *not* starting at the marker look like in general, which is where "factors through a coarse observation" is decided.

## Setting (frozen)

A totally ordered alphabet (A, <); x in A. B a finite alphabet; phi: B -> A^+ with phi(b) = x v_b, v_b in (A \ {x})^*, b -> phi(b) injective. Call phi *x-marked*. lambda(b) = last letter of phi(b). b <_phi c iff phi(b) x <_lex phi(c) x. *Interior keys*: the nonempty suffixes s of the words v_b; B_s = {b : s is a suffix of v_b}; rho_s(b) = the letter just before s in phi(b). Key order: s before t iff s x^omega <_lex t x^omega. The *block key* has B = all of B and relabelling lambda. pi_C erases letters outside C.

## Statements to establish

- T1 (key decomposition). For primitive w over B, with L = BWT_{<_phi}(w): BWT_<(phi w) = [prod over interior keys s with first letter < x, in key order, of rho_s(pi_{B_s} L)] . lambda(L) . [same over keys with first letter > x].
- T2 (separation lemma). For b != c in B exactly one key K has b, c in B_K and rho_K(b) != rho_K(c): the block key if lambda(b) != lambda(c), else the longest common suffix of v_b and v_c.
- T3 (Parikh observation). BWT_<(phi w) is lambda(L) with blocks inserted that depend on Parikh(w) only, for all w, iff lambda is injective (= criterion C with K = 0). If w is perfectly clustering for <_phi, BWT_<(phi w) depends only on Parikh(w) and r <= sum over keys of |rho_K(B_K)|.
- T4 (run observation; B a subset of A with the induced order, so r(BWT_< w) is defined). Let t be the longest common suffix of all v_b, K* = t if t != empty else the block key, and (G): rho_{K*} is injective on B. (a) If (G) and <_phi is < or > on B, then 0 <= r(BWT phi w) - r(BWT w) <= N_int (number of interior keys). (b) If (G) and <_phi is neither, the sensitivity is unbounded (from part A of bwt-run-sensitivity). (c) Conjecture: if (G) fails, unbounded. (d) |B| = 2: (G) holds and the order condition is automatic, so every injective binary x-marked morphism has 0 <= Delta <= N_int.
- O1 (FRSU Lemma 20 as printed). The printed exact form bwt(phi(w)) = bwt(w)^R a^{|w|_a} for phi = (ab, a); T1 predicts E(bwt(w)^R) a^{|w|_a} (lambda = E here, <_phi reversed).

## Frozen rules

- A statement is recorded as proved only with a written argument; checks are evidence over stated ranges. Premises keep their standing.
- The oracle BWT is naive: sort all rotations of the word as strings (primitive words only), read last letters. The checker computes T1's right-hand side from L = naive BWT of w under <_phi and the key data of phi, never from the left-hand side.
- Budget: about two hours wall clock. No transcription of copyrighted text.

## Planned checks (frozen before running)

Morphism range M: all x-marked injective phi with B = A, |A| in {2, 3}, sum |v_b| <= 4, every x in A, every total order on A; plus B = {0, 1} as a sub-alphabet of A = {0, 1, 2}, with sum |v_b| <= 4. Word range W: all Lyndon words over B (not every letter need occur) of length 2..9 for |B| = 2 and 2..7 for |B| = 3 (length-1 words included as primitive).

- K1 (T1): equality for every (phi, order, w) in M x W. Pass: 0 failures.
- K2 (T2): for every phi in M and pair b != c, exactly one key separates, and it is the predicted one. Pass: 0 failures.
- K3 (T3): (i) for every phi in M: "lambda injective" iff every interior rho_s is constant on B_s. (ii) For each (phi, order, w) with BWT_{<_phi}(w) non-increasing, r(BWT phi w) <= sum_K |rho_K(B_K)|. Pass: 0 failures.
- K4 (T4a, d): for every phi in M (B = A) satisfying (G) with <_phi in {<, >}, and every w in W: 0 <= Delta <= N_int. And for |B| = 2 every phi in M satisfies (G). Pass: 0 failures.
- K5 (census, T4b/c against recorded evidence): over the 5,856 census morphisms of bwt-run-sensitivity (letters 0 < 1 < 2), take those that are x-marked or x-final-marked (phi(b) = v_b x; conjugate image, same BWT, where the x-final version is converted to x v_b). Prediction: in the census bounded-or-bounded-looking set (robust OK union criterion-C covered, 228 morphisms) iff (G) and <_phi in {<, >}. Pass: full agreement; any disagreement is reported as a finding (a marked morphism failing (G) but bounded-looking would refute conjecture T4c on the evidence; one satisfying (G) and order but growing would contradict T4a).
- K6 (O1): for all primitive binary w of length 1..12 (all words, not only Lyndon), compare naive bwt(phi(w)) with both bwt(w)^R a^{|w|_a} and E(bwt(w)^R) a^{|w|_a}, phi = (ab, a), a < b. Report counts.
- K7 (T4c evidence beyond the census): ternary x-marked endomorphisms with sum |v_b| in {4, 5} failing (G) with <_phi in {<, >}: max Delta over Lyndon words of length n = 4..10 per n. Classed "growing" if max at n = 10 exceeds max at n = 7. Evidence only.
Frozen at 12:08Z before any check ran.

## Results (after freeze)

Outputs: k1.out (K1-K4), k3post.out, k5.out, k6.out, k7.out, mutants.out. Commands: `python3 -I check.py K1 > k1.out`, `... K3post`, `... K5`, `... K6`, `... K7`, `python3 -I mutants.py`.

- K1 (T1): 2,205,228 (phi, order, w) cases over 1,020 x-marked morphisms, 0 failures.
- K2 (T2): 13,584 pairs, 0 failures. K3i: 6,024, 0 failures. K4 (T4a): 595,884 cases, 0 failures. K4d: 2,244, 0 failures.
- K3ii FAILED: 3,888 of 337,236 clustering cases exceed the frozen bound sum_K |rho_K(B_K)|. Rule defect, not a decomposition failure (K1 holds on the same cases): relabelling a non-increasing word by a non-injective rho can split a letter of the image into two runs (rho = a, b, a on three decreasing letters gives three runs over two letters). The frozen statement is kept and reported as false. Post-freeze repair K3post: r(BWT phi w) <= sum_K r(rho_K(B_K listed decreasingly for <_phi)) <= ||phi|| (total image length), 337,236 cases, 0 failures of either inequality. The Parikh-only dependence on clustering words is unaffected (it follows from K1).
- K5: 324 of the 5,856 census morphisms are marked (initial or final). Tally (G, order, bounded-looking): (T,T,T) 60; (T,F,F) 120; (F,T,F) 48; (F,F,F) 96. 0 disagreements with "bounded iff (G) and order". All 60 are in both the criterion-C set and the robust-flat set (separate count, same session). None of the six flat morphisms outside C is marked.
- K6: 8,032 primitive binary words n <= 12. FRSU Lemma 20's printed form holds on 0 of them (first: w = a, then every two-letter word, e.g. w = ab gives bwt(phi w) = baa, printed form aba). The E-corrected form E(bwt(w)^R) a^{|w|_a} holds on all 8,032. The run statement of Lemma 20 is unaffected (E and reversal preserve r).
- K7: 384 ternary x-marked endomorphisms with sum |v_b| in {4, 5}, failing (G), order in {<, >}: 384 growing by the frozen criterion, 0 flat. Evidence for T4c only.
- Mutants: four predictor mutants (L under the ambient order; all keys after the block part; key order without x-padding; no lambda), each caught by K1 on a reduced range.
