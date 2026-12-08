"""spectrum-move-connectivity: checks D1-D3 of LOG.md.

Moves are exactly those of research/word-structures/appcw6-statistics-on-words/r6b_transforms.py
(reimplemented here identically, on tuple positions, so this directory stands alone).
Also runs the constructive procedure of the written proof (library/laws/appcw6-spectrum-recoverability.md,
section "Proof") from every word to every other word of its class and checks the move bound.
"""
import sys
from itertools import product, combinations
from collections import Counter, defaultdict, deque
from fractions import Fraction
from math import factorial


def spectrum(s, l):
    return tuple(sorted(Counter(s[i:i + l] for i in range(len(s) - l + 1)).items()))


def moves(s, l):
    """All words produced by one rotation, loop exchange or interleaved exchange (r6b definitions)."""
    t, n = l - 1, len(s)
    tup = [s[i:i + t] for i in range(n - t + 1)]
    out = set()
    if tup[0] == tup[-1]:
        for j in range(1, n - t + 1):
            out.add(s[j:] + s[t:j + t])
    pos = defaultdict(list)
    for i, x in enumerate(tup):
        pos[x].append(i)
    for x, v in pos.items():
        for i1, i2, i3 in combinations(v, 3):
            out.add(s[:i1 + t] + s[i2 + t:i3 + t] + s[i1 + t:i2 + t] + s[i3 + t:])
    for x, vx in pos.items():
        for y, vy in pos.items():
            if x == y:
                continue
            for i1, i2 in combinations(vx, 2):
                for j1, j2 in combinations(vy, 2):
                    if i1 < j1 < i2 < j2:
                        out.add(s[:i1 + t] + s[i2 + t:j2 + t] + s[j1 + t:i2 + t] + s[i1 + t:j1 + t] + s[j2 + t:])
    return out


# ---- single named moves on tuple positions (used by the constructive proof) ----
def rot(s, l, j):
    t = l - 1
    return s[j:] + s[t:j + t]


def loopx(s, l, i1, i2, i3):
    t = l - 1
    return s[:i1 + t] + s[i2 + t:i3 + t] + s[i1 + t:i2 + t] + s[i3 + t:]


def interx(s, l, i1, j1, i2, j2):
    t = l - 1
    return s[:i1 + t] + s[i2 + t:j2 + t] + s[j1 + t:i2 + t] + s[i1 + t:j1 + t] + s[j2 + t:]


def steer(s, target, l):
    """The procedure of the proof: transform s into target by moves; returns the list of words visited."""
    t = l - 1
    path = [s]
    m = len(s) - t
    tup = lambda w, i: w[i:i + t]
    edge = lambda w, i: w[i:i + l]  # edge i goes from tuple i to tuple i+1
    if tup(s, 0) != tup(target, 0):
        # closed case: rotate to an occurrence of target's start vertex
        assert tup(s, 0) == tup(s, m), 'open walks share their start'
        j = next(j for j in range(1, m) if tup(s, j) == tup(target, 0))
        s = rot(s, l, j)
        path.append(s)
    while s != target:
        a = next(i for i in range(m) if edge(s, i) != edge(target, i))
        x, beta = tup(s, a), edge(target, a)
        P = [i for i in range(a, m + 1) if tup(s, i) == x]  # p0 = a < p1 < ... < pr
        r = len(P) - 1
        # loops L_k = [P[k-1], P[k]], k = 1..r ; tail T = [P[r], m]
        k = next((k for k in range(2, r + 1) if edge(s, P[k - 1]) == beta), None)
        if k is not None:
            s = loopx(s, l, P[0], P[k - 1], P[k])  # bring L_k (starting with beta) to the front
            path.append(s)
            continue
        assert P[r] < m and edge(s, P[r]) == beta, 'beta must start the tail'
        tail_vertices = {tup(s, q): q for q in range(m, P[r], -1)}  # earliest occurrence in T after P[r]
        found = None
        for k in range(1, r + 1):
            for q in range(P[k - 1] + 1, P[k]):
                if tup(s, q) in tail_vertices:
                    found = (k, q)
                    break
            if found:
                break
        assert found, 'proof: some loop meets the tail away from x'
        k, q1 = found
        if k > 1:
            s = loopx(s, l, P[0], P[k - 1], P[k])  # bring L_k to the front; its interior point moves
            path.append(s)
            q1 = P[0] + (q1 - P[k - 1])
        u = tup(s, q1)
        # tuple positions of x are unchanged at P[r] (segment lengths preserved), tail untouched
        q2 = next(q for q in range(P[r] + 1, m + 1) if tup(s, q) == u)
        assert tup(s, P[0]) == x == tup(s, P[r]) and P[0] < q1 < P[r] < q2
        s = interx(s, l, P[0], q1, P[r], q2)
        assert edge(s, a) == beta
        path.append(s)
    return path


