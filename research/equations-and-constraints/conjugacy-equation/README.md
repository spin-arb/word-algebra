# Investigation: the conjugacy equation xz = zy, made canonical

Claim: `equations-and-constraints--conjugacy-equation` (mechanism `cow:ch1:conjugacy-equation`).
Append-only log.

## Frozen before work (2026-12-05)

**Question.** Lothaire, *Combinatorics on Words* (registry `cow`), Proposition 1.3.4 says that for
x, y ∈ A⁺ the equation xz = zy holds iff x = uv, y = vu, z ∈ u(vu)* for some u, v ∈ A*. The
proposition is an existence statement. Is there a canonical choice of (u, v, k) that turns it
into a bijection, and what follows from that: uniqueness, counting, the structure of the
solution set for a fixed pair (x, y), and transport along morphisms and reversal?

**Hypotheses.** Claims C1–C10 as listed in the docstring of [check.py](check.py), written before
its first run.

**Sources.** `cow-ch1-ms` (sources/representations.tsv), SHA-256
8b0490ebe3029d6143aaac235e9deb8cb1587f56c21882ca6322b8907d4cb076, verified on retrieval on
2026-12-05 and converted locally with Ghostscript `ps2pdf` and `pdftotext`. Neither the PDF nor
its text is committed. Pages used: manuscript pages 7–8 (Section 1.3, Propositions 1.3.1–1.3.4)
and 14–15 (Problems 1.3.1–1.3.5, read only to see whether they state the canonical form; they
do not).

**Accuracy and proof obligations.** Each general claim needs a written proof. Exhaustive checks
are corroborating evidence only. A forward/inverse pair needs both composites verified. Check
the boundary cases x = ε, z = ε, |z| a multiple of |x|, and x = y. Transport claims must state
the class of morphisms and come with a counterexample outside that class.

**Budget.** One session (at most 2 hours of work), exhaustive checks with |x| ≤ 7, |z| ≤ 9 over
{a, b}, |x| ≤ 4, |z| ≤ 6 over {a, b, c}, and 200 random morphisms. No search of the other two
volumes.

## Log

- 2026-12-05. Read cow-ch1-ms pp. 7–8. The proof of 1.3.4 chooses n with n|x| ≥ |z| ≥ (n−1)|x|.
  When |z| is a multiple of |x| this inequality admits two values of n, so the source's
  decomposition is not unique there. Requiring v ≠ ε (equivalently |u| < |x|) removes the
  ambiguity. That requirement is the canonical form adopted here.
- check.py, first run: C1–C9 pass. One defect in the script itself: a malformed C7 line,
  which was a vacuous `or True`, was deleted before the run whose output is recorded below.
  The proposition-level hypotheses were not changed.
- Added C10, the coset law, as a consequence derived after C1–C9 passed. It was proved first,
  then checked. It passes.
- Recorded run (`python3 -I check.py`, Python 3 standard library only): `ALL CHECKS PASS`,
  3380 solutions with nonempty x examined across both alphabets. An erasing witness was found
  among the random morphisms, and the record's minimal witness also behaves as claimed.
- Result: [library/laws/conjugacy-equation.md](../../../library/laws/conjugacy-equation.md).
  Every claim has a written proof.

## Not done, possible next steps

- The free-group form (cow Problem 1.3.1) and the analogous canonical parametrisation of
  x = g y g⁻¹ in the free group, where g ranges over a coset of the centraliser of x.
- Systems: simultaneous conjugacy x_i z = z y_i, and the transport of the coset law to
  equations with constants.
- Whether acow or appcw states the canonical form or the coset law. Not searched (outside
  budget).
