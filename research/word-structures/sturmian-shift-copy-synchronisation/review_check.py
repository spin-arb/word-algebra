#!/usr/bin/env python3
"""Independent definition-based second-reader checks; no producer imports."""
from itertools import product
from functools import lru_cache


def period(w):
    return next(p for p in range(1, len(w) + 1)
                if all(w[j] == w[j-p] for j in range(p, len(w))))


@lru_cache(None)
def runs(w):
    out = set()
    for a in range(len(w)):
        for b in range(a + 2, len(w) + 1):
            p = period(w[a:b])
            if b - a < 2*p:
                continue
            if a and w[a-1] == w[a-1+p]:
                continue
            if b < len(w) and w[b] == w[b-p]:
                continue
            out.add((a,b,p))
    return out


def extend(w, a, b):
    left = 0
    while a-left > 0 and w[a-left-1] == w[b-left-1]:
        left += 1
    right = 0
    while b+right < len(w) and w[a+right] == w[b+right]:
        right += 1
    return a-left, b-left, left+right


def check_small():
    pairs = breaks = eligible = 0
    for n in range(1, 10):
        for bits in product('ab', repeat=n):
            w = ''.join(bits)
            rr = runs(w)
            for y in range(n):
                for x in range(y+1,n):
                    for length in range(1,n-x+1):
                        if w[y:y+length] != w[x:x+length]:
                            continue
                        pairs += 1
                        anchors = []
                        for a,b,p in runs(w[y:y+length]):
                            for side,cut in [(0,a),(1,b)]:
                                if not 0 < cut < length:
                                    continue
                                breaks += 1
                                for start in [y,x]:
                                    assert any(r[side] == start+cut and r[2] == p for r in rr)
                                anchors.append((y+cut,x+cut))
                        if anchors:
                            eligible += 1
                            target = extend(w,y,x)
                            assert all(extend(w,a,b) == target for a,b in anchors)
    print('All binary texts length <= 9:', pairs, 'copy pairs;', breaks,
          'interior break witnesses;', eligible, 'eligible copies; 0 failures')


def check_examples():
    cases = [
        ('aabaaabaabaaabaaabaabaaabbabaabaaabaaabaabaa',5,26,18,4,7,28),
        ('ababaababaabababaababaabababbbabaabababaababaab',6,29,18,5,12,35),
        ('abaababaabaababaababaabaababaababbababaabaababaababaabaa',3,34,22,3,5,36),
    ]
    for w,y,x,length,p,a,b in cases:
        assert w[y:y+length] == w[x:x+length]
        rr = runs(w)
        assert any(r[0] == a and r[2] == p for r in rr)
        assert any(r[0] == b and r[2] == p for r in rr)
        assert extend(w,a,b) == (y,x,length)
        print('Worked example:', len(w), 'letters; left breaks', (p,a,b),
              'recover', extend(w,a,b), '; runs', sorted(r for r in rr if r[0] in (a,b) and r[2]==p))


def check_global_run_claim():
    a,b = 'a','ab'
    while len(b) < 100:
        a,b = b,b+a
    f = b[:100]
    # Fibonacci p_2=3, i_3=6. The record incorrectly used the prefix bound globally.
    witness = next((a,b,p) for a,b,p in sorted(runs(f)) if p == 3 and b-a > 6)
    a,b,p = witness
    print('Counterexample to global prefix-run bound: f[%d:%d]=%s; least period=%d; length=%d > i_3=6' %
          (a,b,f[a:b],p,b-a))
    assert (a,b,p) == (5,14,3)


if __name__ == '__main__':
    check_small()
    check_examples()
    check_global_run_claim()


def check_mersenne_witness():
    # Additional reproduction of the already recorded corrected K10 witness.
    prev, current = 'b', 'a'
    lengths = [1]
    level = 0
    while len(current) < 5000:
        level += 1
        d = [3,1,1][level-1] if level <= 3 else 7
        prev, current = current, current*d + prev
        lengths.append(len(current))
    w = current[:5000]
    starts, pos = [], 1
    while pos < len(w):
        starts.append(pos)
        lo,hi = 0,min(pos-1,len(w)-pos)+1
        while hi-lo > 1:
            mid = (hi+lo)//2
            if w.find(w[pos:pos+mid],1,pos) >= 0:
                lo = mid
            else:
                hi = mid
        pos += max(1,lo)
    for cuts in [(11,20,38,74),(74,142,278,550),(550,1035,2005,3945)]:
        ix = starts.index(cuts[0])
        assert tuple(starts[ix:ix+4]) == cuts
    print('Corrected known-boundary Mersenne witness [3,1,1,7,7,...], k=1:',
          'three exact shifted doubling levels; 0 failures')


if __name__ == '__main__':
    check_mersenne_witness()
