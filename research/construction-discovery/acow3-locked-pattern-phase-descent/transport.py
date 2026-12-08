#!/usr/bin/env python3
"""C4: tagged Toeplitz words T(d, beta): s(dq+j) = q mod d (j < d-1), s(dq+d-1) = beta(s(q)),
w[n] = (n mod d, s(n)).  Checks the two hypotheses of the phase-descent theorem on a prefix
(letter determines position mod d; for every phase r the d-block at dq+r is an injective
function of w[q]) and, as a sanity check only, that every pattern with <= 3 variables and
length <= 6 that is encountered on the prefix with images of length <= 4 is non-locked, while
locked ones are absent there."""
import itertools, sys
from check import AG_locked

def T(d, beta, n):
    s = [0] * n
    for k in range(n):
        q, j = divmod(k, d)
        s[k] = (q % d) if j < d - 1 else beta[s[q]]
    return [(k % d, s[k]) for k in range(n)]

def hyp(w, d):
    assert all(len({k % d for k in range(len(w)) if w[k] == c}) == 1 for c in set(w))
    for r in range(d):
        f = {}
        for q in range((len(w) - r) // d - 1):
            blk = tuple(w[d * q + r: d * q + r + d])
            assert f.setdefault(w[q], blk) == blk, ("not a function", r)
        assert len(set(f.values())) == len(f), ("not injective", r)
    return len(set(w))

def patterns(nv, L):
    seen = set()
    for t in itertools.product(range(nv), repeat=L):
        # normal form: first occurrences in order 0,1,2,...
        m = {}; nf = []
        for x in t:
            m.setdefault(x, len(m)); nf.append(m[x])
        if len(m) == nv:
            seen.add("".join("abcd"[x] for x in nf))
    return sorted(seen)

def encountered(w, p, maxlen=4):
    vs = sorted(set(p)); n = len(w)
    for lens in itertools.product(range(1, maxlen + 1), repeat=len(vs)):
        L = dict(zip(vs, lens)); tot = sum(L[x] for x in p)
        for i in range(n - tot + 1):
            img = {}; pos = i; ok = True
            for x in p:
                seg = tuple(w[pos:pos + L[x]])
                if img.setdefault(x, seg) != seg:
                    ok = False; break
                pos += L[x]
            if ok:
                return (i, lens)
    return None

def main():
    cases = [(2, (0, 1)), (2, (1, 0)), (3, (0, 1, 2)), (3, (1, 2, 0))]
    pats = [p for nv in (1, 2, 3) for L in range(2, 7) for p in patterns(nv, L)]
    for d, beta in cases:
        w = T(d, beta, 1 << 14)
        k = hyp(w, d)
        print("T(d=%d, beta=%s): hypotheses hold on prefix 2^14; %d letters" % (d, beta, k))
        short = w[:300]
        bad = 0; enc = 0; lockedn = 0
        for p in pats:
            e = encountered(short, p)
            lk = AG_locked(p); lockedn += lk
            if e:
                enc += 1
                if lk:
                    bad += 1; print("  LOCKED ENCOUNTER", p, e)
        print("  patterns tested %d (locked %d); encountered on prefix 300 with |h(x)|<=4: %d; locked among them: %d" % (len(pats), lockedn, enc, bad))
    # is T(2,(1,0)) a renaming of w(1)? compare factor counts of length 1..12
    a = T(2, (0, 1), 1 << 14); b = T(2, (1, 0), 1 << 14)
    for L in (4, 8, 12):
        fa = len({tuple(a[i:i + L]) for i in range(len(a) - L)}); fb = len({tuple(b[i:i + L]) for i in range(len(b) - L)})
        print("  factor counts length %d: T(2,id)=%d T(2,swap)=%d" % (L, fa, fb))

if __name__ == "__main__":
    main()
