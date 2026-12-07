# appcw ch. 3: symbolic natural language processing

Investigation `transformations-and-realisations--appcw3-symbolic-language-processing`, mechanism `appcw-ch3-symbolic-language-processing`. Append-only.

## Frozen before reading the range (2026-12-07, before any code ran)

**Question.** Which constructions, theorems with hypotheses and transferable arguments of Lothaire III ch. 3 (Symbolic natural language processing, manuscript pp. 155-198) can be recorded as located library records with standing, and which finite or computable statements in it admit executable witnesses checked against a definition-level brute force?

**Source pin.** `appcw`; representation `appcw-ms` (mainappcow.ps.gz, sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825, fetched and re-verified locally 2026-12-07 before use). Chapter 3 is manuscript pp. 155-198, PostScript ordinals 167-210 (sources/navigation.tsv: appcw-3 at 155/167, appcw-4 at 199/211). Converted locally with Ghostscript `pdfwrite` and `pdftotext -layout`; neither the conversion nor any extracted text is committed. Printed (2005) locators are unknown throughout. Many figures (3.6, 3.8-3.20, 3.22-3.31) are images whose content did not survive text extraction; they are pointed at by number only, never reconstructed from guesswork.

**Range and completeness rule.** Read every page 155-198. The chapter has no numbered propositions; its units are definitions, stated characterisations, constructions (often without pseudo-code), worked examples and remarks. The census of units is taken during the read and listed below before records are written. A unit counts as covered when a record or findings row cites it with its manuscript page and either paraphrases it with hypotheses or says why it is only pointed at (linguistic or engineering remark without mathematical content; figure content not extractable).

**Accuracy rule.** Paraphrase only, no transcription. Every assertion carries one standing: source-stated (page and unit), independently-proved (argument written here), computational-evidence (script and output committed), or unknown. A finite check never upgrades a general statement beyond computational-evidence. Where the printed text and a computation or proof disagree, both are recorded with the page, and the extracted text of that page is re-read before a discrepancy is asserted. Linguistic example data from the figures (e.g. the word-tag table of Fig. 3.3) is not copied; witnesses use invented toy data with the same mechanics.

**Executable witnesses.** One script, `slp.py`, standard library only, exhaustive over stated small ranges: (a) generalized sequential transducers: the output-shifting construction of pp. 171-172 under the literal and a repaired reading, on random finite (acyclic) input-wise synchronous transducers; transduction equality against path enumeration and the GST property checked; (b) GST = sequential followed by finite substitution (p. 171), both directions as constructions, checked on random instances; (c) bimachines (pp. 182-184): semantics, commutative product, the definedness criterion of p. 183 against brute-force conflict search, commutativity, associativity, identity, and compilation to a transducer on the Cartesian product of states, all checked on every input word up to a stated length; (d) aligned (X*) intersection versus relational intersection of transducers (p. 180) on a minimal pair; (e) the Zipf derivations (pp. 160-161) checked numerically; (f) the lemma-difference output code and terminal-output-aware minimisation of a dictionary automaton (pp. 164-165) on an invented dictionary; (g) the tokenizer automaton of p. 159-160 against a direct maximal-factor definition, including texts ending in a letter.

**Budget.** About three hours of wall time; no single computation over 10 minutes. Stop on budget with an exact handoff of uncovered units.

## Census of units (taken during the read, before records)

