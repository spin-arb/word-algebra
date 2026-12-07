# Founding editions and available evidence

The registry identifies the print editions used for ordinary citations. The DOI identifies Cambridge's digital publication. On 5 December 2026 the public Cambridge Core catalogue records and contents were available. An ISBN or DOI identifies a publication and cannot serve as a checksum of a scan or manuscript.

| Registry ID | Print edition | Publisher record |
|---|---|---|
| cow | Addison-Wesley, 1983, ISBN 0-201-13516-7, Encyclopedia of Mathematics and its Applications 17. Corrected Cambridge Mathematical Library edition, 1997, ISBN 9780521599245. Use the latter edition for chapter locators unless otherwise specified. | [Original catalogue](https://books.google.com/books?id=djAoAQAAIAAJ) · [Cambridge](https://doi.org/10.1017/CBO9780511566097) |
| acow | Cambridge University Press, 2002, hardback ISBN 9780521812207, Encyclopedia of Mathematics and its Applications 90. | [Cambridge](https://doi.org/10.1017/CBO9781107326019) |
| appcw | Cambridge University Press, 2005, hardback ISBN 9780521848022, Encyclopedia of Mathematics and its Applications 105. | [Cambridge](https://doi.org/10.1017/CBO9781107341005) |

The advisory surface uses the chapter numbering of these editions, respectively 11, 13 and 10 chapters. Its topic descriptions are navigational. The commissioning journal provides a public concordance. [Chapter concordance and bibliographic leads](https://github.com/lmmx/mibz2/blob/041b343b641768500b85f6309a4435e9e1ff88e0/docs/journal/2026-12-05-algebra-of-computational-structures/word-algebra-research-plan.md)

## Freely available representations

Pages in Jean Berstel's directory on www-igm.univ-mlv.fr offer PostScript for parts or all of the three works. The pages for the later two volumes name the authors of each chapter. On 5 December 2026 their HTTPS endpoint presented a certificate that does not name the host, so verification failed. The same paths were retrieved over plain HTTP. [representations.tsv](representations.tsv) pins every retrieved object by SHA-256 together with its size, transport and observed identity. A digest fixes the bytes obtained. Over an unauthenticated channel, it does not prove authorship.

| Work | Freely available representation | Not established |
|---|---|---|
| cow | Chapter 1 as 17 pages with a TeX output stamp of March 1998, and a separate bibliography. Scans of the 1983 printing of chapter 8 (in Schützenberger's online collected works) and chapter 10 (on Foata's page), and a library scan of the 1997 contents (7 December 2026). | No freely available representation of chapters 2–7, 9 and 11 was found under the rule of research/explore/cow-free-sources/LOG.md. The chapter 1 LaTeX directory returned 403. The 1983 and 1997 printings paginate differently from chapter 7 on, so a scan page is a 1983 locator. |
| acow | A complete manuscript with a title page dated 30 May 2001: 455 pages, 13 chapters in the published order. The author's errata use printed page and line numbers. | Correspondence of pages, numbered items and exercises with the 2002 printing |
| appcw | A complete manuscript with a title page dated 23 June 2004: 575 pages, 10 chapters in the published order. | Correspondence of pages, numbered items and exercises with the 2005 printing |

Both complete manuscripts precede publication. Their internal page numbers end at 445 and 563, while the commissioning journal reports publisher extents of 520 and 628 pages. A manuscript page is therefore not a printed locator. [navigation.tsv](navigation.tsv) gives each chapter's first manuscript page and its PostScript page ordinal, one-based in document order. These positions were checked against chapter headings in a local conversion. Per-chapter files listed on the author pages were not retrieved or pinned.

## Using a representation

Retrieve the registered URL into the ignored `sources/cache/` and compare `sha256sum` with the pin before use. If the bytes differ, register the new object separately and leave existing evidence untouched. Converting PostScript, for example with Ghostscript's `ps2pdf`, produces a local working copy. It does not replace the pinned object. Commit neither source bytes nor extracted full text.

Cite a result as follows: registry ID, representation ID, manuscript page, then chapter, section and the numbered item as it appears there. Add a printed locator only when it has been established from the printed edition. Unknown locators remain unknown. An exercise statement and a proposed solution have separate provenance. Public records contain independently expressed mathematics and ordinary bibliographical provenance. Exclude transcriptions, source files and private access details. Author availability does not grant permission for redistribution.
