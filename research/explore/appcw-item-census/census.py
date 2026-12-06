#!/usr/bin/env python3
"""Frozen rule: count distinct (chapter, label) numbered items in a gs txtwrite extraction.
A line counts if, after stripping leading space, it begins with a head word then a label N.M or N.M.K
followed by '.' and a space. Heads: full kind names, or ligature-truncated forms (orem, rem, ample, mark,
tion) counted as 'truncated'. Figure/Table/Section are excluded (not mathematical statements).
Usage: census.py appcw.txt"""
import re, sys, collections
KINDS = {"Theorem","Lemma","Proposition","Corollary","Definition","Example","Algorithm","Problem","Conjecture","Exercise","Remark","Fact","Claim","Property"}
TRUNC = {"orem","rem","ample","mark","tion","ma","ition","ollary","gorithm"}
rx = re.compile(r"^\s*([A-Za-z]+)\s+(\d+)\.(\d+)(?:\.(\d+))?\.\s")
seen = {}
for line in open(sys.argv[1], errors="replace"):
    m = rx.match(line)
    if not m: continue
    head = m.group(1)
    if head in KINDS: kind = head
    elif head in TRUNC: kind = "truncated"
    else: continue
    key = (int(m.group(2)), m.group(0).split()[1].rstrip("."), kind if kind != "truncated" else "truncated")
    seen.setdefault((key[0], key[1]), set()).add(kind)
tab = collections.defaultdict(collections.Counter)
for (ch, lab), kinds in seen.items():
    k = sorted(kinds - {"truncated"}) or ["truncated"]
    tab[ch][k[0]] += 1
print("chapter\titems\tbreakdown")
for ch in sorted(tab):
    print(f"{ch}\t{sum(tab[ch].values())}\t" + ";".join(f"{k}={v}" for k, v in sorted(tab[ch].items())))
