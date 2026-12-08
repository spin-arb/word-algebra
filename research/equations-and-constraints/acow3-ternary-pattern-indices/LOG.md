# Avoidability index of 3-variable patterns: the five left unknown, then every avoidable one up to length 7 (acow ch. 3)

Investigation `equations-and-constraints--acow3-ternary-pattern-indices` (session ba30386c5a89), entered 2026-12-08 from the preference routine "take one with preference for equations and constraints on words". Draws on `research/equations-and-constraints/zimin-avoidability` (left the avoidability of aabac, aabaca, aabca, ababcb, abbcb unknown) and `research/equations-and-constraints/acow3-universal-avoider` (bounded them by 8 through Corollary 3.2.9). Disjoint from the live holds `word-structures--acow3-binary-patterns` (binary patterns, sec. 3.3.2, Problems) and `construction-discovery--acow3-universal-avoider-morphisms` (Melniuk morphism): this investigation records nothing about binary patterns beyond using Lemma 3.3.1 and Theorem 3.3.3 as source-stated inputs.

Source: acow, representation `acow-ms` (livre.ps.gz, sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e, re-downloaded 2026-12-08 over plain HTTP and hash-matched against sources/representations.tsv). Ghostscript was not available, so the text was read from the PostScript string operands directly (a 30-line extractor, not committed; the Greek variable names come out as ligature glyphs `ff`, `fi`, `fl`, ... and were mapped by position). Manuscript page numbers only; printed locators unknown. Nothing is transcribed beyond pattern words.

## Source reading (frozen 2026-12-08, before any computation)

- p. 108, sec. 3.3.1: avoidability index mu(p): least k with p k-avoidable, infinity if unavoidable; mu is non-increasing for divisibility (p | q implies mu(p) >= mu(q)).
- p. 109, Lemma 3.3.1: aa, aab, aaba, abba, aabb, abab, aabaa, aabab have mu = 3 (divisible by aa, hence 3-avoidable; 2-unavoidable by backtracking), with a table of maximal binary avoiders and counts (aaba: 9 and 91; abab: 18 and 477; aab: 4 and 13).
- pp. 110-111, Theorem 3.3.3: binary patterns have mu in {2, 3, infinity}; the 22 index-3 binary patterns as listed (read and used as in the binary-patterns investigation; its list includes abb and aab); all binary patterns of length >= 6 have mu = 2.
- p. 115, Problem 3.1.2 (exercise statement, source-stated): a simple formula p_1 . p_2 . ... . p_m is avoidable on A iff the pattern p_1 z_1 p_2 ... z_{m-1} p_m with fresh distinct variables z_i is avoidable on A.
- p. 102 (Theorem 3.2.1) and Problem 3.2.1 (p. 116): p is unavoidable iff reducible iff p divides a Zimin word Z_n.
- p. 118, Notes: the ternary classification was started by Nilgens (1991), continued by Cassaigne (1994b) "but is not yet complete"; there is no classification of binary formulas.

## Definitions fixed for the code

Pattern: word over variables; instance h(p) for h non-erasing; u encounters p if some factor of u is an instance. Normal form: variables renamed in order of first occurrence. mu is invariant under renaming and reversal (reverse every avoider). "3-variable pattern" means exactly three distinct variables.

## Frozen rules

R1 (the five, proof). For each of aabac, aabaca, aabca, ababcb, abbcb write c for the isolated variable, p = u c v, and the binary core q: aaba, aaba, aab, abab, abb respectively. Claim mu(p) = 3. Pass when a complete written argument establishes (i) mu(p) <= 3 by divisibility by aa or bb (Lemma 3.3.1 / Thue) and (ii) every infinite binary word encounters p, from the 2-unavoidability of q (Lemma 3.3.1 / Theorem 3.3.3, source-stated) without using Problem 3.1.2 as a black box.

R2 (the five, finite check, independent of R1). Exhaustive depth-first enumeration of binary words avoiding p, by extension with a suffix-instance test. Pass when every search terminates (cap 10^7 nodes); record maximal length, number of avoiders (including the empty word) and one maximal avoider. Also enumerate the cores aab, aaba, abab, abb and record against the Lemma 3.3.1 table; a mismatch is recorded as a finding with the computed value, not repaired.

R3 (extension: every 3-variable pattern of length <= 7). Family: all normal-form words of length 3..7 on exactly three variables (expected count S(3,3)+...+S(7,3) = 1+6+25+90+301 = 423). For each:
 (a) reducible (unavoidable) by the Zimin reduction of `research/equations-and-constraints/zimin-avoidability/zimin.py` (read-only import), cross-checked by divisibility into Z_3 = abacaba; disagreement stops R3 and is recorded.
 (b) For irreducible p: binary exhaustive search as in R2 with cap 2*10^6 nodes and depth cap 400 (cap hit = `unknown`, counted neither way). Termination certifies mu(p) >= 3.
 (c) Upper bounds: p contains a square XX of a nonempty variable word gives mu(p) <= 3 (divisible by aa). p divisible by a binary pattern of mu = 2 under Theorem 3.3.3 (that is, avoidable, not among the 7 unavoidable and not among the 22) gives mu(p) = 2 (standing: rests on source-stated Lemma 3.3.2 / Theorem 3.3.3).
 (d) Verdict per pattern: mu = 3 when (b) terminated and (c) gives <= 3; mu = 2 when (c) gives 2 (then (b) must not have terminated; a terminated search for a mu = 2 pattern stops R3 as a contradiction to be recorded); otherwise the residual is listed with what is known.
 (e) Residual only: binary morphic search: fixed points of uniform binary morphisms of length 2..6 and images of the square-free ternary word mu^omega(a) of Prop. 3.1.1 under binary morphisms with image lengths <= 5; a candidate is accepted as evidence when its 3000-letter prefix avoids p (exhaustive instance check). Standing computational-evidence, never proof. For residual patterns with (b) terminated and no square: ternary exhaustive search (cap 2*10^6) and a long ternary avoider (length 1000) as evidence.
 Also recorded: the number of 3-variable patterns of each length with mu = 2, 3, unknown, infinity.

R4 (literature). After R3's table is frozen, compare with freely available later literature on the ternary classification and on binary formulas (arXiv only). A disagreement is recorded as a finding, the table is not altered.

Budget: 90 minutes single-core CPU in total; C allowed for the searches. Cut runs are reported as cut.

## Deviations (appended; frozen rules above unchanged)

1. avoid.c as first written did not stop when one branch reached the depth cap; it went on exploring sibling branches, so R3's first launch stalled on `aaabc` and was killed before any length-5 row was written (the partial file was overwritten). Fixed so that reaching the depth cap ends the search with status `depthcap` (unknown). R2 was re-run with the fixed binary and its output is identical (R2's searches all terminate, so the cap never fires there).
2. R3 runs the binary searches four at a time in threads (4 cores); results are collected per length before rows are written. No rule changes.
3. R3's second launch stalled for over 15 minutes on `aaabac` and `aaabca`: both are divisible by aaa (mu = 2 by Theorem 3.3.3), so the binary tree is infinite, and the depth-first search was trapped in a large finite subtree below depth 400 where every node costs a deep suffix match. The launch was killed (no length-6 row written). Each search now carries a wall limit: 20 s when a mu = 2 binary divisor already decides the index (the search is then only a consistency check), 300 s otherwise. A search cut by the wall limit is `timeout` and counts as unknown, never as termination.
