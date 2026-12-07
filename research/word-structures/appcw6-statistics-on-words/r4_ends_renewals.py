"""R4: end-effect bounds (6.4.10), (6.4.11), (6.5.4) and the renewal mean (6.5.1),
appcw-ms pp. 262, 282-283, 291-294. Exact rationals by enumeration."""
from itertools import product
from fractions import Fraction as F
from words import periods, principal, occ, clumps, renewals
from chains import CHAINS

out, nf, nc = [], 0, 0
def A(w, ch):
    return sum(ch.prob(w[:p] + w) for p in principal(w)) / ch.prob(w)

for ch in CHAINS:
    lmax = 4 if len(ch.alpha) == 2 else 3
    nmax = 10 if len(ch.alpha) == 2 else 6
    for l in range(2, lmax + 1):
        for tw in product(ch.alpha, repeat=l):
            w = ''.join(tw)
            mu = ch.prob(w); mut = (1 - A(w, ch)) * mu
            for n in range(l, nmax + 1):
                # window: positions -l+2 .. n+l-1 -> string index 0..; position x is index x+l-2
                L = n + 2 * l - 2
                off = l - 2
                p10 = F(0); p11u = F(0); p54 = F(0)
                EI = [F(0)] * (n - l + 2)
                for s, pr in ch.texts(L):
                    o = occ(s, w)                    # 1-based in s; text position = j - off - 1 + 1
                    pos = [j - off - 1 for j in o]   # text positions (1-based) since s[0] is position -l+2
                    inside = [x for x in pos if 1 <= x <= n - l + 1]
                    # (6.4.10): finite-text clumps vs infinite-clump starts in [1, n-l+1]
                    cl_all = []  # chains over all occurrences in window
                    for x in pos:
                        if cl_all and x - cl_all[-1][-1] < l: cl_all[-1].append(x)
                        else: cl_all.append([x])
                    Ninf_t = sum(1 for c in cl_all if 1 <= c[0] <= n - l + 1)
                    fin = clumps(s[off + 1:off + 1 + n], w)
                    if len(fin) != Ninf_t: p10 += pr
                    # (6.4.11): union of left-straddle and right-straddle events
                    left = any(c[0] < 1 and any(1 <= x <= n - l + 1 for x in c) for c in cl_all)
                    right = any(1 <= c[0] <= n - l + 1 and any(x > n - l + 1 for x in c) for c in cl_all)
                    if left or right: p11u += pr
                    # (6.5.4) and E(I_i): finite text only
                    txt = s[off + 1:off + 1 + n]
                    rn = renewals(txt, w)
                    if len(rn) != len(fin): p54 += pr
                    for i in rn: EI[i] += pr
                b10 = (l - 1) * (mu - mut); b11 = 2 * (l - 1) * (mu - mut)
                b54 = (n - 2 * l + 1) * (l - 1) * mu ** 2 / ch.prob(w[0])
                nc += 3
                if p10 > b10: nf += 1; out.append('(6.4.10) %s %s n=%d P=%s > %s' % (ch.name, w, n, p10, b10))
                if p11u > b11: out.append('(6.4.11) union exceeds bound (undecided) %s %s n=%d %s > %s' % (ch.name, w, n, float(p11u), float(b11)))
                if p54 > b54 and n >= 2 * l - 1: nf += 1; out.append('(6.5.4) %s %s n=%d P=%s > %s' % (ch.name, w, n, float(p54), float(b54)))
            # (6.5.1): E(I_i) for the largest n, versus mu/Q(1)
            Q1 = 1 + sum(mu / ch.prob(w[:l - p]) for p in periods(w))
            muR = mu / Q1
            dev = [(i, EI[i] - muR) for i in range(l + 1, n - l + 2) if EI[i] != muR]
            if dev:
                out.append('(6.5.1) %s %s: E(I_i) != mu/Q(1) at i=%s (max |dev| %.3g); first i>l values %s' % (
                    ch.name, w, [i for i, _ in dev], max(abs(float(d)) for _, d in dev),
                    [str(EI[i]) for i in range(l + 1, min(l + 4, n - l + 2))]))
print('R4: %d bound cases, %d refuted' % (nc, nf))
for x in out: print(' ', x)
