"""Checks for appcw ch. 8 secs. 8.3-8.4 (manuscript pp. 408-416). The printed procedures are
implemented as described on the pages (1-based arrays), then compared with brute force from
words.py. Ranges fixed before running: binary n <= 13, ternary n <= 8 (for x,y splits: all
splits of every such word)."""
import sys
from words import *

fails = 0
def report(name, ok, detail=''):
    global fails
    fails += (not ok)
    print(('PASS ' if ok else 'FAIL ') + name + (' :: ' + detail if detail else ''))

def LPE_printed(v):
    """Longest-Prefix-Extension, p. 410, literal; returns LP(1..n+1) with LP(n+1) = 0."""
    n = len(v)
    V = ' ' + v
    LP = [0] * (n + 3)
    LP[1] = n
    if n == 0:
        return [0]
    j = 0
    while j <= n - 2 and V[j + 1] == V[j + 2]:
        j += 1
    LP[2] = j
    k = 2
    for i in range(3, n + 1):
        l = k + LP[k] - i
        if LP[i - k + 1] != l and l >= 0:
            LP[i] = min(l, LP[i - k + 1])
        else:
            j = max(0, l)
            while i + j <= n and V[i + j] == V[j + 1]:
                j += 1
            LP[i] = j
            k = i
    LP[n + 1] = 0
    return LP[1:n + 2]

# p. 408 example and the algorithm
report('p408 example LP of 101101011011', LP_brute('101101011011') == [12, 0, 1, 3, 0, 6, 0, 1, 4, 0, 1, 1, 0])
ok = True; cmp = 0; nwords = 0
for a, N in (('01', 16), ('012', 10), ('0123', 7)):
    for n in range(1, N + 1):
        for v in words(a, n):
            nwords += 1
            if LPE_printed(v) != LP_brute(v):
                ok = False; print('  LPE', v, LPE_printed(v), LP_brute(v)); break
report('Longest-Prefix-Extension (p.410) as printed equals LP_v on %d words (binary<=16, ternary<=10, 4-ary<=7)' % nwords, ok)

def LP_xy(v, w):
    """LP_{v|w}(i), i = 1..|v|: longest factor of vw starting at i that is a prefix of w."""
    s = v + w
    out = []
    for i in range(1, len(v) + 1):
        l = 0
        while i - 1 + l < len(s) and l < len(w) and s[i - 1 + l] == w[l]:
            l += 1
        out.append(l)
    return out

def LS_xy(w, v):
    """LS_{w|v}(i), i = 1..|v|: longest factor of wv ending at |w|+i that is a suffix of w."""
    s = w + v; m = len(w)
    out = []
    for i in range(1, len(v) + 1):
        e = m + i  # 1-based end
        l = 0
        while l < m and e - 1 - l >= 0 and s[e - 1 - l] == w[m - 1 - l]:
            l += 1
        out.append(l)
    return out

def right_repetitions(x, y):
    """Right-Repetitions, p. 413: pairs (start, end) in v = xy, 1-based, with the period p."""
    m, n = len(x), len(y)
    LPy = LP_brute(y)          # LP_y(1..n+1)
    LS = LS_xy(x, y)           # LS_{x|y}(1..n)
    out = set()
    for p in range(1, n + 1):
        if LS[p - 1] + LPy[p] >= p:
            out.add((m - LS[p - 1] + 1, m + p + LPy[p], p))
    return out

def left_repetitions(x, y):
    """Mirror image of right_repetitions ('found similarly', p. 413)."""
    m, n = len(x), len(y)
    L = len(x) + len(y)
    out = set()
    for (i, j, p) in right_repetitions(y[::-1], x[::-1]):
        out.add((L - j + 1, L - i + 1, p))
    return out

