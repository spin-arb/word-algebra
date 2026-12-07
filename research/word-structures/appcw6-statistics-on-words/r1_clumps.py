"""R1: clump algebra of appcw-ms sec. 6.2 (pp. 260-264)."""
from itertools import product
from fractions import Fraction as F
from words import periods, principal, occ, clumps, renewals
from chains import CHAINS

fails = []
def check(cond, msg):
    if not cond:
        fails.append(msg)

# (a) source examples p. 260-261
check(periods('gtgtgtg') == [2, 4, 6] and principal('gtgtgtg') == [2], 'gtgtgtg periods')
check(periods('aacaa') == [3, 4] and principal('aacaa') == [3, 4], 'aacaa periods')
T = 'tgaacaaacaacaatagaacaaaa'
check(occ(T, 'aacaa') == [3, 7, 10, 18], 'aacaa occurrences %s' % occ(T, 'aacaa'))
check([c[0] for c in clumps(T, 'aacaa')] == [3, 18] and [len(c) for c in clumps(T, 'aacaa')] == [3, 1], 'aacaa clumps')
check(renewals(T, 'aacaa') == [3, 10, 18], 'aacaa renewals %s' % renewals(T, 'aacaa'))

def Ck(w, k):
    """C_k by the source recursion C_{k+1} = {w^(p) c}."""
    S = {w}
    for _ in range(k - 1):
        S = {w[:p] + c for c in S for p in principal(w)}
    return S

def Ck_def(w, k, alpha):
    """C_k from the definition: words beginning and ending with w whose occurrences
    form a single chain of exactly k consecutive overlapping occurrences."""
    l, out = len(w), set()
    P = periods(w)
    # generate by shift sequences in P (not only principal), then filter by definition
    def gen(c, j):
        if j == k:
            yield c
            return
        for p in P:
            yield from gen(w[:p] + c, j + 1)
    for c in gen(w, 1):
        o = occ(c, w)
        cl = clumps(c, w)
        if c.startswith(w) and c.endswith(w) and len(o) == k and len(cl) == 1:
            out.add(c)
    return out

ALPH = {'bin': ('ab', 9, 12, 6), 'ter': ('abc', 6, 8, 4)}
nwords = 0
for key, (alpha, wl_max, tl_max, w_for_text) in ALPH.items():
    for l in range(1, wl_max + 1):
        for t in product(alpha, repeat=l):
            w = ''.join(t)
            nwords += 1
            Pp = principal(w)
            # (c) disjointness: at most one principal root w^(p) w can end-align
            for p in Pp:
                for q in Pp:
                    if p < q:
                        # both w^(p)w at i-p and w^(q)w at i-q: needs w^(q) suffix-compatible
                        a, b = w[:p] + w, w[:q] + w
                        # aligned at right end: b ends with a ?
                        check(not b.endswith(a), 'E_p not disjoint %s p=%d q=%d' % (w, p, q))
            # (d) C_k recursion vs definition, k <= 4
            for k in range(1, 5):
                rec = Ck(w, k)
                # injectivity: number of principal-shift sequences equals |rec|
                check(len(rec) == len(Pp) ** (k - 1), 'C_k not injective %s k=%d' % (w, k))
                for c in rec:
                    check(len(occ(c, w)) == k and len(clumps(c, w)) == 1, 'C_k word has wrong occurrences %s %s' % (w, c))
                if l <= 7:
                    check(rec == Ck_def(w, k, alpha), 'C_k recursion != definition %s k=%d' % (w, k))
    # (b) pointwise identity (6.2.6), finite text version
    for l in range(1, w_for_text + 1):
        for t in product(alpha, repeat=l):
            w = ''.join(t)
            Pp = principal(w)
            for n in range(l, tl_max + 1):
                for tx in product(alpha, repeat=n):
                    s = ''.join(tx)
                    o = set(occ(s, w))
                    starts = {c[0] for c in clumps(s, w)}
                    for i in range(1, n - l + 2):
                        lhs = 1 if i in starts else 0
                        rhs = (1 if i in o else 0) - sum(1 for p in Pp if i - p >= 1 and s[i - p - 1:i - p - 1 + p + l] == w[:p] + w)
                        check(lhs == rhs, '(6.2.6) %s in %s at %d' % (w, s, i))
print('R1 word checks: %d words, failures %d' % (nwords, len(fails)))
for f in fails[:20]:
    print('  FAIL', f)

# (e) (6.2.7), (6.2.10) exact in stationary chains
def A(w, ch):
    return sum(ch.prob(w[:p] + w) for p in principal(w)) / ch.prob(w)

nf2 = 0; ncase = 0
for ch in CHAINS:
    for l in range(1, 5 if len(ch.alpha) == 2 else 4):
        for t in product(ch.alpha, repeat=l):
            w = ''.join(t)
            mu, a = ch.prob(w), A(w, ch)
            for k in range(1, 4):
                # source: sum over C_k of mu(c) = A^{k-1} mu
                s = sum(ch.prob(c) for c in Ck(w, k))
                ncase += 1
                if s != a ** (k - 1) * mu:
                    nf2 += 1; print('  FAIL sum C_k', ch.name, w, k, s, a ** (k - 1) * mu)
                # k-clump start probability from definition, in a window with margins
                if l >= 2 and l + (k + 1) * (l - 1) <= 9:
                    margin = l - 1
                    L = margin + l + (k + 1) * (l - 1) + margin
                    i0 = margin + 1  # 1-based position of the candidate start
                    tot = F(0); totc = F(0)
                    for s_, pr in ch.texts(L):
                        cl = clumps(s_, w)
                        # a clump starting at i0 that is entirely determined: require its
                        # last occurrence to end before L - margin + 1 (margin ensures maximality is visible)
                        for c in cl:
                            if c[0] == i0:
                                totc += pr
                                if len(c) == k and c[-1] + l - 1 <= L - margin:
                                    tot += pr
                    want_k = (1 - a) ** 2 * a ** (k - 1) * mu
                    ncase += 1
                    if tot != want_k:
                        nf2 += 1; print('  FAIL mu~_k', ch.name, w, k, tot, want_k)
                    if k == 1:
                        ncase += 1
                        if totc != (1 - a) * mu:
                            nf2 += 1; print('  FAIL mu~', ch.name, w, totc, (1 - a) * mu)
print('R1 probability checks: %d cases, failures %d' % (ncase, nf2))
