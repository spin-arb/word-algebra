#!/usr/bin/env python3
"""Independent review checks; no supplied occurrence locations in either locator.
Post-review examples are regressions, not part of the producer's frozen suite.
"""
from itertools import product, combinations
from math import gcd, ceil


def local_period(text, cut):
    for p in range(1, len(text) + 1):
        if all(text[j] == text[j + p]
               for j in range(max(0, cut-p), min(cut, len(text)-p))):
            return p


def interior_period(text, cut):
    return next((p for p in range(1, min(cut, len(text)-cut)+1)
                 if text[cut-p:cut] == text[cut:cut+p]), None)


def extend(text, first, second):
    a = b = 0
    while first-a > 0 and text[first-a-1] == text[second-a-1]:
        a += 1
    while second+b < len(text) and text[first+b] == text[second+b]:
        b += 1
    return first-a, second-a, a+b


def locate_a(text, scale):
    anchors = [i for i in range(1, len(text))
               if text[i-1:i+1] in ('01', '10') and local_period(text, i) >= scale]
    return {extend(text, a, b) for a, b in combinations(anchors, 2)
            if text[a-1:a+1] == text[b-1:b+1]}


def periodic(text, p):
    return all(text[j] == text[j+p] for j in range(len(text)-p))


def christoffel(n, h):
    return ''.join(str(((j+1)*h)//n - (j*h)//n) for j in range(n))


def intervals(text):
    out = []
    for p in range(3, len(text)):
        for left in range(len(text)-p):
            right = left+p
            while right < len(text) and text[right] == text[right-p]:
                right += 1
            if left and text[left-1] == text[left+p-1]:
                continue
            h = text[left:left+p].count('1')
            if not 0 < h < p or gcd(p,h) != 1:
                continue
            q = pow(h, -1, p)
            if right-left < p+max(q,p-q)-1:
                continue
            if any(periodic(text[left:right], d) for d in range(1,p)):
                continue
            w = christoffel(p,h)
            shifts = [s for s in range(p) if (text[left:left+p]*2)[s:s+p] == w]
            if not shifts:
                continue
            c = left+shifts[0]
            pins = []
            for residue in (c, c+p-q):
                cuts = [t for t in range(left+1,right) if (t-residue)%p == 0]
                pins.append((cuts[0],cuts[-1]))
            out.append((p,h,left,right,pins))
    return out


def locate_b(text):
    hits = set()
    for a,b in combinations(intervals(text),2):
        if a[:2] != b[:2]:
            continue
        for pa,pb in zip(a[4],b[4]):
            for x,y in zip(pa,pb):
                if x != y:
                    hits.add(extend(text,min(x,y),max(x,y)))
    return hits


def main():
    cases = 0
    for size in range(2,9):
        for letters in product('01',repeat=size):
            word = ''.join(letters)
            for cut in range(1,size):
                r = interior_period(word,cut)
                bound = r-1 if r else 10
                # Kill each smaller central square at a newly exposed extreme.
                assigned = {j-cut:v for j,v in enumerate(word)}
                for p in range(1,bound+1):
                    if -p not in assigned:
                        assigned[-p] = '1' if assigned[0] == '0' else '0'
                    elif p-1 not in assigned:
                        assigned[p-1] = '1' if assigned[-1] == '0' else '0'
                lo,hi = min(assigned),max(assigned)
                context = ''.join(assigned.get(j,'0') for j in range(lo,hi+1))
                actual = local_period(context,-lo)
                assert actual == r if r else actual > bound
                cases += 1
    print('R1 simultaneous context extension:',cases,'cases passed')
    text = '011001010010110011001010010110'
    assert (0,15,15) in locate_a(text,5)
    assert (0,15,15) in locate_b(text)
    assert extend(text,8,23) == (0,15,15)
    print('R2 text-only B and text+scale A find (start1,start2,length)=(0,15,15)')
    word='0010100'
    assert len(word)==7 and periodic(word,5) and all(not periodic(word,p) for p in range(1,5))
    assert any(r[:4] == (5,2,0,7) for r in intervals(word))
    example=word+'#'+word
    assert all(example[i:i+7] != example[i+5:i+12] for i in range(len(example)-11))
    print('R3 length-7 period-5 interval is not a standard run; no length-7 distance-5 copy in',example)
    count=0
    for n in range(3,26):
        for h in range(1,n):
            if gcd(n,h)!=1:
                continue
            q=pow(h,-1,n)
            for start in range(n):
                for k in range(1,2*n+1):
                    for residue in (0,n-q):
                        c=sum((start+i)%n==residue for i in range(k))
                        assert k//n <= c <= ceil(k/n)
                        count += 1
    selected=[t for t in range(5,11) if local_period(text,t)>=5]
    assert selected==[5,8,10] and len(selected)/6>2/5
    print('R4 finite per-type floor/ceiling counts:',count,'passed; old density bound fails at 3/6 > 2/5')
    print('TOTAL_FAILURES=0')

if __name__ == '__main__':
    main()
