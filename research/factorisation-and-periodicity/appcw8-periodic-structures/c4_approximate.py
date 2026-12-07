"""Checks for appcw ch. 8 sec. 8.8 (manuscript pp. 427-439). Ranges fixed before running:
binary n <= 12 and ternary n <= 8 for K = 1, 2 unless stated."""
import sys
from words import *

fails = 0
def report(name, ok, detail=''):
    global fails
    fails += (not ok)
    print(('PASS ' if ok else 'FAIL ') + name + (' :: ' + detail if detail else ''))

def is_Krep(r, p, K):
    return 2 * p <= len(r) and hamming(r[:len(r) - p], r[p:]) <= K

def is_Krun(r, p, K):
    return 2 * p <= len(r) and all(hamming(r[i:i + p], r[i + p:i + 2 * p]) <= K for i in range(len(r) - 2 * p + 1))

def maximal(w, p, K, pred):
    """maximal occurrences (i, j) 1-based of factors satisfying pred with period p."""
    n = len(w); out = set()
    for i in range(n):
        for j in range(i + 2 * p - 1, n):
            if not pred(w[i:j + 1], p, K): continue
            if i > 0 and pred(w[i - 1:j + 1], p, K): continue
            if j < n - 1 and pred(w[i:j + 2], p, K): continue
            out.add((i + 1, j + 1))
    return out

# p. 428 examples
report('p428 h(baaacb, bcabcb) = 2', hamming('baaacb', 'bcabcb') == 2)
report('p428 abaaabbacbbacb is a 2-repetition of period 4', is_Krep('abaaabbacbbacb', 4, 2))
report('p428 abcabcabcabdabdabdabdabd is a 1-repetition of period 3', is_Krep('abcabcabcabdabdabdabdabd', 3, 1))
report('p428 abcabcabcabbabcabcabcabb is not a 1-repetition of period 3', not is_Krep('abcabcabcabbabcabcabcabb', 3, 1),
       'mismatches = %d; it is a 1-run of period 3: %s' % (hamming('abcabcabcabbabcabcabcabb'[:-3], 'abcabcabcabbabcabcabcabb'[3:]), is_Krun('abcabcabcabbabcabcabcabb', 3, 1)))

# Example 8.8.1
w = '0100101001001010010100100101001001'
runs = sorted(maximal(w, 6, 3, is_Krun))
print('INFO Example 8.8.1 word (length %d) is a Fibonacci prefix:' % len(w), w == ('0100101001001010010100100101001001010010100100101001'[:len(w)]))
print('INFO maximal 3-runs of period 6:', [(i, j, w[i - 1:j]) for (i, j) in runs])
reps = sorted(maximal(w, 6, 3, is_Krep))
inside = {r: [q for q in reps if r[0] <= q[0] and q[1] <= r[1]] for r in runs}
print('INFO maximal 3-repetitions of period 6:', [(i, j, w[i - 1:j]) for (i, j) in reps])
for r in runs: print('INFO   run', r, 'contains', inside[r])
disp1 = [(2, 18), (2, 15), (3, 17), (5, 19), (6, 18)]
ident = [w[i - 1:j] for (i, j) in runs]
report('Example 8.8.1: exactly three maximal 3-runs of period 6, two of them equal words', len(runs) == 3 and len(set(ident)) == 2)
report('Example 8.8.1: each of the two equal runs contains four maximal 3-repetitions; the third run is itself one',
       len(runs) == 3 and sorted(len(inside[r]) for r in runs) == [1, 4, 4] and any(inside[r] == [r] for r in runs),
       'counts ' + str([len(inside[r]) for r in runs]))

