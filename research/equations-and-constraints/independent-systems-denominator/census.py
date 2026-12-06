#!/usr/bin/env python3
r"""Frozen rule: an 'item' of acow ch.13 is a labelled statement at the start of a text line in the
pinned acow-ms (sha256 24d07369...), manuscript pp. 391-416, matching
^(Theorem|Proposition|Lemma|Corollary|Definition|Example|Remark) 13\.N\.M and ^13\.N\.M  (problems).
Text is `gs -sDEVICE=txtwrite` output with leading blanks stripped (ligature 'c' is dropped by the conversion; labels are unaffected).
Usage: census.py ACOW_NORM_TXT  -> TSV on stdout."""
import re,sys
L=open(sys.argv[1],errors='replace').read().split('\n')
s=next(i for i,l in enumerate(L) if l.strip()=="CHAPTER 13")
e=next(i for i,l in enumerate(L) if i>s and l.strip()=="Bibliography")
seen={}
pat=re.compile(r'^(Theorem|Proposition|Lemma|Corollary|Definition|Example|Remark) (13\.\d+\.\d+)\b')
prob=re.compile(r'^(13\.\d+\.\d+) [A-Z]')
for l in L[s:e]:
    m=pat.match(l)
    if m: seen.setdefault((m.group(1),m.group(2)),l[:70])
    else:
        m=prob.match(l)
        if m: seen.setdefault(("Problem",m.group(1)),l[:70])
print("kind\tlabel\tfirst_line_prefix")
for (k,lab),t in sorted(seen.items(),key=lambda kv:(kv[0][1].split('.')[1:] and [int(x) for x in kv[0][1].split('.')[1:]],kv[0][0])):
    print(f"{k}\t{lab}\t{t}")