def det(M):
    M = [[Fraction(v) for v in row] for row in M]
    n, d = len(M), Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return 0
        if p != c:
            M[c], M[p] = M[p], M[c]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            if f:
                for k in range(c, n):
                    M[r][k] -= f * M[c][k]
    return int(d)


def best_count(s, l):
    """Number of distinct words with the l-spectrum of s, by the BEST theorem with multiplicities."""
    t = l - 1
    m = len(s) - t
    E = Counter((s[i:i + t], s[i + 1:i + 1 + t]) for i in range(m))
    start, end = s[:t], s[-t:]
    closed = start == end
    G = Counter(E)
    if not closed:
        G[(end, start)] += 1  # the added edge f
    V = sorted({v for e in G for v in e})
    idx = {v: i for i, v in enumerate(V)}
    out = Counter()
    L = [[0] * len(V) for _ in V]
    for (u, v), c in G.items():
        out[u] += c
        L[idx[u]][idx[u]] += c
        L[idx[u]][idx[v]] -= c
    minor = [row[1:] for row in L[1:]]  # arborescences towards V[0]; equal for every root in an Eulerian graph
    tw = det(minor) if len(V) > 1 else 1
    prod = 1
    for v in V:
        prod *= factorial(out[v] - 1)
    labelled = tw * prod * (m if closed else 1)
    mult = 1
    for c in E.values():
        mult *= factorial(c)
    assert labelled % mult == 0
    return labelled // mult


DIAM_CAP = 300
PAIR_CAP = 60


def run(alpha, l, n, out):
    cls = defaultdict(list)
    for tt in product(alpha, repeat=n):
        s = ''.join(tt)
        cls[spectrum(s, l)].append(s)
    t = l - 1
    m = n - t
    bound = 2 * (m - 1) + 1
    d1 = spec_bad = d3 = conn_bad = 0
    diam = steer_max = 0
    nonunique = 0
    for sp, v in cls.items():
        V = set(v)
        nbr = {}
        for s in v:
            T = moves(s, l)
            spec_bad += sum(1 for u in T if u not in V)
            nbr[s] = T - {s}
            if bool(nbr[s]) != (len(v) > 1):
                d1 += 1
        if best_count(v[0], l) != len(v):
            d3 += 1
        if len(v) > 1:
            nonunique += 1
            # D2: connectivity by one BFS; diameter (all-source BFS) only for classes of <= DIAM_CAP words
            srcs = v if len(v) <= DIAM_CAP else v[:1]
            for s in srcs:
                dist = {s: 0}
                dq = deque([s])
                while dq:
                    w = dq.popleft()
                    for u in nbr[w]:
                        if u not in dist:
                            dist[u] = dist[w] + 1
                            dq.append(u)
                if len(dist) != len(v):
                    conn_bad += 1
                if len(v) <= DIAM_CAP:
                    diam = max(diam, max(dist.values()))
            # the proof's procedure: every ordered pair if the class is small, else to and from one representative
            pairs = ([(s, w) for s in v for w in v if s != w] if len(v) <= PAIR_CAP
                     else [(s, v[0]) for s in v[1:]] + [(v[0], w) for w in v[1:]])
            for s, w in pairs:
                p = steer(s, w, l)
                assert p[-1] == w and all(spectrum(x, l) == sp for x in p)
                steer_max = max(steer_max, len(p) - 1)
    line = ('%s l=%d n=%d words=%d classes=%d nonunique_classes=%d D1_disagree=%d move_changes_spectrum=%d '
            'D3_count_wrong=%d D2_disconnected=%d max_diam=%d proof_moves_max=%d bound=%d'
            % (alpha, l, n, len(alpha) ** n, len(cls), nonunique, d1, spec_bad, d3, conn_bad, diam, steer_max, bound))
    print(line, file=out, flush=True)
    return d1 + spec_bad + d3 + conn_bad + (steer_max > bound)


if __name__ == '__main__':
    plan = [('ab', range(2, 17)), ('abc', range(2, 11)), ('abcd', range(2, 9))]
    bad = 0
    for alpha, ns in plan:
        for l in (2, 3, 4, 5):
            for n in ns:
                if n < l:
                    continue
                bad += run(alpha, l, n, sys.stdout)
    print('TOTAL failures', bad)