# Theorem 8.4.1
ok_iff = ok_int = ok_cnt = True; nonmin = 0; cases = 0
for a, N in (('01', 13), ('012', 8)):
    for L in range(2, N + 1):
        for v in words(a, L):
            MR = maxreps_scan(v)
            for m in range(1, L):
                x, y = v[:m], v[m:]
                RR = right_repetitions(x, y)
                cases += 1
                # brute: maximal p-periodic intervals of length >= 2p containing the frontier with root in y
                for p in range(1, len(y) + 1):
                    found = [(i, j) for (i, j, q) in MR if p % q == 0 and i <= m + 1 and j >= m and j - max(i, m + 1) + 1 >= p and j - i + 1 >= 2 * p]
                    got = [(i, j) for (i, j, q) in RR if q == p]
                    if bool(found) != bool(got):
                        ok_iff = False
                    if got and found and got[0] not in found:
                        ok_int = False; print('  8.4.1 interval', x, y, p, got, found)
                    if got:
                        i, j = got[0]
                        if minper(v[i - 1:j]) != p: nonmin += 1
                # union of right and left = all maximal repetitions touching the frontier
                want = {(i, j) for (i, j, q) in MR if i <= m + 1 and j >= m}
                have = {(i, j) for (i, j, q) in RR | left_repetitions(x, y)}
                if want != have:
                    ok_cnt = False; print('  union', x, y, sorted(want), sorted(have)); break
report('Thm 8.4.1 (8.4.1) holds iff a p-periodic maximal run of length >= 2p contains the frontier with a root in y (%d splits)' % cases, ok_iff)
report('Thm 8.4.1 the interval [m-LS+1 .. m+p+LP] is that run', ok_int,
       '%d reported intervals have minimal period a proper divisor of p (period p, not minimal period)' % nonmin)
report('Right- plus Left-Repetitions return exactly the maximal repetitions containing the frontier (as intervals)', ok_cnt)

# Theorem 8.4.2 (s-factorisation)
def frontiers(fs):
    b = [0]
    for f in fs: b.append(b[-1] + len(f))
    return b
ok_strict = ok_weak = True; worst = 0; tot = 0
for overlap in (True,):
    for a, N in (('01', 14), ('012', 9)):
        for n in range(2, N + 1):
            for w in words(a, n):
                fs = s_factorisation(w, overlap); b = frontiers(fs)
                for (l, mm, p) in maxreps_scan(w):
                    for i in range(2, len(fs) + 1):
                        if l <= b[i - 1] + 1 and b[i - 1] + 1 <= mm <= b[i]:
                            if l == b[i - 1] + 1: continue  # starts at f_i: no prefix in f1..f_{i-1}
                            pre = b[i - 1] + 1 - l
                            bound = len(fs[i - 1]) + 2 * len(fs[i - 2])
                            tot += 1
                            worst = max(worst, pre - bound)
                            if not pre < bound: ok_strict = False
                            if not pre <= bound: ok_weak = False
report('Thm 8.4.2 prefix of r in f1..f_{i-1} <= |f_i| + 2|f_{i-1}| (%d cases)' % tot, ok_weak, 'max(prefix - bound) = %d' % worst)
report('Thm 8.4.2 strict form (< as stated)', ok_strict)

# Maximal-Repetitions, p. 415
def maximal_repetitions(w, skip_first=False, filter_last=False):
    n = len(w)
    fs = s_factorisation(w, True); b = frontiers(fs); k = len(fs)
    R = set()
    for i in range(1, k + 1):
        fi = fs[i - 1]
        f1 = len(fs[i - 2]) if i >= 2 else 0
        f2 = len(fs[i - 3]) if i >= 3 else 0
        tl = 2 * f1 + max(2 * f2, len(fi))
        pre = w[:b[i - 1]]
        t = pre[max(0, len(pre) - tl):]
        off = b[i - 1] - len(t)  # position shift: t starts at off+1 in w
        for (s, e, p) in right_repetitions(t, fi) | left_repetitions(t, fi):
            if len(t) == 0: continue
            S, E = s + off, e + off
            if filter_last and E >= b[i]: continue
            R.add((S, E))
    # second stage
    start = {j: [] for j in range(1, n + 2)}
    endl = {j: [] for j in range(1, n + 2)}
    for (s, e) in R: endl[e].append((s, e))
    for e in range(1, n + 1):
        for r in endl[e]: start[r[0]].append(r)
    for i in range(1, k + 1):
        fi = fs[i - 1]
        # earlier occurrence (leftmost) of f_i, other than as a suffix
        if fi not in w[:b[i - 1] + len(fi) - 1] or b[i - 1] == 0:
            continue
        q = next(q for q in range(b[i - 1]) if w[q:q + len(fi)] == fi)
        D = b[i - 1] - q
        for j in range(b[i - 1] + 1 + (1 if skip_first else 0), b[i] + 1):
            for r in sorted(start[j - D], key=lambda r: r[1]):
                ln = r[1] - r[0] + 1
                if ln < b[i] - j + 1:
                    rr = (j, j + ln - 1)
                    if rr not in start[j]: start[j].append(rr)
                    R.add(rr)
    return R

