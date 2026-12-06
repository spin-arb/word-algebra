#!/usr/bin/env python3
"""Frozen rule in LOG.md. Usage: compute.py PAGES_TSV NAVIGATION_TSV"""
import csv, sys
def pages(s):
    out=set()
    for part in s.split(','):
        a,_,b=part.partition('-'); out.update(range(int(a),int(b or a)+1))
    return out
pg=list(csv.DictReader(open(sys.argv[1]),delimiter='\t'))
nav=list(csv.DictReader(open(sys.argv[2]),delimiter='\t'))
start={r['target']:int(r['manuscript_page']) for r in nav}
rep={r['target']:r['representation'] for r in nav}
def span(t):
    w,_,n=t.rpartition('-'); nxt=f'{w}-{int(n)+1}'
    return (start[t],start[nxt]-1) if t in start and nxt in start else None
targets=sorted({r['target'] for r in pg}|set(start), key=lambda t:(t.rsplit('-',1)[0],int(t.rsplit('-',1)[1])))
print('target\tspan\tdenominator\tread_pages\tpointer_only_pages\tpct')
for t in targets:
    read=set();ptr=set()
    for r in pg:
        if r['target']==t:
            (read if r['class']=='read' else ptr).update(pages(r['pages']))
    ptr-=read
    s=span(t)
    if s:
        d=s[1]-s[0]+1
        assert all(s[0]<=p<=s[1] for p in read|ptr),(t,s,sorted(read|ptr))
        print(f"{t}\t{s[0]}-{s[1]}\t{d}\t{len(read)}\t{len(ptr)}\t{100*len(read)/d:.1f}")
    else:
        print(f"{t}\tunknown\tunknown\t{len(read)}\t{len(ptr)}\tunknown")
