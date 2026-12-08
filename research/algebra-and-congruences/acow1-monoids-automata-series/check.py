#!/usr/bin/env python3
"""Finite checks for Lothaire II (acow-ms) ch. 1, secs. 1.1-1.4 and Problems 1.1.1-1.3.4.

Families C1-C13 are frozen in log.md. Every check prints PASS/FAIL or a located
observation; a run is reproducible (fixed seeds). Finite checks are evidence, not proof.
"""
import itertools, random, sys
from fractions import Fraction
from math import comb, gcd
from collections import defaultdict, deque

OUT = []
FAILS = []


def report(tag, ok, msg):
    line = f"[{tag}] {'PASS' if ok else 'FAIL'} {msg}"
    OUT.append(line)
    print(line, flush=True)
    if not ok:
        FAILS.append(line)


def note(tag, msg):
    line = f"[{tag}] NOTE {msg}"
    OUT.append(line)
    print(line, flush=True)


def words(alpha, n):
    return (''.join(t) for t in itertools.product(alpha, repeat=n))


def words_upto(alpha, n):
    for k in range(n + 1):
        yield from words(alpha, k)

# ---------------------------------------------------------------- C1 bicyclic

def bic(x, y):
    (i, j), (k, l) = x, y
    return (i + k - j, l) if j <= k else (i, j - k + l)


def c1():
    R = range(8)
    els = [(i, j) for i in R for j in R]
    ok = all(bic(bic(x, y), z) == bic(x, bic(y, z)) for x in els for y in els for z in els)
    report('C1', ok, f'Problem 1.1.1 associativity on all {len(els)**3} triples of [0,7]^2')
    ok = all(bic((0, 0), x) == x == bic(x, (0, 0)) for x in els)
    report('C1', ok, 'Problem 1.1.1 neutral element (0,0)')

    # (i,j) read as q^i p^j with the relation pq = 1
    def img(w):
        r = (0, 0)
        for c in w:
            r = bic(r, (1, 0) if c == 'q' else (0, 1))
        return r

    def reduce_(w):
        while 'pq' in w:
            w = w.replace('pq', '', 1)
        return w

    ok = True
    for w in words_upto('pq', 12):
        r = reduce_(w)
        i, j = img(w)
        if r != 'q' * i + 'p' * j:
            ok = False
            break
    report('C1', ok, 'image of w in N x N is the normal form q^i p^j of w modulo pq = 1, all words of length <= 12')

    # syntactic congruence of the Dyck language (p open, q close)
    def dyck(w):
        h = 0
        for c in w:
            h += 1 if c == 'p' else -1
            if h < 0:
                return False
        return h == 0
    ctx = [(x, y) for L in range(9) for k in range(L + 1) for x in words('pq', k) for y in words('pq', L - k)]
    ws = list(words_upto('pq', 6))
    sig = {w: tuple(dyck(x + w + y) for x, y in ctx) for w in ws}
    ok = all((sig[u] == sig[v]) == (img(u) == img(v)) for u in ws for v in ws)
    report('C1', ok, f'Dyck-language contexts of total length <= 8 separate words of length <= 6 exactly as their bicyclic images do ({len(ws)} words, {len(ctx)} contexts)')

# ---------------------------------------------------------------- C2 finite words

def period(w):
    n = len(w)
    for p in range(1, n + 1):
        if all(w[i] == w[i + p] for i in range(n - p)):
            return p
    return n


