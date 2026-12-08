"""appcw ch. 8 secs. 8.5-8.6 (manuscript pp. 416-421): quasi-squares (Theorem 8.5.2) and
delta-gapped repeats (case split (a)-(d), Lemmas 8.6.1-8.6.2, the GR'' copying argument, Theorem
8.6.3, GR_v). Rules G0-G5 of LOG.md, frozen before running. 1-based positions throughout."""
import sys
from collections import defaultdict
from words import words, lz_factorisation, fib

fails = 0
def report(name, ok, detail=''):
    global fails
    fails += (not ok)
    print(('PASS ' if ok else 'FAIL ') + name + (' :: ' + detail if detail else ''))

def W(w, i):            # 1-based letter
    return w[i - 1]

# ---------------------------------------------------------------- brute force
def GR_brute(w, d):
    n = len(w); out = set()
    for s in range(1, n + 1):
        for p in range(1, n):
            if s + 2 * p + d - 1 > n: break
            if w[s - 1:s - 1 + p] == w[s + p + d - 1:s + 2 * p + d - 1]:
                out.add((s, p))
    return out

def GR_brute2(w, d):     # second brute force: by copy length, then all starts
    n = len(w); out = set()
    for p in range(1, n):
        for s in range(1, n - 2 * p - d + 2):
            if all(W(w, s + t) == W(w, s + p + d + t) for t in range(p)):
                out.add((s, p))
    return out

def QS_brute(u, v):
    n = len(u); out = set()
    for l in range(1, n + 1):
        for p in range(1, n):
            if l + 2 * p - 1 > n: break
            if u[l - 1:l - 1 + p] == v[l + p - 1:l + 2 * p - 1]:
                out.add((l, p))
    return out

# ---------------------------------------------------------------- readings of "contains the frontier after b"
READ = {
    'F2': lambda x, y, b: x <= b and y >= b + 1,
    'F1': lambda x, y, b: x <= b <= y,
    'F0': lambda x, y, b: x <= b + 1 <= y,
    'FT': lambda x, y, b: (x <= b <= y) or (x <= b + 1 <= y),
}

def bounds(w):
    f = lz_factorisation(w)
    b = [0]
    for x in f: b.append(b[-1] + len(x))
    return f, b

def parts(s, p, d):
    L = (s, s + p - 1); G = (s + p, s + p + d - 1); R = (s + p + d, s + 2 * p + d - 1)
    return L, G, R, (s, s + 2 * p + d - 1)

def classify(w, d, rd):
    """Return dict: (s,p) -> ('GR2', None) or ('GR1', i, case) with case in a,b,c,d (d = neither copy
    contains frontier i and not (c)); also flag 'dlit' (printed literal (d): right copy contains
    neither frontier i nor, if l_{i+1} > d, frontier b_i + d)."""
    f, b = bounds(w); k = len(f)
    C = READ[rd]
    out = {}
    for (s, p) in GR_brute(w, d):
        L, G, R, A = parts(s, p, d)
        cont = [i for i in range(1, k) if C(A[0], A[1], b[i])]
        if not cont:
            out[(s, p)] = ('GR2',); continue
        i = max(cont)
        li1 = b[i + 1] - b[i]
        inL = C(L[0], L[1], b[i]); inR = C(R[0], R[1], b[i])
        midR = li1 > d and C(R[0], R[1], b[i] + d)
        if inL: case = 'a'
        elif inR: case = 'b'
        elif midR: case = 'c'
        else: case = 'd'
        dlit = (not inR) and not midR
        out[(s, p)] = ('GR1', i, case, dlit, cont)
    return out, f, b

# ---------------------------------------------------------------- longest extension functions
def LP_of(v, i):          # LP_v(i): lcp(v, v[i..]), i in 1..|v|+1
    l = 0
    while i - 1 + l < len(v) and v[l] == v[i - 1 + l]: l += 1
    return l

def LS_pair(x, y, i):     # LS_{x|y}(i): longest common suffix of x and y[1..i]
    l = 0
    while l < len(x) and l < i and x[len(x) - 1 - l] == y[i - 1 - l]: l += 1
    return l

