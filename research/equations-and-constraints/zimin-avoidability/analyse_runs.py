#!/usr/bin/env python3
"""Summarise runs/v2_*.tsv and runs/v3len6_*.tsv: H1 (reducible vs search evidence) and binary indices."""
import csv, glob, collections
rows = []
for f in sorted(glob.glob('runs/v2_*.tsv') + glob.glob('runs/v3len6_*.tsv')):
    rows += list(csv.DictReader(open(f), delimiter='\t'))
by = collections.defaultdict(dict)
meta = {}
for r in rows:
    by[r['pattern']][int(r['k'])] = r['result']
    meta[r['pattern']] = (int(r['vars']), int(r['len']), r['reducible'] == '1')
bad = [p for p, d in by.items() if meta[p][2] and 'avoider60' in d.values()]
print("patterns with search rows:", len(by))
print("H1 contradictions (reducible but a length-60 avoider found):", bad)
red_ok = [p for p, d in by.items() if meta[p][2] and all(v == 'unavoidable_on_k' for v in d.values())]
red_unk = [p for p, d in by.items() if meta[p][2] and 'unknown' in d.values()]
print("reducible patterns, all tried k certified unavoidable by exhaustion:", len(red_ok), "; with some unknown k:", len(red_unk), red_unk)
irr = {p: d for p, d in by.items() if not meta[p][2]}
first = {}
for p, d in irr.items():
    ks = [k for k in sorted(d) if d[k] == 'avoider60']
    first[p] = ks[0] if ks else None
print("irreducible patterns:", len(irr), "with a length-60 avoider at some k:", sum(v is not None for v in first.values()))
print("irreducible without avoider found (index unresolved by this search):", sorted(p for p, v in first.items() if v is None))
# smallest k with avoider, where all smaller k were certified unavoidable (exact index), vs only upper bound
exact = collections.Counter(); upper = collections.Counter()
for p, d in irr.items():
    k = first[p]
    if k is None:
        continue
    if all(d[j] == 'unavoidable_on_k' for j in d if j < k):
        exact[(meta[p][0], k)] += 1
    else:
        upper[(meta[p][0], k)] += 1
print("avoidability index exact (smaller alphabets certified unavoidable): by (vars, index):", dict(sorted(exact.items())))
print("index only bounded above (a smaller alphabet unresolved): by (vars, k found):", dict(sorted(upper.items())))
# binary patterns (words over {a,b}): each normal form with 2 vars or the 1-var forms represent 2 words
two = {p: first[p] for p in irr if meta[p][0] <= 2}
print("binary normal forms index 3:", sorted(p for p, v in two.items() if v == 3))
print("binary normal forms of length >= 6 whose index is not found to be 2:", [p for p, v in two.items() if meta[p][1] >= 6 and v != 2])
