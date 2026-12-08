"""Follow-up to g3.out: which of the two changes in the repaired Mismatch-Right-Subruns is needed?
Variant A: only line 11's LP^(k)(p) -> LP^(k)(p+1) (LS^(k) kept in lines 9-10). Variant B: only
LS^(k) -> LS^(K-k) in lines 9-10 (LP^(k)(p) kept in line 11). Binary n <= 11, ternary n <= 7."""
import g3_krep as g
from words import words

def variant(w, l, K, fixLP, fixLS):
    n = len(w); S = set()
    for p in range(1, min(n - l + 1, n // 2) + 1):
        for k in range(K + 1):
            ls = g.LSk(w, l, p, (K - k) if fixLS else k)
            lp = g.LPk(w, l, p + 1, k) if fixLP else g.LPk(w, l, p, k)
            if g.LPk(w, l, p + 1, k) + ls >= p:
                for e in range(max(l + 2 * p - ls, l + p), min(l + p + lp, l + 2 * p) + 1): S.add((e, p))
    return S

for name, fl, fs in (('A: LP(p+1) only', True, False), ('B: LS^(K-k) only', False, True), ('both', True, True)):
    for K in (1, 2):
        tot = miss = extra = 0; ex = None
        for a, N in (('01', 11), ('012', 7)):
            for n in range(2, N + 1):
                for w in words(a, n):
                    for l in range(1, n):
                        tot += 1
                        got = variant(w, l, K, fl, fs); want = g.subrun_truth(w, l, K)
                        miss += len(want - got); extra += len(got - want)
                        if (got != want) and ex is None: ex = (w, l, sorted(want - got), sorted(got - want))
        print(('PASS ' if miss == extra == 0 else 'FAIL ') + 'Mismatch-Right-Subruns variant %s (K = %d, %d (w, l)): missing %d, extra %d%s' % (name, K, tot, miss, extra, '' if ex is None else '; first ' + str(ex)))