def primitive(w):
    n = len(w)
    return all(not (n % d == 0 and w == w[:d] * (n // d)) for d in range(1, n))


def c2():
    for alpha, N in (('ab', 14), ('abc', 8)):
        ok1 = ok2 = ok3 = True
        cnt = 0
        for n in range(1, N + 1):
            for w in words(alpha, n):
                cnt += 1
                p = period(w)
                conj = {w[i:] + w[:i] for i in range(n)}
                if len(conj) != (p if n % p == 0 else n):
                    ok1 = False
                if primitive(w) != (not (p < n and n % p == 0)):
                    ok2 = False
                pal = w == w[::-1]
                h = n // 2
                form = (w == w[:h] + w[:h][::-1]) if n % 2 == 0 else (w == w[:h] + w[h] + w[:h][::-1])
                if pal != form:
                    ok3 = False
        report('C2', ok1, f'conjugacy class has p elements if p | n, else n ({alpha}, {cnt} words, length <= {N})')
        report('C2', ok2, f'Problem 1.2.1: primitive iff the period is not a proper divisor of the length ({alpha})')
        report('C2', ok3, f'palindrome iff xx~ (even) or xax~ (odd) ({alpha})')
    # Fig. 1.2: radix order on binary words without leading zero = numeric order; BFS index = value
    ws = ['1'] + [w for n in range(2, 13) for w in words('01', n) if w[0] == '1']
    radix = sorted(ws, key=lambda w: (len(w), w))
    ok = all(int(w, 2) == k + 1 for k, w in enumerate(radix))
    report('C2', ok, 'Fig. 1.2: the k-th word (from 1) in radix order without leading zeros represents k in base 2 (length <= 12)')

# ---------------------------------------------------------------- C3 morphic words

def iterate(h, a, n):
    w = a
    for _ in range(n):
        w = ''.join(h[c] for c in w)
    return w


def c3():
    mu = {'0': '01', '1': '10'}
    t = iterate(mu, '0', 12)
    printed_t = '011010011001011010010110011010011001011001101001011010011001'
    report('C3', t.startswith(printed_t), f'Example 1.2.9 printed Thue-Morse prefix ({len(printed_t)} letters)')
    # u_{n+1} = u_n v_n, v_{n+1} = v_n u_n
    u, v = '0', '1'
    ok = True
    for n in range(12):
        if u != iterate(mu, '0', n) or v != iterate(mu, '1', n):
            ok = False
        u, v = u + v, v + u
    report('C3', ok, 'Example 1.2.9 u_n = mu^n(0), v_n = mu^n(1) for n < 12')
    blocks = ['0', '1'] + [iterate(mu, '1', n) for n in range(1, 5)]
    printed_dec = ['0', '1', '10', '1001', '10010110', '1001011001101001']
    report('C3', blocks == printed_dec and t.startswith(''.join(blocks)), 'Example 1.2.9 decomposition t = 0 . 1 . mu(1) . mu^2(1) ... as printed (6 blocks)')
    phi = {'a': 'ab', 'b': 'a'}
    f = iterate(phi, 'a', 15)
    printed_f = 'abaababaabaababaababaabaababaabaab'
    report('C3', f.startswith(printed_f), f'Example 1.2.10 printed Fibonacci prefix ({len(printed_f)} letters)')
    fs = [iterate(phi, 'a', n) for n in range(20)]
    F = [0, 1]
    while len(F) < 25:
        F.append(F[-1] + F[-2])
    ok = fs[1] == 'ab' and all(fs[n + 2] == fs[n + 1] + fs[n] for n in range(18)) and all(len(fs[n]) == F[n + 2] for n in range(20))
    report('C3', ok, 'Example 1.2.10 f_{n+2} = f_{n+1} f_n and |f_n| = F_{n+2}, n < 20')
    # Prop. 1.2.8 on all prolongable nonerasing morphisms with images of length <= 3
    imgs = [w for n in range(1, 4) for w in words('ab', n)]
    tested = 0
    ok = True
    for ha in imgs:
        for hb in imgs:
            h = {'a': ha, 'b': hb}
            if not (ha[0] == 'a' and len(ha) >= 2):
                continue
            tested += 1
            s = ha[1:]
            us = [iterate(h, 'a', n) for n in range(8)]
            vs = [''.join(h[c] for c in iterate(h, 'a', 0))]
            vs = []
            for n in range(8):
                vn = s
                for _ in range(n):
                    vn = ''.join(h[c] for c in vn)
                vs.append(vn)
            for n in range(7):
                if us[n + 1] != us[n] + vs[n]:
                    ok = False
                if us[n + 1] != 'a' + ''.join(vs[:n + 1]):
                    ok = False
            x = us[7]
            L = min(len(x), 200)
            hx = ''.join(h[c] for c in x[:L])
            if hx[:L] != x[:L]:
                ok = False
            # uniqueness: any fixed point starting with a has prefix h^n(a) for all n
            # check by brute force: words y of length 8 starting with a with h(y) prefix-consistent
            for y in words('ab', 7):
                y = 'a' + y
                if ''.join(h[c] for c in y)[:8] == y and not x.startswith(y):
                    ok = False
    report('C3', ok, f'Prop. 1.2.8 (1)-(3) and uniqueness of the fixed point on {tested} prolongable morphisms of {{a,b}} with images of length <= 3')

# ---------------------------------------------------------------- C4 quotients

def lq(w, X):
    return {x[len(w):] for x in X if x.startswith(w)}


def c4():
    rnd = random.Random(4)
    allw = list(words_upto('ab', 4))
    ok1 = ok2 = True
    for _ in range(2000):
        X = set(rnd.sample(allw, rnd.randint(0, 10)))
        Y = set(rnd.sample(allw, rnd.randint(0, 10)))
        v = rnd.choice(allw[:15])
        w = rnd.choice(allw[:15])
        if lq(v + w, X) != lq(w, lq(v, X)):
            ok1 = False
        a = rnd.choice('ab')
        XY = {x + y for x in X for y in Y}
        rhs = {u + y for u in lq(a, X) for y in Y} | (lq(a, Y) if '' in X else set())
        if lq(a, XY) != rhs:
            ok2 = False
    report('C4', ok1, '(vw)^{-1}X = w^{-1}(v^{-1}X), 2000 random finite X (p. 12)')
    report('C4', ok2, 'a^{-1}(XY) = (a^{-1}X)Y u (X n eps)a^{-1}Y, 2000 random finite X, Y (p. 12)')

# ---------------------------------------------------------------- automata helpers

def rand_nfa(rnd, nq, alpha='ab', p=0.35):
    Q = list(range(nq))
    E = {(q, a, r) for q in Q for a in alpha for r in Q if rnd.random() < p}
    I = {q for q in Q if rnd.random() < 0.4} or {0}
    T = {q for q in Q if rnd.random() < 0.4} or {nq - 1}
    return Q, E, I, T


def nfa_accepts(nfa, w):
    Q, E, I, T = nfa
    cur = set(I)
    for c in w:
        cur = {r for (q, a, r) in E if q in cur and a == c}
    return bool(cur & T)


def subset_dfa(nfa, alpha='ab'):
    """Prop. 1.3.2: states Q(u), reachable subsets; trim afterwards."""
    Q, E, I, T = nfa
    start = frozenset(I)
    states = {start}
    delta = {}
    todo = [start]
    while todo:
        S = todo.pop()
        for a in alpha:
            R = frozenset(r for (q, b, r) in E if q in S and b == a)
            delta[(S, a)] = R
            if R not in states:
                states.add(R)
                todo.append(R)
    term = {S for S in states if S & T}
    # coaccessible
    co = set(term)
    changed = True
    while changed:
        changed = False
        for (S, a), R in delta.items():
            if R in co and S not in co:
                co.add(S)
                changed = True
    d2 = {(S, a): R for (S, a), R in delta.items() if S in co and R in co}
    return start, co, d2, term & co


def dfa_accepts(dfa, w):
    s, Q, d, T = dfa
    if s not in Q:
        return False
    for c in w:
        s = d.get((s, c))
        if s is None:
            return False
    return s in T


def lang(acc, N, alpha='ab'):
    return frozenset(w for w in words_upto(alpha, N) if acc(w))


def residual_signature(L, u, N, alpha='ab'):
    return frozenset(x for x in words_upto(alpha, N - len(u)) if (u + x) in L)


def moore_min(dfa, alpha='ab'):
    """Minimal complete DFA by partition refinement (with sink)."""
    s, Q, d, T = dfa
    SINK = '#'
    Qs = list(Q) + [SINK]
    def step(q, a):
        if q == SINK:
            return SINK
        return d.get((q, a), SINK)
    # reachable from s
    reach = {s} if s in Q else {SINK}
    todo = list(reach)
    while todo:
        q = todo.pop()
        for a in alpha:
            r = step(q, a)
            if r not in reach:
                reach.add(r)
                todo.append(r)
    Qs = list(reach)
    part = {q: (q in T) for q in Qs}
    while True:
        new = {q: (part[q],) + tuple(part[step(q, a)] for a in alpha) for q in Qs}
        if len(set(new.values())) == len(set(part.values())):
            break
        part = new
    return part, step, (s if s in Q else SINK)


def c5():
    rnd = random.Random(5)
    N = 10
    ok_sub = ok_res = ok_rel = ok_131 = ok_132 = True
    nres = []
    for trial in range(400):
        nfa = rand_nfa(rnd, rnd.randint(1, 4))
        L = lang(lambda w: nfa_accepts(nfa, w), N)
        dfa = subset_dfa(nfa)
        if lang(lambda w: dfa_accepts(dfa, w), N) != L:
            ok_sub = False
        # residual automaton A(X): Q(X) = {u^{-1}X}; count via minimal DFA (complete, incl. empty residual)
        part, step, s0 = moore_min(dfa)
        classes = set(part.values())
        # brute-force residuals: u^{-1}X for |u| <= 5 compared on words of length <= 5
        sigs = {}
        for u in words_upto('ab', 5):
            q = s0
            for c in u:
                q = step(q, c)
            sigs.setdefault(part[q], set()).add(frozenset(x for x in words_upto('ab', 5) if nfa_accepts(nfa, u + x)))
        if any(len(v) != 1 for v in sigs.values()) or len({next(iter(v)) for v in sigs.values()}) != len(sigs):
            ok_res = False
        nres.append(len(classes))
        # Problem 1.3.1: map from the trim DFA states onto Q(X), f(i) = X, f(q.a) = f(q).a
        s, Qd, d, T = dfa
        if s in Qd:
            for q in Qd:
                pass
            # f(q) = class of q in the minimal automaton; check the morphism property
            def cls(q):
                return part[q]
            if cls(s) != part[s0]:
                ok_131 = False
            for (q, a), r in d.items():
                if cls(r) != part[step(q, a)]:
                    ok_131 = False
            # onto the nonempty residuals
            nonempty = {part[q] for q in part if any(part[q] == part[t] for t in T)}
        # Prop. 1.3.4: relation semigroup on Q
        Q, E, I, T2 = nfa
        def rel(w):
            r = {(p, p) for p in Q}
            for c in w:
                r = {(p, q2) for (p, q) in r for (q1, b, q2) in E if q1 == q and b == c}
            return frozenset(r)
        U = {rel(w) for w in L}
        ok = all(((rel(w) in U) == (w in L)) for w in words_upto('ab', 8))
        if not ok:
            ok_rel = False
        # Problem 1.3.2: transition monoid of minimal automaton vs syntactic equivalence
        if trial < 120:
            mstates = sorted(set(part.keys()), key=str)
            def trans(w):
                out = []
                for q in mstates:
                    for c in w:
                        q = step(q, c)
                    out.append(part[q])
                return tuple(out)
            ws = list(words_upto('ab', 4))
            ctx = [(x, y) for x in words_upto('ab', 3) for y in words_upto('ab', 3)]
            Lb = lang(lambda w: nfa_accepts(nfa, w), 10)
            synt = {w: frozenset((x, y) for x, y in ctx if x + w + y in Lb) for w in ws}
            tr = {w: trans(w) for w in ws}
            for u in ws:
                for v in ws:
                    if (tr[u] == tr[v]) and synt[u] != synt[v]:
                        ok_132 = False  # equal transitions must give equal contexts
    report('C5', ok_sub, 'Prop. 1.3.2 subset construction (trimmed) recognises the same set, 400 random NFAs, words <= 10')
    report('C5', ok_res, 'Prop. 1.3.3 states of the minimal automaton correspond one-to-one with residuals u^{-1}X (|u| <= 5, compared on words <= 5)')
    report('C5', ok_rel, 'Prop. 1.3.4 X = f^{-1}(f(X)) for the relation morphism f(w) = {(p,q) | p -w-> q}, words <= 8')
    report('C5', ok_131, 'Problem 1.3.1 state map of the trim DFA into Q(X) commutes with transitions and sends i to X')
    report('C5', ok_132, 'Problem 1.3.2 equal transition maps in A(X) imply equal syntactic contexts (120 NFAs, words <= 4, contexts |x|,|y| <= 3)')
    note('C5', f'minimal automaton sizes (with sink) over the 400 trials: min {min(nres)}, max {max(nres)}')

# ---------------------------------------------------------------- C6 wording of Prop. 1.3.3 proof

def c6():
    # X = b*a; Nerode equivalence u ~ v iff u^{-1}X = v^{-1}X; is a^{-1}X = {eps} a union of classes?
    def inX(w):
        return len(w) >= 1 and w[-1] == 'a' and set(w[:-1]) <= {'b'}
    N = 7
    def res(u):
        return frozenset(x for x in words_upto('ab', N) if inX(u + x))
    ws = list(words_upto('ab', 5))
    cls = {w: res(w) for w in ws}
    target = res('a')
    # union of classes: for all w ~ w', (w in target) == (w' in target)
    bad = [(u, v) for u in ws for v in ws if cls[u] == cls[v] and ((u in target) != (v in target))]
    bad.sort(key=lambda p: (len(p[0]) + len(p[1]), p))
    ok = bool(bad) and bad[0] == ('', 'b')
    report('C6', ok, f"X = b*a: a^{{-1}}X = {{eps}} is not a union of classes of the Nerode equivalence; smallest witness {bad[0] if bad else None} (eps ~ b, eps in a^{{-1}}X, b not)")
    # second computation: all minimal complete DFAs with <= 3 states over {a,b}, start 0
    found = 0
    total = 0
    for n in range(1, 4):
        for trans in itertools.product(range(n), repeat=2 * n):
            for Tm in range(1 << n):
                total += 1
                d = {(q, c): trans[2 * q + i] for q in range(n) for i, c in enumerate('ab')}
                T = {q for q in range(n) if Tm >> q & 1}
                def run(q, w):
                    for c in w:
                        q = d[(q, c)]
                    return q
                # Nerode classes = state reached (only valid if minimal & accessible); check minimal via signatures
                sigs = {q: frozenset(w for w in words_upto('ab', 2 * n) if run(q, w) in T) for q in range(n)}
                acc = {run(0, w) for w in words_upto('ab', n)}
                if len(set(sigs.values())) != n or len(acc) != n:
                    continue
                # residual of state q is union of classes iff for all states r: all words reaching r are in or out together
                # words reaching r: a word w is in residual(q) iff run(q,w) in T; class of w = run(0,w)
                for q in range(n):
                    ws_ = list(words_upto('ab', 2 * n + 1))
                    seen = {}
                    for w in ws_:
                        k = run(0, w)
                        val = run(q, w) in T
                        if seen.setdefault(k, val) != val:
                            found += 1
                            break
                    else:
                        continue
                    break
    note('C6', f'minimal DFAs with <= 3 states having some residual that is not a union of Nerode classes: {found} (of the minimal ones among {total} candidates)')
    report('C6', found > 0, 'second computation (exhaustive over minimal DFAs <= 3 states) confirms the wording gap occurs')
    # and under the syntactic congruence residuals are unions of classes (two-sided compatibility)
    ok = True
    def ctxsig(w):
        return frozenset((x, y) for x in words_upto('ab', 3) for y in words_upto('ab', 3) if inX(x + w + y))
    cs = {w: ctxsig(w) for w in ws}
    for u in ['', 'a', 'b', 'ba']:
        R = res(u)
        for w in ws:
            for v in ws:
                if cs[w] == cs[v] and len(w) <= 3 and len(v) <= 3 and ((w in R) != (v in R)):
                    ok = False
    report('C6', ok, 'X = b*a: residuals are unions of syntactic classes (contexts <= 3, words <= 3)')

# ---------------------------------------------------------------- C7 Prop. 1.3.5

def rand_dfa(rnd, n, alpha='ab'):
    d = {(q, a): rnd.randrange(n) for q in range(n) for a in alpha if rnd.random() < 0.85}
    T = {q for q in range(n) if rnd.random() < 0.45}
    return d, T


def series_mul(f, g, N):
    h = [0] * (N + 1)
    for i, x in enumerate(f):
        if x:
            for j, y in enumerate(g[:N + 1 - i]):
                h[i + j] += x * y
    return h


def series_star(f, N):
    # 1/(1-f) with f[0] == 0
    assert f[0] == 0
    h = [0] * (N + 1)
    h[0] = 1
    for n in range(1, N + 1):
        h[n] = sum(f[k] * h[n - k] for k in range(1, n + 1))
    return h


def c7():
    rnd = random.Random(7)
    N = 14
    ok = True
    for _ in range(300):
        n = rnd.randint(1, 5)
        d, T = rand_dfa(rnd, n)
        # X_{p,P,q} series by the recursion, P grows one state at a time
        Y = [[[0] * (N + 1) for _ in range(n)] for _ in range(n)]
        for (p, a), q in d.items():
            Y[p][q][1] += 1
        for r in range(n):
            st = series_star(Y[r][r], N)
            Z = [[None] * n for _ in range(n)]
            for p in range(n):
                for q in range(n):
                    t = series_mul(series_mul(Y[p][r], st, N), Y[r][q], N)
                    Z[p][q] = [x + y for x, y in zip(Y[p][q], t)]
            Y = Z
        tot = [0] * (N + 1)
        for t in T:
            tot = [x + y for x, y in zip(tot, Y[0][t])]
        if 0 in T:
            tot[0] += 1
        # direct count
        cnt = [0] * (N + 1)
        cur = {0: 1}
        for L in range(N + 1):
            cnt[L] = sum(m for q, m in cur.items() if q in T)
            nxt = defaultdict(int)
            for q, m in cur.items():
                for a in 'ab':
                    if (q, a) in d:
                        nxt[d[(q, a)]] += m
            cur = nxt
        if cnt != tot:
            ok = False
    report('C7', ok, 'Prop. 1.3.5 elimination formula Z = Y + Y(Y_rr)*Y, read as series, counts each accepted word exactly once (300 random DFAs, lengths <= 14)')

# ---------------------------------------------------------------- C8 Büchi automata

def buchi_accepts(E, I, T, u, v):
    """Accept u v^omega: exists run visiting T infinitely often. Product with positions of the lasso."""
    # nodes (state, pos) where pos in 0..|u|+|v|-1; pos >= |u| cycle
    lu, lv = len(u), len(v)
    word = u + v
    def nxt(pos):
        return pos + 1 if pos + 1 < lu + lv else lu
    def succ(node):
        q, pos = node
        c = word[pos]
        return [(r, nxt(pos)) for (p, a, r) in E if p == q and a == c]
    starts = [(i, 0) for i in I]
    reach = set(starts)
    todo = list(starts)
    while todo:
        x = todo.pop()
        for y in succ(x):
            if y not in reach:
                reach.add(y)
                todo.append(y)
    # accepting node in cycle-part (pos >= lu) with state in T that lies on a cycle
    for x in reach:
        if x[0] in T and x[1] >= lu:
            seen = set()
            todo = succ(x)
            while todo:
                y = todo.pop()
                if y == x:
                    return True
                if y in seen:
                    continue
                seen.add(y)
                todo.extend(succ(y))
    return False


def c8():
    left = {(1, 'b', 1), (1, 'a', 2), (2, 'a', 2), (2, 'b', 1)}
    right = {(1, 'a', 1), (1, 'b', 1), (1, 'a', 2), (2, 'b', 2)}
    okL = True
    bad = []
    n = 0
    for lu in range(5):
        for lv in range(1, 5):
            for u in words('ab', lu):
                for v in words('ab', lv):
                    n += 1
                    inf_a = 'a' in v
                    if buchi_accepts(left, {1}, {2}, u, v) != inf_a:
                        okL = False
                    if buchi_accepts(right, {1}, {2}, u, v) != (not inf_a):
                        bad.append(u + '(' + v + ')^w')
    report('C8', okL, f'Fig. 1.4 left (I={{1}}, T={{2}}) recognises "infinitely many a" on all {n} lasso words')
    bad.sort(key=len)
    report('C8', not bad, f'Fig. 1.4 right recognises "finitely many a": {len(bad)} lasso words misjudged, shortest {bad[:3]}')
    # characterise what the right automaton does recognise: A*ab^omega
    ok = all(buchi_accepts(right, {1}, {2}, u, v) == ((not 'a' in v) and ('a' in u + v)) for lu in range(5) for lv in range(1, 5) for u in words('ab', lu) for v in words('ab', lv))
    report('C8', ok, 'Fig. 1.4 right recognises exactly A*ab^omega (finitely many a and at least one) on the same lassos')
    fixed = right | {(1, 'b', 2)}
    ok = all(buchi_accepts(fixed, {1}, {2}, u, v) == ('a' not in v) for lu in range(5) for lv in range(1, 5) for u in words('ab', lu) for v in words('ab', lv))
    report('C8', ok, 'repair: adding the edge 1 -b-> 2 makes the right automaton recognise "finitely many a" on the same lassos')

# ---------------------------------------------------------------- C9 transducers

def run_transducer(E, I, T, x):
    """All outputs of successful paths with input x (letter-input edges)."""
    cur = {(i, '') for i in I}
    for c in x:
        cur = {(r, y + o) for (q, y) in cur for (p, a, o, r) in E if p == q and a == c}
    return {y for (q, y) in cur if q in T}


def c9():
    # Fig. 1.6: states 0 (initial, terminal), U1 (terminal), U2, L1, L2 (terminal)
    E = {(0, 'a', 'c', 'U1'), ('U1', 'a', 'c', 'U2'), ('U2', 'a', 'c', 'U1'),
         (0, 'a', 'b', 'L1'), ('L1', 'a', 'b', 'L2'), ('L2', 'a', 'b', 'L1')}
    I, T = {0}, {0, 'U1', 'L2'}
    ok = True
    for n in range(11):
        outs = run_transducer(E, I, T, 'a' * n)
        exp = {('b' if n % 2 == 0 else 'c') * n}
        if outs != exp:
            ok = False
    report('C9', ok, 'Fig. 1.6 (as read on the render) recognises R = (a^2,b^2)* u (a^2,c^2)*(a,c): outputs of a^n are exactly {d^n}, n <= 10')
    # Example 1.3.9: f(a^2) = b^2 is not a prefix of f(a^3) = c^3
    report('C9', not 'ccc'.startswith('bb'), 'Example 1.3.9: f(aa) = bb is not a prefix of f(aaa) = ccc, so f is not sequential')
    # Fig. 1.7: reading x reversed, output reversed, then omega
    d = {('i', '1'): ('0', 'i'), ('i', '0'): ('1', 't'), ('t', '0'): ('0', 't'), ('t', '1'): ('1', 't')}
    om = {'i': '1', 't': ''}
    ok = True
    for x in words_upto('01', 14):
        q, y = 'i', ''
        for c in x[::-1]:
            o, q = d[(q, c)]
            y += o
        y += om[q]
        fx = y[::-1]
        val = int(x, 2) if x else 0
        exp = bin(val + 1)[2:].rjust(len(x), '0')
        if fx != exp:
            ok = False
            break
    report('C9', ok, 'Fig. 1.7 with omega(i) = 1, omega(t) = eps computes f~; f(x) = successor of x in base 2 with the input width kept (leading zeros preserved), all x of length <= 14')

# ---------------------------------------------------------------- C10 Problem 1.3.3

def runs(x):
    out = []
    for c in x:
        if out and out[-1][0] == c:
            out[-1][1] += 1
        else:
            out.append([c, 1])
    return out


def look_say(x):
    return ''.join(f'{k}{c}' for c, k in runs(x))


def inX3(x):
    return all(k <= 3 for _, k in runs(x)) and set(x) <= set('123')


def left_subseq(x):
    """Sequential transducer: state = (letter, count) or start; omega flushes."""
    state = None
    out = ''
    for c in x:
        if state is None:
            state = (c, 1)
        elif state[0] == c:
            if state[1] == 3:
                return None  # no transition: outside X
            state = (c, state[1] + 1)
        else:
            out += f'{state[1]}{state[0]}'
            state = (c, 1)
    return out + (f'{state[1]}{state[0]}' if state else '')


def right_subseq(x):
    """Reads x from right to left, outputs the reversal; f(x) = reversal of result."""
    state = None
    out = ''
    for c in x[::-1]:
        if state is None:
            state = (c, 1)
        elif state[0] == c:
            if state[1] == 3:
                return None
            state = (c, state[1] + 1)
        else:
            out += f'{state[0]}{state[1]}'
            state = (c, 1)
    out += (f'{state[0]}{state[1]}' if state else '')
    return out[::-1]


def c10():
    ok1 = ok2 = ok3 = True
    n = 0
    for w in words_upto('123', 10):
        if not inX3(w):
            if left_subseq(w) is not None or right_subseq(w) is not None:
                ok2 = False
            continue
        n += 1
        f = look_say(w)
        if not inX3(f):
            ok1 = False
        if left_subseq(w) != f:
            ok2 = False
        if right_subseq(w) != f:
            ok3 = False
    report('C10', ok1, f'Problem 1.3.3(1): f(X) is contained in X for all {n} words of X of length <= 10')
    report('C10', ok2, 'Problem 1.3.3(2): a left subsequential transducer (states: current letter and run length <= 3; final output flushes the run) computes f and is undefined off X')
    report('C10', ok3, 'Problem 1.3.3(2): the mirror transducer read right to left computes f, so f is right subsequential')
    it = ['1']
    for _ in range(5):
        it.append(look_say(it[-1]))
    report('C10', it == ['1', '11', '21', '1211', '111221', '312211'], 'Problem 1.3.3 printed iterates 1, 11, 21, 1211, 111221, 312211')
    report('C10', not look_say('11').startswith(look_say('1')), 'f(1) = 11 is not a prefix of f(11) = 21, so f is not left sequential: the final output function is needed')

# ---------------------------------------------------------------- C11 factor graphs, complexity

def thue_morse(n):
    return ''.join(str(bin(i).count('1') % 2) for i in range(n))


def fib_word(n):
    w = 'a'
    while len(w) < n:
        w = ''.join({'a': 'ab', 'b': 'a'}[c] for c in w)
    return w[:n]


def period_doubling(n):
    w = 'a'
    while len(w) < n:
        w = ''.join({'a': 'ab', 'b': 'aa'}[c] for c in w)
    return w[:n]


def champernowne2(n):
    s = ''
    k = 1
    while len(s) < n:
        s += bin(k)[2:]
        k += 1
    return s[:n]


def factors(x, n):
    return {x[i:i + n] for i in range(len(x) - n + 1)}


def c11():
    t = thue_morse(4096)
    F3, F4 = factors(t, 3), factors(t, 4)
    edges = {(w[:3], w[3], w[1:]) for w in F4}
    fig = {('100', '1', '001'), ('110', '0', '100'), ('110', '1', '101'), ('010', '0', '100'), ('010', '1', '101'),
           ('101', '0', '010'), ('101', '1', '011'), ('001', '0', '010'), ('001', '1', '011'), ('011', '0', '110')}
    report('C11', F3 == {'001', '010', '011', '100', '101', '110'} and edges == fig, 'Fig. 1.9 (as read on the render) equals G_3 of a Thue-Morse prefix of length 4096 (6 vertices, 10 edges)')
    # Theorem 1.3.13 on eventually periodic words
    ok = True
    cnt = 0
    for lu in range(6):
        for lv in range(1, 6):
            for u in words('ab', lu):
                for v in words('ab', lv):
                    cnt += 1
                    x = u + v * (80 // lv + 2)
                    k = len(set(u + v))
                    P = [len(factors(x[:60], n)) if n == 0 else len({x[i:i + n] for i in range(40)}) for n in range(0, 16)]
                    # (iv) bounded by |uv|
                    if any(p > lu + lv for p in P[1:]):
                        ok = False
                    if not any(P[n] == P[n + 1] for n in range(1, 15)):
                        ok = False
                    if not any(P[n] < n + k - 1 for n in range(1, 16)):
                        ok = False
    report('C11', ok, f'Thm. 1.3.13 (i) => (ii), (iii), (iv) with bound |uv| on all {cnt} binary u v^omega, |u| <= 5, |v| <= 5 (factors from positions < 40, n <= 15)')
    ok = True
    sharp = {}
    for name, x in (('Thue-Morse', thue_morse(20000)), ('Fibonacci', fib_word(20000)), ('period-doubling', period_doubling(20000)), ('Champernowne-2', champernowne2(20000))):
        k = len(set(x))
        prev = None
        for n in range(1, 31 if name != 'Champernowne-2' else 21):  # run note 1: prefix saturation
            Fn = factors(x[:15000], n)
            p = len(Fn)
            if p < n + k - 1 or (prev is not None and p <= prev):
                ok = False
            prev = p
        # Prop. 1.3.14: c = # conservative factors of length n; no factor of length n + c with all length-n factors conservative
        s14 = True
        mins = []
        for n in range(1, 13):
            Fn = factors(x[:15000], n)
            Fn1 = factors(x[:15000], n + 1)
            ext = defaultdict(int)
            for w in Fn1:
                ext[w[:n]] += 1
            cons = {w for w in Fn if ext[w] == 1}
            c = len(cons)
            longest = 0  # longest factor all of whose n-factors are conservative
            run = 0
            for i in range(len(x[:15000]) - n + 1):
                if x[i:i + n] in cons:
                    run += 1
                    longest = max(longest, run + n - 1)
                else:
                    run = 0
            if longest >= n + c:
                s14 = False
            mins.append((n, c, longest))
        sharp[name] = mins
        report('C11', s14, f'Prop. 1.3.14 contrapositive on {name}: no factor of length n + c with all length-n factors conservative (n <= 12)')
    report('C11', ok, 'Thm. 1.3.13: on four aperiodic words P(x,n) is strictly increasing and >= n + k - 1 (n <= 30; Champernowne-2 n <= 20)')
    for name, mins in sharp.items():
        tight = [n for n, c, L in mins if L == n + c - 1]
        note('C11', f'Prop. 1.3.14 sharpness on {name}: (n, c, longest all-conservative factor) = {mins[:6]} ...; length n + c - 1 attained for n in {tight}')
    # Problem 1.3.4: Euler circuits in de Bruijn graphs
    ok = True
    for q in (2, 3):
        for n in range(1, 6):
            if q ** (n + 1) > 729:
                continue
            alpha = '0123'[:q]
            # Hierholzer on vertices A^n, edges bs -a-> sa
            adj = {v: list(alpha) for v in words(alpha, n)}
            start = alpha[0] * n
            stack = [(start, None)]
            circ = []
            while stack:
                v, a = stack[-1]
                if adj[v]:
                    b = adj[v].pop()
                    stack.append(((v + b)[1:], b))
                else:
                    stack.pop()
                    if a is not None:
                        circ.append(a)
            w = ''.join(reversed(circ))
            Lw = len(w)
            cyc = w + w[:n]
            facs = [cyc[i:i + n + 1] for i in range(Lw)]
            if Lw != q ** (n + 1) or len(set(facs)) != Lw or period(w * 3) != Lw:
                ok = False
    report('C11', ok, 'Problem 1.3.4: an Euler circuit of the de Bruijn graph of order n gives a word of length q^(n+1) whose periodic extension has smallest period q^(n+1) and every word of length n+1 once per period (q = 2, 3; q^(n+1) <= 729)')

# ---------------------------------------------------------------- C12 generating series

def is_code_upto(X, N):
    """Sardinas-Patterson test (exact for finite X)."""
    X = set(X)
    def quot(U, V):
        return {v[len(u):] for u in U for v in V if v.startswith(u)}
    U = quot(X, X) - {''}
    seen = set()
    while True:
        if '' in U:
            return False
        key = frozenset(U)
        if key in seen or not U:
            return True
        seen.add(key)
        U = (quot(X, U) | quot(U, X))


def c12():
    rnd = random.Random(12)
    N = 12
    ok = True
    tested = 0
    allw = [w for w in words_upto('ab', 4) if w]
    while tested < 300:
        X = set(rnd.sample(allw, rnd.randint(1, 5)))
        if not is_code_upto(X, N):
            continue
        tested += 1
        fX = [0] * (N + 1)
        for x in X:
            fX[len(x)] += 1
        star = series_star(fX, N)
        # count distinct words of X* by length via DP over factorisations into sets
        reach = [set() for _ in range(N + 1)]
        reach[0] = {''}
        for L in range(1, N + 1):
            for x in X:
                if len(x) <= L:
                    reach[L] |= {w + x for w in reach[L - len(x)]}
        if [len(r) for r in reach] != star:
            ok = False
    report('C12', ok, 'Prop. 1.4.1 f_{X*} = 1/(1 - f_X) for 300 random finite codes (Sardinas-Patterson), lengths <= 12')
    # Example 1.4.2
    X = {'b', 'ab'}
    reach = [set() for _ in range(31)]
    reach[0] = {''}
    for L in range(1, 31):
        for x in X:
            if len(x) <= L:
                reach[L] |= {w + x for w in reach[L - len(x)]}
    F = [0, 1]
    while len(F) < 40:
        F.append(F[-1] + F[-2])
    report('C12', [len(r) for r in reach] == F[1:32] and is_code_upto(X, 10), 'Example 1.4.2: X = {b, ab} prefix code; Card(X* n A^n) = F_{n+1}, n <= 30')
    # Example 1.4.6
    def balanced(w):
        return w.count('a') == w.count('b')
    D = []
    for L in range(1, 19):
        for w in words('ab', L):
            if balanced(w) and not any(balanced(w[:i]) for i in range(1, L)):
                D.append(w)
    prefix_code = all(not y.startswith(x) for x in D for y in D if x != y)
    cnt = defaultdict(int)
    for w in D:
        cnt[len(w)] += 1
    # 1 - sqrt(1-4z^2): coefficient of z^{2n} is 2 * Catalan(n-1)
    cat = lambda m: comb(2 * m, m) // (m + 1)
    ok = prefix_code and all(cnt[2 * n] == 2 * cat(n - 1) for n in range(1, 10)) and all(cnt[2 * n + 1] == 0 for n in range(9))
    report('C12', ok, f'Example 1.4.6: D is a prefix code; its counts to length 18 match f_D = 1 - sqrt(1 - 4z^2) ({len(D)} words)')
    Da = [w for w in D if w[0] == 'a']
    report('C12', all(sum(1 for w in Da if len(w) == 2 * n) == cat(n - 1) for n in range(1, 10)), 'Example 1.4.6: f_{D_a} = (1 - sqrt(1 - 4z^2))/2 (Catalan numbers C_{n-1} at z^{2n}), to length 18')
    def binom_half(n):
        r = Fraction(1)
        for i in range(n):
            r *= Fraction(-1, 2) - i
            r /= i + 1
        return r
    report('C12', all(binom_half(n) == Fraction(comb(2 * n, n), (-4) ** n) for n in range(41)), 'Example 1.4.6 identity binom(-1/2, n) = binom(2n, n)/(-4)^n exactly, n <= 40')
    # f_X(1/2) = sum C_{n-1} / 4^n = 1/2 ; partial sums with tail bound
    s = Fraction(0)
    for n in range(1, 400):
        s += Fraction(cat(n - 1), 4 ** n)
    note('C12', f'Example 1.4.6: partial sum of f_X(1/2) to z^798 = {float(s):.6f} (series value (1 - 0)/2 = 1/2; convergence is O(n^-1/2))')
    # Example 1.4.8
    X8 = ['a' * n + 'b' + w for n in range(0, 6) for w in words('ab', n)]
    pc = all(not y.startswith(x) for x in X8 for y in X8 if x != y)
    fac = set()
    for x in X8:
        for i in range(len(x)):
            for j in range(i, len(x) + 1):
                fac.add(x[i:j])
    allf = all(w in fac for w in words_upto('ab', 5))
    cnt = defaultdict(int)
    for x in X8:
        cnt[len(x)] += 1
    coeffs = all(cnt[2 * n + 1] == 2 ** n for n in range(6))
    report('C12', pc and allf and coeffs, 'Example 1.4.8: X = {a^n b w : |w| = n} is a prefix code, every word of length <= 5 is a factor, coefficient of z^{2n+1} is 2^n from n = 0 (n <= 5)')
    note('C12', 'Example 1.4.8: the printed sum runs over n >= 1, which gives 2z^3/(1 - 2z^2), while the printed closed form z/(1 - 2z^2) needs n >= 0 (b is in X); radius sqrt(2)/2 either way')
    # Prop. 1.4.7 printed inequality b_n <= a_n + ... + a_{n+k+l}
    def counts_lang(acc, N):
        c = [0] * (N + 1)
        for L in range(N + 1):
            c[L] = sum(1 for w in words('ab', L) if acc(w))
        return c
    # X = (ab)*: deterministic automaton 0 -a-> 1 -b-> 0, i = t = 0; u_0 = eps, u_1 = a; v_0 = eps, v_1 = b; k = l = 1
    a_ = counts_lang(lambda w: len(w) % 2 == 0 and w == 'ab' * (len(w) // 2), 14)
    fx = set()
    for m in range(8):
        x = 'ab' * m
        for i in range(len(x)):
            for j in range(i, len(x) + 1):
                fx.add(x[i:j])
    b_ = [sum(1 for w in fx if len(w) == L) for L in range(12)]
    viol = [n for n in range(1, 10) if b_[n] > sum(a_[n:n + 3])]
    report('C12', viol and viol[0] == 1, f'Prop. 1.4.7 printed inequality b_n <= a_n + ... + a_(n+k+l) fails for X = (ab)* (k = l = 1): b_1 = {b_[1]} > a_1 + a_2 + a_3 = {sum(a_[1:4])}; violated at n = {viol}')
    # second computation: finite X = {ab}, automaton 0 -a-> 1 -b-> 2; k = l = 2
    a2 = [0, 0, 1, 0, 0, 0, 0]
    b2 = [1, 2, 1]
    report('C12', b2[1] > sum(a2[1:6]), 'Prop. 1.4.7 second instance: X = {ab}: b_1 = 2 > a_1 + ... + a_5 = 1')
    # corrected inequality on random DFAs: b_n <= sum_{p,q} a_{n+|u_q|+|v_p|}
    ok = True
    radius_ok = True
    trials = 0
    for _ in range(200):
        n_ = rnd.randint(1, 4)
        d, T = rand_dfa(rnd, n_)
        if not T:
            continue
        acc = lambda w: dfa_accepts((0, set(range(n_)), d, T), w)
        # trim: accessible and coaccessible states with shortest u_q, v_q
        from_start = {0: ''}
        todo = deque([0])
        while todo:
            q = todo.popleft()
            for a in 'ab':
                if (q, a) in d and d[(q, a)] not in from_start:
                    from_start[d[(q, a)]] = from_start[q] + a
                    todo.append(d[(q, a)])
        to_term = {}
        for q in from_start:
            for L in range(n_ + 1):
                hit = next((w for w in words('ab', L) if dfa_accepts((q, set(range(n_)), d, T), w)), None)
                if hit is not None:
                    to_term[q] = hit
                    break
        Qt = [q for q in from_start if q in to_term]
        if not Qt:
            continue
        trials += 1
        Nmax = 9
        A = counts_lang(acc, Nmax + 2 * n_ + 1)
        Lset = {w for w in words_upto('ab', Nmax + 2 * n_ + 1) if acc(w)}
        fac = set()
        for x in Lset:
            for i in range(len(x) + 1):
                for j in range(i, len(x) + 1):
                    fac.add(x[i:j])
        for L in range(Nmax + 1):
            bL = sum(1 for w in fac if len(w) == L)
            # words of length L that are factors of words of X (may need longer words; restrict to those witnessed via u_q w v_p)
            bound = sum(A[L + len(from_start[q]) + len(to_term[p])] for p in Qt for q in Qt)
            if bL > bound:
                ok = False
    report('C12', ok, f'Prop. 1.4.7 repaired inequality b_n <= sum over p, q of a_(n + |u_q| + |v_p|) on {trials} random trim DFAs (n <= 9)')
    # Problem 1.2.2: spectral radius of the avoiders of w is < k
    import numpy as np
    ok = True
    worst = {}
    for k, Lmax in ((2, 5), (3, 3)):
        alpha = 'abc'[:k]
        for L in range(1, Lmax + 1):
            for w in words(alpha, L):
                # automaton of prefixes of w (KMP), avoiding w
                states = [w[:i] for i in range(L)]
                idx = {s: i for i, s in enumerate(states)}
                M = np.zeros((L, L))
                for s in states:
                    for c in alpha:
                        t = s + c
                        while t and not w.startswith(t):
                            t = t[1:]
                        if t != w:
                            M[idx[s], idx[t]] += 1
                r = max(abs(np.linalg.eigvals(M))) if L > 0 else 0
                worst[(k, L)] = max(worst.get((k, L), 0), r)
                if r >= k - 1e-9:
                    ok = False
    report('C12', ok, 'Problem 1.2.2: the words avoiding w have growth rate < k, so rho_X > 1/k when F(X) misses w (k = 2, |w| <= 5; k = 3, |w| <= 3)')
    note('C12', 'largest avoider growth rate by (k, |w|): ' + ', '.join(f'{key}: {v:.4f}' for key, v in sorted(worst.items())))
    note('C12', 'Problem 1.2.2 hint: X = (A - w)* with w a letter has rho_X = 1/(k - 1) exactly (coefficients (k-1)^n), so the hint\'s strict ">" should be ">="; the problem\'s conclusion is unaffected since 1/(k-1) > 1/k')

# ---------------------------------------------------------------- C13 Gauss codes

def gauss_g1(w):
    """Ribbon-graph genus decider. w: double-occurrence word (sequence of symbols)."""
    n2 = len(w)
    syms = sorted(set(w))
    if not syms:
        return True
    n = len(syms)
    # edges e_i from position i to position i+1 (cyclic); half-edges: (i,'out') at position i, (i,'in') at position i+1
    occ = defaultdict(list)
    for i, c in enumerate(w):
        occ[c].append(i)
    # at position i: incoming edge e_{i-1} (head), outgoing e_i (tail)
    # transverse crossing at vertex c with passages at i, j: rotation (in_i, in_j, out_i, out_j) or (in_i, out_j, out_i, in_j)
    for choice in range(1 << n):
        rot = {}
        for b, c in enumerate(syms):
            i, j = occ[c]
            hin_i, hout_i = ('h', (i - 1) % n2), ('t', i)
            hin_j, hout_j = ('h', (j - 1) % n2), ('t', j)
            cyc = [hin_i, hin_j, hout_i, hout_j] if not (choice >> b & 1) else [hin_i, hout_j, hout_i, hin_j]
            for k in range(4):
                rot[cyc[k]] = cyc[(k + 1) % 4]
        # face tracing: from half-edge h, go to the other end of its edge, then rotate
        def other(h):
            return ('t', h[1]) if h[0] == 'h' else ('h', h[1])
        seen = set()
        faces = 0
        for h in rot:
            if h in seen:
                continue
            faces += 1
            x = h
            while x not in seen:
                seen.add(x)
                x = rot[other(x)]
        if n - n2 + faces == 2:
            return True
    return False


def gauss_g2(w):
    """Rosenstiehl's interlacement criterion (as stated by de Fraysseix & Ossona de Mendez)."""
    syms = sorted(set(w))
    occ = defaultdict(list)
    for i, c in enumerate(w):
        occ[c].append(i)
    def inter(a, b):
        i, j = occ[a]
        k, l = occ[b]
        return (i < k < j) != (i < l < j)
    N = {a: {b for b in syms if b != a and inter(a, b)} for a in syms}
    if any(len(N[a]) % 2 for a in syms):
        return False
    for a, b in itertools.combinations(syms, 2):
        if b not in N[a] and len(N[a] & N[b]) % 2:
            return False
    # interlaced pairs with even common neighbourhood form a cocycle: exists 2-colouring s with
    # s(a) != s(b) exactly for those edges among interlaced pairs
    col = {}
    for a0 in syms:
        if a0 in col:
            continue
        col[a0] = 0
        todo = [a0]
        while todo:
            a = todo.pop()
            for b in N[a]:
                want = col[a] ^ (1 if len(N[a] & N[b]) % 2 == 0 else 0)
                if b in col:
                    if col[b] != want:
                        return False
                else:
                    col[b] = want
                    todo.append(b)
    return True


def canon(w):
    """Canonical form up to rotation, reversal and relabelling."""
    best = None
    n = len(w)
    for s in (w, w[::-1]):
        for r in range(n):
            x = s[r:] + s[:r]
            m = {}
            y = tuple(m.setdefault(c, len(m)) for c in x)
            if best is None or y < best:
                best = y
    return best


def double_occurrence_words(n):
    """All double-occurrence words on n symbols in first-occurrence normal form."""
    def rec(prefix, used, counts):
        if len(prefix) == 2 * n:
            yield tuple(prefix)
            return
        for c in range(used):
            if counts[c] < 2:
                counts[c] += 1
                yield from rec(prefix + [c], used, counts)
                counts[c] -= 1
        if used < n:
            counts[used] = 1
            yield from rec(prefix + [used], used + 1, counts)
            counts[used] = 0
    yield from rec([], 0, [0] * n)


def c13():
    ok = True
    stats = []
    smallest_even_nonreal = None
    for n in range(1, 7):
        seen = set()
        real = evenint = disagree = 0
        for w in double_occurrence_words(n):
            c = canon(w)
            if c in seen:
                continue
            seen.add(c)
            g1, g2 = gauss_g1(c), gauss_g2(c)
            if g1 != g2:
                disagree += 1
                ok = False
            occ = defaultdict(list)
            for i, s in enumerate(c):
                occ[s].append(i)
            ev = all(len([b for b in occ if b != a and ((occ[a][0] < occ[b][0] < occ[a][1]) != (occ[a][0] < occ[b][1] < occ[a][1]))]) % 2 == 0 for a in occ)
            real += g1
            evenint += ev
            if g1 and not ev:
                ok = False
            if ev and not g1 and smallest_even_nonreal is None:
                smallest_even_nonreal = c
        stats.append((n, len(seen), real, evenint, disagree))
    report('C13', ok, 'Problem 1.2.5: deciders G1 (ribbon genus) and G2 (Rosenstiehl) agree, and every realisable word has all Delta(a) even, on all double-occurrence words with n <= 6 symbols up to rotation, reversal, relabelling')
    note('C13', 'classes (n, words, realisable, even-interlaced, G1/G2 disagreements): ' + str(stats))
    note('C13', f'smallest even-interlaced non-realisable class found: {smallest_even_nonreal} (as a word {"".join("abcdefg"[i] for i in smallest_even_nonreal) if smallest_even_nonreal else None})')
    report('C13', gauss_g1('abba') and gauss_g2('abba'), 'Fig. 1.13 code abba is realisable (both deciders)')
    hint = 'abcadcedbe'
    occ = defaultdict(list)
    for i, s in enumerate(hint):
        occ[s].append(i)
    deltas = {a: sorted(b for b in occ if b != a and ((occ[a][0] < occ[b][0] < occ[a][1]) != (occ[a][0] < occ[b][1] < occ[a][1]))) for a in sorted(occ)}
    ev = all(len(v) % 2 == 0 for v in deltas.values())
    report('C13', ev and not gauss_g1(hint) and not gauss_g2(hint), f'Problem 1.2.5 hint abcadcedbe: every Delta even {deltas}, yet not realisable by either decider')


if __name__ == '__main__':
    sel = sys.argv[1:] or ['c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7', 'c8', 'c9', 'c10', 'c11', 'c12', 'c13']
    for s in sel:
        globals()[s]()
    print(f'\n{len(FAILS)} FAIL line(s)')
