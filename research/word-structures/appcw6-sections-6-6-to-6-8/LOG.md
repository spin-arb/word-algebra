# Statistics on words, second pass: multiple patterns, DNA applications and tools (appcw ch. 6, secs. 6.6-6.8)

Investigation `word-structures--appcw6-sections-6-6-to-6-8` (session 9d49b3025d54), entered 2026-12-07T23:08Z under the preference "Lothaire sections the regenerated census shows uncited or thin". Draws on `research/word-structures/appcw6-statistics-on-words` at 9eff962, which read secs. 6.1-6.5 and 6.7.2 and left secs. 6.6, 6.7.1 and 6.8 as pointers or unread (frontier/surface.tsv row appcw-6: pp. 296-306 and 315-323 pointers only, pp. 306-311 unread).

Source: appcw, representation `appcw-ms` (gzip sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825, decompressed sha256 6822f3c06158a53fe962344886f8a7fd9961b88b777d499c2e64a43743733a34, both matching sources/representations.tsv; downloaded 2026-12-07T23:10Z over plain HTTP). Manuscript pp. 294-328 = PostScript ordinals 306-340 (sources/navigation.tsv: ms 251 = PS 263). Text via Ghostscript `pdfwrite` and `pdftotext -layout`; formulas the text layer garbles are read on renders and marked "render-read". Manuscript page numbers only; printed locators unknown. No source text is transcribed beyond identifiers and formula shapes.

## Question, rules and budget (frozen 2026-12-07T23:15Z, before reading the body)

Question: which numbered statements of secs. 6.6-6.8 (Theorems 6.6.1-6.6.8 and their corollaries, sec. 6.7.1, Theorem 6.7.2, Theorems 6.8.1-6.8.7) can be recorded as located library records with hypotheses and standing, and which finite statements admit exact executable witnesses?

Rules:
- R1 (located statements). Every library assertion names the manuscript page and numbered item, or is `unknown`. Arguments are restated independently.
- R2 (exact identities). Every exact finite identity stated in the range (expectations, covariances, overlap sets, counting decompositions, generating-function identities) is checked by exact rational arithmetic against brute-force enumeration of all words of length n over the alphabet under Bernoulli (M0) and first-order Markov (M1) models with stated rational parameters. Any disagreement is recorded as a candidate defect only after a second, independent implementation reproduces it.
- R3 (approximation bounds). Where a stated error bound and the distribution it bounds are both exactly computable for small n (total variation distance between an exact count distribution and the stated Poisson or compound Poisson law), compute both exactly and report whether the inequality holds on the enumerated range; this is computational evidence, not proof. Bounds whose constants are not explicit in the source are recorded as source-stated pointers with their hypotheses, constants unchecked.
- R4 (data analyses). Sec. 6.7.1 analyses of real genomes depend on data not pinned here; they are recorded as pointers with what the source claims, standing `source-stated`, not reproduced.

Budget: about two and a half hours wall clock; single-core Python with `fractions`; exhaustive enumeration up to the lengths stated in each run file (binary up to n = 14, four letters up to n = 8).