for label, kw in (('as printed (j from b_{i-1}+1, no last-letter filter)', {}),
                  ('stage 1 filtered to repetitions not reaching the end of f_i', {'filter_last': True}),
                  ('filtered, and stage 2 from j = b_{i-1}+2', {'filter_last': True, 'skip_first': True})):
    ok = True; bad = 0; first = None; tot = 0
    for a, N in (('01', 13), ('012', 8)):
        for n in range(1, N + 1):
            for u in words(a, n):
                w = u + '#'
                tot += 1
                want = {(i, j) for (i, j, p) in maxreps_scan(w)}
                got = maximal_repetitions(w, **kw)
                if want != got:
                    ok = False; bad += 1
                    if first is None: first = (w, sorted(got - want), sorted(want - got))
    report('Maximal-Repetitions %s equals brute force on u# (%d words)' % (label, tot), ok,
           '' if ok else '%d words differ; first %s extra=%s missing=%s' % (bad, first[0], first[1], first[2]))

# d_k(i) counting, p. 416
def dk_counts(w, k, all_powers=False, printed=True):
    n = len(w)
    b = [0] * (n + 3); c = [0] * (n + 3)
    for (l, m, p) in maxreps_scan(w):
        e = (m - l + 1) // p if False else (m - l + 1) / p
        if not all_powers:
            if m - k * p + 1 >= l:
                b[l] += 1; c[m - k * p + 1] += 1
        else:
            t = int(e // k)
            if t >= 1:
                b[l] += t
                for s in range(1, t + 1): c[m - s * k * p + 1] += 1
    d = [0] * (n + 2)
    d[1] = b[1]
    for i in range(1, n):
        if printed:
            d[i + 1] = d[i] + b[i] - c[i - 1]
        else:
            d[i + 1] = d[i] + b[i + 1] - c[i]
    return d[1:n + 1]

def dk_brute(w, k, all_powers=False):
    n = len(w); out = []
    for i in range(n):
        cnt = 0
        for p in range(1, (n - i) // k + 1):
            u = w[i:i + p]
            if w[i:i + k * p] == u * k and (all_powers or primitive(u)): cnt += 1
        out.append(cnt)
    return out

for allp in (False, True):
    for printed in (True, False):
        ok = True; ex = None
        for a, N in (('01', 12), ('012', 7)):
            for n in range(1, N + 1):
                for w in words(a, n):
                    for k in (2, 3):
                        if dk_counts(w, k, allp, printed) != dk_brute(w, k, allp):
                            ok = False
                            if ex is None: ex = (w, k, dk_counts(w, k, allp, printed), dk_brute(w, k, allp))
        report('d_k(i) counting (p.416), %s k-powers, recurrence %s' % ('all' if allp else 'primitively-rooted',
               'as printed d(i+1)=d(i)+b(i)-c(i-1)' if printed else 'd(i+1)=d(i)+b(i+1)-c(i)'), ok, '' if ok else 'first: %s k=%d got %s want %s' % ex)

print('FAILS', fails)
sys.exit(1 if fails else 0)
