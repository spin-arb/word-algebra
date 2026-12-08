claim: transformations-and-realisations--appcw2-construction-algorithms
by: claude-code
outcome: done
evidence: research/transformations-and-realisations/appcw2-construction-algorithms/ (LOG.md, findings.tsv, algos.py, oracles.py, check*.py, costs.py, runs/)

**What was asked:** A preference-swarm take favouring transformations and computational realisations. The least-covered rows in that programme were appcw-2, at 50% with "algorithm code on pp. 126-131 not checked line by line", and acow-11, whose 0% is stale. appcw-2 was taken.
**What I found:** Run literally, the nine construction procedures of Lothaire III ch. 2 build T(y), S(y) and A(y) on every word checked. They are SuffixTrie/SlowFind, SuffixTrie-bis/SlowFind-bis, SuffixTree/SlowFindC/FastFind and SuffixAutomaton/Extension/Clone, together with the Boolean-solidity variant. Every figure snapshot reproduces (29 checks, including the state numbers of Figures 2.1-2.3 and 2.8-2.9). SuffixTrie-bis defines suffix links exactly on the forks and their ancestors, as the text says. One printed proof step fails. In Thm. 2.4.8 (p. 131), the clone-loop position is strict within a call but not across calls: abbbb repeats a position, and at n = 16 there are 17 tests where a strict potential allows 15. The repaired count, (n-1) + clones, keeps the theorem. Exact worst cases: FastFind stages 2n-9 (a b a^{n-2}), clones n-2 (ab^{n-1}), and both Extension loops 3n-4 (ab^{n-2}c) or 3n-8 in binary.
**What changed:** library/constructions/appcw2-suffix-structure-construction-algorithms.md; the investigation record; the surface rows appcw-2 (recounted from the five ch. 2 records to 51 of 54 pages) and acow-11 (stale 0% recounted to 19 of 19 from its two existing records).
**Validation:** Oracles are computed from the factor set (Moore quotient of T(y)), never from an on-line construction. 51 349 words up to renaming over 1-4 letters to lengths 40, 15, 10 and 8 gave 0 failures; costs were counted to lengths 18, 12 and 10. Five code mutants are each caught.
**What's next:** Prove the exact maxima. Sec. 2.8.2 (pp. 149-150, conjugate search) is the last uncited part of ch. 2.
**Caveats:** Finite ranges only. Manuscript pages. No second reader.
**Incidents:** none
**Utility:** 3 | the chapter's construction code is now executable and checked, and the cost claims are quantified
