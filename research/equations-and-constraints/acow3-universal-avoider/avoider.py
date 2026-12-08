#!/usr/bin/env python3
"""Universal avoider w(k) and avoidability bounds (acow-ms ch. 3, secs. 3.1, 3.2.3, 3.3.3-3.3.4).

Run: python3 avoider.py [all|selftest|r1|r2|r3|r4|r5|r6|r7|r8] > results.txt
Patterns are tuples of ints in normal form. Words are Python strings over single characters.
"""
import itertools
import re
import sys
import time
from fractions import Fraction

sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/zimin-avoidability')
from zimin import patterns, reducible, adjacency_components  # noqa: E402

# ---------------------------------------------------------------- encounter tests


def pattern_regex(p):
    seen, out = {}, []
    for x in p:
        if x in seen:
            out.append('\\%d' % seen[x])
        else:
            seen[x] = len(seen) + 1
            out.append('(.+)')
    return re.compile(''.join(out), re.S)


def encounters(w, p):
    if not p:
        return True
    return pattern_regex(p).search(w) is not None


def encounters_brute(w, p):
    """independent matcher: enumerate start, then assign images by backtracking."""
    if not p:
        return True
    n = len(w)

    def rec(pos, i, h):
        if i == len(p):
            return True
        x = p[i]
        if x in h:
            v = h[x]
            return w.startswith(v, pos) and rec(pos + len(v), i + 1, h)
        for L in range(1, n - pos + 1):
            h[x] = w[pos:pos + L]
            if rec(pos + L, i + 1, h):
                return True
            del h[x]
        return False
    return any(rec(s, 0, {}) for s in range(n))


import os
import subprocess

ENC_BIN = os.environ.get('ENCOUNTER_BIN', '/tmp/encounter')


def encounters_c(w, pats, cap=4_000_000_000):
    """compiled exhaustive matcher (encounter.c); w: str or list; returns {pstr: 1|0|-1}."""
    if isinstance(w, str):
        w = [ord(c) for c in w]
    inp = '%d\n%s\n%s\n' % (len(w), ' '.join(map(str, w)), '\n'.join(pstr(p) for p in pats))
    out = subprocess.run([ENC_BIN, str(cap)], input=inp, capture_output=True, text=True, check=True).stdout
    res = {}
    for line in out.splitlines():
        f = line.split()
        res[f[0]] = int(f[1])
    return res


# ---------------------------------------------------------------- phi_k and w(k)

def phi_letters(k):
    """letters a_i -> index i, b_i -> index 2k + i, as integers."""
    K = 2 * k

    def img(c):
        if c < K:  # a_i
            i = c
            return [x for t in range(k) for x in (t, K + (i + t) % K)]
        i = c - K  # b_i
        return [x for t in range(k) for x in (k + t, K + (i + t) % K)]
    return {c: img(c) for c in range(2 * K)}


def w_prefix(k, length):
    m = phi_letters(k)
    w = [0]
    while len(w) < length:
        w = [y for c in w for y in m[c]]
    return w[:length]


def to_str(w):
    return ''.join(chr(0x100 + c) for c in w)


def name(c, k):
    K = 2 * k
    return ('a%d' % c) if c < K else ('b%d' % (c - K))


def printed_rule(v, k):
    """Lemma 3.2.6 rules (manuscript p. 106), indices mod 2k."""
    K = 2 * k
    c0, c1 = v
    if c0 < K and c1 >= K:  # v = a_i b_j
        i, j = c0, c1 - K
        return (j - i) % K if i <= k - 1 else K + (j + k - i) % K
    if c0 >= K and c1 < K:  # v = b_j a_{i+1}
        j, i = c0 - K, (c1 - 1) % K
        return (j - i) % K if i <= k - 1 else K + (j + k - i) % K
    return None


