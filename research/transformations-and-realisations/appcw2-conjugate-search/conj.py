"""Checks for appcw sec. 2.8.2-2.8.3 (manuscript pp. 149-151) and Problems
2.7.1, 2.7.2, 2.8.1, 2.8.2 (p. 153). Oracles come from definitions only.

Usage: python3 conj.py H  (H in H1..H9, or all)
"""
import itertools, sys

# ---------------------------------------------------------------- words

def canon_words(k, n):
    """All words of length n over letters 0..k-1, up to renaming (first
    occurrences in increasing order); yields strings over 'abcd'."""
    letters = 'abcd'
    def rec(prefix, used):
        if len(prefix) == n:
            yield prefix
            return
        for c in range(min(used + 1, k)):
            yield from rec(prefix + letters[c], max(used, c + 1))
    yield from rec('', 0)

def all_words(alpha, n):
    for t in itertools.product(alpha, repeat=n):
        yield ''.join(t)

def factors(y):
    return {y[i:j] for i in range(len(y) + 1) for j in range(i, len(y) + 1)}

def endpos(y, u):
    """End cuts of occurrences of u in y (cut j = position after last letter)."""
    return frozenset(j for j in range(len(u), len(y) + 1) if y[j - len(u):j] == u)

def conjugates(x):
    return {x[i:] + x[:i] for i in range(max(len(x), 1))}

