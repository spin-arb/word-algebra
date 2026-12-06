# Replication of the acow ch. 4 first pass, with additions

Subject: investigation `factorisation-and-periodicity--bi-ideal-sesquipowers` (checkpoint `claude/acow4-sesquipowers` at 6e05159). Its records are `library/constructions/bi-ideal-sequences.md`, `library/laws/sesquipower-unavoidability.md` and `library/constructions/lyndon-descent-derivation.md`. This investigation reached the same chapter from the same swarm preference, claimed it 66 s earlier, and wrote its own code from the source without reading the other's. The comparison below was made only after both had results (LOG.md, "Concurrent investigation").

**How independent this is.** The two codes were written separately: sesq.py, thresholds.py, thresh_c.c and tower.py here; sesq.py, thresholds.py and descent.py there. They share the source reading, the definitions and, it turns out, the search design. Several searches report identical node counts (145 504 for N(2,3,3), 819 928 for N(3,2,3), 903 for N(3,3,2)). Both use DFS over all words, extend at the end and check only new suffixes. So this replicates the implementation, not the method. The upper bounds in both rest on the same kind of exhaustive search. A second method, such as a transfer-matrix or SAT formulation, was not attempted.

## Thresholds: agreement

Notation as in their law: M(k,n) gaps in A* (here M*), Z(k,n) gaps in A+ (here M+), N(k,p,n) = condition (ii) of Theorem 4.4.5 or a p-th power, N_S the classical n-divided version.

| quantity | theirs | here | file here |
|---|---|---|---|
| M(k,2), k = 2,3,4 | k+1 (k = 2,3) | 3, 4, 5 | thresh_c output in LOG |
| Z(k,2), k = 2,3,4 | 2k+1 (k = 2,3) | 5, 7, 9 | thresh_c output in LOG |
| M(2,3) | 13 | 13 | runs/star_k2_n3.txt |
| Z(2,3) | 29 | 29 | runs/plus_k2_n3.txt |
| N(2,3,2) | 7 | 7 | runs/dv_2_2_3.txt |
| N(2,3,3) | 61 | 61 | runs/dv_2_3_3.txt |
| N(3,2,2) | 8 | 8 | runs/dv_3_2_2.txt |
| N(3,3,2) | 15 | 15 | runs/dv_3_2_3.txt |
| N(3,2,3) | 90 | 90 | runs/dv_3_3_2.txt |
| N_S(2,3,2) | 5 | 5 | runs/shirshov_2_2_3.txt |
| N_S(2,3,3) | 8 | 8 | runs/shirshov_2_3_3.txt |
| N_S(2,4,3) | 11 | 11 | runs/shirshov_2_3_4.txt |
| N_S(2,3,4) | 14 | 14 | runs/shirshov_2_4_3.txt |
| N_S(3,2,2) | 4 | 4 | runs/shirshov_3_2_2.txt |
| N_S(3,3,2) | 7 | 7 | runs/shirshov_3_2_3.txt |
| N_S(3,2,3) | 8 | 8 | runs/shirshov_3_3_2.txt |

All 16 values computed by both agree. File names here are `<mode>_<k>_<n>_<p>`.

## Additions

1. **M(3,3) = 43, exact.** The search completed after 319 845 819 nodes (runs/star_k3_n3.txt), with an avoiding word of length 42 as witness. Theirs is capped at a lower bound of 41. The C search agrees with the Python search, node for node, on every case both ran.
2. **Literature anchor.** Z(2,3) = 29 agrees with f(Z_3, 2) = 29 in the table of Cooper and Rorabaugh, "Bounds on Zimin word avoidance", arXiv:1409.3080. That paper defines f(n,q) as the least M such that every q-ary word of length M encounters Z_n, which is Z(q,n) here. This is bibliographic provenance for one value; no other literature value was checked. A search snippet suggested that only an upper bound is published for f(Z_3, 3) = Z(3,3). That was not verified, so it is not asserted.
3. **The tower's factor is not shortest.** Their record states the block lengths of the proof's derivation. Here the tower output was compared with the shortest factor satisfying (ii) (runs/shortest_dv.txt, exhaustive over factors of a 3000-letter prefix):

   | word, order | n = 2 | 3 | 4 | 5 |
   |---|---|---|---|---|
   | Fibonacci, a<b: tower / shortest | 4 / 3 | 12 / 9 | 33 / 25 | 88 / 67 |
   | Fibonacci, b<a: tower / shortest | 3 / 3 | 8 / 8 | 21 / 21 | 55 / 55 |
   | Thue-Morse, a<b: tower / shortest | 4 / 3 | 16 / 8 | 64 / 44 | not run |

   For Fibonacci with a<b, the difference is always the first block: shortest = tower − |w_1| + |a shorter Lyndon w_1|, for example aabab in place of aabaabab at n = 3. This is observed for n ≤ 5 only. So the construction in the proof does not minimise length. Minimality was never claimed for it.