def r1():
    print('## R1 Lemma 3.2.6')
    ok_all = True
    for k in (1, 2, 3, 4):
        K = 2 * k
        L = 1
        while L < 20000:
            L *= K
        w = w_prefix(k, L)
        res, pre, bad = {}, {}, []
        for n in range(len(w) - 1):
            v = (w[n], w[n + 1])
            res.setdefault(v, set()).add(n % (4 * k))
            x = w[n // K]
            pre.setdefault(v, set()).add(x)
            r = printed_rule(v, k)
            if r != x:
                bad.append((n, v, x, r))
        multi_res = [v for v in res if len(res[v]) > 1]
        multi_pre = [v for v in pre if len(pre[v]) > 1]
        even_cycle = all(w[2 * i] == i % K for i in range(len(w) // 2))
        print('k=%d prefix=%d distinct2=%d (8k^2=%d) multi-residue=%d multi-preimage=%d rule-mismatch=%d even-positions-cycle=%s'
              % (k, L, len(res), 8 * k * k, len(multi_res), len(multi_pre), len(bad), even_cycle))
        for b in bad[:5]:
            n, v, x, r = b
            print('  mismatch at n=%d v=%s%s actual x=%s printed=%s' % (n, name(v[0], k), name(v[1], k), name(x, k), None if r is None else name(r, k)))
        ok_all &= (len(res) == 8 * k * k and not multi_res and not multi_pre and not bad and even_cycle)
    print('R1 verdict:', 'pass' if ok_all else 'FAIL')


def irreducible_family(maxvars, maxlen, minlen=1):
    for p in patterns(maxvars, maxlen):
        if len(p) >= minlen:
            yield p, reducible(p)


def pstr(p):
    return ''.join('abcdefgh'[x] for x in p)


OPEN5 = ['aabac', 'aabaca', 'aabca', 'ababcb', 'abbcb']


def summarise(label, res, expect):
    hit = [k for k, v in res.items() if v == 1]
    unk = [k for k, v in res.items() if v == -1]
    no = [k for k, v in res.items() if v == 0]
    print('%s: %d patterns, encountered %d, not encountered %d, unknown (node cap) %d'
          % (label, len(res), len(hit), len(no), len(unk)))
    bad = hit if expect == 0 else no
    if bad:
        print('  %s: %s' % ('ENCOUNTERED' if expect == 0 else 'NOT ENCOUNTERED', ' '.join(sorted(bad, key=lambda x: (len(x), x)))))
    if unk:
        print('  unknown: %s' % ' '.join(sorted(unk, key=lambda x: (len(x), x))))
    return hit, no, unk


def r2():
    print('## R2 Corollary 3.2.9')
    w1 = w_prefix(1, 4096)
    summarise('k=1 powers a^2..a^7 vs w(1) prefix 4096', encounters_c(w1, [(0,) * n for n in range(2, 8)]), 0)
    irr = [p for p, red in irreducible_family(3, 7) if not red]
    for L in (256, 1024):
        t0 = time.time()
        summarise('k=2 irreducible <=3 vars len<=7 vs w(2) prefix %d' % L, encounters_c(w_prefix(2, L), irr, cap=10 ** 8), 0)
        print('  (%.1fs)' % (time.time() - t0))
    open5 = [tuple('abc'.index(c) for c in s) for s in OPEN5]
    print('  open five reducible?', [reducible(p) for p in open5])
    summarise('k=2 open five vs w(2) prefix 4096', encounters_c(w_prefix(2, 4096), open5, cap=10 ** 10), 0)


def r3():
    print('## R3 reducible patterns are encountered by w(2) prefix 1024')
    red = [p for p, r in irreducible_family(3, 7) if r and p]
    summarise('k=2 reducible <=3 vars len 1..7 vs w(2) prefix 1024', encounters_c(w_prefix(2, 1024), red), 1)


def r4():
    print('## R4 Theorem 3.3.4 arithmetic')
    for n in range(1, 41):
        Nn = 4 * ((n + 2) // 2)  # 4 ceil((n+1)/2)
        assert Nn <= 2 * n + 4, n
    eq = [n for n in range(1, 41) if 4 * ((n + 2) // 2) == 2 * n + 4]
    print('4 ceil((n+1)/2) <= 2n+4 for n=1..40: pass; equality exactly at n =', eq)
    print('frozen prediction \"equality exactly for odd n\" (mine, not the source): refuted; equality holds exactly for even n')
    print('N_1..N_6 =', [4 * ((n + 2) // 2) for n in range(1, 7)])


def Nn(n):
    return 4 * ((n + 2) // 2)


def Tn(n):
    v = Fraction(Nn(n) - 1) * (n + 1) * (n + 2) / 2 + n * n + 2 * n + 4
    assert v.denominator == 1
    return int(v)


def S_seq(N):
    S = {1: 3}
    for n in range(2, N + 1):
        S[n] = Tn(n) + 2 * S[n - 1] + sum(i * S[n + 1 - i] for i in range(2, n + 1))
    return S


def g_image(n, i, B):
    """g(a_i) of manuscript p. 112 as a string over {a,b}; B[j] = B_j."""
    N = Nn(n)

    def z(j):
        return ('a' + 'b' * j) * (B[n - j] - 1) + 'a' + 'b' * (n + j * N)
    s = 'a' * (B[n - 1] + 1) + 'b' * (n + i)
    for j in range(1, n):
        s += z(j) + 'b' * i
    s += 'a' + 'b' * (n + n * N + i) + 'a'
    return s


def g_image_printed_order(n, i, B):
    """literal printed order: a^{B+1} b^{n+i} z1 b^i z2 b^i ... z_{n-2} b^i z_{n-1} b^i a b^{n+nN+i} a"""
    return g_image(n, i, B)


def r5():
    print('## R5 Theorem 3.3.5 arithmetic')
    S = S_seq(200)
    ratios = [(n, Fraction(S[n], 5 ** n)) for n in range(1, 201)]
    worst = max(ratios, key=lambda t: t[1])
    print('S_1..S_8 =', [S[n] for n in range(1, 9)])
    print('T_1..T_8 =', [Tn(n) for n in range(1, 9)])
    print('max S_n/5^n over n<=200: n=%d value=%.6f; all < 200: %s' % (worst[0], float(worst[1]), all(r < 200 for _, r in ratios)))
    print('S_n/5^n at n=10,50,100,200: %s' % [round(float(dict(ratios)[n]), 6) for n in (10, 50, 100, 200)])
    for th in (4, 5):
        print('S_n/%d^n at n=50,100,200: %s' % (th, [float(Fraction(S[n], th ** n)) for n in (50, 100, 200)]))
    for n in range(2, 13):
        B = {j: S[j] for j in range(1, n)}
        M = Tn(n) + 2 * B[n - 1] + sum(i * B[n + 1 - i] for i in range(2, n + 1))
        lens = [len(g_image(n, i, B)) for i in range(Nn(n))]
        rhs = max(lens) + B[n - 1] + 1
        print('n=%d M=%d max|g(a_i)|+B_{n-1}+1=%d diff M-rhs=%d' % (n, M, rhs, M - rhs))
    S4 = S_seq(400)
    print('growth: S_400/S_399 = %.12f; 1/(1-2^(-1/3)) = %.12f' % (float(Fraction(S4[400], S4[399])), 1 / (1 - 2 ** (-1 / 3))))
    th = 5
    K = Fraction(2, th) + sum(Fraction(i, th ** (i - 1)) for i in range(2, 400))
    C = max(Fraction(3, th), max(Fraction(Tn(n), th ** n) / (1 - K) for n in range(1, 80)))
    print('theta=5: K (sum truncated at i=399) = %.6f; C = max(3/theta, max_n T_n/((1-K) theta^n)) = %.4f (< 200: %s)' % (float(K), float(C), C < 200))


def thue_morse(L):
    return ''.join('ab'[bin(i).count('1') % 2] for i in range(L))


def fixed_point(m, a, L):
    w = a
    while len(w) < L:
        w = ''.join(m[c] for c in w)
    return w[:L]


def longest_avoider(p, k, cap=10 ** 7):
    """exhaustive extension search over k letters (letters introduced in order)."""
    rx = pattern_regex(p)
    best = [0]
    nodes = [0]

    def suffix_hit(w):
        # new occurrences must end at the last letter
        return any(rx.fullmatch(w, s) for s in range(len(w)))

    t0 = time.time()

    def rec(w, used):
        nodes[0] += 1
        if nodes[0] > cap or (nodes[0] % 1000 == 0 and time.time() - t0 > 60):
            raise TimeoutError
        best[0] = max(best[0], len(w))
        for c in range(min(used + 1, k)):
            w2 = w + 'abcdefgh'[c]
            if not suffix_hit(w2):
                rec(w2, max(used, c + 1))
    try:
        rec('', 0)
    except TimeoutError:
        return None, nodes[0]
    return best[0], nodes[0]


def overlap_period(t):
    """least p such that t has a factor of length 2p+1 with period p, else None."""
    import numpy as np
    a = np.frombuffer(t.encode(), dtype=np.uint8)
    for p in range(1, len(a) // 2 + 1):
        eq = (a[:-p] == a[p:]).astype(np.int8)
        # longest run of equalities >= p+1 means a factor of length 2p+1 with period p
        d = np.diff(np.concatenate(([0], eq, [0])))
        runs = np.flatnonzero(d == -1) - np.flatnonzero(d == 1)
        if runs.size and runs.max() >= p + 1:
            return p
    return None


def r6():
    print('## R6 Propositions 3.1.1-3.1.3')
    t = thue_morse(8192)
    r = encounters_c(t, [(0, 0, 0)])
    print('Thue-Morse 8192: encounters aaa=%s (1 yes, 0 no, -1 unknown)' % r['aaa'])
    # w encounters ababa iff w has a factor of length 2p+1 with period p (u = its first letter,
    # v = the next p-1 letters; conversely uvuvu has period |uv| and length >= 2|uv|+1).
    found = overlap_period(t)
    assert overlap_period('abbabaabaab') == 3 and overlap_period('abbabaab') is None  # controls
    print('Thue-Morse 8192: factor of length 2p+1 with period p (i.e. encounters ababa): %s' % ('none' if found is None else 'p=%d' % found))
    u = fixed_point({'a': 'abc', 'b': 'ac', 'c': 'b'}, 'a', 4096)
    print('u 4096: encounters aa (square)=%s' % encounters_c(u, [(0, 0)])['aa'])
    sig = {'a': 'abb', 'b': 'ab', 'c': 'a'}
    su = ''.join(sig[c] for c in u)
    print('sigma(u) is a prefix of Thue-Morse: %s (len %d)' % (su == thue_morse(len(su)), len(su)))
    for k in (1, 2, 3, 4):
        L, nodes = longest_avoider((0, 1, 0), k)
        print('Prop 3.1.2 k=%d longest aba-avoider=%s (2k=%d) nodes=%d' % (k, L, 2 * k, nodes))
    for k, (p, lname) in [(2, ((0, 1, 0), 'aba')), (3, ((0, 1, 0), 'aba'))]:
        l = 2 * k + 1
        N = k ** l * (l + 1) + l
        Z3 = (0, 1, 0, 2, 0, 1, 0)
        L, nodes = longest_avoider(Z3, k)
        print('Prop 3.1.3 p=%s k=%d l=%d printed N=%d; exact longest abacaba-avoider=%s (threshold %s) nodes=%d'
              % (lname, k, l, N, L, None if L is None else L + 1, nodes))


def r7():
    print('## R7 Problem 3.2.2 hint: w(1) avoids locked patterns')
    locked = []
    for p in patterns(3, 7):
        if not p:
            continue
        n, comp = adjacency_components(p)
        if len(set(comp)) == 1:
            locked.append(p)
    summarise('locked <=3 vars len<=7 vs w(1) prefix 256', encounters_c(w_prefix(1, 256), locked, cap=2 * 10 ** 9), 0)
    summarise('locked <=3 vars len<=7 vs w(1) prefix 1024', encounters_c(w_prefix(1, 1024), locked, cap=10 ** 8), 0)


def r8():
    print('## R8 sharpness of 2k-1 at k=1 (exploratory)')
    irr2 = [p for p, red in irreducible_family(2, 6) if not red and max(p) >= 1]
    summarise('irreducible 2-variable len<=6 vs w(1) prefix 1024', encounters_c(w_prefix(1, 1024), irr2), 0)


def selftest():
    print('## selftest: regex matcher vs brute matcher')
    import random
    rnd = random.Random(20261208)
    pats = [p for p in patterns(3, 5) if p]
    n = 0
    for trial in range(300):
        L = rnd.randint(1, 40)
        k = rnd.randint(2, 3)
        w = ''.join(rnd.choice('abc'[:k]) for _ in range(L))
        for p in rnd.sample(pats, 12):
            a, b = encounters(w, p), encounters_brute(w, p)
            assert a == b, (w, p)
            n += 1
    for k in (1, 2):
        w = to_str(w_prefix(k, 40))
        for p in pats:
            assert encounters(w, p) == encounters_brute(w, p)
            n += 1
    print('agreement on %d (word, pattern) pairs: pass' % n)
    m = 0
    for trial in range(60):
        w = ''.join(rnd.choice('abc') for _ in range(rnd.randint(1, 30)))
        r = encounters_c(w, pats)
        for p in pats:
            assert (r[pstr(p)] == 1) == encounters(w, p), (w, p)
            m += 1
    print('compiled matcher agrees with regex matcher on %d pairs: pass' % m)


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    steps = {'selftest': selftest, 'r1': r1, 'r2': r2, 'r3': r3, 'r4': r4, 'r5': r5, 'r6': r6, 'r7': r7, 'r8': r8}
    for key in (steps if which == 'all' else [which]):
        t0 = time.time()
        steps[key]()
        print('(%s %.1fs)' % (key, time.time() - t0))
        sys.stdout.flush()
