#!/usr/bin/env python3
"""The universal avoider w(k) of acow-ms ch. 3 (p. 106) and checks C1-C4.

Letters of A_k: ('a', i) and ('b', i), 0 <= i < 2k; encoded as ints a_i -> i, b_i -> 2k + i.
Run: python3 avoider.py c1 | c2 | c3 | c4 | toeplitz
"""
import os, re, sys, time, itertools, multiprocessing as mp

HERE = os.path.dirname(os.path.abspath(__file__))
ZIMIN = os.path.join(HERE, '..', '..', 'equations-and-constraints', 'zimin-avoidability')
sys.path.insert(0, os.path.abspath(ZIMIN))
import zimin  # noqa: E402  (reused unmodified: normalise, patterns, adjacency_components, free_sets, reducible, zimin)


# ---------------- the morphism phi_k (p. 106) ----------------
def phi(k):
    """phi_k(a_i) = a_0 b_i a_1 b_{i+1} ... a_{k-1} b_{i+k-1};
       phi_k(b_i) = a_k b_i a_{k+1} b_{i+1} ... a_{2k-1} b_{i+k-1}; indices mod 2k."""
    m = 2 * k
    A = lambda i: i % m
    B = lambda i: m + (i % m)
    img = {}
    for i in range(m):
        img[A(i)] = tuple(x for s in range(k) for x in (A(s), B(i + s)))
        img[B(i)] = tuple(x for s in range(k) for x in (A(k + s), B(i + s)))
    return img