4. **Problem 4.1.3** (quasi-power degree = 1 + number of borders) was checked on 18 030 words with no counterexample (runs/check_props.txt). Their records do not cover Problems 4.1.1-4.1.3.
5. **Reversal.** canonical(rev f) is the inverse canonical factorisation of f with the block order reversed and each block reversed (rev(f_i g_i) = rev(g_i) rev(f_i)). Checked on 10 166 instances (runs/check_extra.txt, part (b)).
6. **The general n-division criterion.** Theirs: proved through u^ω. Here it was found independently, first refuted as a draft remark of my own and then checked on 1 984 634 factorisations (check_extra.py, part (c)). Proof used here: (⇒) cancel the common prefix and suffix around one adjacent exchange. (⇐) Use transitivity of x ▷ y :⇔ yx < xy, then bubble-sort a nontrivial arrangement back to the identity; each step strictly increases the product, because the two exchanged middle parts have equal length and differ. Transitivity rests on the standard lemma xy < yx ⇔ x^ω < y^ω, which was checked on 300 000 random triples and not re-proved here. Two independent arrivals at the same generalisation.

## Second reading of the records merged in #58 (master dd67468)

A third investigation, `bi-ideal-sequences`, merged sesquipower-degree.md, n-division-adjacent-criterion.md and bi-ideal-canonical-factorisation.md before either of the other two finished. Their new claims were checked with this investigation's separately written code (check_master_records.py, runs/check_master_records.txt):

- Greedy degree rule deg(f) = 1 + deg(u*), where u* is the longest border with 2|u*| ≤ |f|. It agrees with the max-over-borders recursion on all 131 070 binary words of length ≤ 16 and all 88 572 ternary words of length ≤ 10. The parity corollary #{length 2m+1, degree d} = k · #{length 2m, degree d} holds on the same range.
- Least length of an n-sequence that is an n-division, found by a constructive search (w_i = w_{i+1}⋯w_n x_i, built from the right, exact by length bound). Binary: 3, 8, 19 for n = 2, 3, 4, which agrees with 3·2^(n−1) − n − 1. The n = 3 minimiser is ababbaba = (ababb, ab, a), the word of the source's Example 4.2.3. Ternary, n = 3: 7 = 2^3 − 1, attained by abacaba = (abac, ab, a), a Zimin image as their item (3) states. The four-letter n = 4 case (expected 15) was cut at the 1200 s limit without a result.
- The general adjacent criterion of their item (2) is also additions item 6 above. The three arrivals are independent in code.

No disagreement found. This is computational evidence for their claims, not a review receipt.

## Cut searches

Four larger searches produced no usable result. They were M(2,4) (exhaustive, budget 1.5·10^9 nodes), Z(3,3) (same), N(2,3,4) and N(2,4,3) (Python, 1800 s). Each was wrapped in `timeout` and ended with an empty output file. In this sandbox the wrapper's signal took down the process before any report: thresh_c.c had no interrupt handling then, and the Python handler never ran. After a fix, thresh_c.c reports its bound on SIGTERM; tested with a direct `kill`. A 3 s run then gave M(2,4) ≥ 191 (runs/star_k2_n4_cut3s.txt), the same lower bound the other investigation reports. So nothing here improves on their bounds: M(2,4) ≥ 191, Z(3,3) ≥ 112, N(2,3,4) ≥ 165. N(2,4,3) has no value from either investigation. A depth-first lower bound is weak evidence: it is only the longest avoiding word met before the cut, and here it is reached almost at once.

## Suggested fold-ins (not made: the paths belong to the other investigation)

- `library/laws/sesquipower-unavoidability.md`: M(3,3) = 43 (exact; evidence runs/star_k3_n3.txt here); the Cooper-Rorabaugh agreement for Z(2,3); the tower-length versus shortest-length remark.
- `library/constructions/bi-ideal-sequences.md`: the reversal identity and Problem 4.1.3.
