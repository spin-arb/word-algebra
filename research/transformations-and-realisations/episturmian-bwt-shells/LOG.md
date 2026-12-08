# episturmian-bwt-shells: how episturmian morphisms transform the BWT

Investigation `transformations-and-realisations--episturmian-bwt-shells`, opened 2026-12-08 at master 7b8312c.
Draws on `library/laws/return-derivation-branching-bwt.md` (open thread 2; Theorem L4b) and derived-BWT campaign lead 13
(mibz2 `docs/journal/2026-12-05-algebra-of-computational-structures/derived-bwt-campaign-opportunities.md`).

## Frozen before work (2026-12-08T02:45Z)

**Question.** For a finite primitive cyclic word w over a finite alphabet A with an arbitrary total order <, how is
BWT(phi(w)) obtained from BWT(w) when phi is an elementary episturmian morphism (mu_x: x -> x, y -> xy; its conjugate
tau_x: x -> x, y -> yx; a letter permutation)? What run-count increment, run-length realisation and clustering
criterion follow for arbitrary finite directive words, and does palindromic-prefix derivation preserve perfect
clustering in the Arnoux-Rauzy/episturmian family?

**Hypotheses frozen.**
- H1 (shell law). BWT_<(mu_x(w)) = BWT_<(tau_x(w)) = x^{|w|_{<x}} . BWT_<(w) . x^{|w|_{>x}} for every primitive w, every x in A, every order.
- H2 (run increment). r(BWT(mu_x w)) - r(BWT w) = [|w|_{<x} > 0 and BWT(w) starts with a letter != x] + [|w|_{>x} > 0 and BWT(w) ends with a letter != x], in {0,1,2}.
- H3. Theorem L4b of return-derivation-branching-bwt is the special case sigma_k = mu_0 o pi (pi: c -> c+1 mod k).
- H4 (clustering). sigma_delta(s) is perfectly clustering for < iff the nested shell word is non-increasing; for |A| = 3 and a letter seed this coincides with Ferenczi-Zamboni (arXiv:2305.18986v?, Corollary 13).
- H5 (derivation). D_x(mu_x(w)) = w with the same induced order; hence derivation by the first directive letter preserves perfect clustering for the same order, and can create it.
- H6. The same law holds for eBWT of multisets of primitive words.

**Accuracy and proof obligations.** Every law is proved in the record or labelled computational evidence. Finite checks compare
against a naive BWT (sort rotations by infinite periodic order, i.e. by rot^omega; for primitive words sorting rot.rot suffices
lexicographically at length 2n). Boundary cases: |A| = 1, x absent from w, w a single letter, seed of length > 1.

**Budget.** At most ~3 hours wall clock and a few CPU-minutes of exhaustive checks: all primitive words of length <= 10 over
<= 3 letters and <= 7 over 4 letters, every x and every order; all directive words of length <= 9 over 3 letters for H4; random
eBWT multisets. Stop when H1-H6 are each proved, refuted or bounded.

**Source pins.** FZ: S. Ferenczi and L. Q. Zamboni, Clustering and Arnoux-Rauzy words, arXiv:2305.18986 (Adv. Appl. Math. 153
(2024)), freely available; read 2026-12-08: Definition 2 (sec. 3.1, p. 6), Proposition 12 and Corollary 13 (sec. 3.4, pp. 12-13).
CPM: G. Fici, G. Romana, M. Sciortino, C. Urbina, On the impact of morphisms on BWT-runs, CPM 2023, LIPIcs 259, paper 10
(open access): Lemma 20 (p. 10:8) is the binary instance bwt(phi(w)) = bwt(w)^R a^{|w|_a} for phi = (ab, a); Theorem 21
(p. 10:9) characterises Sturmian morphisms as the binary morphisms preserving r. Neither states the k-letter, every-order law H1
(as far as read here; wider literature status unknown).

## Run 1 (2026-12-08T02:50Z-03:05Z)

- `check.py` (python3 -I, 4 min 50 s): every hypothesis H1-H6 passes, 0 failures; output in `check.out`. First run compared FZ's
  "clusters" against "some order clusters" by mistake (113,184 spurious mismatches, all for orders whose middle letter is not
  admissible); FZ's Corollary 13 says clustering occurs only for orders with an admissible middle letter, so the comparison was
  corrected to per-order before the recorded run. Perfect-clustering comparison was right in both runs.
- `general_k.py` (2 min 18 s): candidate criterion C (no interior stage) equals the shell criterion and equals clustering for k = 3, 4, 5
  on 20,638,608 pairs; output `general_k.out`. Proof of S4 written afterwards in the law record.
- Verdicts: H1, H2, H3, H5, H6 proved; H4 proved for every alphabet size (S4), extending FZ Cor. 13. Budget held.
