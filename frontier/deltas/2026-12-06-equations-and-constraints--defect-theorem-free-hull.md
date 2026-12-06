claim: equations-and-constraints--defect-theorem-free-hull
by: claude-code
outcome: done
evidence: library/constructions/free-hull.md; library/laws/defect-theorem-graph-bound.md; research/equations-and-constraints/defect-theorem-free-hull/ (README.md, hull.py, check.py, results.txt, findings.tsv)

**What was asked:** Both founding volumes define the free hull of a finite set of words as an intersection of all free submonoids containing it. Can it be computed with certificates? What normal form, transport and sharpness of the acow Prop 6.2.3 graph bound follow?
**What I found:** Flattening (replace y' = yw by w whenever wY* ∩ Y* ≠ ∅, decided by a finite suffix search that returns the relation) reaches the hull base in at most Lg(X) − Card Alph(X) steps, whatever the choices. Every finite X factors uniquely as a code composed with a hull-full set (H(Z) = B*). A hull-full code is an alphabet. H(θX) = H(θ(H X)) for every morphism, and θ commutes with H for injective θ; X = {a, b} with θ = (aa, aaa) is a counterexample otherwise. The dependency-graph component count never increases along flattening and ends at the rank. It equals the rank when it is ≤ 2 (so for Card X ≤ 3), and is first strict at {a, ab, ba, bb}, which is Lg-minimal over {a, b}. Free rank is subadditive but neither monotone nor submodular. For canonical conjugacy solutions the hull is {u, v} (or t^gcd(i,j) when uv = vu; my first expectation there was wrong and is recorded).
**What changed:** One construction record, one law record and an investigation with a standard-library reference implementation and checks against an independent brute-force hull and Sardinas–Patterson. No surface row, tool or schema changed.
**What's next:** Computing ω- and ζ-free hulls (acow §6.2.2, §6.3) by Büchi-style completion over the same suffix states; Nielsen reduction as the free-group analogue of flattening; worst-case step families.
**Caveats:** Unchecked by a second reader. Locators are manuscript pages of cow-ch1-ms and acow-ms, extracted from PostScript strings; printed pages are unknown. Minimality of the strict example is over {a, b} only.
**Incidents:** none
**Utility:** 3 | turns a non-constructive closure into an exact, certified algorithm with a unique normal form, morphism transport, and a proved refinement and delimitation of acow Prop 6.2.3
