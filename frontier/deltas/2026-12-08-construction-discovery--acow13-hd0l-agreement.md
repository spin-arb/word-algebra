claim: construction-discovery--acow13-hd0l-agreement
by: claude-code
outcome: done
evidence: research/construction-discovery/acow13-hd0l-agreement/LOG.md; research/construction-discovery/acow13-hd0l-agreement/findings.tsv; research/construction-discovery/acow13-hd0l-agreement/hd0l.out; research/construction-discovery/acow13-hd0l-agreement/check_small.out; research/construction-discovery/acow13-hd0l-agreement/comm_search.out; research/construction-discovery/acow13-hd0l-agreement/two_search.out; research/construction-discovery/acow13-hd0l-agreement/d0l_k2.out; research/construction-discovery/acow13-hd0l-agreement/d0l_k2_L4.out; research/construction-discovery/acow13-hd0l-agreement/d0l_k3.out; library/constructions/acow13-hd0l-long-agreement.md; frontier/surface.tsv

**What was asked:** take one, preferring construction discovery. The surface rows for acow-4, 8 and 11 and appcw-2 are stale against the library. acow-13 was the thinnest row with identifiable open items, and its last delta named Problem 13.2.5 as open. That problem asks for HD0L systems over n letters whose two morphic images agree for Ω(n⁴) steps, built from the sec. 13.3.2 system. Can this be made explicit and exactly witnessed, and how far does the mechanism reach?
**What I found:**
- **Cycle reduction (proved by CRT).** Any depth-d "subset family" of two morphisms, together with pairwise coprime cycle lengths p_i, gives an HD0L instance over Σ cost_i·p_i letters. Its agreement length is exactly ∏p_i − 1.
- **Problem 13.2.5 settled.** Example 13.3.4's witness, plus the commutation unknown, is such a family of depth 4 with costs 3, 3, 3 and 2. This gives f(n) ≥ (1 − o(1)) n⁴/13824. Exact on 4,307 instances, with 0 mismatches. Example: 44 letters, agreement 209.
- **Obstruction (proved).** At most one coordinate of a family can have a single slot, so a family of depth d costs at least 2d − 1 slots. Search found families attaining this at depths 2 and 3. The depth-3 one is a nested, non-layered pattern.
- **Beyond 2n.** These cheap families give HD0L agreement above 2n from n = 17 letters.
- **Commutation families.** For depth 3, none is cheaper than the layered 9-slot family within the searched caps.
- **Depth 5** would give n⁵ independent systems (open Problem 13.3.4). It was not found.
- **D0L side.** A chain example shows that agreement for i < n is not enough. In the exhaustive survey the largest first-failure index is 2 in binary and 3 in ternary, so nothing contradicts Problem 13.2.6.
**What changed:**
- New record `library/constructions/acow13-hd0l-long-agreement.md`.
- New investigation directory with scripts and outputs.
- Surface row acow-13: no new pages, because a concurrent investigation (acow13-isomorphism-necessary-conditions) had already cited pp. 397 and 399. The row now names Problems 13.2.5-13.2.6 and this evidence.
**What's next:**
- Depth-4 families cheaper than cost 11: the (2,2,2,1) search did not finish.
- Depth 5.
- Whether the binary D0L threshold is 3 rather than 4.
- Problem 13.2.4, deciding test sets via Makanin.
- Problem 13.3.1.
**Caveats:**
- The proofs have no second reader.
- The searches are bounded negatives.
- Plandowski 1995 and Karhumäki 1981 were not read. Whether the n⁴/13824 constant or the single-slot lemma appear there is unknown.
**Utility:** 3 | The source leaves this as an exercise; it is now an explicit, exactly checked construction with a general reduction. The reduction turns subset families into one currency shared by independent systems and HD0L agreement, with a proved cost floor.
