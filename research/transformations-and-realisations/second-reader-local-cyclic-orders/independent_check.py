#!/usr/bin/env python3
"""Second-reader independent checks for local-cyclic-order-realisability.

Written from the definitions only; imports nothing from the original
investigation's local_cycles.py / verify_all.py. Every local first-return
cycle is computed by literally sorting the N rotations of a Lyndon word.

Checks R1-R9 (frozen before running; see README.md in this directory):
  R1  binary: Phi injective, r(w) = r_lo, criterion (1)+(C1)+(C2) of Theorem D
      equals the image exactly, saturation set, (C1)/(C2) independence
  R2  binary single-block fibre counts p_{<=n_a}(n_b-comaj), p_{<=n_b}(n_a-maj)
  R3  Corollary F family and its three realisations, 3 <= n <= 10
  R4  Christoffel pure-rotation pairs, coprime n_a+n_b <= 14
  R5  alphabet reversal equivariance (binary N<=12, ternary N<=9); word-reversal witness
  R6  ternary: (3,3,1) witness; pairwise-vs-global gap for every Parikh vector
      with n_i >= 3 and N <= 11, plus (4,4,4); (3,5,3) sigma_b fibre size 8
  R7  ternary non-injectivity for every Parikh vector with N <= 10
  R8  (5,5,5) surjectivity (open question 3 of the original record)
  R10 binary marginal-vs-joint gap: Parikh vectors n_a+n_b <= 11 having a pair of
      marginally realisable cycles that is not jointly realisable
  R9  (C1)-only vs (C2)-only counts for 2 <= n_a <= n_b, n_a+n_b <= 13, (n_a-1)!(n_b-1)! <= 400000
"""
import itertools
import sys
from collections import Counter, defaultdict
from math import factorial, gcd


def multiset_perms(counts, letters):
    # generate all words with given letter counts (lexicographic, no duplicates)
    n = sum(counts)
    counts = list(counts)
    word = []

    def rec():
        if len(word) == n:
            yield ''.join(word)
            return
        for i, l in enumerate(letters):
            if counts[i]:
                counts[i] -= 1
                word.append(l)
                yield from rec()
                word.pop()
                counts[i] += 1
    yield from rec()


def is_lyndon(w):
    return all(w < w[i:] + w[:i] for i in range(1, len(w)))


def lyndon_words(counts, letters):
    for w in multiset_perms(counts, letters):
        if is_lyndon(w):
            yield w


def local_cycles(w, letters):
    """Return (tuple of one-line local first-return cycles, psi)."""
    N = len(w)
    rots = sorted((w[i:] + w[:i], i) for i in range(N))
    rank = {start: r for r, (_, start) in enumerate(rots)}
    psi = [rank[(start + 1) % N] for (_, start) in rots]
    first = [rot[0] for rot, _ in rots]
    sig = []
    off = 0
    for l in letters:
        m = w.count(l)
        block = range(off, off + m)
        s = []
        for x in block:
            y = psi[x]
            while not (off <= y < off + m):
                y = psi[y]
            s.append(y - off)
        sig.append(tuple(s))
        off += m
    return tuple(sig), psi


def single_cycle(p):
    n = len(p)
    seen, x, c = set(), 0, 0
    while x not in seen:
        seen.add(x)
        x = p[x]
        c += 1
    return c == n


def cycles(m):
    return [p for p in itertools.permutations(range(m)) if single_cycle(p)]


def des(p):
    return [i for i in range(len(p) - 1) if p[i] > p[i + 1]]


def std(vals):
    order = sorted(vals)
    return tuple(order.index(v) for v in vals)


def exit_map(sig, stay):
    """tau(sigma, S): external entries E -> exits X, zero-step convention."""
    m = len(sig)
    img = {sig[x] for x in stay}
    E = [e for e in range(m) if e not in img]
    out = []
    for e in E:
        y = e
        while y in stay:
            y = sig[y]
        out.append(y)
    return out


