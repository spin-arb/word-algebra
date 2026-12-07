"""C6 p. 304 bounds on P(I^c != Y~) and C7 r-scan independence (p. 269). See LOG.md."""
from fractions import Fraction as F
from itertools import product
from chains import CHAINS
from pat import P, occ, families
from c4c5_clumps_renewals import competing_renewals

def M(ch, wr, wt):
    if wr == wt:
        return F(0)
    return sum(1 / ch.prob(wt[:len(wr) - p]) for p in P(wr, wt))

def declumped(text, w):
    o = occ(text, w)
    return {i for i in o if not any(i - len(w) < j < i for j in o)}

def c6():
    cases = fails = 0
    first = None
    tally = {}
    def note(key, bad, info):
        t = tally.setdefault(key, [0, 0, None])
        t[0] += 1
        if bad:
            t[1] += 1
            t[2] = t[2] or info
    for ch in CHAINS:
        lmax, nmax = (4, 9) if len(ch.alpha) == 2 else (3, 6)
        for q in (2, 3):
            for fam in families(ch.alpha, 2, lmax, q):
                if q == 3 and max(map(len, fam)) > 3:
                    continue
                for n in range(max(map(len, fam)), nmax + 1):
                    T = list(ch.texts(n))
                    data = []
                    for s, pr in T:
                        cr = competing_renewals(s, fam)
                        data.append((pr, {(i, w) for i, w in cr}, {w: declumped(s, w) for w in fam}))
                    anydiff = sum(pr for pr, I, Y in data if any(((i, w) in I) != (i in Y[w]) for w in fam for i in range(1, n + 1)))
                    total = F(0)
                    for w in fam:
                        Smr = sum(ch.prob(x) * M(ch, x, w) for x in fam)
                        root = sum(1 / ch.prob(w[:len(w) - p]) for p in P(w, w))
                        b1 = ch.prob(w) ** 2 * root * Smr
                        b2 = ch.prob(w) * Smr
                        total += (n - len(w) + 1) * ch.prob(w) * Smr * (1 + ch.prob(w) * root)
                        for i in range(1, n - len(w) + 2):
                            p10 = sum(pr for pr, I, Y in data if (i, w) in I and i not in Y[w])
                            p01 = sum(pr for pr, I, Y in data if (i, w) not in I and i in Y[w])
                            for key, val, bd in (('10', p10, b1), ('01', p01, b2)):
                                cases += 1
                                note(key + (' q=1-word-only' if all(M(ch, x, w) == 0 for x in fam) else ''), val > bd, (ch.name, fam, n, i, w, val, bd))
                                if val > bd:
                                    fails += 1
                                    first = first or (key, ch.name, fam, n, i, w, val, bd)
                    cases += 1
                    note('sum', anydiff > total, (ch.name, fam, n, anydiff, total))
                    if anydiff > total:
                        fails += 1
                        first = first or ('sum', ch.name, fam, n, anydiff, total)
    for k, (c, f, i) in sorted(tally.items()):
        print(f'  C6 {k}: {c} cases, {f} violations; first {i}')
    return f'C6: {cases} inequality cases (pointwise 1-0, 0-1 and summed), {fails} violations; first {first}'

def c7():
    cases = fails = 0
    first = None
    for ch in CHAINS:
        lmax, dmax = (3, 6) if len(ch.alpha) == 2 else (3, 4)
        for l in range(2, lmax + 1):
            for w in (''.join(t) for t in product(ch.alpha, repeat=l)):
                cond = lambda s: ch.prob(s) / ch.prob(w)  # P(continuation | w just read), s starts with w
                def ends(s):
                    return [i + l for i in range(len(s) - l + 1) if s[i:i + l] == w]  # end positions (1-based)
                joint, f1 = {}, {}
                for m in range(1, 2 * dmax + 1):
                    for t in product(ch.alpha, repeat=m):
                        s = w + ''.join(t)
                        e = ends(s)
                        if e[-1] != len(s):
                            continue
                        k = len(e) - 1  # occurrences after the first, the last ending exactly at the end
                        if k == 1:
                            f1[m] = f1.get(m, 0) + cond(s)
                        if k == 2:
                            d1 = e[1] - e[0]
                            joint[(d1, m - d1)] = joint.get((d1, m - d1), 0) + cond(s)
                for d1 in range(1, dmax + 1):
                    for d2 in range(1, dmax + 1):
                        cases += 1
                        if joint.get((d1, d2), 0) != f1.get(d1, 0) * f1.get(d2, 0):
                            fails += 1
                            first = first or (ch.name, w, d1, d2)
    return f'C7: {cases} (d1, d2) cases, {fails} failures of P(D1 = d1, D2 = d2) = f(d1) f(d2); first {first}'

if __name__ == '__main__':
    print(c7())
    print(c6())
