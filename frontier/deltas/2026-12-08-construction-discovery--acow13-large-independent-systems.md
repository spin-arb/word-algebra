claim: construction-discovery--acow13-large-independent-systems
by: claude-code
outcome: done
evidence: research/construction-discovery/acow13-large-independent-systems/LOG.md; research/construction-discovery/acow13-large-independent-systems/findings.tsv; research/construction-discovery/acow13-large-independent-systems/check.out; research/construction-discovery/acow13-large-independent-systems/search_h3.out; library/constructions/acow13-independent-system-constructions.md; library/laws/acow13-independent-system-bounds.md; frontier/surface.tsv

**What was asked:** take one, preferring construction discovery. Lothaire II ch. 13 was the thinnest unheld row with a free source (42%), and its secs. 13.3-13.4 hold the constructions of large independent systems. The source leaves some of them "analogous" or as exercises. Can they be made explicit and exactly witnessed, and how far does the mechanism reach?
**What I found:**
- Every separating witness of Examples 13.3.2 and 13.3.4 and of Thm 13.3.3(ii) is exact on finite ranges, as is the free-group commutator system of Thm 13.3.6 (n <= 8).
- The render of p. 401 settles the reading of (13.3.1) that the earlier compactness record had marked as doubtful.
- The mechanism behind Example 13.3.4 is a reusable selection lemma: a depth-d layered family of words gives n^d independent free-monoid equations. Example 13.3.4 is the case d = 3.
- The n^4 system of Thm 13.3.5(ii), whose proof is printed only as "analogous", is now explicit with 10n unknowns.
- Problem 13.3.3 has a one-unknown independent system of every size in the roots of unity.
- In Example 13.4.1 equality holds exactly for i <= n, which is sharper than the printed range i < n-1. The failure at n+1 is proved, and p. 404 has a slip.
- Superadditivity (Problem 13.3.2) is proved; it needs an infinite alphabet.
- Symmetric layered families never reach depth 4. This is proved for two layers and is conjecture H3 in general, with no counterexample among 4.0 million families. If H3 holds, commuting with one y caps D_1 at n^3 in free monoids.
**What changed:** One construction record and one law record (`library/constructions/acow13-independent-system-constructions.md`, `library/laws/acow13-independent-system-bounds.md`). The investigation directory with check and search scripts and their outputs. Surface row acow-13 goes from 11 to 17 of 26 pages, and the verified column is now partial.
**What's next:** Settle H3 against the literature (Holub 2001, Appel-Djorup) or prove it. Search for non-symmetric depth-4 families, which would improve Thm 13.3.5(i) (open Problem 13.3.4). Prove w_j != 1 for all n in Thm 13.3.6, and prove the i <= n range of Example 13.4.1 for all n. Problem 13.2.5 (HD0L) and sec. 13.5 beyond the compactness record remain.
**Caveats:** All finite checks are computational evidence. The proofs have no second reader. The literature pointers were not read.
**Utility:** 3 | The selection lemma and the depth-3 ceiling make the source's two ad hoc examples into one mechanism with a clear limit. The explicit n^4 system and the exact Fin(A*) range are new to the library.
