"""appcw ch. 8 sec. 8.7 (manuscript pp. 421-427): Right-Local-Squares (p. 426) run literally inside
the whole local-period algorithm of Theorems 8.7.3 and 8.7.5. Rule G6 of LOG.md, frozen before
running. Positions are cuts i in 1..n-1 (w = uv, |u| = i); the square xx with |x| = p centred at c
is w[c-p+1..c] w[c+1..c+p] (letters outside w free)."""
from words import words, minper, s_factorisation, fib

fails = 0
def report(name, ok, detail=''):
    global fails
    fails += (not ok)
    print(('PASS ' if ok else 'FAIL ') + name + (' :: ' + detail if detail else ''))

def MLP_brute(w, i):
    n = len(w)
    for p in range(1, n + 1):
        if all(w[t] == w[t + p] for t in range(max(0, i - p), min(n - p, i))):
            return p

def internal_brute(w, i):
    n = len(w)
    for p in range(1, min(i, n - i) + 1):
        if w[i - p:i] == w[i:i + p]: return p
    return None

def LS_pair(x, y, i):     # longest common suffix of x and y[1..i]
    l = 0
    while l < len(x) and l < i and x[len(x) - 1 - l] == y[i - 1 - l]: l += 1
    return l

def LP_of(v, i):
    l = 0
    while i - 1 + l < len(v) and v[l] == v[i - 1 + l]: l += 1
    return l

def right_local_squares(w, b, f, j, MLP, variant, stats):
    """Right-Local-Squares for factor f_j (1-based j), literal. variant: 'printed' (line 13 as
    printed) or 'mirrored' (line 13 also keeping centres c'_p <= c'_q - q, the clause Lemma 8.7.2
    needs for c_p < c_q). t_j as on line 6, computed before line 2."""
    fj = f[j - 1]; lj = len(fj); bj1 = b[j - 1]
    lprev = len(f[j - 2]) if j >= 2 else 0
    lprev2 = len(f[j - 3]) if j >= 3 else 0
    tlen = 2 * lprev + max(2 * lprev2, lj)
    t = w[max(0, bj1 - tlen):bj1]
    q = 0; cq = None
    for p in range(1, lj + 1):
        LSh = min(LS_pair(t, fj, p), p)
        LPh = min(LP_of(fj, p + 1), p)
        if LSh + LPh >= p:
            I = set(range(p - LSh, LPh + 1))
            if p < 2 * q:
                cqp = cq - bj1
                keep = set(range(cqp - (p - q), cqp + (p - q) + 1)) | set(range(cqp + q, lj))
                if variant == 'mirrored':
                    keep |= set(x for x in I if x <= cqp - q)
                I &= keep
            stats['checks'] += len(I)
            bound = 3 * (p - q) if p < 2 * q else 2 * (p - q)
            stats['excess'] = max(stats['excess'], len(I) - bound)
            for x in I:
                c = bj1 + x
                if 1 <= c <= len(w) - 1 and MLP.get(c) is None:
                    MLP[c] = p
            q = p
            cq = bj1 + p - LSh

def left_centred(w, b, f, j, MLP):
    """Squares centred left of f_j (c < b_{j-1}), ending inside f_j, starting >= 1, increasing p.
    Not printed (the text says 'a similar algorithm'); written here directly."""
    bj1, bj = b[j - 1], b[j]
    for p in range(1, bj - bj1 + bj1 + 1):
        for c in range(max(1, bj1 + 1 - p), bj1):
            if c - p + 1 >= 1 and c + p <= bj and c + p >= bj1 + 1:
                if w[c - p:c] == w[c:c + p] and MLP.get(c) is None:
                    MLP[c] = p

def RS_sweep(w):
    """Lemma 8.7.4 as printed: RS(i) for i in [ceil(n/2)..n-1]; 0 when none. LS_w(j): longest
    factor ending at j that is a suffix of w."""
    n = len(w)
    LSw = {}
    for j in range(1, n + 1):
        l = 0
        while l < j and w[j - 1 - l] == w[n - 1 - l]: l += 1
        LSw[j] = l
    LNS = {j: (LSw[j] if LSw[j] < n - j else n - j - 1) for j in range(1, n + 1)}
    pairs = []; best = -1
    for j in range(n, 0, -1):
        if LNS[j] > best:
            pairs.append((j, LNS[j])); best = LNS[j]
    pairs.sort(key=lambda t: -t[1])
    RS = {}
    lo = (n + 1) // 2
    if not pairs: return {i: 0 for i in range(lo, n)}
    j0, v0 = pairs[0]
    for i in range(lo, n - v0): RS[i] = 0
    for k, (j, v) in enumerate(pairs):
        vn = pairs[k + 1][1] if k + 1 < len(pairs) else 0
        for i in range(n - v, n - vn):
            if lo <= i <= n - 1: RS[i] = n - j
    for i in range(lo, n): RS.setdefault(i, 0)
    return RS

