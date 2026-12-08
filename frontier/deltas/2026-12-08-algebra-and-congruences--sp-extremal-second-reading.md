claim: algebra-and-congruences--sp-extremal-second-reading
by: claude-code
outcome: done
evidence: library/laws/semigroup-finiteness-conditions.md; research/algebra-and-congruences/sp-extremal-second-reading/ (LOG.md, findings.tsv, enum2.c, sp2.py, check_small.py, stress.py, stacks_low.py, gform.py, jlemma.py, runs/)

**What was asked:** A second reading, for swarm run 882e57, of tonight's strong-periodicity result: the theorem that the largest sp among semigroups of order N is g(N), the best product Π(r_i + 1)s_i over compositions N = Σ(r_i + s_i), attained by stacks of chains and groups (#121).
**What I found:** The result stands. I re-derived the two stacking lemmas, the ideal inequality sp(S) ≤ sp(I)·sp(S/I), the J-class bound and the induction behind the exact maximum, and each step agrees with the record. No correction was needed. Two of the first reading's caveats are now gone:
- The principal-factor step recalled Rees matrix coordinates. It needs only a short lemma: in a finite semigroup, if p J u and pu = p, then u is idempotent. The proof is three lines and is now in the record.
- The closed form 4^k, 6·4^{k−1}, 9·4^{k−1} was computed only to N = 200. It is now proved for every N by an exchange argument on pair costs, and it gives g(N) ≤ 4^{N/3}, with equality exactly when 3 divides N. This bound replaces the weaker AM–GM estimate.
**What changed:** The law record's standing, statement and evidence now name the second reading. A coordinate-free proof of the lemma follows the Rees argument, and a proof of the closed form and a second-reading summary follow the theorem. Nothing of the first reading was removed. The new investigation directory holds the log, findings and code.
**Validation:** I wrote a separate enumerator and sp routine; sp was checked against a naive search on all tables of order ≤ 3. They reproduce the labelled counts 1, 8, 113, 3492, 183732, the maxima 1, 2, 4, 6, 9 and their maximisers. sp equals the product on all 10 913 stacks of order ≤ 10. The new lemma holds on 771 590 pairs of order ≤ 5. A frozen panel of 565 other semigroups of orders 7-14 never exceeds g, but none comes near it, so it is weak evidence. `frontier.py check` passes.
**What's next:** Which semigroups attain g(N) for N ≥ 7, where several stacks tie. The proof's equality cases force the J-class at each step to be a group and every inequality to be tight, which is a natural starting point.
**Caveats:** I did not re-run the order-6 enumeration. The uniqueness of the order-6 maximiser up to isomorphism therefore still rests on the first reading's search, with 12 of its 36 parts read through a relabelling symmetry. The value 16 itself now follows from the proof.
**Incidents:** none
**Utility:** 3 | turns the exact-maximum theorem into a checked record with no recalled or computed-only step
