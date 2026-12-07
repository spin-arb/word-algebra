+++
id = "construction.speech-recognition-transducer-cascade"
kind = "construction"
notation = "G: language-model automaton (log semiring); P: pronunciation transducer, words -> phones; C: context-dependency transducer, context-dependent phones -> phones; H: HMM transducer, distributions -> context-dependent phones; O: observation automaton; O * H: application of H to O with acoustic weights; tilde: augmented with auxiliary symbols; Pi_eps: auxiliary symbols replaced by eps"
standing = "source-stated (statistical formulation, n-gram and Katz back-off automata, pronunciation and context-dependency transducers, HMM transducer, cascade and optimisation formulas 4.3.1-4.3.16, appcw-ms pp. 213-225); computational-evidence (context-dependency transducer for two phones: 7 states, 18 transitions as in Figure 4.9; for each of the 255 phone strings of length 0-7 the inverse image is exactly the expected triphone sequence, none for the empty string; Figure 4.7(b) back-off state weights are -ln of unigram frequencies with an end marker)"
statement = "Recognition is ŵ = argmax over w of the sum over d, c, p of P(o|d) P(d|c) P(c|p) P(p|w) P(w) (4.3.4); with the Viterbi approximation (sum replaced by max, i.e. log semiring replaced by tropical) it is the lowest-weight path of Pi2(O * H o C o P o G) (4.3.14). Offline, the integrated transducer N = Pi_eps(min(det(H~ o det(C~ o det(P~ o G))))) (4.3.16) is built, auxiliary symbols #0..#(D-1) (D the maximal homophony degree) making each intermediate determinization possible. The triphonic context-dependency transducer has states (left phone, current phone), reads p_q_r (q between p and r), outputs q and moves to (q, r)."
hypotheses = ["the component models are assumed independent (p. 214)", "n-gram Markov assumption with history length < n (4.3.6)", "failure transitions approximated by eps-transitions in G (p. 217)", "that auxiliary symbols guarantee determinizability is asserted, not proved, in the source (p. 223)"]
sources = [
  "appcw; appcw-ms; manuscript pp. 213-215; sec. 4.3.1; noisy-channel formulation, eq. 4.3.1-4.3.4; footnote 4",
  "appcw; appcw-ms; manuscript pp. 215-217; sec. 4.3.2; n-gram models eq. 4.3.5-4.3.8; Katz back-off eq. 4.3.9; failure transitions; Figure 4.7; footnotes 5-6",
  "appcw; appcw-ms; manuscript p. 217; sec. 4.3.3; pronunciation model; Figure 4.8",
  "appcw; appcw-ms; manuscript pp. 218-219; sec. 4.3.4; triphonic context-dependency transducer definition (Q, I, F, E); Figure 4.9",
  "appcw; appcw-ms; manuscript pp. 219-220; sec. 4.3.5; three-state HMM transducer, Figure 4.10; Gaussian mixtures eq. 4.3.10; cepstral features eq. 4.3.11; Figure 4.11",
  "appcw; appcw-ms; manuscript pp. 220-222; sec. 4.3.6; Viterbi approximation eq. 4.3.12-4.3.13; cascade eq. 4.3.14, Figure 4.12; synchronous beam search; footnote 8",
  "appcw; appcw-ms; manuscript pp. 222-225; sec. 4.3.7; NAB component sizes; auxiliary symbols; eq. 4.3.15-4.3.16; on-the-fly composition for dialog grammars",
]
dependencies = ["construction.weighted-transducer-composition", "construction.weighted-determinization", "law.weight-pushing-and-weighted-minimization"]
evidence = ["research/transformations-and-realisations/appcw4-weighted-transducers/wfst.py", "research/transformations-and-realisations/appcw4-weighted-transducers/wfst.out"]
+++

# The speech-recognition transducer cascade

Printed-edition locators are unknown; page numbers are the manuscript's running heads. This is the chapter's application section; it is recorded for the word constructions it uses, not for its empirical claims.