def LP_pair(y, x, i):     # LP_{y|x}(i): lcp of y[i..] and x
    l = 0
    while i - 1 + l < len(y) and l < len(x) and y[i - 1 + l] == x[l]: l += 1
    return l

# ---------------------------------------------------------------- Lemma 8.6.1 (case (a))
def lemma861(w, d, i, b):
    """Printed form: returns {p: set of starts} for p in [1..l_{i+1}-1-d] satisfying (8.6.1)."""
    li1 = b[i + 1] - b[i]
    out = {}
    if li1 <= d + 1: return out
    F = w[b[i]:b[i + 1] - 1]                     # f_{i+1}[1..l_{i+1}-1]
    t = w[:b[i]][-(li1 - 1 - d):] if li1 - 1 - d > 0 else ''
    t = w[max(0, b[i] - (li1 - 1 - d)):b[i]]     # suffix of f1..fi of length l_{i+1}-1-d
    for p in range(1, li1 - d):
        LSh = LS_pair(t, F, d + p)
        LPh = LP_of(F, d + p + 1)
        if LSh + LPh >= p:
            lo = b[i] + 1 - min(LSh, p); hi = b[i] + 1 + min(LPh - p, 0)
            out[p] = set(range(lo, hi + 1))
    return out

# ---------------------------------------------------------------- quasi-squares: Lemma 8.5.1 + Theorem 8.5.2
def QS_lm(u, v, m):
    """Quasi-squares whose left root touches the frontier after m (m+1-p <= l <= m+1), by Lemma
    8.5.1 with the printed functions (LP-hat capped at n-m-i+1, which is m-i+1 for n = 2m)."""
    n = len(u); out = set()
    for p in range(1, n - m + 1):
        if m + 2 * p > n + p and False: pass
        LSh = min(LS_pair(u[:m], v[m:], p), p)
        LPh = min(LP_pair(v[m:], u[m:], p + 1), (n - m) - (p + 1) + 1) if p + 1 <= n - m else 0
        if LSh + LPh >= p:
            for l in range(m + 1 - LSh, m + 1 + min(LPh - p, 0) + 1):
                if l >= 1 and l + 2 * p - 1 <= n:
                    out.add((l, p))
    return out

def QS_dc(u, v, off=0, depth=0, stats=None):
    n = len(u)
    if n < 2: return set()
    m = n // 2
    res = set()
    res |= QS_lm(u, v, m)
    # QS^rm by the mirror: right roots of (u, v) are left roots of (v^R, u^R)
    ur, vr = u[::-1], v[::-1]
    for (l2, p) in QS_lm(vr, ur, n - m):
        l = n + 2 - l2 - 2 * p
        res.add((l, p))
    if stats is not None: stats['depth'] = max(stats.get('depth', 0), depth)
    for (l, p) in QS_dc(u[:m], v[:m], 0, depth + 1, stats): res.add((l, p))
    for (l, p) in QS_dc(u[m:], v[m:], 0, depth + 1, stats): res.add((l + m, p))
    return res

# ---------------------------------------------------------------- generic family: repeats whose copy contains position x
def repeats_containing(w, d, x, which):
    """All (s,p) with the right (which='R') or left (which='L') copy containing position x, via
    longest extension at the fixed position x and distance D = p + d (Theorem 8.4.1 style)."""
    n = len(w); out = set()
    for p in range(1, n):
        D = p + d
        if which == 'R':
            # right copy [r..r+p-1] contains x, left copy is shifted by -D
            if x - D < 1: continue
            back = 0
            while back < p and x - back - D >= 1 and W(w, x - back) == W(w, x - back - D): back += 1
            fwd = 0
            while fwd < p and x + 1 + fwd <= n and W(w, x + 1 + fwd) == W(w, x + 1 + fwd - D): fwd += 1
            # r in [x - back + 1 .. x] and r + p - 1 <= x + fwd
            for r in range(max(x - back + 1, x - p + 1), x + 1):
                if r + p - 1 <= x + fwd and r - D >= 1:
                    out.add((r - D, p))
        else:
            if x + D > n: continue
            back = 0
            while back < p and x - back >= 1 and W(w, x - back) == W(w, x - back + D): back += 1
            fwd = 0
            while fwd < p and x + 1 + fwd + D <= n and W(w, x + 1 + fwd) == W(w, x + 1 + fwd + D): fwd += 1
            for s in range(max(x - back + 1, x - p + 1), x + 1):
                if s + p - 1 <= x + fwd:
                    out.add((s, p))
    return out

