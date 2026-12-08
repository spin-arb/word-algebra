"""The placement-correlation matrix K and its strata (frozen definitions in LOG.md).

prob: a function word -> stationary probability of the word (first-order chain).
"""
from fractions import Fraction as F


def placements(x, y):
    """Yield (s, stratum, merged word) for every consistent meeting placement of y relative to x."""
    lx, ly = len(x), len(y)
    for s in range(-(ly - 1), lx):
        lo, hi = min(0, s), max(lx, s + ly)
        buf = [None] * (hi - lo)
        for i, ch in enumerate(x):
            buf[i - lo] = ch
        ok = True
        for i, ch in enumerate(y):
            k = s + i - lo
            if buf[k] is not None and buf[k] != ch:
                ok = False
                break
            buf[k] = ch
        if not ok:
            continue
        e = s + ly - lx
        if s == 0 and e == 0:
            st = 'D'
        elif s >= 0 and e >= 0:
            st = 'F'
        elif s <= 0 and e <= 0:
            st = 'B'
        elif s > 0 and e < 0:
            st = 'I'
        else:
            st = 'O'
        yield s, st, ''.join(buf)


def K(x, y, prob, strata='DFBIO'):
    return sum((prob(m) for s, st, m in placements(x, y) if st in strata), F(0))


def Kplus(x, y, prob):
    return K(x, y, prob, 'DF')


def occurs_strictly_between(m, fam, lo, hi):
    """Does some family word occur in m starting at a position j with lo < j < hi (0-based)?"""
    return any(m[j:j + len(w)] == w for w in fam for j in range(lo + 1, hi))


def clump_rate(fam, prob):
    """H3: y_s = mu(w^s) - sum over principal F-placements s' > 0 of w^s relative to w^r."""
    out = []
    for ws in fam:
        y = prob(ws)
        for wr in fam:
            for s, st, m in placements(wr, ws):
                if st == 'F' and s > 0 and not occurs_strictly_between(m, fam, 0, s):
                    y -= prob(m)
        out.append(y)
    return out
