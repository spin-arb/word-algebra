import itertools,sys
def lyndon(k,n):
    w=[-1]
    while w:
        w[-1]+=1
        m=len(w)
        if m==n or True:
            yield tuple(w)
        while len(w)<n: w.append(w[len(w)-m])
        while w and w[-1]==k-1: w.pop()
def gen(k,n):
    for w in lyndon(k,n):
        if n%len(w)==0 and len(w)==n: yield w
def bwt(w,key):
    n=len(w); ww=w+w
    rots=sorted(range(n),key=lambda i: [key[c] for c in ww[i:i+n]])
    return [w[i-1] for i in rots]
def r(L): return sum(1 for i in range(len(L)) if i==0 or L[i]!=L[i-1])
k=3
orders=list(itertools.permutations(range(k)))
for n in range(2,13):
    best={}
    for w in gen(k,n):
        rs={o:r(bwt(list(w),{c:o.index(c) for c in range(k)})) for o in orders}
        for o in orders:
            d=rs[o]-rs[(0,1,2)]
            if d>best.get(o,(-99,))[0]: best[o]=(d,w)
    print(n,{''.join('abc'[c] for c in o):best[o][0] for o in orders}, 'rev wit', best[(2,1,0)][1])
