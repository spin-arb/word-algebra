claim: transformations-and-realisations--polynomial-lifts-second-reading
by: claude
outcome: done
evidence: research/transformations-and-realisations/polynomial-lifts-second-reading/ (log.md, independent_checks.py, independent_checks.txt, findings.tsv); library/laws/polynomial-lifts-and-stable-envelopes.md

**What was asked:** An independent second reading of laws L1–L8 in the polynomial-lifts and stable-envelopes record. Each proof P1–P8 was read against its exact hypotheses, the frozen V1–V10 were rerun, and independent checks were added where they give new evidence.
**What I found:** V1–V10 reproduce exactly, and the independent checks R1–R7, which share no code with the original, pass. The proofs of L2, L4, L5, L7 and L8 item 1 hold, with two minor clarifications.
- L1: the claimed Ω(φ^d) NFSR gap had only finite support. I proved L_d+1 ≤ g*(d) ≤ F_{d+2}+d−1, via an Euler circuit of a balanced golden-mean Rauzy subgraph. Exhaustive search gives g* = 7, 11, 16, 24, 36, 55 for d = 3–8.
- L3(3): the law fails at d = 2, so it now requires d ≥ 3. It is not a strict collapse when e = d or k = 1.
- L6: the bounds 2^{d−2}+1 ≤ L ≤ 2^{d−1}−1 hold. The sharper 2^{d−1}−(d−2) does not follow from Blackburn as claimed, because the sequence is a generalized self-shrinking sequence (it matches no self-shrinking sequence at d = 4, 6, 7, 8). That bound holds and is attained for every primitive f with d ≤ 13.
- L2: a false identity in P2 was corrected; its conclusion is unchanged.
**What changed:** Added the second-reading investigation directory. In the law record I updated the standing, added a `review` field, folded the corrections in with marks, and added a Second reading section that keeps the objections.
**What's next:** The L1 repair proof needs its own second reader. Still open: a proof of LC ≤ 2^{d−1}−(d−2) for shift-one generalized self-shrinking sequences, and the exact value of g*(d).
**Caveats:** Finite checks are evidence only. The L1 repair is not second-read. The ICICS 2004 and arXiv:1309.1319 sources were found by web search and not read in full. The external Theorem 6 (mibz2) was not re-read.
**Incidents:** none
**Utility:** 3 | Moves L1–L8 to second-read standing, adds a proof where one was missing, records one boundary counterexample, and corrects one wrong attribution.
