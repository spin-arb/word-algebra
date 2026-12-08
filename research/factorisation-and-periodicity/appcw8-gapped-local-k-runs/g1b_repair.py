"""Repair checks after g1.out (rules G3, G5 of LOG.md: a failing printed form is re-run next to a
repaired form). Reading FT only (the one under which g1.out shows every printed bound and Lemma
8.6.1 exact). Repair R1: w' = w[b_i-delta-m_i+4 .. b_i+m_i-1-delta] with every position < 1
replaced by a fresh letter '$' (distinct from '#' and the alphabet), so |w'| = 2m_i - 4 always.
Repair R2: the inverse of Lemma 8.6.2 with the right copy at b_i-m_i+j+p+3 (already shown in g1.out)."""
from collections import defaultdict
import g1_gapped as g
from g1_gapped import report, GR_brute, QS_brute, QS_dc, classify, bounds, parts, READ
from words import words, fib

def window(w, lo, hi):
    return ''.join('$' if x < 1 else w[x - 1] for x in range(lo, hi + 1))

def GR_algorithm_repaired(w, d):
    orig = g.GR_algorithm
    # rerun the pipeline with (d) built on the padded window
    f, b = bounds(w); k = len(f); n = len(w); C = READ['FT']
    base = orig(w, d, 'FT', True)
    extra = set()
    for i in range(1, k):
        li1 = b[i + 1] - b[i]; mi = min(d, li1)
        if mi < 3: continue
        lo = b[i] - d - mi + 4; hi = b[i] + mi - 1 - d
        if lo >= 1: continue          # already handled by the printed construction
        w1 = window(w, lo, hi); w2 = '#' * (mi - 2) + w[b[i] + 1:b[i] + mi - 1]
        for (j, p) in QS_dc(w1, w2):
            s = b[i] - d - mi + 3 + j
            if s >= 1 and w[s - 1:s - 1 + p] == w[s + p + d - 1:s + 2 * p + d - 1]:
                extra.add((s, p))
    # the copying stage must see the new GR' members too: rerun copy over base | extra
    allf = base | extra
    from collections import defaultdict as dd
    starts = dd(set)
    for (s, p) in allf: starts[s].add(p)
    for i in range(2, k + 1):
        st = b[i - 1] + 1; L = b[i] - b[i - 1] - 1
        if L <= 0: continue
        v = w[st - 1:st - 1 + L]
        q = next(q for q in range(1, st) if w[q - 1:q - 1 + L] == v)
        for s in range(st, st + L):
            for p in sorted(starts.get(s - (st - q), ())):
                if s + 2 * p + d - 1 <= st + L - 1: starts[s].add(p)
    return {(s, p) for s in starts for p in starts[s]}

def run():
    tot = bad = 0; ex = None
    for a, N in (('01', 11), ('012', 7)):
        for n in range(1, N + 1):
            for u in words(a, n):
                w = u + '#'
                for d in (3, 4, 5):
                    cl, f, b = classify(w, d, 'FT')
                    for i in range(1, len(f)):
                        li1 = b[i + 1] - b[i]; mi = min(d, li1)
                        mid = {(s, p) for (s, p), c in cl.items() if c[0] == 'GR1' and c[1] == i and c[2] == 'd'}
                        if mi < 3:
                            if mid: bad += 1; ex = ex or (w, d, i, 'm_i < 3 but GR^mid nonempty')
                            continue
                        tot += 1
                        lo = b[i] - d - mi + 4; hi = b[i] + mi - 1 - d
                        w1 = window(w, lo, hi); w2 = '#' * (mi - 2) + w[b[i] + 1:b[i] + mi - 1]
                        img = {(b[i] - d - mi + 3 + j, p) for (j, p) in QS_brute(w1, w2)}
                        if img != mid:
                            bad += 1; ex = ex or (w, d, i, sorted(mid), sorted(img))
    report('R1 [FT] Lemma 8.6.2 with the window padded by a fresh letter left of position 1: GR^mid_i = image of QS(w\', w\'\') (%d (w, delta, i))' % tot, bad == 0, str(ex) if ex else '')
    # how many failures in g1 were exactly the lo < 1 windows
    cnt = 0
    for a, N in (('01', 11), ('012', 7)):
        for n in range(1, N + 1):
            for u in words(a, n):
                w = u + '#'
                for d in (3, 4, 5):
                    cl, f, b = classify(w, d, 'FT')
                    for i in range(1, len(f)):
                        li1 = b[i + 1] - b[i]; mi = min(d, li1)
                        if mi >= 3 and b[i] - d - mi + 4 < 1 and any(c[0] == 'GR1' and c[1] == i and c[2] == 'd' for c in cl.values()):
                            cnt += 1
    print('INFO (w, delta, i) with a nonempty GR^mid_i and printed window start b_i-delta-m_i+4 < 1:', cnt)
    tot = bad = 0; ex = None
    for a, N in (('01', 10), ('012', 6)):
        for n in range(1, N + 1):
            for u in words(a, n):
                w = u + '#'
                for d in (1, 2, 3, 4):
                    tot += 1
                    G = GR_algorithm_repaired(w, d); T = GR_brute(w, d)
                    if G != T:
                        bad += 1
                        if ex is None or len(w) < len(ex[0]): ex = (w, d, sorted(T - G), sorted(G - T))
    report('R1+R2 [FT] Theorem 8.6.3 pipeline with the padded window = GR (%d (w, delta))' % tot, bad == 0, '%d failures, smallest %s' % (bad, ex) if bad else '')
    tot = bad = 0
    for a, N in (('01', 13),):
        for n in (N,):
            for u in words(a, n):
                w = u + '#'
                for d in (3, 5, 7):
                    tot += 1
                    if GR_algorithm_repaired(w, d) != GR_brute(w, d): bad += 1
    report('R1+R2 [FT] pipeline = GR on all binary u of length 13, delta in {3,5,7} (%d)' % tot, bad == 0, '%d failures' % bad if bad else '')
    fw = fib(14)[:300] + '#'
    for d in (1, 3, 6, 10):
        report('R1+R2 [FT] Fibonacci prefix of length 300, delta = %d (%d repeats)' % (d, len(GR_brute(fw, d))), GR_algorithm_repaired(fw, d) == GR_brute(fw, d))
    print('FAILS', g.fails)

if __name__ == '__main__':
    run()
