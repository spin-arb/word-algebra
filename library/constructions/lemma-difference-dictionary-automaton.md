+++
id = "construction.lemma-difference-dictionary-automaton"
kind = "construction"
notation = "Dictionary: finite set of entries (form f, lemma l, tag t); k(f, l) = |f| - |lcp(f, l)|; code(f, l, t) = k · l[|lcp|:] · '.' · t; out(f) the sorted concatenation of the codes of f's entries; a deterministic automaton over letters with a terminal output function; Moore minimisation with initial classes given by out"
standing = "source-stated (dictionary forms, lookup in time linear in the word, the code of trailing deletions plus appended letters, concatenated outputs on terminal states, merging only equal outputs, about 2000 distinct outputs for the vocabulary, delimiter tokenization by a two-state automaton: appcw-ms pp. 159-166); independently-proved (decoding, output-aware minimisation is the correct quotient, ignoring outputs is unsound, the tokenizer needs an end-of-text flush); computational-evidence (invented 33-entry dictionary; 87381 texts for the tokenizer)"
statement = "A full-form dictionary maps each word form to a finite set of (lemma, tag) pairs. Encoding each pair relative to the form, as 'delete k final letters, append s, tag t', makes the outputs of regularly inflected forms identical across lemmas, so a trie whose terminal states carry the concatenated codes minimises to a small acyclic automaton (a DAWG with outputs) with few distinct output strings. Minimisation must start from the partition by output string: two terminal states are mergeable only if their codes agree, and merging by right language alone returns wrong lemmas. Lookup is a single deterministic traversal plus decoding, linear in the form's length and independent of dictionary size. Before lookup, delimiter-based tokenization is the two-state automaton of letters vs delimiters, registering a word on each letter-to-delimiter switch; as described, it misses a word that ends the text, which an end-of-input flush repairs."
hypotheses = ["letters A and delimiters D disjoint (p. 159)", "the dictionary is finite; k is taken minimal (via the longest common prefix of form and lemma), which reproduces the codes shown in the source's Fig. 3.5 for its examples (e.g. a doubled-consonant -ing form codes as 4 deletions, an e-dropping -ing form as 3 deletions plus 'e')", "the number of distinct outputs (about 2000) is an empirical figure for the source's English tag set, not reproduced here"]
sources = [
  "appcw; appcw-ms; manuscript pp. 159-160; sec. 3.1.2; letters and delimiters; word tokens as maximal occurrences of letter words; two delimiter-token conventions; two-state automaton of Fig. 3.2 registering a token when control shifts from state 1 to state 0",
  "appcw; appcw-ms; manuscript pp. 161-163; sec. 3.1.4; word tags (lemma, part of speech, inflectional features), Fig. 3.3; lexical tagging; electronic dictionary of about a million words; compound words",
  "appcw; appcw-ms; manuscript p. 163; sec. 3.1.4; lookup by tries with outputs at leaves or by transducers, linear in the word and independent of dictionary size; homography makes the transduction non-functional",
  "appcw; appcw-ms; manuscript pp. 163-164; sec. 3.1.4; p-sequential form by postponing differences to terminal outputs (Fig. 3.4); swapping for generation",
  "appcw; appcw-ms; manuscript pp. 164-165; sec. 3.1.4; DAWG approximation (Fig. 3.5): output shifted to terminal states with an integer counting final letters of the form not in the lemma; several outputs concatenated; minimisation merges terminal states only with identical outputs; about 2000 distinct output strings; table of outputs",
  "appcw; appcw-ms; manuscript pp. 165-166; sec. 3.1.4; list, DAWG and lemma dictionary as three forms; maintenance on the lemma form; lacunae, errors, ambiguity",
]
dependencies = ["library/structures/sequential-transducer-hierarchy.md"]
evidence = ["research/transformations-and-realisations/appcw3-symbolic-language-processing/slp.py", "research/transformations-and-realisations/appcw3-symbolic-language-processing/slp.out"]
+++

# Lemma-difference dictionary automata

Printed-edition locators are unknown. Page numbers are the manuscript's running heads. The source's own word table (Fig. 3.3) is not reproduced; the witness uses an invented dictionary with the same mechanics.

## The code (source-stated p. 164-165; decoding independently proved)

For an entry (f, l, t) let c = lcp(f, l), k = |f| - |c| and s = l with its prefix c removed. Then l = f[:|f|-k] · s, so code(f, l, t) = 'k s . t' decodes back to (l, t) from f alone. ∎ The code depends on f and l only through the *change at the end*, so walk/walked and talk/talked receive the same code '2.V:past'. In the invented dictionary (33 entries, 29 forms, 33 distinct (lemma, tag) pairs) the terminal outputs collapse to 12 distinct strings (slp.out section f).

## Minimisation with outputs (independently proved)

Lookup must return out(f) at the end of f. Two states of the trie can be merged in a correct deterministic automaton iff, for every continuation, they either both reject or both accept with the same output, i.e. iff they have the same *output-labelled* right language. Moore refinement started from the partition 'non-terminal / terminal with output o' computes exactly this coarsest congruence; starting instead from 'non-terminal / terminal' computes the right-language congruence of the domain, which merges terminal states with different outputs and returns wrong lemmas. ∎ Invented dictionary: trie 78 states; output-aware minimal automaton 44 states with correct lookup for all 29 forms; output-blind minimisation 27 states with 2 merged terminal states carrying conflicting outputs. With lemmas spelled out in full instead of coded, the outputs are all distinct (29) and minimisation merges nothing (78 states): the code is what makes the DAWG small.

## Tokenization boundary (independently proved; computational evidence)

Word tokens are the maximal factors in A^+ (the source writes A*, but the empty word is not a token). The two-state automaton (state 1 inside a word) registers a token on each 1 -> 0 transition (p. 159-160). A text that ends in a letter ends in state 1 and its last word is never registered. Over all 87381 texts of length ≤ 8 on {a, b, space, full stop}, the rule as stated disagrees with the maximal-factor definition on exactly the 43690 texts ending in a letter (shortest: the one-letter text); adding 'register the pending word if the input ends in state 1' removes every disagreement. The source's examples end in a delimiter, where the stated rule is correct.
