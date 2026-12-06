#!/usr/bin/env python3
"""Zimin reduction (acow-ms section 3.2, p. 102) and brute-force avoidance cross-check.

Patterns are tuples of ints in normal form (variables numbered by first occurrence).
Run: python3 zimin.py [selftest|family|h2|h3]
"""
import sys, time, itertools
from functools import lru_cache


def normalise(p):
    m = {}
    out = []
    for x in p:
        if x not in m:
            m[x] = len(m)
        out.append(m[x])
    return tuple(out)


def patterns(maxvars, maxlen):
    """all normal-form patterns, 0 <= length <= maxlen, <= maxvars variables"""
    def rec(p, nv):
        yield tuple(p)
        if len(p) == maxlen:
            return
        for x in range(min(nv + 1, maxvars)):
            p.append(x)
            yield from rec(p, max(nv, x + 1))
            p.pop()
    yield from rec([], 0)


def adjacency_components(p):
    """union-find on vertices ('L',x) = x, ('R',x) = n + x for AG(p)."""
    n = (max(p) + 1) if p else 0
    parent = list(range(2 * n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for a, b in zip(p, p[1:]):  # edge L_a - R_b when ab is a factor
        ra, rb = find(a), find(n + b)
        if ra != rb:
            parent[ra] = rb
    return n, [find(i) for i in range(2 * n)]


def free_sets(p):
    n, comp = adjacency_components(p)
    ok = [x for x in range(n) if comp[x] != comp[n + x]]
    res = []
    for r in range(1, len(ok) + 1):
        for F in itertools.combinations(ok, r):
            if all(comp[x] != comp[n + y] for x in F for y in F):
                res.append(F)
    return res


def delete(p, F):
    return normalise(tuple(x for x in p if x not in F))


@lru_cache(maxsize=None)
def reducible(p):
    if not p:
        return True
    return any(reducible(delete(p, F)) for F in free_sets(p))


@lru_cache(maxsize=None)
def reducible_singletons(p):
    if not p:
        return True
    return any(reducible_singletons(delete(p, F)) for F in free_sets(p) if len(F) == 1)


def reduction_chain(p):
    """a list of free sets reducing p to the empty pattern, or None"""
    if not p:
        return []
    for F in free_sets(p):
        q = delete(p, F)
        if reducible(q):
            return [F] + reduction_chain(q)
    return None


def zimin(n):
    z = ()
    for i in range(n):
        z = z + (i,) + z
    return z


# ---------------- avoidance ----------------
def _match(pat, s, idx, pos, bind):
    """does pat[idx:] under partial binding match s[pos:] exactly"""
    if idx == len(pat):
        return pos == len(s)
    v = pat[idx]
    rest = len(pat) - idx - 1
    b = bind.get(v)
    if b is not None:
        if s[pos:pos + len(b)] == b:
            return _match(pat, s, idx + 1, pos + len(b), bind)
        return False
    for l in range(1, len(s) - pos - rest + 1):
        bind[v] = s[pos:pos + l]
        if _match(pat, s, idx + 1, pos + l, bind):
            del bind[v]
            return True
        del bind[v]
    return False


def ends_with_occurrence(pat, w):
    """is some factor image h(pat) a suffix of w (non-erasing h)"""
    if not pat:
        return True  # the empty pattern occurs everywhere
    w = tuple(w)
    for i in range(len(w) - len(pat) + 1):
        if _match(pat, w[i:], 0, 0, {}):
            return True
    return False


class Timeout(Exception):
    pass


def search(pat, k, target=60, find=True, deadline=None):
    """DFS over words with letters introduced in order (symmetry breaking).
    find=True: return an avoiding word of length target, or None if none exists
    (None means the tree was exhausted: exact).  find=False: not used.
    Returns (word|None, maxlen_reached, exhausted)"""
    best = [0]
    steps = [0]

    def rec(w, used):
        steps[0] += 1
        if deadline and (steps[0] & 1023) == 0 and time.time() > deadline:
            raise Timeout
        if len(w) > best[0]:
            best[0] = len(w)
        if len(w) >= target:
            return w
        for c in range(min(used + 1, k)):
            w.append(c)
            if not ends_with_occurrence(pat, w):
                r = rec(w, max(used, c + 1))
                if r is not None:
                    return r
            w.pop()
        return None
    try:
        r = rec([], 0)
    except Timeout:
        return None, best[0], False
    return (tuple(r) if r is not None else None), best[0], True


def random_search(pat, k, target=60, budget_s=5.0, node_cap=30000, seed=1):
    """randomised-order DFS with restarts: finds an avoider of length target or None.
    None is NOT evidence of unavoidability (incomplete search)."""
    import random
    rng = random.Random(seed)
    t_end = time.time() + budget_s
    while time.time() < t_end:
        nodes = [0]

        def rec(w, used):
            nodes[0] += 1
            if nodes[0] > node_cap:
                return None
            if len(w) >= target:
                return tuple(w)
            cs = list(range(min(used + 1, k)))
            rng.shuffle(cs)
            for c in cs:
                w.append(c)
                if not ends_with_occurrence(pat, w):
                    r = rec(w, max(used, c + 1))
                    if r is not None:
                        return r
                w.pop()
                if nodes[0] > node_cap:
                    return None
            return None
        r = rec([], 0)
        if r is not None:
            return r
    return None


def selftest():
    # manuscript examples: AG(alpha beta alpha) from fig 3.1 has 6 vertices, 4 edges (p = alpha beta alpha gamma? text garbled);
    # we test only independently derivable facts.
    assert reducible(())
    assert reducible((0,))           # alpha
    assert reducible((0, 1, 0))      # alpha beta alpha
    assert not reducible((0, 0))     # alpha alpha: square, avoidable
    assert not reducible((0, 1, 0, 1))
    for n in range(0, 5):
        assert reducible(zimin(n)) and len(zimin(n)) == 2 ** n - 1
    # Prop 3.1.2: alpha beta alpha on k letters: length 2k word avoids, 2k+1 does not
    for k in (1, 2, 3, 4):
        w, mx, ex = search((0, 1, 0), k, target=60)
        assert w is None and ex and mx == 2 * k, (k, mx)
    print("selftest ok")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "selftest"
    if cmd == "selftest":
        selftest()
    elif cmd == "family":
        maxv, maxl = int(sys.argv[2]), int(sys.argv[3])
        per = float(sys.argv[4]) if len(sys.argv) > 4 else 20.0
        print("pattern\tvars\tlen\treducible\tsingleton_only\tk\tresult\tmaxlen")
        part, nparts = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (0, 1)
        for idx, p in enumerate(sorted(patterns(maxv, maxl), key=lambda q: (len(q), q))):
            if not p or idx % nparts != part:
                continue
            red = reducible(p)
            ks = (2, 3, 4) if red else (2, 3, 4, 5)
            for k in ks:
                w, mx, ex = search(p, k, 60, deadline=time.time() + 3.0)
                if ex:
                    res = "unavoidable_on_k" if w is None else "avoider60"
                else:
                    w = random_search(p, k, 60, budget_s=(1.5 if red else 3.0))
                    res, mx = ("avoider60", 60) if w is not None else ("unknown", mx)
                print("\t".join(map(str, ["".join("abcdefg"[x] for x in p), (max(p) + 1), len(p), int(red), int(reducible_singletons(p)), k, res, mx])), flush=True)
                if res == "avoider60":
                    break


def h2_h3():
    zs = {n: zimin(n) for n in range(5)}
    rows = []
    for n, L in ((1, 6), (2, 10), (3, 12), (4, 10)):
        cnt = red = maxred = 0
        top = []
        multi = []
        for p in patterns(n, L):
            if not p or max(p) + 1 != n:
                continue
            cnt += 1
            if reducible(p):
                red += 1
                maxred = max(maxred, len(p))
                if len(p) == 2 ** n - 1:
                    top.append(p)
                if not reducible_singletons(p):
                    multi.append(p)
        multi.sort(key=lambda p: (len(p), p))
        rows.append((n, L, cnt, red, maxred, 2 ** n - 1, [p for p in top], multi[:5], len(multi)))
    for r in rows:
        n, L, cnt, red, maxred, bound, top, multi5, nmulti = r
        fmt = lambda p: "".join("abcdefg"[x] for x in p)
        print(f"n={n} maxlen={L} patterns_with_exactly_n_vars={cnt} reducible={red} max_len_reducible={maxred} bound={bound} "
              f"reducible_at_bound={[fmt(p) for p in top]} reducible_but_not_by_singletons={nmulti} first5={[fmt(p) for p in multi5]}")


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "h2h3":
    h2_h3()