def GR_algorithm(w, d, rd, lit_lemma=True):
    """Theorem 8.6.3 end to end under reading rd. GR': (a) by Lemma 8.6.1 as printed (if
    lit_lemma) filtered to class membership, else by repeats_containing; (b), (c) by
    repeats_containing at the frontier letter(s); (d) by Lemma 8.6.2 + QS_dc. GR'' by copying from
    the LZ reference. Every candidate from (a)-(d) is kept only if it is a delta-repeat in GR'_i of
    its class (output-sensitive filtering; a family that misses members is not repaired)."""
    f, b = bounds(w); k = len(f); n = len(w)
    C = READ[rd]
    found = set()
    letters = lambda bb: [bb, bb + 1]
    for i in range(1, k):
        li1 = b[i + 1] - b[i]
        def inclass(s, p, case):
            L, G, R, A = parts(s, p, d)
            if A[1] > n: return False
            if not C(A[0], A[1], b[i]): return False
            if i + 1 < k and C(A[0], A[1], b[i + 1]): return False
            inL = C(L[0], L[1], b[i]); inR = C(R[0], R[1], b[i])
            midR = li1 > d and C(R[0], R[1], b[i] + d)
            c = 'a' if inL else 'b' if inR else 'c' if midR else 'd'
            return c == case
        cand = set()
        # (a)
        if lit_lemma:
            for p, S in lemma861(w, d, i, b).items():
                for s in S: cand.add((s, p, 'a'))
        else:
            for x in letters(b[i]):
                for (s, p) in repeats_containing(w, d, x, 'L'): cand.add((s, p, 'a'))
        # (b)
        for x in letters(b[i]):
            if 1 <= x <= n:
                for (s, p) in repeats_containing(w, d, x, 'R'): cand.add((s, p, 'b'))
        # (c)
        if li1 > d:
            for x in letters(b[i] + d):
                if 1 <= x <= n:
                    for (s, p) in repeats_containing(w, d, x, 'R'): cand.add((s, p, 'c'))
        # (d): Lemma 8.6.2 with repaired inverse
        mi = min(d, li1)
        if mi >= 3:
            lo = b[i] - d - mi + 4; hi = b[i] + mi - 1 - d
            if lo >= 1:
                w1 = w[lo - 1:hi]
                w2 = '#' * (mi - 2) + w[b[i] + 1:b[i] + mi - 1]
                if len(w1) == len(w2) == 2 * mi - 4:
                    for (j, p) in QS_dc(w1, w2):
                        cand.add((b[i] - d - mi + 3 + j, p, 'd'))
        for (s, p, case) in cand:
            if s >= 1 and inclass(s, p, case) and w[s - 1:s - 1 + p] == w[s + p + d - 1:s + 2 * p + d - 1]:
                found.add((s, p))
    # GR'': copy, sweeping starts left to right
    ref = {}
    for i in range(2, k + 1):
        st = b[i - 1] + 1; L = b[i] - b[i - 1] - 1   # f_i = v a, |v| = L
        if L <= 0: continue
        v = w[st - 1:st - 1 + L]
        q = next(q for q in range(1, st) if w[q - 1:q - 1 + L] == v)
        ref[i] = (st, L, q)
    gr = set(found)
    starts = defaultdict(set)
    for (s, p) in gr: starts[s].add(p)
    for i in sorted(ref):
        st, L, q = ref[i]
        for s in range(st, st + L):
            src = s - (st - q)
            for p in sorted(starts.get(src, ())):
                if s + 2 * p + d - 1 <= st + L - 1:
                    starts[s].add(p)
    for s in starts:
        for p in starts[s]: gr.add((s, p))
    return gr

