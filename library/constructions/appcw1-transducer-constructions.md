+++
id = "construction.appcw1-transducer-constructions"
kind = "construction"
notation = "a transducer over A, B is an automaton whose edges (p, u, v, q) carry an input word u and an output word v; literal when u, v are letters or eps; a sequential transducer (Q, i, T) has a partial next-state map p.a, an output map p*a in B*, an initial prefix lam and a partial terminal function T: Q -> B*, and realises f(x) = lam (i*x) T(i.x); relations compose left to right, (x, z) in s o t iff (x, y) in s and (y, z) in t for some y; a half-edge is a pair (u, q) in B* x Q; delay(x, y) = (w^{-1}x, w^{-1}y) with w the longest common prefix"
standing = "source-stated (appcw ch. 1, sec. 1.5, appcw-ms pp. 39-50, Problem 1.5.1); computational-evidence (Examples 1.5.6-1.5.14 and the general constructions on all inputs to length 9 and on 600 random sequential transducers or pairs; transducers.out); independently-proved (the two-path counterexample to the printed twinning condition and the corrected initial state of a composed sequential transducer, both below); counterexamples to four printed statements, with repairs"
statement = "The product construction on Q x Q' with three edge kinds (matched letter, eps-output of the first, eps-input of the second) realises the composition of literal transducers; a sequential transducer composed with a sequential transducer is sequential; a functional transducer is equivalent to a sequential one iff it has the twinning property (Choffrut), and ToSequentialTransducer, a subset construction on half-edges with longest-common-prefix extraction, then terminates; sequential transducers are minimised by normalising outputs (each state emits the longest common prefix of its future outputs as early as possible) and then minimising the input automaton with outputs and terminal values in the initial partition."
hypotheses = [
  "the twinning property as printed (for twin paths with loop outputs v', v'': v', v'' conjugate and u'v'v'... = u''v''v''...) is too strong when v' = v'' = eps: it then demands u' = u'', which a sequential function need not satisfy (two-path counterexample below); the standard condition is equality of delays, delay(u', u'') = delay(u'v', u''v''), and the two agree whenever v'v'' != eps",
  "the composition S o S' of sequential transducers must start in (i'.lam, i), where i'.lam is the state S' reaches after reading S's initial prefix lam; the printed initial state (i', i) is right only when lam = eps (counterexample below); the initial prefix lam'(i'*lam) and the transition and terminal formulas are right",
  "normalisation with M[p, q] = lcp of the outputs of all edges p -> q (p. 49) overestimates pi_p when parallel edges or loops have different outputs (p -a|ab-> q, p -b|a-> q, T(q) = a gives aa for the lcp a of {aba, aa}; 86 wrong states in 428 random transducers); the equation must range over edges: Y_p = lcp of {v X_q : (p, a, v, q) an edge} and N_p",
  "Example 1.5.8's composite (right shift with itself) also accepts the one-letter word a, besides the words ending with aa and eps",
  "the termination tests of p. 48 (bounded half-edge labels, equal terminal outputs) presuppose a trim transducer with a literal input automaton; Problem 1.5.1's bound 2n^2 M was not checked",
]
sources = [
  "appcw; appcw-ms; manuscript pp. 39-43; ch. 1, sec. 1.5; relations, inverse and composition (written left to right), Examples 1.5.1-1.5.9, rational relations, transducers, literal and synchronous transducers, the three-kind product construction and ComposeTransducers, the image of a word through Compose({(eps, x)}, R)",
  "appcw; appcw-ms; manuscript pp. 43-45; ch. 1, sec. 1.5; sequential transducers, Example 1.5.10, composition of sequential transducers with its formulas",
  "appcw; appcw-ms; manuscript pp. 45-48; ch. 1, sec. 1.5.1; the twinning property, Example 1.5.11 (circular right shift, Figure 1.34), half-edges, Next, Closure, Lcp, Explore, ToSequentialTransducer, Example 1.5.12, the failure tests",
  "appcw; appcw-ms; manuscript pp. 48-50; ch. 1, sec. 1.5.2; normalisation, the semiring of longest common prefixes with 0, the fixed point of X = MX + N, Example 1.5.13, LongestCommonPrefixArray, NormalizeTransducer, Example 1.5.14",
  "appcw; appcw-ms; manuscript p. 93; ch. 1, Problem 1.5.1 (half-edge length bound, pointed at); Notes p. 97 (Schutzenberger 1977, Choffrut 1977 and 1979, Mohri 1994, Beal and Carton 2001-2002, Weber and Klemm 1995, Breslauer 1998; not consulted)",
]
dependencies = ["library/constructions/appcw1-automata-constructions.md", "library/structures/sequential-transducer-hierarchy.md", "library/constructions/gst-output-shifting.md"]
evidence = ["research/transformations-and-realisations/appcw1-algorithms-on-words/LOG.md", "research/transformations-and-realisations/appcw1-algorithms-on-words/transducers.py", "research/transformations-and-realisations/appcw1-algorithms-on-words/transducers.out", "research/transformations-and-realisations/appcw1-algorithms-on-words/findings.tsv"]
+++

# Transducer constructions of Lothaire III, chapter 1

Printed (2005) locators are unknown; pages are `appcw-ms` manuscript pages. Chapter 3 builds on these definitions (library/structures/sequential-transducer-hierarchy.md); this record keeps the chapter 1 constructions and their defects.

