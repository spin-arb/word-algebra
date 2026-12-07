"""Checks for appcw ch. 8 secs. 8.5 and 8.7 (manuscript pp. 416-418, 421-427). Ranges fixed
before running: quasi-squares all pairs u, v binary with n = 2m <= 10; local periods binary
n <= 14, ternary n <= 9."""
import sys
from words import *

fails = 0
def report(name, ok, detail=''):
    global fails
    fails += (not ok)
    print(('PASS ' if ok else 'FAIL ') + name + (' :: ' + detail if detail else ''))

# ---- Lemma 8.5.1 ----
def lemma851(u, v):
    n = len(u); m = n // 2
    up, vp, ul = u[m:], v[m:], u[:m]
    def LPhat(i):  # i in 1..m (and m+1 -> 0)
        if i > m: return 0
        s = vp + up; l = 0
        while i - 1 + l < len(s) and l < len(up) and s[i - 1 + l] == up[l]: l += 1
        return min(l, m - i + 1)
    def LShat(i):
        s = ul + vp; e = m + i; l = 0
        while l < m and s[e - 1 - l] == ul[m - 1 - l]: l += 1
        return min(l, i)
    out = {}
    for p in range(1, m + 1):
        if LShat(p) + LPhat(p + 1) >= p:
            out[p] = set(range(m + 1 - LShat(p), m + 1 + min(LPhat(p + 1) - p, 0) + 1))
    return out

def qs_left_brute(u, v):
    n = len(u); m = n // 2; out = {}
    for p in range(1, m + 1):
        for l in range(1, n + 1):
            if l + 2 * p - 1 > n: continue
            if not (m + 1 - p <= l <= m + 1): continue
            if u[l - 1:l - 1 + p] == v[l + p - 1:l + 2 * p - 1]:
                out.setdefault(p, set()).add(l)
    return out

ok = True; tot = 0; ex = None
for n in (2, 4, 6, 8, 10):
    for u in words('01', n):
        for v in words('01', n):
            tot += 1
            if lemma851(u, v) != qs_left_brute(u, v):
                ok = False
                if ex is None: ex = (u, v, lemma851(u, v), qs_left_brute(u, v))
report('Lemma 8.5.1: (8.5.1) iff a left-frontier quasi-square of period p exists, start interval (8.5.2) exact (%d pairs)' % tot, ok, '' if ok else str(ex))

# ---- local periods ----
def centred_squares(w, i):
    """periods of squares centred at position i (w = uv, |u| = i), with type."""
    n = len(w); u, v = w[:i], w[i:]
    out = []
    for p in range(1, n + 1):
        x = None
        # x is determined letter by letter where u and v overlap it; check consistency
        ok = True
        # condition: for 1<=t<=p, letters of x: from u (x suffix of u, aligned at end) and from v (x prefix of v)
        xs = [None] * p
        for t in range(p):  # x[t]
            a = i - p + t      # index in w of x[t] via u (left copy)
            b = i + t          # index in w via v (right copy)
            for idx in (a, b):
                if 0 <= idx < n:
                    if xs[t] is None: xs[t] = w[idx]
                    elif xs[t] != w[idx]: ok = False
        if ok:
            kind = 'internal' if (p <= i and p <= n - i) else ('both' if (p > i and p > n - i) else ('right' if p > n - i else 'left'))
            out.append((p, kind))
    return out

def MLP(w, i):
    return centred_squares(w, i)[0][0]

ok_cft = ok_win = ok_bound = ok_both = True; tot = 0
for a, N in (('01', 14), ('012', 9)):
    for n in range(2, N + 1):
        for w in words(a, n):
            tot += 1
            P = minper(w)
            M = [MLP(w, i) for i in range(1, n)]
            if max(M) > P: ok_bound = False
            if P not in M: ok_cft = False
            # among any P consecutive positions of 1..n-1
            for s in range(1, n - P + 1):
                if P not in M[s - 1:s - 1 + P]: ok_win = False; break
            for i in range(1, n):
                sq = centred_squares(w, i)
                if sq[0][1] == 'both' and sq[0][0] != P: ok_both = False
