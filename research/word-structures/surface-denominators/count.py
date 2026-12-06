#!/usr/bin/env python3
"""Per-chapter denominators from pinned manuscripts, and locator citations from library/research.

Usage: count.py ACOW.txt APPCW.txt REPO_ROOT   (texts are pdftotext -layout of the pinned ps files)
Frozen rule (see log.md): denominators are the *labelled* items the manuscript itself numbers:
  sections  n.k (k>=1) from the table of contents;
  results   Theorem|Proposition|Lemma|Corollary n.k.m at a line start in the body;
  defs      Definition (ligature-damaged 'De nition') n.k.m at a line start;
  examples  Example n.k.m at a line start;
  problems  n.k.m at a line start inside a 'Problems' block (Chapter n, section n.k).
Numerator (observed, a lower bound on what is documented): distinct labels cited by locator
in library/ and research/ files, attributed to one book by the nearest preceding book token on
the line else the file's only book token.
"""
import re, sys, glob, os, csv, collections

def read(p): return open(p, encoding="utf-8", errors="replace").read().splitlines()

RES = r"(?:Theorem|Proposition|Lemma|Corollary)"
DEF = r"(?:Definition|De\s?nition)"
def denominators(lines, nchap):
    # body starts at the first body 'Proposition 1.' / 'Theorem 1.' style item after the TOC
    sec = collections.defaultdict(set); items = collections.defaultdict(lambda: collections.defaultdict(set))
    tocre = re.compile(r"^\s*(\d+)\.(\d+)\s+[A-Za-z]")
    # the main TOC ends at the first undotted '1.0 Introdu...' body heading; per-chapter
    # mini-TOCs after it are ignored (their sections repeat the main TOC's)
    body_start = next(i for i, l in enumerate(lines)
                      if re.match(r"^\s*1\.0\.?\s+Introdu", l) and ". . ." not in l)
    for l in lines[:body_start]:
        m = tocre.match(l)
        if m and 1 <= int(m[1]) <= nchap: sec[int(m[1])].add(int(m[2]))
    inprob = None
    for i in range(body_start + 1, len(lines)):
        l = lines[i]
        m = re.match(rf"^\s*({RES})\s+(\d+)\.(\d+)\.(\d+)\b", l)
        if m: items[int(m[2])]["results"].add(f"{m[2]}.{m[3]}.{m[4]}"); continue
        m = re.match(rf"^\s*{DEF}\s+(\d+)\.(\d+)\.(\d+)\b", l)
        if m: items[int(m[1])]["defs"].add(f"{m[1]}.{m[2]}.{m[3]}"); continue
        m = re.match(r"^\s*Example\s+(\d+)\.(\d+)\.(\d+)\b", l)
        if m: items[int(m[1])]["examples"].add(f"{m[1]}.{m[2]}.{m[3]}"); continue
        m = re.match(r"^\s*(\d+)\.(\d+)\.(\d+)\s{2,}\S", l)
        if m: items[int(m[1])]["problems"].add(f"{m[1]}.{m[2]}.{m[3]}")
    return sec, items

ITEM = re.compile(r"(Theorems?|Propositions?|Props?\.?|Lemmas?|Cor(?:ollar(?:y|ies))?\.?|Definitions?|Defs?\.?|Examples?|Problems?|Exercises?|Probs?\.?|§|sec\.|Sec\.|section)\s*((?:\d+\.\d+(?:\.\d+)?(?:\s*(?:[-–]|to)\s*\d+\.\d+(?:\.\d+)?)?(?:\s*(?:,|and|&)\s*)?)+)")
def expand(tok):
    out = []
    for part in re.split(r"\s*(?:,|and|&)\s*", tok.strip()):
        m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)\s*(?:[-–]|to)\s*(\d+)\.(\d+)\.(\d+)", part)
        if m and m[1] == m[4] and m[2] == m[5] and 0 <= int(m[6]) - int(m[3]) < 30:
            out += [f"{m[1]}.{m[2]}.{k}" for k in range(int(m[3]), int(m[6]) + 1)]; continue
        m = re.fullmatch(r"(\d+\.\d+(?:\.\d+)?)", part)
        if m: out.append(m[1])
    return out

def cls(word):
    w = word.lower()
    if w.startswith(("theorem", "prop", "lemma", "cor")): return "results"
    if w.startswith("def"): return "defs"
    if w.startswith("example"): return "examples"
    if w.startswith(("problem", "exercise", "prob")): return "problems"
    return "sections"

def citations(root):
    cites = {"cow": set(), "acow": set(), "appcw": set()}  # sets of (class, label)
    unattr = 0
    for p in glob.glob(root + "/library/**/*.md", recursive=True) + glob.glob(root + "/research/**/*.md", recursive=True) + glob.glob(root + "/research/**/*.tsv", recursive=True):
        txt = read(p); full = "\n".join(txt)
        books = set(re.findall(r"\b(appcw|acow|cow)\b", full))
        for l in txt:
            toks = [(m.start(), m[1]) for m in re.finditer(r"\b(appcw|acow|cow)\b", l)]
            for m in ITEM.finditer(l):
                prev = [b for s, b in toks if s < m.start()]
                book = prev[-1] if prev else (next(iter(books)) if len(books) == 1 else None)
                if book is None: unattr += 1; continue
                for lab in expand(m[2]): cites[book].add((cls(m[1]), lab))
    return cites, unattr

if __name__ == "__main__":
    acow, appcw, root = sys.argv[1:4]
    cites, unattr = citations(root)
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["target", "sections", "results", "defs", "examples", "problems", "cited_sections", "cited_results", "cited_defs", "cited_examples", "cited_problems"])
    for book, f, n in (("acow", acow, 13), ("appcw", appcw, 10)):
        sec, items = denominators(read(f), n)
        for ch in range(1, n + 1):
            S = {f"{ch}.{k}" for k in sec[ch] if k >= 1}
            it = items[ch]
            c = cites[book]
            allc = {lab for _, lab in c}
            # a section counts as cited if its own label or any item label inside it is cited
            cs = {s for s in S if s in allc or any(x.startswith(s + ".") for x in allc)}
            row = [f"{book}-{ch}", len(S)]
            for k in ("results", "defs", "examples", "problems"): row.append(len(it[k]))
            row.append(len(cs))
            for k in ("results", "defs", "examples", "problems"): row.append(len(it[k] & {lab for t, lab in c if t == k}))
            w.writerow(row)
    sys.stderr.write(f"unattributed citations: {unattr}\n")
