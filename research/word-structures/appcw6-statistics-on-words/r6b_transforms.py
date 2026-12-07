"""R6 refinement (added after r6_sbh.py showed the literal three-obstruction test is not sufficient):
non-unique recoverability iff some single rotation or transposition produces a DIFFERENT word."""
from itertools import product, combinations
from collections import Counter, defaultdict
from r6_sbh import spectrum

def transforms(s, l):
    t, n = l - 1, len(s)
    tup = [s[i:i + t] for i in range(n - t + 1)]
    out = set()
    if tup[0] == tup[-1]:
        for j in range(1, n - t + 1):
            out.add(s[j:] + s[t:j + t])
    pos = defaultdict(list)
    for i, x in enumerate(tup): pos[x].append(i)
    for x, v in pos.items():
        for i1, i2, i3 in combinations(v, 3):
            out.add(s[:i1 + t] + s[i2 + t:i3 + t] + s[i1 + t:i2 + t] + s[i3 + t:])
    for x, vx in pos.items():
        for y, vy in pos.items():
            if x == y: continue
            for i1, i2 in combinations(vx, 2):
                for j1, j2 in combinations(vy, 2):
                    if i1 < j1 < i2 < j2:
                        out.add(s[:i1 + t] + s[i2 + t:j2 + t] + s[j1 + t:i2 + t] + s[i1 + t:j1 + t] + s[j2 + t:])
    return out

if __name__ == '__main__':
    bad = Counter(); ex = {}; tot = 0; spec_bad = 0
    for alpha, nmax in (('ab', 13), ('abc', 8)):
        for l in (2, 3, 4):
            for n in range(l, nmax + 1):
                cls = defaultdict(list)
                for tt in product(alpha, repeat=n):
                    s = ''.join(tt); cls[spectrum(s, l)].append(s)
                for v in cls.values():
                    for s in v:
                        tot += 1
                        T = transforms(s, l)
                        spec_bad += sum(1 for u in T if spectrum(u, l) != spectrum(s, l))
                        pred_nonunique = any(u != s for u in T)
                        if pred_nonunique != (len(v) > 1):
                            k = (alpha, l, 'pred nonunique' if pred_nonunique else 'pred unique')
                            bad[k] += 1; ex.setdefault(k, (s, v[:4]))
    print('words tested %d; transforms changing spectrum %d; disagreements %d' % (tot, spec_bad, sum(bad.values())))
    for k, c in bad.items(): print(' ', k, c, ex[k])