def primitive_root(x):
    n = len(x)
    for p in range(1, n + 1):
        if n % p == 0 and x[:p] * (n // p) == x:
            return x[:p]
    return x

# ------------------------------------------------- suffix automaton A(x)

class SA:
    """Suffix automaton A(y): states = right classes (end-position sets) of
    factors; f = suffix link, L = length of longest word in the class."""
    def __init__(self, y):
        self.nxt = [{}]; self.f = [None]; self.L = [0]
        last = 0
        for a in y:
            cur = len(self.L)
            self.nxt.append({}); self.L.append(self.L[last] + 1); self.f.append(None)
            p = last
            while p is not None and a not in self.nxt[p]:
                self.nxt[p][a] = cur; p = self.f[p]
            if p is None:
                self.f[cur] = 0
            else:
                q = self.nxt[p][a]
                if self.L[p] + 1 == self.L[q]:
                    self.f[cur] = q
                else:
                    cl = len(self.L)
                    self.nxt.append(dict(self.nxt[q])); self.L.append(self.L[p] + 1)
                    self.f.append(self.f[q])
                    while p is not None and self.nxt[p].get(a) == q:
                        self.nxt[p][a] = cl; p = self.f[p]
                    self.f[q] = cl; self.f[cur] = cl
            last = cur
        self.last = last
        self.y = y

    def size(self):
        return len(self.L), sum(len(d) for d in self.nxt)

    def run(self, u):
        p = 0
        for a in u:
            p = self.nxt[p].get(a)
            if p is None:
                return None
        return p

def check_sa_against_oracle(y):
    """A(y) states <-> distinct endpos classes of factors; L, f as defined."""
    A = SA(y)
    classes = {}
    for u in factors(y):
        classes.setdefault(endpos(y, u), []).append(u)
    assert len(classes) == len(A.L), (y, len(classes), len(A.L))
    for E, us in classes.items():
        ps = {A.run(u) for u in us}
        assert len(ps) == 1 and None not in ps, (y, us)
        p = ps.pop()
        longest = max(us, key=len)
        assert A.L[p] == len(longest)
        if p != 0:
            shortest = min(us, key=len)
            # suffix link: class of the longest proper suffix outside the class
            assert A.f[p] == A.run(shortest[1:]), (y, us)
    return A

# ------------------------------------------------------- f-hat (p. 150)

def next_set(A, p):
    return frozenset(A.nxt[p])

def fhat_by_inclusion(A):
    """f-hat[p] = f[p] if Next(p) strictly inside Next(f[p]), else
    f-hat[f[p]] (possibly undefined). Computed in order of increasing L."""
    order = sorted(range(len(A.L)), key=lambda p: A.L[p])
    fh = [None] * len(A.L)
    for p in order:
        q = A.f[p]
        if q is None:
            fh[p] = None
        elif next_set(A, p) < next_set(A, q):
            fh[p] = q
        else:
            fh[p] = fh[q]
    return fh

def fhat_by_degree(A):
    order = sorted(range(len(A.L)), key=lambda p: A.L[p])
    fh = [None] * len(A.L)
    for p in order:
        q = A.f[p]
        if q is None:
            fh[p] = None
        elif len(A.nxt[p]) != len(A.nxt[q]):
            fh[p] = q
        else:
            fh[p] = fh[q]
    return fh

# ------------------------------------- LengthsOfFactors (p. 148), literal

def lengths_of_factors(A, y, link, k=None):
    """Returns (lengths, per-letter count of line-5 executions,
    end positions i with l_i >= k if k given)."""
    l, p = 0, 0
    out, cost, hits = [], [], []
    for i, a in enumerate(y):
        c = 0
        if a in A.nxt[p]:
            l, p = l + 1, A.nxt[p][a]
        else:
            while True:                     # do p <- f[p] while ...
                p = link[p]; c += 1
                if p is None or a in A.nxt[p]:
                    break
            if p is not None:
                l, p = A.L[p] + 1, A.nxt[p][a]
            else:
                l, p = 0, 0
        out.append(l); cost.append(c)
        if k is not None and l >= k:
            hits.append(i)
    return out, cost, hits

def lengths_oracle(x, y):
    F = factors(x)
    res = []
    for i in range(len(y)):
        best = 0
        for s in range(i + 1):
            if y[s:i + 1] in F:
                best = i + 1 - s
                break
        res.append(best)
    return res

def LCF(x, y):
    F = factors(x)
    return max((len(u) for u in factors(y) if u in F), default=0)

# ----------------------------------------------------------------- runs

def xy_pairs(kmax_x, kmax_y):
    """x over canonical words on 1..4 letters to the frozen lengths; y over
    all words on alph(x) plus one fresh letter to the frozen lengths."""
    X = {1: 10, 2: 10, 3: 7, 4: 6}
    Y = {1: 8, 2: 8, 3: 5, 4: 4}
    for k in range(1, 5):
        alpha = 'abcd'[:k] + 'e'
        for m in range(0, X[k] + 1):
            for x in canon_words(k, m):
                if len(set(x)) != k and m >= k:
                    continue
                for n in range(0, Y[k] + 1):
                    for y in all_words(alpha, n):
                        yield k, x, y

def single_words():
    R = {1: 16, 2: 11, 3: 8, 4: 7}
    for k in range(1, 5):
        for m in range(0, R[k] + 1):
            for x in canon_words(k, m):
                if m >= k and len(set(x)) != k:
                    continue
                yield k, x

def H1_H2():
    n = fail1 = fail2 = 0
    undefined_hat = 0
    for k, x in single_words():
        A = check_sa_against_oracle(x) if len(x) <= 11 else SA(x)
        for p in range(len(A.L)):
            q = A.f[p]
            if q is not None and not next_set(A, p) <= next_set(A, q):
                fail1 += 1
                print('H1 FAIL', x, p)
        h1, h2 = fhat_by_inclusion(A), fhat_by_degree(A)
        if h1 != h2:
            fail2 += 1; print('H2 FAIL', x)
        undefined_hat += sum(1 for p in range(1, len(A.L)) if h1[p] is None)
        n += 1
    print(f'H1/H2: {n} words; H1 failures {fail1}; H2 failures {fail2}; '
          f'nonroot states with f-hat undefined {undefined_hat}')

X_RANGE = {1: 10, 2: 10, 3: 7, 4: 6}
Y_RANGE = {1: 8, 2: 8, 3: 5, 4: 4}

def _one_x(args):
    """All checks of H3-H6 for one pattern x against every y in range."""
    k, x = args
    alpha = 'abcd'[:k] + 'e'
    m = len(x)
    A = SA(x); fh = fhat_by_inclusion(A); F = factors(x)
    C = conjugates(x) if m else set()
    A2 = SA(x + x) if m else None; fh2 = fhat_by_inclusion(A2) if m else None
    Aw = SA(x + primitive_root(x)[:-1]) if m else None
    npairs = f3 = f5 = f6 = f6w = 0
    mf = mh = 0; wf = wh = None
    for n in range(0, Y_RANGE[k] + 1):
        for y in all_words(alpha, n):
            lf, cf, _ = lengths_of_factors(A, y, A.f)
            lh, ch, _ = lengths_of_factors(A, y, fh)
            lo = []
            for i in range(len(y)):
                lo.append(next((i + 1 - s for s in range(i + 1) if y[s:i + 1] in F), 0))
            if not (lf == lh == lo):
                f3 += 1; print('H3 FAIL', x, y, lf, lh, lo, flush=True)
            lcf = max((j - i for i in range(len(y) + 1) for j in range(i, len(y) + 1)
                       if y[i:j] in F), default=0)
            if max(lf, default=0) != lcf:
                f5 += 1; print('H5 FAIL', x, y, flush=True)
            a, b = max(cf, default=0), max(ch, default=0)
            if a > mf: mf, wf = a, y
            if b > mh: mh, wh = b, y
            if m:
                truth = [i for i in range(m - 1, len(y)) if y[i - m + 1:i + 1] in C]
                if lengths_of_factors(A2, y, fh2, k=m)[2] != truth:
                    f6 += 1; print('H6 FAIL x^2', x, y, flush=True)
                if lengths_of_factors(Aw, y, Aw.f, k=m)[2] != truth:
                    f6w += 1; print('H6 FAIL xw', x, y, flush=True)
            npairs += 1
    return k, x, npairs, f3, f5, f6, f6w, mf, wf, mh, wh

def H3_H4_H5_H6():
    from multiprocessing import Pool
    jobs = [(k, x) for k in range(1, 5) for m in range(0, X_RANGE[k] + 1)
            for x in canon_words(k, m) if not (m >= k and len(set(x)) != k)]
    tot = [0] * 5
    maxcost = {}
    with Pool(4) as pool:
        for k, x, npairs, f3, f5, f6, f6w, mf, wf, mh, wh in pool.imap_unordered(_one_x, jobs, chunksize=8):
            for i, v in enumerate((npairs, f3, f5, f6, f6w)):
                tot[i] += v
            cur = maxcost.setdefault((k, len(x)), [0, 0, None, None])
            if mf > cur[0]: cur[0], cur[2] = mf, (x, wf)
            if mh > cur[1]: cur[1], cur[3] = mh, (x, wh)
    print(f'H3/H5/H6: {len(jobs)} patterns, {tot[0]} pairs; H3 failures {tot[1]}; '
          f'H5 (LCF = max l_i) failures {tot[2]}; H6 A(x^2) failures {tot[3]}; '
          f'H6 A(x.w A^-1) failures {tot[4]}')
    print('H4: max line-5 executions per letter, by (Card alph(x), |x|): with f / with f-hat (x, y witness)')
    for (k, m), (a, b, wa, wb) in sorted(maxcost.items()):
        print(f'  k={k} m={m}: f {a} {wa}; f-hat {b} {wb}')

def metric_check():
    """H5: d(x,y) = |x|+|y|-2 LCF(x,y) is a metric: exhaustive triples."""
    words = [w for n in range(0, 6) for w in all_words('ab', n)] + \
            [w for n in range(0, 4) for w in all_words('abc', n) if 'c' in w]
    lcf = {}
    def L(u, v):
        key = (u, v) if u <= v else (v, u)
        if key not in lcf:
            lcf[key] = LCF(u, v)
        return lcf[key]
    def d(u, v):
        return len(u) + len(v) - 2 * L(u, v)
    fails = 0; tight = 0
    for u in words:
        for v in words:
            if (d(u, v) == 0) != (u == v): fails += 1
            for w in words:
                if d(u, w) > d(u, v) + d(v, w):
                    fails += 1; print('triangle FAIL', u, v, w)
                elif d(u, w) == d(u, v) + d(v, w) and len({u, v, w}) == 3:
                    tight += 1
    print(f'H5 metric: {len(words)} words, {len(words)**3} triples, failures {fails}, '
          f'tight triangles (distinct) {tight}')

def minimal_prefix_check():
    """H6: the shortest prefix of x^2 containing every conjugate of x has
    length |x| + |w| - 1, w the primitive root (|x| >= 1)."""
    fails = n = 0
    for k, x in single_words():
        if not x:
            continue
        m = len(x); C = conjugates(x); xx = x + x
        best = next(L for L in range(m, 2 * m + 1)
                    if C <= {xx[i:i + m] for i in range(L - m + 1)})
        if best != m + len(primitive_root(x)) - 1:
            fails += 1; print('prefix FAIL', x, best)
        n += 1
    print(f'H6 minimal prefix: {n} words, failures {fails}')

def trie_size(words):
    return len({w[:i] for w in words for i in range(len(w) + 1)})

def H7():
    print('H7: trie of conjugates vs A(x^2), maximum over words of length m')
    for k, R in ((2, 16), (3, 10)):
        best = {}
        for m in range(1, R + 1):
            for x in canon_words(k, m):
                t = trie_size(conjugates(x))
                A = SA(x + x); s, e = A.size()
                b = best.setdefault(m, [0, None, 0, None])
                if t > b[0]: b[0], b[1] = t, x
                if s > b[2]: b[2], b[3] = s, x
        for m, (t, xt, s, xs) in sorted(best.items()):
            print(f'  k={k} m={m}: max trie nodes {t} ({xt}); max states of A(x^2) {s} ({xs}); 4m-1 = {4*m-1}')
    print('  family a^n b^n: (n, trie nodes, formula 3n^2/2... see LOG)')
    for n in range(1, 13):
        x = 'a' * n + 'b' * n
        print(f'    n={n} m={2*n} trie {trie_size(conjugates(x))} A(x^2) states {SA(x+x).size()[0]}')

# --------------------------------- Problem 2.8.2: conjugates via S(x x c y)

def compact_tree_nodes(t):
    """Explicit nodes of the compact suffix tree S(t) without end marker:
    root, forks (>= 2 children in the suffix trie) and suffixes."""
    trie_children = {}
    for i in range(len(t) + 1):
        for j in range(i, len(t)):
            trie_children.setdefault(t[i:j], set()).add(t[j])
    sufs = {t[i:] for i in range(len(t) + 1)}
    nodes = {''} | {u for u, ch in trie_children.items() if len(ch) >= 2} | sufs
    return nodes

def conj_via_suffix_tree(x, y, c='#', with_marker=True, mark_all=False):
    m = len(x)
    t = x + x + (c if with_marker else '') + y
    nodes = compact_tree_nodes(t)
    base = 2 * m + (1 if with_marker else 0)
    # mark: nodes whose subtree holds a suffix starting at s <= m (in x x)
    marked = set()
    for s in range(0, (2 * m if mark_all else m + 1)):
        u = t[s:]
        for v in nodes:
            if u.startswith(v):
                marked.add(v)
    starts = []
    for j in range(len(y)):
        u = t[base + j:]
        # lowest explicit ancestor-or-self of the suffix that is marked
        depth = max(len(v) for v in marked if u.startswith(v))
        if depth >= m:
            starts.append(j)
    return [j + m - 1 for j in starts]  # end positions

def H8():
    fails = n = 0; nomarker_fail = None; fa = 0; nm_all = None
    for k, x, y in xy_pairs(None, None):
        m = len(x)
        if m == 0 or m > 6 or len(y) > 6:
            continue
        C = conjugates(x)
        truth = [i for i in range(m - 1, len(y)) if y[i - m + 1:i + 1] in C]
        got = conj_via_suffix_tree(x, y)
        if got != truth:
            fails += 1; print('H8 FAIL', x, y, got, truth)
        if nomarker_fail is None and conj_via_suffix_tree(x, y, with_marker=False) != truth:
            nomarker_fail = (x, y)
        if conj_via_suffix_tree(x, y, mark_all=True) != truth:
            fa += 1
        if nm_all is None and conj_via_suffix_tree(x, y, with_marker=False, mark_all=True) != truth:
            nm_all = (x, y)
        n += 1
    print(f'H8: {n} pairs; marking suffixes starting at s <= |x|: failures {fails} with c, '
          f'first failure without c {nomarker_fail}; marking every suffix starting in x x: '
          f'failures {fa} with c, first failure without c {nm_all}')

# ------------------------------------------- Problems 2.7.1 and 2.7.2

def occ_counts(A):
    """Card endpos(p) for each state: 1 on prefix (non-clone) states, summed
    up the suffix-link tree."""
    cnt = [0] * len(A.L)
    # non-clone states are those created as 'cur': their L values are 1..n
    # and they are the states reached by the prefixes of y
    p = 0
    for a in A.y:
        p = A.nxt[p][a]; cnt[p] = 1
    for q in sorted(range(1, len(A.L)), key=lambda q: -A.L[q]):
        cnt[A.f[q]] += cnt[q]
    return cnt

def end_extremes(A):
    lo = [None] * len(A.L); hi = [None] * len(A.L)
    p = 0
    for j, a in enumerate(A.y, start=1):
        p = A.nxt[p][a]; lo[p] = hi[p] = j
    for q in sorted(range(1, len(A.L)), key=lambda q: -A.L[q]):
        r = A.f[q]
        lo[r] = lo[q] if lo[r] is None else min(lo[r], lo[q])
        hi[r] = hi[q] if hi[r] is None else max(hi[r], hi[q])
    return lo, hi

def H9():
    f1 = f2 = n = 0
    for k, y in single_words():
        if len(y) > 11:
            continue
        A = SA(y); cnt = occ_counts(A)
        F = factors(y) - {''}
        for kk in range(1, len(y) + 2):
            via = set()
            for p in range(1, len(A.L)):
                if cnt[p] >= kk:
                    via |= {u for u in F if A.run(u) == p}
            truth = {u for u in F if len(endpos(y, u)) >= kk}
            if via != truth:
                f1 += 1; print('2.7.1 FAIL', y, kk)
        lo, hi = end_extremes(A)
        got = max([min(A.L[p], hi[p] - lo[p]) for p in range(1, len(A.L))], default=0)
        truth = max([len(u) for u in F
                     if any(j2 - j1 >= len(u) for j1 in endpos(y, u) for j2 in endpos(y, u))],
                    default=0)
        if got != truth:
            f2 += 1; print('2.7.2 FAIL', y, got, truth)
        n += 1
    print(f'H9: {n} words; Problem 2.7.1 failures {f1}; Problem 2.7.2 failures {f2}')

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    table = {'H1': H1_H2, 'H3': H3_H4_H5_H6, 'H5': metric_check,
             'H6': minimal_prefix_check, 'H7': H7, 'H8': H8, 'H9': H9}
    for key, fn in table.items():
        if which in ('all', key):
            fn()

# ---------------- H7b: exact state count of A(x x) from cyclic left-special factors

def cyclic_left_special(x):
    m = len(x)
    out = set()
    for l in range(1, m):
        left = {}
        for r in range(m):
            u = (x + x)[r:r + l]
            left.setdefault(u, set()).add(x[r - 1])
        out |= {u for u, s in left.items() if len(s) >= 2}
    return out

def H7b():
    fails_formula = fails_bound = n = 0
    attain = {}
    for k, x in single_words():
        m = len(x)
        if m == 0 or m > 12:
            continue
        s = SA(x + x).size()[0]
        xx = x + x
        ls = {u for u in cyclic_left_special(x) if not xx.startswith(u)}
        if s != 2 * m + 1 + len(ls):
            fails_formula += 1; print('H7b formula FAIL', x, s, ls)
        kk = len(set(x))
        if s > 3 * m + 1 - kk:
            fails_bound += 1; print('H7b bound FAIL', x)
        if s == 3 * m + 1 - kk:
            attain.setdefault((kk, m), x)
        n += 1
    print(f'H7b: {n} words; |A(xx)| = 2|x| + 1 + #(cyclic left-special factors of x, '
          f'lengths 1..|x|-1, not prefixes of xx): failures {fails_formula}; '
          f'|A(xx)| <= 3|x| + 1 - Card alph(x): failures {fails_bound}')
    print('  bound attained (Card alph, m): first witness')
    for key in sorted(attain):
        print('   ', key, attain[key])
    for m in range(2, 17):
        x = 'a' + 'b' * (m - 1)
        assert SA(x + x).size()[0] == 3 * m - 1
    print('  a b^(m-1): |A(xx)| = 3m - 1 for m = 2..16 (asserted)')

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] in ('H7b', 'all'):
    H7b()
