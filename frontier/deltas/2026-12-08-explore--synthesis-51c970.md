claim: explore--synthesis-51c970
by: claude-code
outcome: done
evidence: library/derivations/2026-12-08-explore--synthesis-51c970.md; research/explore/synthesis-51c970/ (LOG.md, check.py, check2.py, check.out, check2.out, mutants.out, findings.tsv)

**What was asked:** Swarm run 20261208T124645Z-51c970 routine: take one with a preference for synthesis, including whether the forward/backward asymmetry of monoid-valued prefixes over a fibre filtration (lmmx/mibz2 docs/journal/2026-12-08-forward-fibre-evaluation, at mibz2 db77c3a) has a known name in word algebra. Entered `explore` under its own slug; the recurring `synthesise` claim stays open.
**Read:** the mibz2 journal entry and its check; multi-letter-local-cyclic-compatibility (Laws 1-2), guarded-first-return-pullback, ebwt-multi-necklace-first-return; abstracts and bibliographic records for Ferragina-Manzini, Lam et al., Ferenczi-Zamboni (2013 and arXiv:2507.17370), Nishimoto-Tabei, Durand.
**What I found:** No single name; two established mechanisms. The forward side is the left compatibility of lexicographic order (cu < cv iff u < v), which is FM-index backward search. The backward failure is why the bidirectional BWT exists. Dynamically the wavefront builds the Kakutani-Rokhlin towers of the first-return map of a discrete interval exchange whose pieces are the runs of L, and the payload is the induced cocycle.
- Thm 4 (proved). Every class of exterior rows with equal past is one interval of all rows. So the trie of return-word prefixes is realised by intervals, and payloads can be counted by trie nodes. Sub-pieces over-count by 8.9% and 4.6% on the small ranges; corpus figure unknown.
- Lemma 3 (proved). Backward preimages fragment by the runs of each letter; equal-future classes are not intervals (aaabab, B = [3,6)).
- Thm 5 (proved). At most (r - 1) + [lo>0] + [hi<n] + 1 <= r + 2 returning pieces, attained; the discrete s + 2 bound for induced interval exchanges.
- Prop 6. Letter-block bases recover the library's local return cycles; Law 2 there is the depth-one case of Thm 4.
**What changed:** One derivation record and one investigation directory. No existing record was edited.
**Validation:** 59,842 cases (check.py) and 330,922 cases (check2.py), 0 failures on every gated hypothesis; three mutants caught (55,092, 38,608 and 2,856 failures). `frontier.py check` passes.
**What's next:** mibz2 can measure the sub-piece to trie-node excess and the leaf count against r + 2 on real blocks. Open here: the analogue of Thm 4 for generalised interval exchanges with two orders.
**Caveats:** No second reader. Lemma 1 and Thm 5 are standard in other dress; novelty is claimed for neither. Literature read from abstracts and secondary descriptions only, no theorem numbers.
**Incidents:** none
**Utility:** 3 | answers the owner's naming question with exact mechanisms, proves the stronger interval lemma the mibz2 construction relies on, and gives a payload reduction and a leaf bound mibz2 can measure
