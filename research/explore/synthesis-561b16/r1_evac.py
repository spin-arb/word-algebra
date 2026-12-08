"""R1: evacuation built from jeu de taquin, and recoil sets (frozen in LOG.md).

Tableaux are lists of rows, row 0 first (the French bottom row); entries
increase along rows and strictly up columns. Row insertion (Schensted) as in
acow ch. 5: a letter x bumps the least entry > x of a row into the next row.
"""
import itertools, sys

def insert(P, Q, x, label):
    r = 0
    while True:
        if r == len(P):
            P.append([x]); Q.append([label]); return
        row = P[r]
        j = next((k for k, y in enumerate(row) if y > x), None)
        if j is None:
            row.append(x); Q[r].append(label); return
        row[j], x = x, row[j]
        r += 1

def rs(w):
    P, Q = [], []
    for i, x in enumerate(w, 1):
        insert(P, Q, x, i)
    return P, Q

def shape(t):
    return tuple(len(r) for r in t)

def rec(t):
    """i is a recoil iff i+1 sits in a strictly higher row than i."""
    pos = {v: r for r, row in enumerate(t) for v in row}
    m = len(pos)
    return frozenset(i for i in range(1, m) if pos[i + 1] > pos[i])

def slide_out(t):
    """Remove the entry at (0,0) and slide the hole outwards (jeu de taquin).
    Returns the new tableau and the cell finally vacated."""
    t = [list(r) for r in t]
    r, c = 0, 0
    while True:
        right = t[r][c + 1] if c + 1 < len(t[r]) else None
        up = t[r + 1][c] if r + 1 < len(t) and c < len(t[r + 1]) else None
        if right is None and up is None:
            t[r].pop(c)
            if not t[r]:
                t.pop(r)
            return t, (r, c)
        if up is None or (right is not None and right < up):
            t[r][c] = right; c += 1
        else:
            t[r][c] = up; r += 1

def evac(t):
    m = sum(shape(t))
    out = [[None] * L for L in shape(t)]
    cur = t
    for k in range(1, m + 1):
        cur, (r, c) = slide_out(cur)
        out[r][c] = m + 1 - k
    return out

def syt(sh):
    """All standard tableaux of shape sh (rows bottom-up)."""
    m = sum(sh)
    def rec_(t, k):
        if k > m:
            yield [list(r) for r in t]; return
        for r in range(len(sh)):
            L = len(t[r])
            if L < sh[r] and (r == 0 or len(t[r - 1]) > L):
                t[r].append(k)
                yield from rec_(t, k + 1)
                t[r].pop()
    yield from rec_([[] for _ in sh], 1)

def partitions(m, mx=None):
    if mx is None: mx = m
    if m == 0:
        yield (); return
    for k in range(min(m, mx), 0, -1):
        for p in partitions(m - k, k):
            yield (k,) + p

def main(M=10, N=4, L=8):
    fails = 0; nt = 0
    for m in range(1, M + 1):
        for lam in partitions(m):
            maj_gf, comaj_gf = {}, {}
            for t in syt(lam):
                nt += 1
                e = evac(t)
                ok = (shape(e) == lam and evac(e) == t
                      and rec(e) == frozenset(m - i for i in rec(t)))
                if not ok:
                    fails += 1
                    if fails < 5: print("FAIL", lam, t, e)
                mj = sum(rec(t)); cm = sum(m - i for i in rec(t))
                maj_gf[mj] = maj_gf.get(mj, 0) + 1
                comaj_gf[cm] = comaj_gf.get(cm, 0) + 1
            if maj_gf != comaj_gf:
                fails += 1; print("EQUIDIST FAIL", lam)
    print(f"(a)-(c) and maj/comaj equidistribution: {nt} standard tableaux, m <= {M}; failures {fails}")
    f2 = 0; f3 = 0; nw = 0
    for l in range(1, L + 1):
        for w in itertools.product(range(1, N + 1), repeat=l):
            nw += 1
            P, Q = rs(w)
            des = frozenset(i for i in range(1, l) if w[i - 1] > w[i])
            if rec(Q) != des:
                f3 += 1
            ws = tuple(N + 1 - x for x in reversed(w))
            P2, Q2 = rs(ws)
            if Q2 != evac(Q):
                f2 += 1
                if f2 < 4: print("Q FAIL", w, Q, Q2, evac(Q))
    print(f"(d) Q(w#) = evac Q(w): {nw} words over {N} letters, length <= {L}; failures {f2}")
    print(f"(e) Des(w) = Rec(Q(w)) calibration: failures {f3}")
    return fails + f2 + f3

if __name__ == "__main__":
    sys.exit(1 if main() else 0)
