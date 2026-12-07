# Free copies of Lothaire I (Combinatorics on Words), chapters 2 to 11

Investigation `explore--cow-free-sources`, mechanism `surface:cow-2-11-free-copies`. Campaign lead 4 of docs/campaigns/2026-12-07.md. Base: origin/master 1b3845d.

## Frozen rule and budget (written before searching)

- **Admissible**: a copy retrievable without login, payment, loan or institutional access, hosted by a chapter author, the editors of an author's collected works, the publisher as open access, or a public repository with an open-access status. Controlled digital lending (borrow-only scans) and Google Books previews are not free copies. Unofficial uploads are excluded and not followed.
- **Identity check**: before pinning, the bytes are retrieved, hashed, and the first and last chapter pages viewed: chapter number, title and printed page numbers must match the publisher's chapter page range.
- **Budget**: the author directory of the existing pins; the Internet Archive's metadata API; the publisher's chapter pages for access status; one search per chapter author (or pair) plus two general searches; the authors' institutional pages that the searches surface. About an hour of work; stop there and record the rest as an obstruction.
- **Not done here**: no text is transcribed or committed. Section titles in the counts below are navigation facts from a public table of contents, used only for counts.

## Result

Two of the ten chapters have an admissible free copy; eight have none within the budget.

| row | chapter (author per publisher) | free copy | identity check |
|---|---|---|---|
| cow-8 | The Critical Factorization Theorem (M.-P. Schützenberger) | `cow-ch8-scan`, a scan in the online collected works of Schützenberger on the Berstel host | 10 PDF pages: title page of the 1983 Addison-Wesley edition, then chapter 8 on printed pp. 153-161 (viewed p. 153 heading "Chapter 8 ... 8.1 Preliminaries" and p. 161 ending with the Notes) |
| cow-10 | Rearrangements of Words (D. Foata) | `cow-ch10-scan`, on Foata's institutional page (pub43), linked from his publication list | 31 PDF pages: printed pp. 184-212 (chapter heading and 10.1 on p. 184) plus two pages of chapter references, numbered to 214 |
| cow-2, 3, 4, 5, 6, 7, 9, 11 | Berstel-Reutenauer; Pin; Pirillo; Perrin; Sakarovitch-Simon; Reutenauer; Choffrut; Cori | none found | see searches.tsv |

Also pinned, as navigation context only: `cow-toc-1997`, a library catalogue's scan of the title page and contents of the Cambridge 1997 printing (4 pages). It gives the section structure of every chapter.

## Observations (standing: observed from the pinned bytes and the publisher pages on 7 December 2026)

1. **Two paginations.** Cambridge Core's chapter metadata for the 1997 edition (DOI 10.1017/CBO9780511566097) gives chapter 8 as pp. 153-161 and chapter 10 as pp. 184-212, which agree with the 1983 scans. The contents page of the 1997 printing (`cow-toc-1997`) gives chapter 7 at p. 145, chapter 8 at p. 155, chapter 9 at p. 164, chapter 10 at p. 186 and chapter 11 at p. 215, two pages later from chapter 7 on (chapter 6 agrees at p. 105 in both). Which printing Cambridge Core's PDFs follow, and where the two pages enter, is unknown. The Schützenberger collected-works bibliography gives the chapter as pp. 145-153, matching neither; unknown why. Locators from the scans are therefore given as "1983 printing" pages, never as 1997 pages.
2. **Edition relation.** sources/README.md asks for 1997 locators by default. The scans are of the 1983 printing; the 1997 printing is described by its own preface as a reprint with minor corrections. What changed in chapters 8 and 10 is unknown.
3. **Publisher access.** Every chapter page on Cambridge Core reads "Get access" (checked for the book listing, chapter 2 and chapter 8). No chapter is open access.
4. **Internet Archive.** The 1983 edition exists as `combinatoricsonw0000loth`, status borrowable/print-disabled only: excluded by the rule.
5. **Sakarovitch-Simon (cow-6).** A University of São Paulo repository record (item 002941272) is reported by a search engine to carry a green open-access version. The repository refused or reset every connection on 7 December 2026 (two curl attempts, one fetch: 503). Unknown; the nearest next step.

## Section-level denominators (from `cow-toc-1997`, counting numbered sections, excluding Notes and Problems)

cow-2: 5 (2.0-2.4); cow-3: 6 (3.0-3.5); cow-4: 4 (4.0-4.3); cow-5: 5 (5.0-5.4); cow-6: 4 (6.0-6.3); cow-7: 4 (7.0-7.3); cow-8: 3 (8.1-8.3); cow-9: 10 (9.0-9.9, where 9.9 is titled Problems; 9 without it); cow-10: 7 (10.1-10.7); cow-11: 5 (11.0-11.4). Page denominators (1983 printing, chapter start to the page before the next chapter, as in the surface-page-denominators rule): cow-8 9 pages (153-161), cow-10 29 pages (184-212). The other chapters have publisher page ranges but no free copy to read them in.

## What remains

- cow-6: retry the São Paulo repository record and, if it serves an open-access file, apply the identity check and pin it.
- Chapters 2, 3, 4, 5, 7, 9, 11: no admissible copy. An author asked directly could host one; that is outside this programme's authority and is not done.
- No library record yet cites a page of the two new copies. They are now readable for an ordinary investigation (critical factorisation already has records drawing on acow; the Foata transformations connect to acow ch. 11 and ch. 10 records).