# Lemma 8.8.2 and the (000100)^n example
ok = True; ex = None; tot = 0
for a, N in (('01', 12), ('012', 8)):
    for n in range(2, N + 1):
        for r in words(a, n):
            for p in range(1, n // 2 + 1):
                s = hamming(r[:n - p], r[p:])
                for K in (1, 2):
                    if not is_Krun(r, p, K) or s < K: continue
                    tot += 1
                    c = len(maximal(r, p, K, is_Krep))
                    if c != s - K + 1:
                        ok = False
                        if ex is None: ex = (r, p, K, s, c)
report('Lemma 8.8.2: a K-run of period p with s >= K mismatches contains s-K+1 maximal K-repetitions (%d cases)' % tot, ok, '' if ok else str(ex))
ok = all(is_Krun('000100' * m, 3, 1) and len(maximal('000100' * m, 3, 1, is_Krep)) == 2 * m - 1 for m in range(1, 8))
report('p430 (000100)^n is a 1-run of period 3 containing 2n-1 1-repetitions, n = 1..7', ok)

# Theorem 8.8.3 and Mismatch-Right-Repetitions
def LPk(w, l, p, k):  # (8.8.1), 1-based l, p
    n = len(w); j = 0; mm = 0
    while l + p + j <= n:
        if w[l + p + j - 1] != w[l + j]:
            if mm == k: break
            mm += 1
        j += 1
    return j

def LSk(w, l, p, k):  # (8.8.2)
    j = 0; mm = 0
    while l - j >= 1 and l + p - j <= len(w):
        if w[l + p - j - 1] != w[l - j - 1]:
            if mm == k: break
            mm += 1
        j += 1
    return j

def thm883(w, l, K, end_arg, ls_upper):
    out = set()
    n = len(w)
    for p in range(1, n - l + 1):
        for k in range(K + 1):
            LS = LSk(w, l, p, (K - k) if ls_upper else k)
            if LS + LPk(w, l, p + 1, k) >= p:
                LSs = LSk(w, l, p, K - k)
                out.add((l - LSs + 1, l + p + LPk(w, l, p + end_arg, k), p))
    return out

def classify_extra(w, l, K, t):
    i, j, p = t
    n = len(w)
    # boundary-limited: the left extension reached position 1 with fewer than K-k mismatches, or
    # the right reached n with fewer than k, for every k producing t
    return i == 1 or j >= n

def brute883(w, l, K):
    n = len(w); out = set()
    for p in range(1, n // 2 + 1):
        if hamming(w[:n - p], w[p:]) < K: continue  # source excludes words with fewer than K mismatches
        for (i, j) in maximal(w, p, K, is_Krep):
            if i - 1 <= l <= j + 1 and j - max(i, l + 1) + 1 >= p:
                out.add((i, j, p))
    return out

for label, end_arg, lsu in (('theorem as printed: end l+p+LP^(k)(p)', 0, True),
                            ('end l+p+LP^(k)(p+1)', 1, True),
                            ('Mismatch-Right-Repetitions line 9 test with LS^(k) and end LP^(k)(p+1)', 1, False)):
    ok = True; ex = None; tot = 0; extra = missing = 0; nonboundary = [0]
    for a, N in (('01', 11), ('012', 7)):
        for n in range(3, N + 1):
            for w in words(a, n):
                for K in (1, 2):
                    for l in range(2, n):
                        tot += 1
                        got = {t for t in thm883(w, l, K, end_arg, lsu) if hamming(w[:n - t[2]], w[t[2]:]) >= K}
                        want = brute883(w, l, K)
                        if got != want:
                            ok = False
                            extra += len(got - want); missing += len(want - got)
                            nonbd = [t for t in got - want if not classify_extra(w, l, K, t)]
                            nonboundary[0] += len(nonbd)
                            if ex is None: ex = (w, l, K, sorted(got - want), sorted(want - got))
    report('Thm 8.8.3, %s (%d (w, l, K) cases)' % (label, tot), ok, '' if ok else 'extra %d (of which %d not touching an end of w) missing %d; first %s' % (extra, nonboundary[0], missing, ex))

# Lemma 8.8.4 (LZ-factorisation with overlapping copies, sec. 8.8.2)
for sentinel in ('', '#'):
  ok = True; ex = None; tot = 0
  for a, N in (('01', 12), ('012', 8)):
    for n in range(2, N + 1):
        for u in words(a, n):
            w = u + sentinel
            fs = lz_factorisation(w, True)
            b = [0]
            for f in fs: b.append(b[-1] + len(f))
            spans = [(b[t] + 1, b[t + 1]) for t in range(len(fs))]
            for K in (1, 2):
                for p in range(1, len(w) // 2 + 1):
                    for (i, j) in maximal(w, p, K, is_Krep):
                        tot += 1
                        s0 = j - p + 1
                        inside = sum(1 for (x, y) in spans if s0 <= x and y <= j)
                        if inside >= K + 1:
                            ok = False
                            if ex is None: ex = (w, K, p, (i, j), fs)
  report('Lemma 8.8.4: the period-length suffix of a maximal K-repetition contains at most K whole LZ-factors, words %s (%d cases)' % ('u (last factor may be cut by the end)' if not sentinel else 'u# (unique last letter)', tot), ok, '' if ok else str(ex))

print('FAILS', fails)
sys.exit(1 if fails else 0)