def local_periods(w, variant='printed', stats=None):
    n = len(w)
    if stats is None: stats = {'checks': 0, 'excess': -10**9}
    f = s_factorisation(w, overlap_ok=False)
    b = [0]
    for x in f: b.append(b[-1] + len(x))
    MLP = {}
    for j in range(1, len(f) + 1):
        fj = f[j - 1]; lj = len(fj); bj1 = b[j - 1]
        if j >= 2 and lj >= 2:
            # non-overlapping left copy w[bj1+1-D .. b_j-D], D >= lj
            D = next(D for D in range(lj, bj1 + 1) if w[bj1 - D:bj1 - D + lj] == fj)
            for i in range(1, lj):
                src = MLP.get(bj1 + i - D)
                if src is not None and src <= min(i, lj - i):
                    MLP[bj1 + i] = src
        if j >= 2:
            right_local_squares(w, b, f, j, MLP, variant, stats)
            left_centred(w, b, f, j, MLP)
    internal = dict(MLP)
    RS = RS_sweep(w)
    LSr = RS_sweep(w[::-1])
    pw = minper(w)
    out = {}
    for i in range(1, n):
        if i in MLP: out[i] = MLP[i]; continue
        r = RS.get(i, 0)
        l = LSr.get(n - i, 0)
        out[i] = r if r else (l if l else pw)
    return out, internal

def run():
    for variant in ('printed', 'mirrored'):
        tot = bad_int = bad_all = 0; exi = exa = None
        st = {'checks': 0, 'excess': -10**9}
        for a, N in (('01', 14), ('012', 9)):
            for n in range(2, N + 1):
                for w in words(a, n):
                    tot += 1
                    out, internal = local_periods(w, variant, st)
                    ti = {i: internal_brute(w, i) for i in range(1, n) if internal_brute(w, i) is not None}
                    ta = {i: MLP_brute(w, i) for i in range(1, n)}
                    if internal != ti:
                        bad_int += 1
                        if exi is None or len(w) < len(exi[0]):
                            exi = (w, s_factorisation(w, False), {i: (internal.get(i), ti.get(i)) for i in range(1, n) if internal.get(i) != ti.get(i)})
                    if out != ta:
                        bad_all += 1
                        if exa is None or len(w) < len(exa[0]):
                            exa = (w, {i: (out.get(i), ta.get(i)) for i in range(1, n) if out.get(i) != ta.get(i)})
        report('G6 [%s line 13] Theorem 8.7.3: stage one returns exactly the internal minimal squares (%d words, binary <= 14, ternary <= 9)' % (variant, tot), bad_int == 0, '%d failures, smallest (w, s-factors, {i: (algorithm, truth)}) %s' % (bad_int, exi) if bad_int else '')
        report('G6 [%s line 13] Theorem 8.7.5: all local periods MLP_w(i) exact' % variant, bad_all == 0, '%d failures, smallest %s' % (bad_all, exa) if bad_all else '')
        print('INFO [%s] individual minimality checks %d; max over runs of (checks - bound 3(p-q) or 2(p-q)) = %d' % (variant, st['checks'], st['excess']))
    for L in (100, 200, 300):
        fw = fib(15)[:L]
        out, _ = local_periods(fw, 'mirrored')
        report('G6 [mirrored] Fibonacci prefix of length %d: all local periods exact' % L, out == {i: MLP_brute(fw, i) for i in range(1, L)})
        out, _ = local_periods(fw, 'printed')
        report('G6 [printed] Fibonacci prefix of length %d: all local periods exact' % L, out == {i: MLP_brute(fw, i) for i in range(1, L)})
    print('FAILS', fails)

if __name__ == '__main__':
    run()
