"""Independent review oracle; frozen scope in LOG.md, 2026-12-10."""
from itertools import product, combinations
from collections import defaultdict


def primitive(w):
    return all(w != w[:d] * (len(w) // d)
               for d in range(1, len(w)) if len(w) % d == 0)


def local_period(w, i):
    n = len(w)
    return next(p for p in range(1, n + 1)
                if all(w[(i - p + j) % n] == w[(i + j) % n]
                       for j in range(p)))


def anchors(t, r):
    return [i for i in range(r, len(t) - r + 1)
            if all(t[i-p:i] != t[i:i+p] for p in range(1, r+1))]


def find_copies(t):
    """Input is text only. Return maximal equal occurrence intervals, all scales."""
    found = set()
    r = 1
    while 2*r <= len(t):
        buckets = defaultdict(list)
        for c in anchors(t, r):
            buckets[t[c-r:c+r]].append(c)
        for positions in buckets.values():
            for a, b in combinations(positions, 2):
                left = 0
                while a-left > 0 and b-left > 0 and t[a-left-1] == t[b-left-1]:
                    left += 1
                right = 0
                while b+right < len(t) and t[a+right] == t[b+right]:
                    right += 1
                found.add((a-left, a+right, b-left, b+right))
        r *= 2
    return found


def main():
    roots = cuts = 0
    for alphabet, max_n in [('01', 10), ('012', 6)]:
        for n in range(2, max_n+1):
            r = 1 << ((n-1).bit_length()-1)
            for letters in product(alphabet, repeat=n):
                w = ''.join(letters)
                if not primitive(w):
                    continue
                spectrum = [local_period(w, i) for i in range(n)]
                assert all(p == n or p <= (n-1)//2 for p in spectrum), w
                crit = [i for i, p in enumerate(spectrum) if p == n]
                assert len(crit) >= 2, w
                g = max((crit[(j+1) % len(crit)]-crit[j]) % n
                        for j in range(len(crit)))
                length = 2*r+g-1
                for s in range(n):
                    t = ''.join(w[(s+j) % n] for j in range(length))
                    got = anchors(t, r)
                    want = [j for j in range(r, length-r+1)
                            if (s+j) % n in crit]
                    assert got == want and got, (w, s)
                roots += 1
                cuts += n
    print(f'independent spectrum/extraction: roots={roots}, cuts={cuts}, failures=0')
    t = '10' + '00100101'*2 + '111' + '00100101'*2 + '0'
    found = find_copies(t)
    assert (2, 18, 21, 37) in found
    for a, b, c, d in found:
        assert t[a:b] == t[c:d]
        assert a == 0 or t[a-1] != t[c-1]
        assert d == len(t) or t[b] != t[d]
    print(f'raw-text finder: {len(found)} maximal duplicate pairs; includes (2,18,21,37)')
    phrases = []
    start = 0
    while start < len(t):
        longest = 1
        for source in range(start):
            length = 0
            while start+length < len(t) and t[source+length] == t[start+length]:
                length += 1
            longest = max(longest, length)
        phrases.append((start, start+longest))
        start += longest
    expected = [(0,1),(1,2),(2,4),(4,7),(7,9),(9,14),(14,18),(18,21),(21,37),(37,38)]
    assert phrases == expected
    print(f'Example A s-parse: {phrases}; shared interior boundaries=0, aligned whole phrases=0')
    w = '000101'
    t = w*4
    assert all(i in anchors(t, 1) for i in [3, 4, 5])
    assert [t[i] for i in [3, 4, 5]] == list('101')
    assert primitive(w) and max(p for p in [local_period(w,i) for i in range(6)] if p < 6) == 2
    print('wrong-scale triple: (3,4,5), bits 101 suggests n=2, actual n=6; r=1 outside [2,5]')
    print('REVIEW_FAILURES=0')


if __name__ == '__main__':
    main()
