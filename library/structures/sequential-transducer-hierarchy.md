+++
id = "structure.sequential-transducer-hierarchy"
kind = "structure"
notation = "A input alphabet, B output alphabet; a transducer edge is (p, u : v, q) with u in A*, v in B*; X a finite subset of A* x B*; I(i) initial output set, T(q) terminal output set (terminal iff defined); a finite substitution s maps each letter of an alphabet C to a finite subset of B* and extends to a monoid morphism C* -> finite subsets of B*"
standing = "source-stated (definitions and the two characterisations, appcw-ms pp. 157-158, 163, 171, 182); independently-proved (GST = sequential then finite substitution, both directions; every finite relation is p-sequential; a^n -> {b^n, c^n} is rational but realised by no GST); computational-evidence (both directions of the GST characterisation on 500 random GSTs, all inputs of length <= 6)"
statement = "Ch. 3 of Lothaire III uses a ladder of input-deterministic devices for transductions. A sequential transducer (one initial state, input-synchronous, at most one edge per state and letter, one initial and one terminal output string) realises a word function. A p-sequential transducer allows up to p terminal output strings per terminal state, and so realises finitely-valued relations whose branching is postponed to the end; every finite relation has one. A generalized sequential transducer (GST) allows several edges with the same origin and letter provided they share their end, together with finite initial and terminal output sets; a relation is realised by a GST iff it is a sequential transduction followed by a finite substitution. A bimachine (two deterministic context automata and a letter output table) realises exactly the regular word functions. Input-deterministic traversal is possible for all four; ambiguity in the sense of the chapter (distinct paths with the same input label) is excluded for sequential and p-sequential transducers but not for GSTs."
hypotheses = ["finite transducers, input-wise synchronous (every input label a letter) except where stated", "GST: at most one initial state; 'same origin and same input letter implies same end'", "finite substitution: letterwise finite sets, extended multiplicatively", "the bimachine characterisation is recalled by the source without proof (attributed in the notes to Schutzenberger 1961); not re-proved here"]
sources = [
  "appcw; appcw-ms; manuscript pp. 155-156; sec. 3.0; levels of language and sets of strings (introduction, no mathematical claim recorded)",
  "appcw; appcw-ms; manuscript pp. 156-157; sec. 3.1.1; transliteration as segmentation by a finite input code (often prefix) followed by translation of segments; a non-prefix example; encodings designed for sequential transliteration",
  "appcw; appcw-ms; manuscript pp. 166-170; sec. 3.1.5; morphological analysis and generation as transductions (Fig. 3.7; state-labelled graph form of Fig. 3.8 with the same expressive power); ambiguous morphological transducers cannot in general be traversed input-deterministically, and p-sequential forms explode for agglutinative languages",
  "appcw; appcw-ms; manuscript p. 157; sec. 3.1.1; finite transducer, labels (u : v), input-wise literal and synchronous, realised transduction, regular expressions in A* x B* (recalled from sec. 1.5)",
  "appcw; appcw-ms; manuscript pp. 157-158; sec. 3.1.1; sequential transducer (three properties, initial and terminal outputs), word functions, minimisation (sec. 1.5.2), terminal outputs needed for a non-prefix input code",
  "appcw; appcw-ms; manuscript p. 163; sec. 3.1.4; homography; p-sequential transducer; ambiguous transducer; p-sequential transducers are not ambiguous",
  "appcw; appcw-ms; manuscript p. 164; sec. 3.1.4; the generation dictionary obtained by swapping input and output can be made p-sequential provided the dictionary is finite",
  "appcw; appcw-ms; manuscript p. 171; sec. 3.1.5; generalized sequential transducer and its characterisation as a sequential transduction composed with a finite substitution",
  "appcw; appcw-ms; manuscript pp. 181-182; sec. 3.1.8; bimachine definition and the characterisation 'regular and a function'",
  "appcw; appcw-ms; manuscript p. 196; Notes; sequential transducers from Schutzenberger 1977, p-sequential from Mohri 1994, GST construction adapted from Roche 1997, bimachines from Schutzenberger 1961 (bibliographical provenance only)",
]
dependencies = ["library/constructions/gst-output-shifting.md", "library/constructions/bimachine-commutative-product.md"]
evidence = ["research/transformations-and-realisations/appcw3-symbolic-language-processing/LOG.md", "research/transformations-and-realisations/appcw3-symbolic-language-processing/slp.py", "research/transformations-and-realisations/appcw3-symbolic-language-processing/slp.out"]
+++

# The sequential-transducer ladder of Lothaire III ch. 3

Printed-edition locators are unknown. Page numbers are the manuscript's running heads.

## Definitions (source-stated)