## Composition of literal transducers (pp. 42-43)

Given S over (A, B) and S' over (B, C), literal at least on the output of S and the input of S', the composite has states Q x Q' and three kinds of edges. If p -a|b-> q in S and p' -b|c-> q' in S', there is an edge (p, p') -a|c-> (q, q'). If p -a|eps-> q in S, there is an edge (p, p') -a|eps-> (q, p') for every p'. If p' -eps|c-> q' in S', there is an edge (p, p') -eps|c-> (p, q') for every p. Initial states are I x I' and terminal states T x T'. Then (p, r) -x|z-> (q, s) iff some y has p -x|y-> q and r -y|z-> s, so the composite realises the composition.

Checked on the chapter's examples: the two Fibonacci transducers of Figure 1.29, the circular right shift on words ending in a and its inverse (Figure 1.30), their composite (the identity on words ending in a, plus eps), the right 2-shift (see the hypotheses for its domain), and the image aba of ab under the Fibonacci morphism (Example 1.5.9).

## Sequential transducers and their composition (pp. 43-45)

The output extends as p*(xa) = (p*x)((p.x)*a), and f(x) = lam (i*x) T(i.x). For S over (A, B) and S' over (B, C), the composite has states Q' x Q. It moves by (p', p).x = (p'.(p*x), p.x), outputs (p', p)*x = p'*(p*x), and has terminal function T''(q', q) = (q'*T(q)) T'(q'.T(q)) and initial prefix lam' (i'*lam).

**Correction (independently proved).** S' must read lam before S reads anything, so the composite starts in (i'.lam, i). With the printed initial state (i', i), take S the identity on {a, b} with lam = b, and S' with r0 -a|x-> r0, r0 -b|y-> r1, r1 -a|z-> r1, r1 -b|w-> r1. The printed composite maps a to yx, but S' maps S(a) = ba to yz. With the corrected initial state the formulas agree with f'(f(x)) on 600 random pairs of sequential transducers with random initial prefixes, all inputs of length at most 6.

## Determinisation: twinning and half-edges (pp. 45-48)

ToSequentialTransducer is a subset construction on sets of half-edges (u, q), where u is output already produced on that branch but not yet emitted. At each letter it takes the epsilon-closure of the successors, emits the longest common prefix v of their outputs and erases v from every half-edge. A state's terminal output is the u of its terminal half-edge. On Figure 1.30's left shift it terminates with the two states {(eps, 0)} and {(a, 0), (b, 1)} of Figure 1.35. On the circular right shift of all words (Figure 1.34, initial and terminal states {0, 3}) it does not terminate within 60 states, as the text predicts (Example 1.5.11).

**Twinning.** The text states that a transducer is equivalent to a sequential one iff it realises a function and has the twinning property. The standard twinning property, for twin paths i -u|u'-> q -v|v'-> q and i' -u|u''-> q' -v|v''-> q', is delay(u', u'') = delay(u'v', u''v''). The text writes it as "v', v'' conjugate and u'v'v'v'... = u''v''v''v''...". That form agrees with the standard one when v'v'' is nonempty, but when v' = v'' = eps it requires u' = u''.

*Counterexample (independently proved, and checked):* take edges i -a|a-> q1, q1 -b|eps-> q1, q1 -c|eps-> t and i -a|eps-> q2, q2 -b|eps-> q2, q2 -d|a-> t, with t terminal. It realises the function a b^n c -> a, a b^n d -> a. That function is sequential (i -a|a-> q, q loops on b with output eps, q -c, d|eps-> t), and ToSequentialTransducer terminates on it with 3 states. The twin paths with u = a and v = b at q1 and q2 have u' = a, u'' = eps and v' = v'' = eps, so the printed condition fails while the delays agree.

## Normalisation and minimisation (pp. 48-50)

pi_p is the longest common prefix of the outputs X_p from state p. The normalised transducer has lam' = lam pi_i, p*'a = pi_p^{-1}(p*a) pi_{p.a} and T'(p) = pi_p^{-1}T(p). Minimisation then runs any automaton minimisation from the initial partition "same terminal output and same output on every letter". The vector (pi_p) is the greatest fixed point of an order-preserving map on (B* with 0)^Q, the order being "is a prefix of, with 0 on top". It is the limit of the decreasing iteration from 0.

**Correction.** The map must range over edges: Y_p = lcp({v X_q : (p, a, v, q) an edge} together with N_p). The printed matrix form first collapses all edges p -> q to M[p, q] = lcp of their outputs. This is wrong because lcp(o1 pi_q, o2 pi_q) is in general not lcp(o1, o2) pi_q. Minimal witness: p -a|ab-> q, p -b|a-> q, T(q) = a. Here X_p = {aba, aa} has lcp a, but the printed fixed point gives aa, and the normalised outputs would then be undefined. With the edge form, the fixed point equals the lcp of the outputs on all tested random trim sequential transducers, and normalisation preserves the realised function. Example 1.5.13 is unaffected, because its parallel edges have equal outputs. Its fixed point (eps, b) is reached in one step, the normalised transducer is 0 -a|ab-> 1, 0 -b|a-> 0, 1 -a|ab-> 1, 1 -b|a-> 0 with empty terminal outputs, and minimisation merges the two states into the one-state Fibonacci transducer (Example 1.5.14).
