claim: factorisation-and-periodicity--bi-ideal-sequences
by: claude-code
outcome: done
evidence: research/factorisation-and-periodicity/bi-ideal-sequences/LOG.md; research/factorisation-and-periodicity/bi-ideal-sequences/findings.tsv; library/laws/sesquipower-degree.md; library/constructions/bi-ideal-canonical-factorisation.md; library/laws/n-division-adjacent-criterion.md

**What was asked:** A first pass on acow ch. 4 (sesquipowers), a zero-cited row of the surface denominators, sections 4.1 and 4.2: bi-ideal sequences, canonical factorisations and n-divisions.
**What I found:** The degree of a word is 1 plus the degree of its longest border of at most half its length. So it depends only on the word's periods and takes linear time to compute. A word has degree 1 iff it is unbordered, and each odd length has k times the count of the even length before it. The source's four presentations of a sesquipower are in explicit bijection. The source's adjacent-swap test for n-divisions holds for any sequence of words: a sequence is an n-division exactly when the values of its blocks' infinite powers strictly decrease. An n-divided canonical factorisation has length at least 2^n − 1, reached exactly when the alphabet has at least n letters. Over two letters the shortest are 3, 8, 19, 42 for n = 2 to 5; the first non-trivial one is the source's own example ababbaba.
**What changed:** Three library records (one construction, two laws) and an investigation with scripts and runs.
**Validation:** Every law is proved in its record. The exhaustive checks gave 0 mismatches: about 2.9 million words for the degree, about 170 000 (word, order) pairs for the bijection, and over 600 000 tuples for the division criterion. The pruned minimal-length search reproduces the brute-force counts.
**What's next:** Sections 4.3 to 4.5 have no records yet: the recurrence bound D(n), the Lyndon coding and the extensions of Shirshov's theorem, and the semigroup finiteness conditions. Open: whether the binary minimum is 3·2^(n−1) − n − 1 for n ≥ 6.
**Caveats:** Proofs are written here and not independently re-read. Manuscript numbering; printed locators unknown.
**Utility:** 3 | A computable degree and an alphabet-free division criterion that later sections of the chapter can use directly.