## Formulation (source-stated pp. 214-215, 220-221)

Bayes' rule turns argmax P(w|o) into argmax P(o|w) P(w). P(o|w) factors through phones p, context-dependent phones c and distribution sequences d, each stage an independent model given as a weighted transducer, so recognition is a sum over middle words of a product: exactly composition (construction.weighted-transducer-composition). The *Viterbi approximation* replaces the sum by its largest term; in negative logs this is the change from the log to the tropical semiring, which leaves topology and weights untouched, and since composition never uses (+), composition is the same in both (footnote 8). Recognition is then a single-source shortest path in W = Pi2(O * H o C o P o G); W is acyclic because O is a chain of observation frames. W is too large to build (the source's estimate: 1000 frames for 10 s times about 10^8 transitions), so a synchronous beam search (Viterbi with non-admissible pruning) is used.

## Components

- **n-gram grammar G** (pp. 215-217). An n-gram model conditions each word on at most n-1 predecessors; the Katz back-off model uses a discounted estimate when c(h w) > 0 and otherwise alpha_h P(w | h'), h' the history without its first word. As an automaton: states are histories, a transition labelled w from h to the history h'w (the de Bruijn-graph pattern) for seen n-grams, and a failure transition to the back-off state, approximated by an eps-transition. Figure 4.7(b) (bigram from "hello bye bye", log semiring): at the back-off state 2 the weights bye/0.693, hello/1.386 and final 1.386 equal -ln 2/4, -ln 1/4, -ln 1/4, the unigram frequencies with an end-of-sentence token, and exp(-w) sums to 1 with the final weight included (computational check, to the printed 3 decimals). The other weights (8.318, 7.625, the negative eps-weights) depend on a discount the chapter does not give: unknown.
- **Pronunciation P** (p. 217). One small weighted transducer per word (Figure 4.8: data, with 2 x 2 pronunciation choices), closure of their union.
- **Context dependency C** (pp. 218-219). For phone set P: states (p, q) with p in P, q in P or eps, plus a start state (eps, C); start (eps, C), final states (p, eps); transitions from (p, Y), Y = q or the start marker, reading the triphone p_q_r, writing q, to (q, r), all weights 0 (log semiring). For P = {p, q}: 7 states and 18 transitions, matching Figure 4.9. Check: for each phone string x_1..x_n (n = 1..7) the paths writing it read exactly the triphone sequence with x_{i-1}, x_i, x_{i+1} (eps at the ends), and the empty phone string has none, since the start state is not final. The inverse transducer is not deterministic: from the start state each phone labels 3 transitions (p. 223); footnote 11 says n-phonic models can be built with a deterministic inverse directly (not reconstructed here).
- **HMM transducer H** (pp. 219-220). Three states per context-dependent phone, each with a distribution, closure of their union; O * H weights distribution d_i at frame o_j by -log d_i(o_j) (Gaussian mixtures over 39-dimensional cepstral features).

The source writes P(c | d) on p. 218 for the phone-to-context-dependent-phone mapping that p. 214 calls P(c | p); and it refers to Figure 4.7 as "Figure 4.3.2" on p. 217. Both are typographical.

## Optimisation (source-stated pp. 222-225)

Building T = H o C o P o G naively is infeasible at the reported sizes and T is highly non-deterministic. Determinize after each composition: det(P~ o G), then C~ composed with it and determinized, then H~ likewise; finally replace auxiliary symbols by eps (4.3.15), with weighted minimization before that last step (4.3.16). P o G need not be determinizable (homophones; even without them the twins property can fail), so each word's pronunciation ends with #0, homophones with #1, ..., at most D symbols; C~ gets self-loops mapping each auxiliary phone to a new auxiliary context-dependent phone, H~ gets D self-loops at its start state. The source asserts, without proof here, that this guarantees determinizability at each step (unknown). The payoff stated: at most about 50 alternatives (distinct phones) per state of det(P~ o G) instead of up to the vocabulary size.

For changing grammars (dialog systems) the components are optimised separately and N is composed on the fly.
