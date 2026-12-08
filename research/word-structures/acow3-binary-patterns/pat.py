"""Pattern instances, exhaustive avoider search, divisibility, Zimin reduction.

Patterns are strings over variable letters; words are strings over alphabet letters.
An instance of p is h(p) for a non-erasing morphism h. Used by check_*.py.
"""
import itertools, sys
sys.setrecursionlimit(10000)


def _match(p, w, start, end, i, img):
    """Can p[i:] be matched against w[start:end] exactly, given images img?"""
    if i == len(p):
        return start == end
    v = p[i]
    if v in img:
        s = img[v]
        if w.startswith(s, start) and start + len(s) <= end:
            return _match(p, w, start + len(s), end, i + 1, img)
        return False
    # minimal room for the rest: each later new var >= 1, known vars fixed
    rest = 0
    seen = set(img)
    seen.add(v)
    for x in p[i + 1:]:
        rest += len(img[x]) if x in img else 1
    cnt = p[i:].count(v)
    # len(v) * cnt + (other stuff) == end - start; bound len(v)
    for l in range(1, end - start + 1):
        if start + l > end:
            break
        img[v] = w[start:start + l]
        if _match(p, w, start + l, end, i + 1, img):
            del img[v]
            return True
        del img[v]
    return False


def has_suffix_instance(w, p, maxlen=None):
    """Does some suffix of w equal h(p)?  Tries every suffix length."""
    n = len(w)
    lo = len(p)
    hi = n if maxlen is None else min(n, maxlen)
    for L in range(lo, hi + 1):
        if _match(p, w, n - L, n, 0, {}):
            return True
    return False


def encounters(w, p):
    n = len(w)
    for e in range(len(p), n + 1):
        if has_suffix_instance(w[:e], p):
            return True
    return False


def avoiders(p, alphabet, cap=10**6):
    """Exhaustive DFS over words avoiding p.  Returns (finite, count, maxlen, a longest word).
    count includes the empty word.  finite=False when cap is hit."""
    count = 0
    best = ""
    stack = [""]
    while stack:
        w = stack.pop()
        count += 1
        if len(w) > len(best):
            best = w
        if count >= cap:
            return False, count, len(best), best
        for a in alphabet:
            x = w + a
            if not has_suffix_instance(x, p):
                stack.append(x)
    return True, count, len(best), best


def all_maxwords(p, alphabet, maxlen):
    """All avoiders of length maxlen (finite case)."""
    out = []
    stack = [""]
    while stack:
        w = stack.pop()
        if len(w) == maxlen:
            out.append(w)
        for a in alphabet:
            x = w + a
            if not has_suffix_instance(x, p):
                stack.append(x)
    return out


def divides(p, q):
    """p | q: q has a factor h(p), h non-erasing into variables of q."""
    return encounters(q, p)


def normal(p):
    m = {}
    out = []
    for x in p:
        if x not in m:
            m[x] = "abcdefghij"[len(m)]
        out.append(m[x])
    return "".join(out)


# ---- Zimin reduction (independent re-implementation) ----
def free_sets(p):
    vs = sorted(set(p))
    parent = {}

    def f(x):
        while parent.setdefault(x, x) != x:
            x = parent[x]
        return x

    def u(x, y):
        parent[f(x)] = f(y)

    for v in vs:
        f(("L", v)); f(("R", v))
    for x, y in zip(p, p[1:]):
        u(("L", x), ("R", y))
    out = []
    for r in range(1, len(vs) + 1):
        for F in itertools.combinations(vs, r):
            ok = all(f(("L", x)) != f(("R", y)) for x in F for y in F)
            if ok:
                out.append(F)
    return out


_red = {}


def reducible(p):
    if p == "":
        return True
    if p in _red:
        return _red[p]
    r = False
    for F in free_sets(p):
        q = "".join(x for x in p if x not in F)
        if reducible(q):
            r = True
            break
    _red[p] = r
    return r