A *finite transducer* over A and B is a finite automaton whose edges carry pairs (u : v), u in A*, v in B*; its *transduction* is the set of labels of successful paths, a relation between A* and B*. It is *input-wise literal* if input labels lie in A ∪ {ε}, *input-wise synchronous* if they lie in A (p. 157). Relations specified by a regular expression over A* x B* are exactly those realised by finite transducers (recalled from ch. 1, p. 157).

1. **Sequential** (pp. 157-158): at most one initial state, synchronous, at most one edge per (state, letter); one output string attached to the initial state and one to each terminal state. Output of w: initial output, then the path's outputs, then the terminal output of the last state. Realises a partial function A* -> B*. Terminal outputs are what makes transliteration from a *non-prefix* input code sequential (p. 158): the decision between two segmentations is delayed to the next symbol or the end.
2. **p-sequential** (p. 163): as sequential, but each terminal state carries at most p output strings. No two distinct paths share an input label, so it is *not ambiguous* in the chapter's sense, yet it realises relations that are not functions (homographs: one form, several tags).
3. **Generalized sequential (GST)** (p. 171): at most one initial state with a finite set I of outputs, synchronous, finite terminal output sets T(q), and edges (p, a : u, q), (p, a : v, r) with the same origin and letter must have q = r. Several outputs may therefore be attached to one (state, letter) step, provided they lead to the same state.
4. **Bimachine** (pp. 181-182): see library/constructions/bimachine-commutative-product.md.

## Characterisations

**GST = sequential followed by finite substitution** (source-stated p. 171; independently proved here).
*Forward.* Given a GST, let O(p, a) be the finite set of outputs on the edges leaving p with letter a (they share the end δ(p, a)). Introduce a fresh letter for each distinct finite set among I, the O(p, a) and the T(q). The sequential transducer with the same states, edges (p, a : [O(p,a)], δ(p,a)), initial output [I] and terminal outputs [T(q)] emits a word of fresh letters; the finite substitution [S] -> S expands it to I · O(p_0,a_1) ··· O(p_{n-1},a_n) · T(p_n), which is exactly the GST's output set on a_1 ··· a_n, because the path through the GST is determined by the input and every choice of edge output is free. *Backward.* Given sequential τ with outputs in C* and finite substitution s, replace each edge (p, a : w, q) by the edges (p, a : x, q) for x in s(w), and set I = s(initial output), T(q) = s(terminal output of q). All new edges from (p, a) end at q, so this is a GST, realising s ∘ τ. ∎ Computational evidence: both constructions agree with path enumeration on 500 random GSTs (≤ 4 states, outputs over {x, y}) for every input over {a, b} of length ≤ 6 (slp.out, section b).

**Finite relations are p-sequential** (source-stated for dictionaries, p. 164; independently proved). Take the trie of the domain; attach to the node of w the set of outputs of w as terminal outputs, with ε on every edge. Then p = maximal number of outputs per input. ∎ This is the trivial p-sequential form; the chapter's point is the *aligned* form in which shared output prefixes travel on edges (Figs. 3.4, 3.5), see library/constructions/lemma-difference-dictionary-automaton.md.

**Bimachines realise exactly the regular functions** (source-stated p. 182, recalled without proof).

## A rational relation outside the GST class (independently proved)

R = {(a^n, b^n), (a^n, c^n) : n ≥ 1} is realised by a two-branch finite transducer but by no GST. On a^n a GST follows a unique state path, so its output set is a product X_0 X_1 ··· X_{n+1} of finite non-empty sets (initial, n edge sets, terminal). If two factors had two elements each, say {u_1, u_2}{v_1, v_2}, the four products would contain at least three distinct words unless |u_1| = |u_2| and |v_1| = |v_2|, which forces u_1 = u_2; so exactly one factor X_i has two elements and all others are singletons. Then b^n = P y S and c^n = P z S with P, S fixed, so P = S = ε and X_i = {b^n, c^n}, all other factors {ε}. Since the GST has finitely many output sets, n is bounded: contradiction for large n. ∎ The source's output-shifting construction does not terminate on this transducer (library/constructions/gst-output-shifting.md), which is consistent with its warning that termination is only certain for finite transductions (p. 172).

## Boundaries

- A sequential transducer with no terminal output functions is the prefix-code case; the non-prefix example of p. 156 (a 5-symbol phoneme sequence segmented 3 + 2, a 4-symbol one 2 + 2) needs at least one symbol of look-ahead, which the terminal output supplies at the end of input.
- 'Ambiguous' in this chapter means *path*-ambiguous (two paths with the same input label), not 'multi-valued': p-sequential transducers are multi-valued yet unambiguous; GSTs may be path-ambiguous (two edges with one origin, letter and end) yet traversable input-deterministically.
