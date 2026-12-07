"""Parts B and C of LOG.md: exact unavoidability thresholds by exhaustive extension search.

M(k,n)   : every word of length M over k letters has a factor that is a sesquipower
           of order n (bi-ideal sequence, middles g_i may be empty).       [mode 'sesq']
Z(k,n)   : the same with all g_i nonempty, i.e. the factor is the image of the
           Zimin word Z_n under a non-erasing morphism.                     [mode 'zimin']
N(k,p,n) : every word of length N over the ORDERED k-letter alphabet has a factor
           u^p (u nonempty) or a factor s = w_1...w_n, (w_i) an n-sequence of Lyndon
           words with w_1 > ... > w_n (condition (ii) of acow Theorem 4.4.5). [mode 'shirshov-bi']
N_S(k,p,n): the same with (ii) weakened to: s is n-divided (Shirshov).      [mode 'shirshov']

A search extends words letter by letter, pruning a word as soon as one of its suffixes
has the forbidden property (every factor is a suffix of some prefix, so this is exact).
For the renaming-invariant modes ('sesq', 'zimin') a new letter is allowed only if it is
at most one more than the largest letter used so far. The threshold is the maximal
surviving length + 1 when the search terminates; on hitting the node or time cap the
result is reported as 'unknown' with the longest survivor as a lower bound.

usage: python3 thresholds.py MODE k n [p] [--cap-seconds S]
"""
import sys
import time
from functools import lru_cache
from sesq import borders, is_lyndon

sys.setrecursionlimit(100000)


@lru_cache(maxsize=400000)
def deg(f, strict):
    best = 1
    for u in borders(f):
        if 2 * len(u) < len(f) or (not strict and 2 * len(u) == len(f)):
            best = max(best, 1 + deg(u, strict))
    return best


@lru_cache(maxsize=400000)
def bi_lyndon(s, n):
    """s = w_1...w_n with (w_i) an n-sequence, all w_i Lyndon, strictly decreasing.

    Recursion on the bi-ideal sequence (f_1..f_n), f_n = s: w_1 = f_{n-1} g_{n-1},
    i.e. s = w_1 f_{n-1} where f_{n-1} is a border of s with 2|f_{n-1}| <= |s|.
    Strict decrease is equivalent to w_{n-1} != w_n (check_a.py observation).
    """
    if n == 1:
        return is_lyndon(s)
    for u in borders(s):
        if 2 * len(u) <= len(s):
            w1 = s[:len(s) - len(u)]
            if is_lyndon(w1) and _rest(u, n - 1, w1):
                return True
    return False


@lru_cache(maxsize=400000)
def _rest(u, m, prev):
    """u = w_2...w_n (n-1 = m blocks) as an m-sequence of Lyndon words, and the
    full sequence (prev, w_2, ..., w_n) strictly decreasing."""
    if m == 1:
        return is_lyndon(u) and prev > u
    for b in borders(u):
        if 2 * len(b) <= len(u):
            w = u[:len(u) - len(b)]
            if is_lyndon(w) and prev > w and _rest(b, m - 1, w):
                return True
    return False


@lru_cache(maxsize=400000)
def n_divided(s, n):
    """s splits into n nonempty blocks u_1..u_n with u_{i+1}u_i < u_i u_{i+1}
    (equivalent to being an n-division: library/constructions/bi-ideal-sequences.md)."""
    return _nd(s, n, None)


@lru_cache(maxsize=400000)
def _nd(s, n, prev):
    if n == 1:
        return bool(s) and (prev is None or s + prev < prev + s)
    for i in range(1, len(s) - n + 2):
        u = s[:i]
        if prev is None or u + prev < prev + u:
            if _nd(s[i:], n - 1, u):
                return True
    return False


def has_power_suffix(w, p):
    L = len(w)
    for d in range(1, L // p + 1):
        seg = w[L - p * d:]  # suffix of length p*d; a p-th power iff it has period d
        if seg[d:] == seg[:-d]:
            return True
    return False


def bad_suffix(w, mode, n, p):
    L = len(w)
    if mode in ("sesq", "zimin"):
        strict = mode == "zimin"
        for i in range(L):
            if deg(w[i:], strict) >= n:
                return True
        return False
    if has_power_suffix(w, p):
        return True
    test = bi_lyndon if mode == "shirshov-bi" else n_divided
    for i in range(L):
        if test(w[i:], n):
            return True
    return False


def search(mode, k, n, p=None, cap_seconds=600):
    """Depth-first search holding only the current path (memory O(length))."""
    alpha = "abcdefghij"[:k]
    t0 = time.time()
    best = ""
    nodes = 0
    capped = False

    def children(w):
        if mode in ("sesq", "zimin"):
            top = max((alpha.index(c) for c in w), default=-1)
            letters = alpha[:min(k, top + 2)]
        else:
            letters = alpha
        for c in letters:
            x = w + c
            if not bad_suffix(x, mode, n, p):
                yield x

    stack = [children("")]
    path = [""]
    while stack:
        nxt = next(stack[-1], None)
        if nxt is None:
            stack.pop()
            path.pop()
            continue
        nodes += 1
        if len(nxt) > len(best):
            best = nxt
        if (nodes & 1023) == 0 and time.time() - t0 > cap_seconds:
            capped = True
            break
        path.append(nxt)
        stack.append(children(nxt))
    return dict(mode=mode, k=k, n=n, p=p, threshold=None if capped else len(best) + 1,
                lower_bound=len(best) + 1, witness=best, nodes=nodes,
                seconds=round(time.time() - t0, 1), capped=capped)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    cap = 600
    if "--cap-seconds" in sys.argv:
        cap = float(sys.argv[sys.argv.index("--cap-seconds") + 1])
        args = [a for a in args if a != str(sys.argv[sys.argv.index("--cap-seconds") + 1])]
    mode, k, n = args[0], int(args[1]), int(args[2])
    p = int(args[3]) if len(args) > 3 else None
    r = search(mode, k, n, p, cap)
    print("\t".join(f"{a}={b}" for a, b in r.items()))
