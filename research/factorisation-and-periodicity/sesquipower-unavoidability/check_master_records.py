"""Independent checks, with this investigation's code, of claims in records
merged by PR #58 (master dd67468):
 library/laws/sesquipower-degree.md: greedy rule deg(f) = 1 + deg(u*) with u*
   the longest border of length <= |f|/2; parity corollary
   #{len 2m+1, deg d} = k * #{len 2m, deg d}.
 library/laws/n-division-adjacent-criterion.md (3)-(4): the least length of a
   word with an n-division that is an n-sequence is 2^n - 1 when k >= n; over
   two letters it is 3*2^(n-1) - n - 1 (8 for n=3, 19 for n=4)."""
from itertools import product
from collections import Counter
from sesq import degree, borders, compositions, is_nseq, is_ndivision

def greedy(w):
    c = [u for u in borders(w) if 2 * len(u) <= len(w)]
    return 1 if not c else 1 + greedy(c[-1])

for A, L in (("ab", 16), ("abc", 10)):
    bad = tot = 0
    cnt = Counter()
    for l in range(1, L + 1):
        for t in product(A, repeat=l):
            w = "".join(t); tot += 1
            d = degree(w)
            if d != greedy(w): bad += 1
            cnt[(l, d)] += 1
    par = [(m, d) for (l, d) in cnt if l % 2 == 0 for m in [l // 2]
           if 2 * m + 1 <= L and cnt[(2 * m + 1, d)] != len(A) * cnt[(2 * m, d)]]
    print(f"{A} len<={L}: words={tot} greedy-vs-max mismatches={bad}; parity corollary failures={len(par)}")
    degree.cache_clear()

def min_len(A, n, Lmax):
    """Least |w_1...w_n| over n-sequences that are n-divisions, built from
    the right: w_n = x_n, w_i = (w_{i+1}...w_n) x_i, x_i in A*; total length
    grows with each choice so a length-ordered search is exact."""
    best = None
    def rec(blocks, total):
        nonlocal best
        if best and total >= best[0]:
            return
        if len(blocks) == n:
            if is_ndivision(tuple(blocks)):
                best = (total, "".join(blocks), tuple(blocks))
            return
        tail = "".join(blocks)
        room = Lmax - total - len(tail)
        for l in range(0, room + 1):
            for t in product(A, repeat=l):
                b = tail + "".join(t)
                # prune with the adjacent criterion (necessary condition)
                if blocks and not (blocks[0] + b < b + blocks[0]):
                    continue
                rec([b] + blocks, total + len(b))
    for l in range(1, Lmax + 1):
        for t in product(A, repeat=l):
            rec(["".join(t)], l)
    return best
for A, n, Lmax in (("ab", 2, 10), ("ab", 3, 12), ("ab", 4, 22), ("abc", 3, 9), ("abcd", 4, 16)):
    print(f"min length of an n-sequence n-division, alphabet {A}, n={n}:", min_len(A, n, Lmax), flush=True)
