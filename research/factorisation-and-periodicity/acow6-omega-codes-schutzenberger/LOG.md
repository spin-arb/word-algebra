# acow ch. 6, second half: ω-codes, ζ-codes, three-element codes and Schützenberger's theorem

Investigation `factorisation-and-periodicity--acow6-omega-codes-schutzenberger`, mechanism `acow6-secs-6-3-6-to-6-4-and-problems`. Draws on (provenance only) `library/laws/hull-rank-chain.md` and `library/constructions/free-hull.md` at 3dfaabc.

## Source pin

acow, representation `acow-ms` (livre.ps.gz, sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e, re-fetched from the registered URL and re-verified 2026-12-08). Converted locally with Ghostscript `ps2pdf` and `pdftotext -layout`; neither bytes nor extracted text are committed. Chapter 6 starts at manuscript p. 173 = PostScript page 183 (offset 10 throughout the chapter, checked on the running heads of pp. 184-202). Manuscript page numbers only; printed (2002) locators unknown. Everything recorded is paraphrase.

## Bounded question (frozen before reading the range in detail)

The surface row acow-6 cites 15 of 30 pages; the uncited pages are 187-197 and 200-202 (computed 2026-12-08 over every `library/**/*.md` locator naming an acow page). They contain: sec. 6.3.2 (Hypothesis 6.3.7, Lemma 6.3.8, Proposition 6.3.9, Lemmas 6.3.10-6.3.12, Remark 6.3.13, the proof of Proposition 6.3.6), sec. 6.3.3 (Corollary 6.3.14, Proposition 6.3.15, Examples 6.3.16-6.3.17), sec. 6.4 (Theorem 6.4.1 with its proof, Examples 6.4.2-6.4.4), Problems 6.1.1-6.1.5 (p. 197-198), 6.3.1-6.3.6, 6.4.1-6.4.2 (pp. 199-200) and the Notes (pp. 200-202).

Question: which of these statements carry over as reusable laws with exact hypotheses; which finite claims admit executable witnesses; which are only located.

**Completeness rule.** Every numbered item on pp. 187-197 and 200-202 is inventoried in `items.tsv` with page, standing and what this investigation did with it (record / witness / pointer). Problems are source-stated statements; any solution here carries its own standing.

**Accuracy rule.** Every assertion carries one of: source-stated (with page), independently-proved (argument given in the record), computational-evidence (script and run named, finite domain stated), unknown. Finite enumeration never upgrades a general statement beyond computational-evidence.

**Decision procedures (frozen before running).** For finite X ⊆ A⁺:
- *code / ω-code:* two independent implementations: (i) the dangling-suffix graph (state = the word by which one factorisation is ahead; an edge for every word of X read by the lagging side), X a code iff ε is unreachable from the initial residuals, an ω-code iff moreover no cycle is reachable; (ii) the product of the prefix automata of xX^ω and yX^ω over pairs x ≠ y, X not an ω-code iff some product language is infinite. They must agree on every set tested; the certified-free-hulls `is_omega_code` is a third, read-only comparison.
- *Amb_X* (finite-word definition, p. 186): Pref(xX^ω) ∩ Pref(yX^ω), recognised by the product automaton. "Amb_X = Pref(σ) for a unique infinite σ" is tested as: the product language is infinite and the subset automaton has at most one outgoing letter at every reachable state.
- *number of infinite words with two factorisations starting differently:* the trimmed dangling graph with letter-labelled edges; at most one such word iff its subset automaton never branches (König's lemma on a finitely branching prefix-closed language).
- *maximality of a finite code:* completeness (every word is a factor of X*), tested by the subset construction of the factor automaton of X*; cross-checked against Kraft equality Σ k^{-|x|} = 1. Problem 6.4.1 (p. 200) states maximal ⇔ complete for rational codes; Kraft equality as a characterisation of maximal finite codes is standard theory of codes outside the pinned source (pointer only, used here only as a cross-check).

**Budget.** At most 3 h wall time; enumeration domains capped at binary total length ≤ 16 and ternary ≤ 10 for 3-element sets, binary words of length ≤ 4 for maximal codes; a run longer than 20 min is cut and the domain reduced, with the reduction recorded.

## Attempts

(appended below)

### 2026-12-08, attempt 1 (about 01:00-01:50Z)

- Read pp. 184-202 in the local conversion. The Greek letters dropped by the text layer were identified from context and the figures' labels: ζ-codes (consistent with library/laws/hull-rank-chain.md), σ_X for the unique ambiguous word (Figures 6.12-6.16 label it σX). Inventory: `items.tsv`, with every numbered item on pp. 186-202.
- `codes.py`: the frozen decision procedures. Methods (i) and (ii) are asserted equal on every call. The certified-free-hulls `is_omega_code` was compared in every sweep (key M). `hulls.hull(X, "zeta")` from that investigation, read-only, gives Y_ζ for the Theorem 6.3.4 check.
- s1 `examples.py` → `runs/s1-examples.txt`: all 19 example checks pass.
- s2 `sweep.py` → `runs/s2-sweep.txt`. The first version took 50 s at Card 3, L ≤ 9 because the Lemma 6.3.10 check was quadratic. It was replaced by the equivalent adjacent-pair test (every pairwise lcp of a finite set is the lcp of some lexicographically adjacent pair), recorded in the script. Final domains are within the frozen caps. Zero failures.
- s3 `many4.py` → `runs/s3-many4.txt`. The first version enumerated all 4-subsets of 2 046 words, which was hopeless; it was killed before any output and replaced by enumeration by exact total length. Least total length 9, 8 codes.
- s4 `schutz.py`. The first run's printout called its examples "smallest", but they were the first five in search order. It was rerun with corrected wording and added checks (reversal ω ⇔ suffix, ζ ⇔ bifix, Card-3 prefix-or-suffix). Domains are binary ℓ ≤ 4 and ℓ ≤ 5 (background), and ternary ℓ ≤ 2, 3.
- s5 `prob611.py` → `runs/s5-problem-6-1-1.txt`.
- s6 `devolder.py` → `runs/s6-devolder.txt`. The reduction (θ purely periodic ⇔ some p^ω doubly factorised, for non-ω three-element codes) is proved in the record and cross-checked per code. One web search (standard mode) for the conjecture's later status found Devolder, Latteux, Litovsky and Staiger 1994 ("Codes and infinite words") and Karhumäki's three-element results, but no statement of resolution. Status: unknown.
- Verdict: rule satisfied. Every numbered item of the range is inventoried with a treatment; no failures; caveats in findings.tsv.
- s4 binary ℓ ≤ 5 was cut at the frozen 20-minute cap with no output; the recorded domain is reduced to binary ℓ ≤ 4 and ternary ℓ ≤ 3 (runs/s4-schutzenberger-ab5.txt states this).
