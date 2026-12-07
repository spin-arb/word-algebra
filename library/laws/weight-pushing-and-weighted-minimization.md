+++
id = "law.weight-pushing-and-weighted-minimization"
kind = "law"
notation = "d[q]: shortest distance from q to F, the (+)-sum over paths pi from q to F of w[pi] (x) rho[n[pi]] (4.2.6), including the empty path when q is final; pushing: w[e] <- d[p[e]]^-1 (x) w[e] (x) d[n[e]], lambda[q] <- lambda[q] (x) d[q], rho[q] <- d[q]^-1 (x) rho[q] (4.2.7-4.2.9)"
standing = "source-stated (pushing, Proposition 4.2.4, Theorem 4.2.5, semiring change for deterministic automata, Proposition 4.2.6, appcw-ms pp. 209-213); independently-proved (corrected Proposition 4.2.4(2) and repaired proof of 4.2.6, below); computational-evidence (Figures 4.5(b),(c), 4.6(b),(c) reproduced; path weights preserved on 2599 tropical and 2565 probability instances; the printed 4.2.4(2) fails on every probability instance, the corrected form on none; minimization equivalent and redistribution-invariant on 2747 deterministic tropical instances)"
statement = "Pushing preserves the weight of every accepting path. After pushing, at every state q with d[q] != 0, rho'[q] (+) (sum of outgoing weights) = 1; the printed form (outgoing weights alone sum to 1, Proposition 4.2.4(2)) is false in general: in the probability semiring it fails at every final state with nonzero final weight. For deterministic automata, pushing followed by classical minimization on (letter, weight) pairs yields a minimal deterministic automaton (Theorem 4.2.5); all minimal ones share one topology, so the pushing semiring may be any semiring with the same product, and state-minimal implies transition-minimal (Proposition 4.2.6)."
hypotheses = ["K zero-sum-free and weakly left divisible (p. 209); the arguments here use that each d[q] has a two-sided inverse, as in the tropical, probability, log and (max, x) semirings; the weakly divisible non-cancellative case is unknown here", "d[q] well defined, in K and nonzero: K closed or k-closed (p. 210), e.g. tropical with no negative cycles, probability on acyclic or convergent machines", "distributivity of (x) over the infinite sums defining d (p. 210)", "minimization: input deterministic (p. 211)"]
sources = [
  "appcw; appcw-ms; manuscript pp. 209-211; sec. 4.2.3; eq. 4.2.6-4.2.11; Proposition 4.2.4 with proof; complexity of shortest distances (linear acyclic, Dijkstra-type for tropical, Floyd-Warshall generalisation for closed semirings); Figure 4.5",
  "appcw; appcw-ms; manuscript pp. 211-213; sec. 4.2.4; minimal deterministic weighted automaton; equivalent states; Theorem 4.2.5; complexities; Figure 4.6; non-uniqueness up to weight distribution; pushing in (R+, max, x, 0, 1); Proposition 4.2.6 with proof",
  "appcw; appcw-ms; manuscript p. 224; sec. 4.3.7; tropical vs log pushing in recognition (empirical and conjectural claims)",
  "appcw; appcw-ms; manuscript p. 226; Notes; pushing and minimization from Mohri 1997; shortest distance and k-closed semirings from Mohri 2002",
]
dependencies = ["construction.weighted-determinization"]
evidence = ["research/transformations-and-realisations/appcw4-weighted-transducers/wfst.py", "research/transformations-and-realisations/appcw4-weighted-transducers/wfst.out"]
+++

# Weight pushing and weighted minimization

Printed-edition locators are unknown; page numbers are the manuscript's running heads.

## Pushing (source-stated pp. 209-210)

Pushing redistributes weight towards the initial states without changing the realised function: compute every shortest distance d[q] to the final states, then reweight by 4.2.7-4.2.9. Reweighting is linear; computing d depends on the semiring (linear on acyclic machines; for the tropical semiring a Dijkstra-type bound; for closed semirings such as (R+, +, x) a Floyd-Warshall generalisation, cubic in states, quadratic space). The unweighted transducer normalisation of chapter 1 is a special case.

## Path weights are invariant (Proposition 4.2.4(1), source-stated, proof checked)

Along a path the inserted factors d[n[e_i]] (x) d[p[e_{i+1}]]^-1 cancel, as do d at the two ends against the new lambda and rho. This is the potential (gauge) transformation of a weighted graph by phi = d: any phi with invertible values preserves accepting path weights; d is the choice that normalises. Evidence: every path of length at most 6 keeps its weight on 2599 random trim tropical automata (cyclic) and 2565 random trim acyclic probability automata.

## Stochasticity, corrected (independently proved; computational evidence)

