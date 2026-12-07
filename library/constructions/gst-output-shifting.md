+++
id = "construction.gst-output-shifting"
kind = "construction"
notation = "Transducer (Q, i, I, E, T), input-wise synchronous; E_{p,a} the edges with origin p and letter a, each e = (p, a : u_e, q_e); L_{p,a} = {u_e q_e} a finite language over B ∪ Q; a factorisation L_{p,a} = M N with M ⊂ B*, N ⊂ B*Q"
standing = "source-stated (construction, preference for long M, termination for finite transductions, possible non-termination otherwise: appcw-ms pp. 171-172); independently-proved (correctness of the copying reading; failure of the replacing reading when some q_e has another in-edge; non-termination on a^n -> {b^n, c^n} via the GST obstruction); computational-evidence (3000 random acyclic transducers: copying reading terminates, yields a GST and preserves the relation in all 3000 for both factorisation strategies; replacing reading preserves it in 1917 of 3000)"
statement = "To turn an input-synchronous transducer into an equivalent generalized sequential transducer (GST), repeatedly pick a state p and letter a whose a-edges lead to different states, factor the set L_{p,a} of 'output then end-state' words as M N, send p on a to a fresh state r with outputs M, and give r a copy of every out-edge (and terminal output) of each q_e, prefixed by the matching remainder from N. Read with copying, every step preserves the relation, and on finite (acyclic) transducers the process terminates in a GST. Read literally ('replacing each edge (q_e, b:w, s)'), the out-edges of q_e are moved rather than copied, which loses every path that enters q_e by another edge; shortest witness below. On infinite transductions the process can run forever, and must when the relation has no GST, e.g. a^n -> {b^n, c^n}."
hypotheses = ["input-wise synchronous transducer with one initial state (alignment already tuned, p. 170)", "N is read as a set of pairs (x, q): the printed 'for all x in N' prefixes the B*-part x of each element x q of N to the out-edges of that q", "termination: the realised transduction is finite (acyclic trim transducer); for cyclic input the source makes no termination claim"]
sources = [
  "appcw; appcw-ms; manuscript p. 170; sec. 3.1.5; ambiguous morphological transducers, why ToSequentialTransducer fails, the two methods applied after input-synchronous alignment; method 1 (determinise and minimise over X ⊂ A* x B*, residual ambiguity only between distinct outputs)",
  "appcw; appcw-ms; manuscript p. 171; sec. 3.1.5; GST definition and characterisation; E_{p,a}, u_e, q_e, L_{p,a} = {u_e q_e}",
  "appcw; appcw-ms; manuscript p. 172; sec. 3.1.5; the three steps (new state r, edges (p, a : v, r) for v in M, replacement of edges (q_e, b : w, s) by (r, b : xw, s) and of T(q_e) by N T(q_e)), longer M preferred, terminates for finite transductions, otherwise not certain; Fig. 3.10 (image, not extracted)",
  "appcw; appcw-ms; manuscript p. 196; Notes; construction adapted from Roche 1997 (provenance only)",
]
dependencies = ["library/structures/sequential-transducer-hierarchy.md"]
evidence = ["research/transformations-and-realisations/appcw3-symbolic-language-processing/slp.py", "research/transformations-and-realisations/appcw3-symbolic-language-processing/slp.out", "research/transformations-and-realisations/appcw3-symbolic-language-processing/findings.tsv"]
+++

# Output shifting to a generalized sequential transducer

Printed-edition locators are unknown. Page numbers are the manuscript's running heads.

## The step (copying reading)

Let p, a have edges e = (p, a : u_e, q_e) with at least two distinct ends. Choose any factorisation {u_e q_e} = M N, M ⊂ B*, N ⊂ B*Q (always possible: M = {ε}, N = L_{p,a}; or M = {c} with c the longest common prefix of the u_e, which is the source's 'longer M is better' in its simplest form).

1. Add a fresh state r.
2. Replace E_{p,a} by the edges (p, a : v, r), v in M. All a-edges from p now end at r.
3. For each element x q of N and each edge (q, b : w, s), add (r, b : xw, s). If q is terminal, add x T(q) to T(r) (r is terminal iff some such q is).

States q_e and their other edges are left as they were; unreachable states can be trimmed afterwards.

**Correctness (independently proved).** A successful path through p --a--> q_e --b--> ... with output u_e w ... is replaced by p --a:v--> r --b:xw--> ... with v x = u_e (since u_e q_e = v x q_e for some v in M, x q_e in N), and conversely every new path p --a:v--> r --b:xw--> s comes from v x q_e in M N = L_{p,a}, i.e. from an old edge with output v x followed by the old edge (q_e, b : w, s). Paths ending at r use T(r) = ∪ x T(q_e) in the same way. Paths not using (p, a) are untouched, because q_e keeps its edges. So the relation is unchanged. ∎

**Termination on finite transductions (source-stated, p. 172; argument here).** Let the transducer be acyclic and let h(q) be the length of the longest path from q. Call (p, a) *bad* if its a-edges have at least two ends. A step on a bad (p, a) changes only the a-edges of p (now all ending at r) and adds r, whose out-edges are copies of out-edges of the q_e; hence the transducer stays acyclic, h(r) ≤ max h(q_e) < h(p), and the only new bad pairs are of the form (r, b), finitely many, each of height h(r) < h(p). So the multiset of heights of bad pairs decreases strictly in the multiset order (one element replaced by finitely many smaller ones), which is well founded: the process stops, and it stops exactly when no pair is bad, i.e. at a GST. ∎ The bound is on termination, not size: the number of created states can grow exponentially with the height.

## The literal 'replacing' reading fails (independently proved; computational evidence)

The printed step replaces each edge (q_e, b : w, s) by the edges from r. If q_e has an in-edge other than those in E_{p,a}, paths through that in-edge lose their continuation. Hand witness (slp.out, section a): edges 0 -a:x-> 1, 0 -a:y-> 2, 0 -b:ε-> 1, 1 -a:ε-> 3, 2 -a:ε-> 3, 3 terminal. The relation is {(aa, x), (aa, y), (ba, ε)}; the replacing reading yields {(aa, x), (aa, y)}, dropping ba. The copying reading yields the full relation and a GST. On 3000 random acyclic transducers (3-7 states, 2-12 edges, outputs over {x, y}), the copying reading preserved the relation in 3000 under both factorisation strategies; the replacing reading in 1917. The replacing reading is sound when no q_e has another in-edge (e.g. on a trie-shaped transducer, the dictionary situation of p. 163).

The printed text also writes 'for all x in N' and 'substitute N T(q_e) for T(q_e)' although N ⊂ B*Q carries state letters; the typed reading used here (and in slp.py) pairs each remainder x with its own q_e and puts the result on T(r).

## Non-termination on infinite transductions

For edges 0 -a:b-> 1, 1 -a:b-> 1, 0 -a:c-> 2, 2 -a:c-> 2 (both 1 and 2 terminal), the relation a^n -> {b^n, c^n} has no GST at all (library/structures/sequential-transducer-hierarchy.md), so no relation-preserving procedure can end in a GST; the construction creates a new state at every step (10, 50 and 200 states at the respective caps, never terminating, slp.out). This sharpens the source's 'not certain to terminate' (p. 172) by an explicit obstruction.

## Relation to method 1 (p. 170)

Determinising and minimising the transducer as an automaton over the finite alphabet X of edge labels leaves at most one edge per (state, (letter, output)) pair, so the residual nondeterminism is between edges with the same letter and *different* outputs (source-stated). Output shifting removes that residue by moving the disagreement to the right until the ends coincide.