def criterion(sa, sb):
    """Theorem D as stated (1)+(C1)+(C2); returns (ok, c1, c2, r)."""
    na, nb = len(sa), len(sb)
    ra = na - 1 - min(des(sa)) if na >= 2 else 1
    rb = 1 + max(des(sb)) if nb >= 2 else 1
    r = max(1, ra, rb)
    if r > min(na, nb):
        return False, None, None, r
    Aaa = set(range(na - r))
    Bbb = set(range(r, nb))
    tau_a = exit_map(sa, Aaa)
    tau_b = exit_map(sb, Bbb)
    c1 = std([sa[x] for x in range(na - r, na)]) == std(tau_b)
    c2 = std([sb[y] for y in range(r)]) == std(tau_a)
    return c1 and c2, c1, c2, r


def L(*n):
    def mu(k):
        r, p = 1, 2
        while p * p <= k:
            if k % p == 0:
                k //= p
                if k % p == 0:
                    return 0
                r = -r
            p += 1
        return -r if k > 1 else r
    g = 0
    for x in n:
        g = gcd(g, x)
    N = sum(n)
    s = 0
    for d in range(1, g + 1):
        if g % d == 0:
            m = factorial(N // d)
            for x in n:
                m //= factorial(x // d)
            s += mu(d) * m
    return s // N


def partitions_at_most(s, m):
    if s < 0:
        return 0
    # p_{<=m}(s)
    table = [1] + [0] * s
    for part in range(1, m + 1):
        for v in range(part, s + 1):
            table[v] += table[v - part]
    return table[s]


FAIL = []


def check(name, cond, detail=''):
    if not cond:
        FAIL.append((name, detail))
        print('FAIL', name, detail)


def R1_R2():
    sat = set()
    tot_nk = 0
    indep = {}
    for N in range(2, 15):
        for na in range(1, N):
            nb = N - na
            img = {}
            for w in lyndon_words((na, nb), 'ab'):
                sig, _ = local_cycles(w, 'ab')
                check('R1-inj', sig not in img, (w, img.get(sig)))
                img[sig] = w
                runs = sum(1 for i in range(N) if w[i] == 'a' and w[(i + 1) % N] == 'b')
                ok, c1, c2, r = criterion(*sig)
                check('R1-run', r == runs, (w, r, runs))
                check('R1-sound', ok, w)
            tot_nk += len(img)
            check('R1-L', len(img) == L(na, nb), (na, nb))
            if factorial(na - 1) * factorial(nb - 1) == len(img):
                sat.add((na, nb))
            if na + nb <= 11:
                ca, cb = cycles(na), cycles(nb)
                only1 = only2 = 0
                for sa in ca:
                    for sb in cb:
                        ok, c1, c2, r = criterion(sa, sb)
                        check('R1-complete', ok == ((sa, sb) in img), (sa, sb))
                        if c1 is not None and c1 and not c2:
                            only1 += 1
                        if c1 is not None and c2 and not c1:
                            only2 += 1
                indep[(na, nb)] = (only1, only2)
                # R2 single-block counts
                fa, fb = Counter(s[0] for s in img), Counter(s[1] for s in img)
                for sa in ca:
                    comaj = sum(na - 1 - i for i in des(sa))
                    check('R2-a', fa[sa] == partitions_at_most(nb - comaj, na), (na, nb, sa))
                for sb in cb:
                    maj = sum(i + 1 for i in des(sb))
                    check('R2-b', fb[sb] == partitions_at_most(na - maj, nb), (na, nb, sb))
    check('R1-sat', sat == {(1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (3, 2)}, sorted(sat))
    first_indep = min((a + b, (a, b)) for (a, b), (x, y) in indep.items() if x and y)
    print(f'R1/R2: {tot_nk} binary necklaces N<=14; saturation set {sorted(sat)}; '
          f'first (C1)/(C2) independence at {first_indep[1]}')


def R3():
    for n in range(3, 11):
        sp = tuple((i + 1) % n for i in range(n))
        sm = tuple((i - 1) % n for i in range(n))
        ok, c1, c2, r = criterion(sm, sp)
        check('R3-obstr', (not ok) and r == n - 1 and not c1 and not c2, n)
        for w, want in [('a' * n + 'b' * n, (sp, sm)),
                        ('aa' + 'ba' * (n - 2) + 'bb', (sp, sp)),
                        ('aabb' + 'ab' * (n - 2), (sm, sm))]:
            sig, _ = local_cycles(w, 'ab')
            check('R3-real', sig == want, (n, w, sig))
    print('R3: Corollary F checked for 3<=n<=10')


def R4():
    cnt = 0
    for N in range(2, 15):
        for na in range(1, N):
            nb = N - na
            if gcd(na, nb) != 1:
                continue
            psi = [(x + nb) % N for x in range(N)]
            bwt = ''.join('a' if (i - nb) % N < na else 'b' for i in range(N))
            check('R4-bwt', bwt == 'b' * nb + 'a' * na, (na, nb))
            # find the necklace with this psi by brute force
            want = (tuple((x + nb) % na for x in range(na)), tuple((y - na) % nb for y in range(nb)))
            found = [w for w in lyndon_words((na, nb), 'ab') if local_cycles(w, 'ab')[1] == psi]
            check('R4-unique', len(found) == 1, (na, nb))
            check('R4-sig', local_cycles(found[0], 'ab')[0] == want, (na, nb))
            cnt += 1
    print(f'R4: {cnt} coprime pairs')


def rev(s):
    m = len(s)
    return tuple(m - 1 - s[m - 1 - u] for u in range(m))


def R5():
    for counts, letters in [((a, N - a), 'ab') for N in range(2, 13) for a in range(1, N)] + \
            [((a, b, N - a - b), 'abc') for N in range(3, 10) for a in range(1, N) for b in range(1, N - a)]:
        tr = str.maketrans(letters, letters[::-1])
        for w in lyndon_words(counts, letters):
            sig, _ = local_cycles(w, letters)
            sig2, _ = local_cycles(w.translate(tr), letters)
            check('R5-alpha', sig2 == tuple(rev(s) for s in reversed(sig)), w)
    s1 = local_cycles('aaababbb', 'ab')[0][0]
    s2 = local_cycles('aaababbb'[::-1], 'ab')[0][0]
    check('R5-wordrev', s1 == (1, 2, 3, 0) and s2 == (1, 3, 0, 2), (s1, s2))
    print('R5: alphabet reversal equivariance and word-reversal witness confirmed')


def ternary_image(counts):
    fib = defaultdict(list)
    for w in lyndon_words(counts, 'abc'):
        fib[local_cycles(w, 'abc')[0]].append(w)
    return fib


def gap_report(counts):
    fib = ternary_image(counts)
    img = set(fib)
    ab = {(s[0], s[1]) for s in img}
    ac = {(s[0], s[2]) for s in img}
    bc = {(s[1], s[2]) for s in img}
    C = [cycles(n) for n in counts]
    tot = pw = 0
    gaps = []
    for t in itertools.product(*C):
        tot += 1
        if (t[0], t[1]) in ab and (t[0], t[2]) in ac and (t[1], t[2]) in bc:
            pw += 1
            if t not in img:
                gaps.append(t)
    return fib, tot, pw, gaps


def R6():
    sig = local_cycles('aabbcab', 'abc')[0]
    check('R6-331', sig[:2] == ((2, 0, 1), (1, 2, 0)), sig)
    fib331 = ternary_image((3, 3, 1))
    check('R6-331-all', len(fib331) == 4, len(fib331))
    gapvecs = {}
    for N in range(9, 12):
        for a in range(3, N):
            for b in range(3, N - a):
                c = N - a - b
                if c < 3:
                    continue
                fib, tot, pw, gaps = gap_report((a, b, c))
                if gaps:
                    gapvecs[(a, b, c)] = (tot, pw, len(gaps), gaps)
                print(f'  ({a},{b},{c}): |C|={tot} pairwise={pw} image={len(fib)} gaps={len(gaps)}')
    fib, tot, pw, gaps = gap_report((4, 4, 4))
    print(f'  (4,4,4): |C|={tot} pairwise={pw} image={len(fib)} gaps={len(gaps)}')
    check('R6-444', not gaps and len(fib) == tot)
    check('R6-gapvecs', set(gapvecs) == {(3, 5, 3), (5, 3, 3), (3, 3, 5)}, sorted(gapvecs))
    tot, pw, ng, gaps = gapvecs[(3, 5, 3)]
    check('R6-353', tot == 96 and pw == 96 and ng == 2, (tot, pw, ng))
    check('R6-353-trip', set(gaps) == {((1, 2, 0), (2, 4, 3, 1, 0), (2, 0, 1)),
                                       (rev((2, 0, 1)), rev((2, 4, 3, 1, 0)), rev((1, 2, 0)))}, gaps)
    check('R6-533', gapvecs[(5, 3, 3)][2] == 6 and gapvecs[(3, 3, 5)][2] == 6)
    # sigma_b fibre of (0 2 3 1 4) in (3,5,3): exactly 8 necklaces; record their (sigma_a, sigma_c)
    fibb = [(w, s) for s, ws in ternary_image((3, 5, 3)).items() if s[1] == (2, 4, 3, 1, 0) for w in ws]
    check('R6-fibb', len(fibb) == 8, len(fibb))
    print('R6: sigma_b-fibre in (3,5,3):', sorted((s[0], s[2]) for _, s in fibb))


def R7():
    inj = []
    for N in range(3, 11):
        for a in range(1, N):
            for b in range(1, N - a):
                c = N - a - b
                fib = ternary_image((a, b, c))
                if max(len(v) for v in fib.values()) == 1:
                    inj.append((a, b, c))
    check('R7', not inj, inj)
    print('R7: ternary Parikh vectors N<=10 on which Phi is injective:', inj)


def R8():
    fib = ternary_image((5, 5, 5))
    print(f'R8: (5,5,5) necklaces={sum(map(len, fib.values()))} (L={L(5,5,5)}), '
          f'image={len(fib)} of {24 ** 3}, max fibre={max(map(len, fib.values()))}')
    return len(fib)


def R9():
    rows = []
    for N in range(4, 14):
        for na in range(2, N - 1):
            nb = N - na
            if na > nb or factorial(na - 1) * factorial(nb - 1) > 400000:
                continue
            o1 = o2 = 0
            for sa in cycles(na):
                for sb in cycles(nb):
                    ok, c1, c2, r = criterion(sa, sb)
                    if c1 is None:
                        continue
                    o1 += c1 and not c2
                    o2 += c2 and not c1
            rows.append((na, nb, o1, o2))
            check('R9-eq', o1 == o2, (na, nb, o1, o2))
    print('R9: (n_a, n_b, #C1-only, #C2-only):', rows)


def R10():
    gaps = []
    for N in range(2, 12):
        for na in range(1, N):
            nb = N - na
            img = {local_cycles(w, 'ab')[0] for w in lyndon_words((na, nb), 'ab')}
            ma = {s[0] for s in img}
            mb = {s[1] for s in img}
            if any((x, y) not in img for x in ma for y in mb):
                gaps.append((na, nb))
    check('R10', gaps and min(gaps, key=sum) == (3, 3) and
          all(a >= 3 and b >= 3 for a, b in gaps), gaps)
    print('R10: binary vectors with marginal-vs-joint gap (N<=11):', gaps)


if __name__ == '__main__':
    which = sys.argv[1:] or ['R1', 'R3', 'R4', 'R5', 'R6', 'R7', 'R8', 'R9', 'R10']
    for name in which:
        {'R1': R1_R2, 'R3': R3, 'R4': R4, 'R5': R5, 'R6': R6, 'R7': R7, 'R8': R8, 'R9': R9, 'R10': R10}[name]()
    print('FAILURES:', len(FAIL))
    for f in FAIL[:20]:
        print('  ', f)