def fixed_point(k, L):
    img = phi(k)
    w = [0]
    while len(w) < L:
        w = [y for x in w for y in img[x]]
        if len(w) == 1:
            break
    # phi(a_0) starts with a_0, so iteration from a_0 gives growing prefixes
    w = [0]
    while len(w) < L:
        w = [y for x in w[: (L // (2 * k)) + 1] for y in img[x]]
    return tuple(w[:L])


def name(k, x):
    m = 2 * k
    return ('a%d' % x) if x < m else ('b%d' % (x - m))


# ---------------- C1: Lemma 3.2.6 ----------------
def factors2_closure(k):
    img = phi(k)
    first = img[0]
    S = {first[i:i + 2] for i in range(len(first) - 1)}
    frontier = list(S)
    while frontier:
        new = []
        for (x, y) in frontier:
            u = img[x] + img[y]
            for i in range(len(u) - 1):
                f = u[i:i + 2]
                if f not in S:
                    S.add(f)
                    new.append(f)
        frontier = new
    return S


def printed_decode(k, v):
    """the four printed rules of Lemma 3.2.6 (p. 106), indices mod 2k; None if no rule applies"""
    m = 2 * k
    x, y = v
    isA = lambda z: z < m
    if isA(x) and not isA(y):
        i, j = x, y - m
        if 0 <= i <= k - 1:
            return (j - i) % m              # x = a_{j-i}
        if k <= i <= 2 * k - 1:
            return m + (j + k - i) % m      # x = b_{j+k-i}
    if not isA(x) and isA(y):
        j, i1 = x - m, y
        i = (i1 - 1) % m
        if 0 <= i <= k - 1:
            return (j - i) % m              # x = a_{j-i}
        if k <= i <= 2 * k - 1:
            return m + (j + k - i) % m      # x = b_{j+k-i}
    return None


def c1(kmax=6):
    out = []
    for k in range(1, kmax + 1):
        S = factors2_closure(k)
        L = 4 * k * 4 ** 4
        w = fixed_point(k, L)
        pos = {}
        bad_mod = bad_dec = 0
        dec_mismatch = []
        for n in range(L - 1):
            v = w[n:n + 2]
            assert v in S, (k, n, v)
            r = n % (4 * k)
            if pos.setdefault(v, r) != r:
                bad_mod += 1
            x = w[n // (2 * k)]
            d = printed_decode(k, v)
            if d != x:
                bad_dec += 1
                if len(dec_mismatch) < 3:
                    dec_mismatch.append((n, [name(k, t) for t in v], name(k, x), None if d is None else name(k, d)))
        seen = {w[n:n + 2] for n in range(L - 1)}
        # recognising words per letter: 2k words with pairwise distinct last letters (proof of Lemma 3.2.7)
        rec = {}
        for v in S:
            rec.setdefault(printed_decode(k, v), []).append(v)
        rec_ok = all(len(vs) == 2 * k and len({v[1] for v in vs}) == 2 * k for vs in rec.values()) and len(rec) == 4 * k
        line = ('k=%d |F2|=%d (8k^2=%d) prefix-seen=%d bad_mod4k=%d bad_decode=%d recognising_sets_ok=%s %s'
                % (k, len(S), 8 * k * k, len(seen), bad_mod, bad_dec, rec_ok, dec_mismatch))
        print(line)
        out.append((k, len(S) == 8 * k * k and bad_mod == 0 and bad_dec == 0 and rec_ok))
    return out


# ---------------- encounter decision via backreference regex ----------------
def pattern_regex(p):
    seen = {}
    parts = []
    for x in p:
        if x in seen:
            parts.append('\\%d' % seen[x])
        else:
            seen[x] = len(seen) + 1
            parts.append('(.+?)')
    return re.compile(''.join(parts), re.S)


def encode(w):
    return ''.join(chr(0x100 + x) for x in w)


def verify_witness(p, w, start, images):
    h = [tuple(ord(c) - 0x100 for c in s) for s in images]
    u = tuple(y for x in p for y in h[x])
    return all(len(t) > 0 for t in h) and tuple(w[start:start + len(u)]) == u


_W = {}


class _Cap(Exception):
    pass


def _alarm(signum, frame):
    raise _Cap()


def _encounter(args):
    p, k, L, cap = args
    import signal
    signal.signal(signal.SIGALRM, _alarm)
    signal.alarm(int(cap))
    try:
        return _encounter_inner(p, k, L)
    except _Cap:
        return (p, k, 'unknown', None)
    finally:
        signal.alarm(0)


ENCOUNTER = os.environ.get('ENCOUNTER_BIN', '/tmp/encounter')  # cc -O2 -o /tmp/encounter encounter.c


def _encounter_inner(p, k, L):
    import subprocess
    key = (k, L)
    if key not in _W:
        _W[key] = fixed_point(k, L)
    w = _W[key]
    inp = '%d %s %d %s' % (L, ' '.join(map(str, w)), len(p), ' '.join(map(str, p)))
    out = subprocess.run([ENCOUNTER], input=inp, capture_output=True, text=True).stdout.split()
    if out[0] == 'absent':
        return (p, k, 'not-in-prefix', None)
    start, lens = int(out[1]), list(map(int, out[2:]))
    h, pos, seen = {}, start, {}
    for x in p:
        if x not in h:
            h[x] = tuple(w[pos:pos + lens[x]])
        pos += lens[x]
    u = tuple(y for x in p for y in h[x])
    assert all(len(t) > 0 for t in h.values()) and tuple(w[start:start + len(u)]) == u
    return (p, k, 'encountered', (start, lens))


def run_encounters(pats, k, L, cap=20, procs=4, log=None):
    res = {}
    with mp.Pool(procs) as pool:
        for r in pool.imap_unordered(_encounter, [(p, k, L, cap) for p in pats]):
            res[r[0]] = r
            if log:
                log.write('%d\t%s\t%s\n' % (k, pstr(r[0]), r[2]))
                log.flush()
    return res


def locked(p):
    """AG(p) connected over all 2n vertices x^L, x^R"""
    n, comp = zimin.adjacency_components(p)
    return n > 0 and len({comp[v] for v in range(2 * n)}) == 1


def pstr(p):
    return ''.join('abcdefgh'[x] for x in p)


def c2(L=4096, L2=1024):
    """Patterns in order of length.  If a pattern q already found absent from a prefix divides p
    (f(q) a factor of p, f non-erasing), then p is absent from the same prefix: an occurrence h(p) would
    contain h(f(q)).  Such rows are marked 'absent<=L(by q)'; only the rest are searched.
    Tier 1: prefix L, 20 s cap.  Tier 2 (deviation 3 of the log): a pattern over the cap is searched
    on the prefix L2 with a 60 s cap."""
    F3 = [p for p in zimin.patterns(3, 7) if p]
    F4L = [p for p in zimin.patterns(4, 8) if p and max(p) == 3 and locked(p)]
    t0 = time.time()
    rows = []
    for k in (1, 2):
        pats = sorted(set(F3 + (F4L if k == 1 else [])), key=lambda p: (len(p), p))
        absent = {L: [], L2: []}
        R = {}
        with open(os.path.join(HERE, 'runs', 'c2_progress_k%d.txt' % k), 'w') as lg:
            for n in sorted({len(p) for p in pats}):
                todo = []
                for p in (q for q in pats if len(q) == n):
                    why = None
                    for LL in (L, L2):
                        q0 = next((q for q in absent[LL] if len(q) < len(p) and divides(q, p)), None)
                        if q0 is not None:
                            why = 'absent<=%d(by %s)' % (LL, pstr(q0))
                            break
                    if why is not None:
                        R[p] = (p, k, why, None)
                    else:
                        todo.append(p)
                got = run_encounters(todo, k, L, cap=20, log=lg)
                hard = [p for p in todo if got[p][2] == 'unknown']
                got2 = run_encounters(hard, k, L2, cap=60, log=lg) if hard else {}
                for p in todo:
                    r = got[p]
                    if r[2] == 'not-in-prefix':
                        R[p] = (p, k, 'absent<=%d' % L, None)
                        absent[L].append(p)
                    elif r[2] == 'encountered':
                        R[p] = r
                    else:
                        r2 = got2[p]
                        if r2[2] == 'not-in-prefix':
                            R[p] = (p, k, 'absent<=%d' % L2, None)
                            absent[L2].append(p)
                        else:
                            R[p] = r2 if r2[2] == 'encountered' else (p, k, 'unknown', None)
                lg.write('# length %d done at %.1fs: searched %d, tier-2 %d\n' % (n, time.time() - t0, len(todo), len(hard)))
                lg.flush()
        for p, (_, _, verdict, wit) in R.items():
            rows.append((k, pstr(p), max(p) + 1, len(p), zimin.reducible(p), locked(p),
                         len(zimin.free_sets(p)) == 0, verdict, wit))
    with open(os.path.join(HERE, 'runs', 'c2_encounters.tsv'), 'w') as f:
        f.write('k\tpattern\tvars\tlen\treducible\tlocked_AG_connected\tno_free_set\tverdict\twitness(start,image_lengths)\n')
        for r in rows:
            f.write('\t'.join(map(str, r)) + '\n')
    print('c2 rows', len(rows), 'time %.1fs' % (time.time() - t0))
    return rows


# ---------------- C3: Problem 3.2.1 / H-Z ----------------
def divides(p, z):
    """p | z: f(p) is a factor of z for a non-erasing morphism f (variables to variables)"""
    zs = ''.join(chr(0x100 + x) for x in z)
    return pattern_regex(p).search(zs) is not None


def c3():
    sys.path.insert(0, os.path.abspath(ZIMIN))
    import enumerate_reducible as er
    out = []
    Z = {m: zimin.zimin(m) for m in range(0, 7)}
    # exact enumeration of reducible patterns with n <= 4 variables (from the drawn-on investigation)
    built = er.build(4)
    for n in range(0, 5):
        pats = built[n] if isinstance(built, (list, dict)) else None
        out.append((n, pats))
    return out, Z


# ---------------- C4: Theorem 3.3.4 ----------------
def c4(nmax=200):
    worst = []
    for n in range(1, nmax + 1):
        k = (n + 1 + 1) // 2  # ceil((n+1)/2)
        b = 4 * k
        assert b <= 2 * n + 4
        assert 2 * k > n
        worst.append((n, b, 2 * n + 4, b == 2 * n + 4))
    eq = [n for (n, b, c, e) in worst if e]
    print('Thm 3.3.4: 4*ceil((n+1)/2) <= 2n+4 for n<=%d; equality exactly for even n: %s'
          % (nmax, all(n % 2 == 0 for n in eq) and len(eq) == nmax // 2))


# ---------------- Toeplitz reading of w(k) ----------------
def toeplitz(kmax=4, L=1 << 14):
    """index sequence I(n) of w(k): I(2t) = t mod 2k, I(2km + 2s + 1) = I(m) + s mod 2k (s < k)"""
    for k in range(1, kmax + 1):
        m = 2 * k
        w = fixed_point(k, L)
        I = [x % m for x in w]
        par = [0 if x < m else 1 for x in w]
        ok_par = all(par[n] == n % 2 for n in range(L))
        ok_even = all(I[2 * t] == t % m for t in range(L // 2))
        ok_odd = all(I[2 * k * q + 2 * s + 1] == (I[q] + s) % m
                     for q in range(L // (2 * k)) for s in range(k))
        print('k=%d letter parity = position parity: %s; I(2t)=t mod 2k: %s; I(2kq+2s+1)=I(q)+s: %s'
              % (k, ok_par, ok_even, ok_odd))
    # k = 1 against the regular paperfolding sequence, both read as 0/1
    w = fixed_point(1, L)
    I = [x % 2 for x in w]
    J = [I[2 * t + 1] for t in range(L // 2)]  # odd-position indices: J(t) = I(t)
    # regular paperfolding f(n), n >= 1: n = 2^e (2j+1), f(n) = j mod 2 (A014707 convention, 0/1)
    def pf(n):
        while n % 2 == 0:
            n //= 2
        return ((n - 1) // 2) % 2
    seqI = I[0:L - 1]
    cand = [pf(n + 1) for n in range(0, L - 1)]
    print('k=1: I(n) = paperfolding f(n+1) for n < %d:' % (L - 1), seqI == cand)
    return I


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'c1'
    if what == 'c1':
        c1()
    elif what == 'c2':
        c2()
    elif what == 'c4':
        c4()
    elif what == 'toeplitz':
        toeplitz()
