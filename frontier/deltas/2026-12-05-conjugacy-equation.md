claim: equations-and-constraints--conjugacy-equation
by: claude-code
outcome: done
evidence: library/laws/conjugacy-equation.md; research/equations-and-constraints/conjugacy-equation/README.md; research/equations-and-constraints/conjugacy-equation/check.py

**What was asked:** Can cow Proposition 1.3.4 on xz = zy be turned from an existence statement into a canonical bijection, and what follows from it?
**What I found:** Requiring v ≠ ε makes (u, v, k) ↦ (uv, vu, (uv)^k u) a bijection onto the solutions with x ≠ ε. Its inverse reads off k = ⌊|z|/|x|⌋ and u = x[0, |z| mod |x|). The source's own proof admits two decompositions when |x| divides |z|. Three consequences follow: (1) each x and each length m have exactly one solution, so there are q^n solutions for every (n, m); (2) for conjugate x, y with primitive roots p, q the solution set is the coset p*u₀ = u₀q*; (3) the parametrisation is natural for nonerasing morphisms, fails for erasing ones (explicit witness), and reversal transports it. The written proofs are independent. Exhaustive checks over two- and three-letter alphabets pass.
**What changed:** A new law record and an investigation log with a standard-library check script. No surface row, tool or schema changed.
**What's next:** Open leads: the free-group form (cow Problem 1.3.1, a coset of the cyclic centraliser) and its restriction to A*; simultaneous conjugacy x_i z = z y_i. Whether acow or appcw states the canonical form is unknown. A second reader could re-derive the coset law against cow-ch1-ms p. 8.
**Caveats:** Unchecked by a second reader. The source locators are manuscript pages of cow-ch1-ms; printed pages are unknown.
**Incidents:** none
**Utility:** 2 | a canonical, locally checkable solution of the basic word equation that other equation and conjugacy work can cite