def run():
    # ---- G0
    ok = True
    for a, N in (('01', 10), ('012', 6)):
        for n in range(1, N + 1):
            for u in words(a, n):
                for d in (1, 2, 3):
                    if GR_brute(u, d) != GR_brute2(u, d): ok = False
                sq = {(l, p) for l in range(1, n + 1) for p in range(1, n) if l + 2 * p - 1 <= n and u[l-1:l-1+p] == u[l+p-1:l+2*p-1]}
                if QS_brute(u, u) != sq: ok = False
    report('G0 calibration: two brute forces for GR agree; QS(u,u) = square occurrences', ok)

    RANGES = (('01', 11), ('012', 7))
    DS = (1, 2, 3, 4)
    # ---- G1 case split and printed bounds, per reading
    for rd in ('F2', 'F1', 'F0', 'FT'):
        tot = 0; over = 0
        viol = defaultdict(lambda: [0, None]); mx = defaultdict(lambda: -10**9)
        for a, N in RANGES:
            for n in range(1, N + 1):
                for u in words(a, n):
                    w = u + '#'
                    for d in DS:
                        cl, f, b = classify(w, d, rd)
                        for (s, p), c in cl.items():
                            tot += 1
                            if c[0] == 'GR2':
                                # inside a factor: does it avoid the factor's first letter and head?
                                L, G, R, A = parts(s, p, d)
                                j = next(j for j in range(1, len(b)) if b[j - 1] < A[0] <= b[j])
                                inside_v = A[1] <= b[j] - 1
                                if not inside_v:
                                    viol['GR2 not inside v (contains the head of its factor)'][0] += 1
                                    if viol['GR2 not inside v (contains the head of its factor)'][1] is None:
                                        viol['GR2 not inside v (contains the head of its factor)'][1] = (w, d, s, p)
                                continue
                            _, i, case, dlit, cont = c
                            if dlit and case == 'a': over += 1
                            li, li1 = b[i] - b[i - 1], b[i + 1] - b[i]
                            mi = min(d, li1)
                            L, G, R, A = parts(s, p, d)
                            chk = []
                            if case == 'a':
                                chk.append(('(a) p <= l_{i+1}-1-delta', p <= li1 - 1 - d, p - (li1 - 1 - d)))
                            if case == 'b':
                                chk.append(('(b) p <= l_i + l_{i+1} - 2', p <= li + li1 - 2, p - (li + li1 - 2)))
                                chk.append(('(b) right copy starts strictly after the start of f_i', R[0] > b[i - 1] + 1, b[i - 1] + 2 - R[0]))
                            if case == 'c':
                                chk.append(('(c) right copy inside w[b_i+2..b_i+l_{i+1}-1]', R[0] >= b[i] + 2 and R[1] <= b[i] + li1 - 1, R[1] - (b[i] + li1 - 1)))
                                chk.append(('(c) p <= l_{i+1}-2', p <= li1 - 2, p - (li1 - 2)))
                            if case == 'd':
                                chk.append(('(d) right copy inside f_{i+1}[2..m_i-1]', R[0] >= b[i] + 2 and R[1] <= b[i] + mi - 1, R[1] - (b[i] + mi - 1)))
                                chk.append(('(d) p <= m_i - 2', p <= mi - 2, p - (mi - 2)))
                                chk.append(('(d) left copy inside w[b_i-delta-m_i+4..b_i+m_i-2-delta]', L[0] >= b[i] - d - mi + 4 and L[1] <= b[i] + mi - 2 - d, 0))
                            for name, good, excess in chk:
                                mx[name] = max(mx[name], excess)
                                if not good:
                                    viol[name][0] += 1
                                    if viol[name][1] is None or len(w) < len(viol[name][1][0]): viol[name][1] = (w, d, s, p, i, [len(x) for x in f])
        print('INFO reading %s: %d delta-repeats classified; %d case-(a) repeats also satisfy the literal (d)' % (rd, tot, over))
        for name in sorted(set(list(mx) + list(viol))):
            v = viol.get(name, [0, None])
            report('G1 [%s] %s' % (rd, name), v[0] == 0, ('%d violations, max excess %d, smallest witness (w, delta, s, p, i, factor lengths) %s' % (v[0], mx[name], v[1])) if v[0] else 'max excess %d' % mx[name])

    # ---- G2 Lemma 8.6.1 per reading
    for rd in ('F2', 'F1', 'F0', 'FT'):
        tot = 0; bad = 0; ex = None; badiff = 0; exiff = None
        for a, N in RANGES:
            for n in range(1, N + 1):
                for u in words(a, n):
                    w = u + '#'
                    for d in DS:
                        cl, f, b = classify(w, d, rd)
                        truth = defaultdict(set)
                        for (s, p), c in cl.items():
                            if c[0] == 'GR1' and c[2] == 'a': truth[(c[1], p)].add(s)
                        for i in range(1, len(f)):
                            li1 = b[i + 1] - b[i]
                            lem = lemma861(w, d, i, b)
                            for p in range(1, max(0, li1 - d)):
                                tot += 1
                                T = truth.get((i, p), set()); S = lem.get(p, set())
                                if bool(T) != bool(S):
                                    badiff += 1
                                    if exiff is None: exiff = (w, d, i, p, sorted(T), sorted(S))
                                if T != S:
                                    bad += 1
                                    if ex is None or len(w) < len(ex[0]): ex = (w, d, i, p, sorted(T), sorted(S))
                            # repeats of (a) with p outside [1..l_{i+1}-1-d] would be missed
        report('G2 [%s] Lemma 8.6.1 iff ((8.6.1) <=> some repeat), %d (i,p)' % (rd, tot), badiff == 0, '' if badiff == 0 else '%d failures, first %s' % (badiff, exiff))
        report('G2 [%s] Lemma 8.6.1 interval (8.6.2) = exact start set, %d (i,p)' % (rd, tot), bad == 0, '' if bad == 0 else '%d failures, smallest (w, delta, i, p, true starts, printed interval) %s' % (bad, ex))

    # ---- G3 Lemma 8.6.2 index arithmetic (reading-independent algebra; membership under FT and F1)
    for rd in ('F1', 'FT', 'F2', 'F0'):
        tot = fwd_bad = inv_print_bad = inv_rep_bad = bij_bad = 0; ex = {}
        for a, N in RANGES:
            for n in range(1, N + 1):
                for u in words(a, n):
                    w = u + '#'
                    for d in (3, 4, 5):
                        cl, f, b = classify(w, d, rd)
                        for i in range(1, len(f)):
                            li1 = b[i + 1] - b[i]; mi = min(d, li1)
                            mid = {(s, p) for (s, p), c in cl.items() if c[0] == 'GR1' and c[1] == i and c[2] == 'd'}
                            lo = b[i] - d - mi + 4; hi = b[i] + mi - 1 - d
                            if mi < 3 or lo < 1:
                                if mid:
                                    bij_bad += 1; ex.setdefault('bij', (w, d, i, sorted(mid), 'w1 undefined'))
                                continue
                            w1 = w[lo - 1:hi]; w2 = '#' * (mi - 2) + w[b[i] + 1:b[i] + mi - 1]
                            qs = QS_brute(w1, w2)
                            for (s, p) in mid:
                                tot += 1
                                j = s + d - b[i] + mi - 3
                                jr = s + d + p - b[i] + mi - 3
                                if (j, p) not in qs or jr != j + p:
                                    fwd_bad += 1; ex.setdefault('fwd', (w, d, i, s, p, j, jr))
                            img = set()
                            for (j, p) in qs:
                                s = b[i] - d - mi + 3 + j
                                img.add((s, p))
                                # printed: w[b_i-d-m_i+j+3 .. +p-1] = w[b_i-m_i+j+3 .. +p-1]
                                A = w[b[i] - d - mi + j + 2:b[i] - d - mi + j + p + 2]
                                Bp = w[b[i] - mi + j + 2:b[i] - mi + j + p + 2]
                                Br = w[b[i] - mi + j + p + 2:b[i] - mi + j + 2 * p + 2]
                                if A != Bp: inv_print_bad += 1; ex.setdefault('invp', (w, d, i, j, p, A, Bp))
                                if A != Br: inv_rep_bad += 1; ex.setdefault('invr', (w, d, i, j, p, A, Br))
                            if img != mid:
                                bij_bad += 1; ex.setdefault('bij', (w, d, i, sorted(mid), sorted(img)))
        report('G3 [%s] forward map: each GR^mid repeat gives a quasi-square at j = l+delta-b_i+m_i-3 with right root at j+p (%d)' % (rd, tot), fwd_bad == 0, str(ex.get('fwd', '')))
        report('G3 [%s] printed inverse (right copy at b_i-m_i+j+3) is a delta-repeat' % rd, inv_print_bad == 0, '%d failures, first %s' % (inv_print_bad, ex.get('invp')) if inv_print_bad else '')
        report('G3 [%s] repaired inverse (right copy at b_i-m_i+j+p+3) is a delta-repeat' % rd, inv_rep_bad == 0, str(ex.get('invr', '')))
        report('G3 [%s] GR^mid_i = image of QS(w\', w\'\') (bijection)' % rd, bij_bad == 0, '%d failures, first %s' % (bij_bad, ex.get('bij')) if bij_bad else '')

    # ---- G4 Theorem 8.5.2
    ok = True; ex = None; tot = 0; maxdepth = 0
    for a, N in (('01', 10), ('012', 6)):
        for n in range(1, N + 1):
            for u in words(a, n):
                for v in (u, u[::-1], u[1:] + u[:1]):
                    tot += 1
                    st = {}
                    if QS_dc(u, v, stats=st) != QS_brute(u, v):
                        ok = False; ex = ex or (u, v, sorted(QS_dc(u, v) ^ QS_brute(u, v)))
    for a, N in (('01', 6), ('ab', 0)):
        for n in range(1, N + 1):
            for u in words(a, n):
                for v in words(a, n):
                    tot += 1
                    if QS_dc(u, v) != QS_brute(u, v):
                        ok = False; ex = ex or (u, v, sorted(QS_dc(u, v) ^ QS_brute(u, v)))
    report('G4 Theorem 8.5.2 divide and conquer (Lemma 8.5.1 + mirror + halves) = QS(u,v) (%d pairs, all binary pairs n <= 6)' % tot, ok, str(ex) if ex else '')

    # ---- G5 Theorem 8.6.3 end to end, and GR_v
    for rd in ('F1', 'FT', 'F2', 'F0'):
        for lit in (True, False):
            tot = 0; bad = 0; ex = None
            for a, N in (('01', 10), ('012', 6)):
                for n in range(1, N + 1):
                    for u in words(a, n):
                        w = u + '#'
                        for d in DS:
                            tot += 1
                            g = GR_algorithm(w, d, rd, lit)
                            t = GR_brute(w, d)
                            if g != t:
                                bad += 1
                                if ex is None or len(w) < len(ex[0]): ex = (w, d, 'missing', sorted(t - g), 'extra', sorted(g - t))
            report('G5 [%s, (a) by %s] Theorem 8.6.3 pipeline = GR (%d (w,delta))' % (rd, 'Lemma 8.6.1 as printed' if lit else 'direct extension at the frontier letters', tot), bad == 0, '%d failures, smallest %s' % (bad, ex) if bad else '')
    # Fibonacci prefixes
    fw = fib(14)[:200] + '#'
    for d in DS:
        report('G5 [FT, direct] Fibonacci prefix of length 200, delta = %d: pipeline = GR (%d repeats)' % (d, len(GR_brute(fw, d))), GR_algorithm(fw, d, 'FT', False) == GR_brute(fw, d))
    # GR_v
    ok = True; tot = 0
    for a, N in (('01', 9), ('012', 6)):
        for n in range(1, N + 1):
            for u in words(a, n):
                w = u + '#'
                for d in (1, 2, 3):
                    G = GR_brute(w, d)
                    for vv in set(w[i:i + d] for i in range(len(w) - d + 1)):
                        tot += 1
                        nxt = {}
                        occ = [i for i in range(1, len(w) - d + 2) if w[i - 1:i - 1 + d] == vv]
                        fam = {(s, p) for (s, p) in G if (s + p) in occ}
                        tru = {(s, p) for (s, p) in G if w[s + p - 1:s + p - 1 + d] == vv}
                        if fam != tru: ok = False
    report('G5 GR_v (sec. 8.6.2): gap-start filtering by occurrences of v = brute force (%d (w, delta, v))' % tot, ok)
    print('FAILS', fails)

if __name__ == '__main__':
    run()
