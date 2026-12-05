claim: factorisation-and-periodicity--fine-wilf-extremal
by: claude-code
outcome: done
evidence: library/laws/fine-wilf.md; library/constructions/central-words.md; research/factorisation-and-periodicity/fine-wilf-extremal/{LOG.md,check.py,findings.tsv}

**What was asked:** Prove Fine–Wilf independently, count doubly periodic words exactly and characterise every extremal word, both coprime and gcd-d, with inverse constructions for central words.
**What I found:** Join positions at distances p and q. This period graph is a tree at length p + q − 1 for coprime p, q, so below that it is a forest with c = n − max(0, n−p) − max(0, n−q) components. The words with both periods number exactly k^c, and the gcd case is a sum over residue columns. Extremal words for gcd d are d − 1 constant columns plus a central word on the short column; there are k^d(k−1) of them. The central word z_{h,m} is a rotation coding and is the 2-colouring of the threshold graph. h ↔ w via w ↦ |w|₁ + 1 is a bijection from units mod m to central words of length m − 2. The P10P split has |p| = h⁻¹ − 2 mod m (new and proved; a reversed first guess failed on all 11756 test words).
**What changed:** New records library/laws/fine-wilf.md and library/constructions/central-words.md, and the investigation log, check script and findings. No surface row or tool changed.
**What's next:** Three or more periods (cycles appear below the threshold), the Christoffel-path/Euclid reading of the threshold tree, and deriving the standard pair from the rotation window are all open. The acow §2.2.2 characteristic words would consume this record.
**Caveats:** Equivalence of the period definition with the standard-pair definition of central words is cited from acow Theorem 2.2.11, not re-proved. Locators are manuscript pages; printed pages are unknown. No second reader yet, so standing is source-stated or independently proved, not checked.
**Incidents:** none
**Utility:** 2 | an exact counting law and a three-way dictionary (unit, period pair, palindromic split) for Fine–Wilf extremal words that later Sturmian and periodicity work can compose with