| p. | unit | kind |
|---|---|---|
| 155-156 | levels of language (letter, morpheme, word, sentence); syntagmatic and paradigmatic axes as sets of strings | introduction, no mathematical claim |
| 156-157 | transliteration = segmentation by a finite input code + translation of segments; input code often prefix; non-prefix example (kil/to vs ki/lo) | definitions, example |
| 157 | finite transducer, labels (u : v), input-wise literal, input-wise synchronous, realised transduction; regular expression in A* x B* iff finite transducer | definitions, recalled theorem (ch. 1) |
| 157-158 | sequential transducer (one initial state, synchronous, input-deterministic, initial and terminal outputs); realises word functions; minimisable | definition, recalled facts |
| 158 | terminal outputs needed when input code not prefix; alignment adjusted by shifting labels; Fig. 3.1 | remark, figure |
| 158 | normalisation transducer size of order of the total length of the input code | engineering estimate |
| 158-159 | ambiguous transliteration (target more informative); Korean/Japanese Chinese characters | remark |
| 159-160 | tokenization: letters A and delimiters D disjoint; word tokens maximal occurrences of A* factors; two delimiter-token conventions; two-state automaton Fig. 3.2, register token on 1 -> 0 | definition, construction |
| 160 | tokenization by possible word-start positions (Thai) recognised by a transducer | remark |
| 160-161 | Zipf law n_r = n_1 / r^a; r_n = (n_1/n)^{1/a}; count between n and n+1 (3.1.2), ~ n_1/n^2 for a = 1; hapax count proportional to n_1^{1/a}; N = n_1 H_R ~ n_1 ln R; empirical disagreement listed | law, derivations, empirical remarks |
| 161-163 | word tags (lemma, part of speech, inflectional features); lexical tagging; electronic dictionary; compound words; local grammars forward-referenced | definitions |
| 163 | lookup by trie or transducer in time linear in the word, independent of dictionary size | complexity claim |
| 163 | homography: dictionary transduction not a function, so no sequential transducer; p-sequential transducer (at most p terminal outputs per terminal state); ambiguous transducer = distinct paths with the same input label; p-sequential is unambiguous | definitions |
| 163-164 | making a dictionary transducer p-sequential by postponing differences to terminal outputs; then a variant of ToSequentialTransducer; Fig. 3.4 | construction (sketched) |
| 164 | swapping input/output gives a generation dictionary, which can be made p-sequential provided the dictionary is finite | claim |
| 164-165 | DAWG with outputs: output = (number of trailing letters to delete, string to append, tag); several outputs concatenated at a terminal state; minimisation merges terminal states only when their outputs agree; about 2000 distinct outputs for the whole vocabulary (Fig. 3.5) | construction, empirical figure |
| 165-166 | list / DAWG / dictionary of lemmas as three forms; maintenance on the lemma form | remark |
| 166 | lexical lacunae, errors, ambiguity; error-tolerant lookup; German compounds; Unitex, Fig. 3.6 | remarks |
| 166-168 | morphological analysis; agglutinative languages; stems and affixes; canonical forms; generation | definitions, example |
| 168-170 | transducer for English suffix morphology (Fig. 3.7); state-labelled "graph" form (Fig. 3.8) of the same expressive power | example, notation |
| 169-170 | ambiguous transducers cannot in general be traversed input-deterministically; p-sequential fails for agglutinative languages (blow-up) | claim |
| 170-171 | method 1: determinise and minimise as an automaton over X subset of A* x B* (Fig. 3.9); residual ambiguity only between edges with distinct outputs | construction |
| 171 | generalized sequential transducer (finite initial/terminal output sets; synchronous; edges with same origin and input have the same end); realised iff sequential transduction composed with a finite substitution; input-deterministic traversal | definition, characterisation |
| 171-172 | method 2: output-shifting construction via factorisations L_{p,a} = M N, M in B*, N in B*Q; prefer long M; terminates if the transduction is finite, otherwise not certain (Fig. 3.10) | construction |
| 172 | swapping input/output for generation, same methods | remark |
| 172-174 | combinatorial constraints as an automaton at the underlying level (Fig. 3.11); morphological changes as a transducer (Fig. 3.12); apply then intersect, or precompose: restrict the output of R to L by composing with the identity of L (a variant of automaton intersection) | constructions |
| 174-175 | dependence on the stem dictionary; marks on stems; the automaton as an output restriction | remark |
| 175 | three ways of combining separate descriptions | overview |
| 175-177 | cascades: composition of transductions (Figs. 3.13-3.16); default input @ and copy output @; composition not commutative; global transduction invariant under re-alignment of one stage; precomposition not necessarily faster; some stages commute | construction, remarks |
| 177 | overlapping application sites uv, vw: rules need an interpretation of overlaps | remark |
| 178 | literal alignment; alignment as a subset of X* for finite X in A* x B*; literal = subset of ((A u eps) x (B u eps))* | definitions |
| 178-180 | two-level morphology: the aligned pairs as an intersection of regular languages over X (Figs. 3.17-3.20, default @, sink state) | construction |
| 180 | intersection over X* is not intersection of relations in A* x B*; intersection of regular relations need not be regular | claims |
| 180 | composition and intersection orthogonal and combinable | remark |
| 180-181 | two-level rule formalism (symbol, left context, right context) compiled to transducers | notation (formula on p. 181 is a figure-like display, pointed at) |
| 181-182 | bimachine: left and right deterministic automata, output function gamma; semantics; Fig. 3.21 | definition, example |
| 182 | realised by a bimachine iff regular and a function | characterisation (recalled) |
| 182-183 | "applies" / "does not apply"; commutative product when two bimachines never apply at the same position; commutative, associative, identity neutral; finite product defined iff pairwise defined | construction, laws |
| 183 | readable-rule conventions: terminal-state-dependent table, applied set I, contexts A*L and A*R (mirror of R given); Fig. 3.22 | conventions |
| 183-184 | product of rules defined iff A*L1 n A*L2, A*R1 n A*R2, I1 n I2 not simultaneously nonempty; tested automatically | criterion |
| 184 | bimachines are functional; variation via composition with finite substitutions (dream: three auxiliary symbols); generation is the natural direction; analysis by compiling to a transducer on the Cartesian product of states and swapping | constructions |
| 184-186 | phonetic variations; Spanish c -> theta rule (Fig. 3.23); dictionary needed for English/French; word-boundary deletion and its reversal | remarks, example |
| 186 | automaton of analyses (acyclic); footnote 5: the state order of an acyclic automaton need not be a lattice | definition, remark |
| 187 | weighted automata over a semiring K, terminal weight function, path weight product; Markov chain special case; max-product path selection; weights from a corpus | definitions |
| 187-189 | word-bag model; statistical engineering approaches and their constraints (corpus size, context size, tag set) | remarks |
| 188 | cross-reference "section 3.1.1 about Zipf's law" | internal reference |
| 189-190 | linguistic patterns as finite automata (Fig. 3.25), local grammars (Fig. 3.26) | definitions |
| 190 | matching: compile, determinise, match at each text position | construction |
| 191-192 | automata invoking sub-automata; non-recursive invocation equivalent to one finite automaton by substitution, with size explosion (about 100 automata to a 50-Mb automaton); matching keeps sub-automata separate | construction, empirical figure |
| 192 | recursive invocation: equivalent context-free grammar, one variable per automaton, finitely many productions each; RTN | construction |
| 192-193 | parsing with RTNs; parameterised RTNs and tables of syntactic properties | remarks |
| 193 | open problems: selectional constraints | open problems (linguistic) |
| 193-194 | finite automata vs context-free grammars controversy; eliminating recursion by cycles for terminal embeddings and bounded central embedding depth | remark, construction sketch |
| 194-196 | lexical ambiguity reduction: acyclic automaton of analyses intersected with constraint automata (Figs. 3.29-3.31); intersection associative and commutative so constraints accumulate in any order; weighted alternative | construction, law |
| 196-197 | notes (Saussure ... Mohri, Pereira and Riley) | bibliography |
| 198 | blank | - |