report('Thm 8.7.1 CFT: some position 1..n-1 has MLP = p(w) (%d words)' % tot, ok_cft)
report('Thm 8.7.1 CFT: every window of p(w) consecutive positions within 1..n-1 contains one', ok_win)
report('p.427: MLP(i) <= p(w) at every position', ok_bound)
report('p.427: a minimal square that is both left- and right-external has period p(w)', ok_both)

# Lemma 8.7.2 (internal squares)
ok_lit = ok_sym = True; tot = 0; ex = None
for a, N in (('01', 13), ('012', 8)):
    for n in range(2, N + 1):
        for w in words(a, n):
            sqs = [(c, p) for c in range(1, n) for p in range(1, n) if c - p >= 0 and c + p <= n and w[c - p:c] == w[c:c + p]]
            minint = {}
            for (c, p) in sqs:
                if c not in minint or p < minint[c]: minint[c] = p
            for cp, p in minint.items():
                for (cq, q) in sqs:
                    if q >= p: continue
                    tot += 1
                    c1 = abs(cp - cq) <= p - q
                    lit = c1 or cp >= cq + q
                    sym = c1 or (cp >= cq + q if cp > cq else cp <= cq - q)
                    if not lit:
                        ok_lit = False
                        if ex is None: ex = (w, cp, p, cq, q)
                    if not sym: ok_sym = False
report('Lemma 8.7.2 with (8.7.2) read literally as c_p >= c_q + q in both cases (%d pairs)' % tot, ok_lit, '' if ok_lit else 'first (w, c_p, p, c_q, q) = %s' % (ex,))
report('Lemma 8.7.2 with the symmetric case c_p <= c_q - q when c_p < c_q (the proof\'s "symmetric")', ok_sym)

# Lemma 8.7.4: RS(i) procedure
def RS_printed(w):
    n = len(w)
    LS = LS_brute(w)  # 1..n
    LNS = {j: (LS[j - 1] if LS[j - 1] < n - j else n - j - 1) for j in range(1, n + 1)}
    keep = []; best = None
    for j in range(n, 0, -1):
        if best is not None and LNS[j] <= best: continue
        keep.append(j); best = LNS[j] if best is None else max(best, LNS[j])
    keep.sort(key=lambda j: -LNS[j])
    RS = {}
    lo = -(-n // 2)
    if keep:
        j0 = keep[0]
        for i in range(lo, n - LNS[j0]): RS[i] = 0
        for t, j in enumerate(keep):
            nxt = LNS[keep[t + 1]] if t + 1 < len(keep) else 0
            for i in range(n - LNS[j], n - nxt):
                RS[i] = n - j
    return {i: RS.get(i, 'unset') for i in range(lo, n)}

def RS_brute(w, not_left=True):
    n = len(w); out = {}
    for i in range(-(-n // 2), n):
        ps = [p for (p, k) in centred_squares(w, i) if k == 'right' or (k == 'both' and not not_left)]
        out[i] = min(ps) if ps else 0
    return out

for nl in (True, False):
    ok = True; ex = None; tot = 0
    for a, N in (('01', 12), ('012', 8)):
        for n in range(2, N + 1):
            for w in words(a, n):
                tot += 1
                if RS_printed(w) != RS_brute(w, nl):
                    ok = False
                    if ex is None: ex = (w, RS_printed(w), RS_brute(w, nl))
    report('Lemma 8.7.4 procedure vs smallest %s square centred at i (%d words)' % ('right-external, not left-external' if nl else 'right-external (either)', tot), ok, '' if ok else 'first %s' % (ex,))

print('FAILS', fails)
sys.exit(1 if fails else 0)
