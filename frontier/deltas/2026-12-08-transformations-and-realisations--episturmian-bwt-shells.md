claim: transformations-and-realisations--episturmian-bwt-shells
by: claude-code
outcome: done
evidence: research/transformations-and-realisations/episturmian-bwt-shells/ (LOG.md, findings.tsv, check.py, check.out, general_k.py, general_k.out); library/laws/episturmian-bwt-shells.md; library/constructions/episturmian-rle-bwt.md

**What was asked:** Take one, preferring transformations and computational realisations. Every row of this programme had a first pass, so I took open thread 2 of the return-derivation BWT law (extend the k-bonacci nested shell to arbitrary Arnoux-Rauzy directive words) together with derived-BWT lead 13 (does derivation preserve clustering in the Arnoux-Rauzy family?).
**What I found:** The morphism x -> x, y -> xy wraps the BWT in a shell of x's: one in front for each smaller letter, one behind for each larger letter. This holds for every alphabet size and every order. Iterating gives the run-length BWT of any standard episturmian word from Parikh vectors alone, with the k-bonacci law L4b as a special case. The shell decides clustering: a standard episturmian word clusters for an order exactly when no letter of its directive word is followed by letters on both sides of it. For three letters this is Ferenczi and Zamboni's Corollary 13, and the criterion holds for any alphabet. Derivation along the directive word preserves perfect clustering and can create it.
**What changed:** One law, one construction and the investigation directory.
**What's next:** A closed run-count formula in terms of the directive word; derivation by factors that are not palindromic prefixes; check whether section 4 of Ferenczi-Zamboni already contains the k-letter criterion.
**Caveats:** Proofs written here, no second reader; checks finite (5.3M shell-law cases, 20.6M clustering pairs, 0 failures). Wider literature status of the k-letter shell law unknown; the binary case is Fici et al., CPM 2023, Lemma 20.
**Incidents:** none
**Utility:** 3 | Replaces a hand-built k-bonacci proof with a one-line law covering every episturmian word and order, and settles lead 13 for directive-word derivation.