## Attempt 1: witnesses and records (2026-12-07)

Ran `python3 -I slp.py > slp.out` (about 3 minutes; output committed). Extracted text of pp. 159-160, 161, 172, 183-184 and 188 re-read before any discrepancy was recorded.

Results (details in findings.tsv):

- GST characterisation (p. 171) proved both ways and checked on 500 random GSTs; an explicit rational relation with no GST.
- Output-shifting construction (pp. 171-172): sound and terminating on acyclic input when the out-edges of the q_e are *copied*; the printed 'replacing' reading loses paths (1917 of 3000 preserved; hand witness); does not terminate on the GST-less relation a^n -> {b^n, c^n}.
- Bimachines (pp. 181-184): product laws, exactness of the three-intersection test with its suffix-comparability reduction, compilation to an unambiguous transducer; no exception in any range.
- Two-level vs relational intersection (p. 180): minimal strict example; non-closure of relations by the a^n b^m pair.
- Zipf (pp. 160-161): derivations exact under the idealised law; the hapax-proportion conclusion needs a = 1; cross-reference typo on p. 188.
- Dictionary DAWG (pp. 164-165): code and output-aware minimisation proved; output-blind minimisation unsound; tokenizer needs an end-of-input flush.
- RTNs (pp. 190-194): substitution and grammar translation spelled out; bounded-depth recursion elimination is a strict under-approximation.

Records: library/structures/sequential-transducer-hierarchy.md, library/constructions/gst-output-shifting.md, library/constructions/bimachine-commutative-product.md, library/laws/aligned-intersection-and-cascades.md, library/laws/zipf-rank-frequency-consequences.md, library/constructions/lemma-difference-dictionary-automaton.md, library/structures/recursive-transition-network.md.

Coverage under the completeness rule: every census unit is cited by a record with its page. Pages cited: 155-197 (43 of 44; p. 198 is blank). Pointed at only, not developed: the engineering and linguistic remarks of pp. 158-159, 165-166, 187-189, 192-193 (no mathematical claim), the two-level rule display of p. 181, and the content of the image figures 3.6, 3.8-3.20, 3.22-3.31 (not extracted; never reconstructed). Not done within budget: a sequentialisation (ToSequentialTransducer) witness for the non-prefix transliteration example; weighted-automaton algorithms (deferred by the source to ch. 4).