The printed part 2 says the outgoing weights at every state sum to 1 (4.2.11). Its proof expands d[q] as the sum over first transitions e of w[e] (x) d[n[e]], which omits the empty path present when q is final. The correct recurrence is d[q] = rho[q] (+) sum over e in E[q] of w[e] (x) d[n[e]], hence

rho'[q] (+) sum over e in E[q] of w'[e] = d[q]^-1 (x) d[q] = 1.

*Counterexample to the printed form.* One state, initial and final with weight 1, a loop a/(1/2), probability semiring: d = 1 + 1/2 + 1/4 + ... = 2; after pushing the loop keeps 1/2 and the final weight becomes 1/2; the outgoing sum is 1/2. Figure 4.5(c) itself shows the gap: state 3 is final with weight 1 and has no outgoing transitions. On the random samples, some state violates the printed form in all 2565 probability instances and 2219 of 2599 tropical ones (where "sum = 1" means "min = 0"); the corrected form holds in all. The text's own description of Figures 4.5(b)-(c) and 4.6(c) concerns non-final states and is consistent with the corrected form.

## Figures (computational evidence)

Figure 4.5(a) read in the tropical semiring: d = (0, 0, 4, 0) and pushing gives exactly 4.5(b) (d/4, e/5, e/0, f/1). Read in the probability semiring (same numbers as weights, unit final weight): d = (15, 1, 9, 1) and pushing gives exactly 4.5(c) (b/(1/15), c/(5/15), e/(9/15), e/(4/9), f/(5/9), initial 15). Figure 4.6(a) pushed in the probability semiring gives 4.6(b) (initial 459/5, a..e = 1, 2, 3, 20, 25 over 51, then 4/9 and 5/9) and in (max, x) gives 4.6(c) (initial 25, .04, .08, .12, .8, 1, then .8 and 1).

## Minimization (Theorem 4.2.5, source-stated; computational evidence)

For a deterministic automaton: push, then run classical minimization treating each (letter, weight) pair as a letter, with final weights part of the initial partition. Two states are equivalent when the same words lead to final states with the same weights from both; a weighted automaton is minimal when no two states become equivalent after any redistribution of weights (p. 211). Complexity: linear for acyclic inputs, O(|E| log |Q|) in general for the tropical semiring.

Evidence: Figure 4.5(a) minimizes to 3 states (unweighted minimization alone keeps 4: states 1 and 2 merge only after pushing). On 2747 random trim deterministic tropical automata (at most 6 states, 3 letters), the result agrees with the input on all words of length at most 6; applying a random integer potential to the input never changes the number of states or transitions of the result; pushing strictly reduced the minimum in 8 instances.

**Figure 4.5(d) omits two transitions.** The minimal automaton printed there has from state 0 only a/0, b/1, c/5. The minimization of 4.5(a) also has d/4 and e/5 from state 0 to the merged state 1 (the pushed weights of 4.5(b)); without them the words de, df, ee, ef of 4.5(a) are not accepted, so the printed 4.5(d) is not equivalent to 4.5(a). Figure 4.6(b) shows the analogous five transitions correctly. (Rendered page re-read.)

## Changing the pushing semiring (source-stated pp. 212-213)

A deterministic automaton has at most one path per word, so (+) never acts on path weights: pushing may be done in any semiring K' with the same product, and the result is still minimal over K, stochastic in K'. Minimal automata are not unique but share one topology (source-stated; argument not given). Pushing in (max, x) costs a single-source shortest-path computation; the same 7-transition, 3-state topology results from pushing Figure 4.6(a) in either semiring. In recognition, minimization in the log and tropical semirings gives identical sizes with different weight distributions; log pushing is reported to help beam pruning and tropical pushing to slow it, with an explicitly conjectural explanation (p. 224).

## Proposition 4.2.6 (states minimal => transitions minimal)

*Source proof (p. 213).* Take a transition-minimal deterministic B; if two of its states were equivalent, merging them would strictly reduce transitions; so B is state-minimal, and state-minimal automata share their topology.

*Gap.* Merging does not always strictly reduce transitions: in 0 -a-> 1, 0 -b-> 2 with 1 and 2 final sinks of equal weight, merging 1 and 2 keeps 2 transitions (wfst.out). *Repair (independently proved).* Merging two equivalent states of a trim deterministic automaton never increases the number of transitions (the merged state keeps one representative's outgoing transitions, and equivalent trim states have the same outgoing letters). Starting from a transition-minimal B, push it (topology unchanged) and merge until no equivalent pair is left; the result B' has no two equivalent states, which is minimality in the sense of p. 211 (that this coincides with fewest states is part of Theorem 4.2.5), with at most, hence exactly, B's number of transitions; by the shared-topology statement every state-minimal A has that number too.
