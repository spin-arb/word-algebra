"""Checks E1-E6 for the evacuation / reverse-complement proof (rule frozen in log.md).

Fresh implementation. Tableaux are lists of rows, row 0 the French bottom row;
reading word = rows from the top row down. Row insertion: a letter x bumps the
leftmost entry > x of a row into the next row up.

Mutation hooks (module globals) are switched by mutate.py.
"""
import itertools
import sys

MUT = {"larger": False, "label_k": False, "plain_rev": False,
       "std_rl": False, "always_up": False}


# ---------- insertion ----------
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


def Pt(w):
    return rs(w)[0]


def Qt(w):
    return rs(w)[1]


def freeze(t):
    return tuple(tuple(r) for r in t)


def reading(t):
    return [x for row in reversed(t) for x in row]


def shape(t):
    return tuple(len(r) for r in t)


def is_tableau(t):
    for r, row in enumerate(t):
        if any(row[k] >= row[k + 1] for k in range(len(row) - 1)):
            return False
        if r and (len(row) > len(t[r - 1]) or any(t[r - 1][k] >= row[k] for k in range(len(row)))):
            return False
    return True


# ---------- jeu de taquin ----------
def check_hole_invariant(t, hr, hc):
    """Rows and columns increase when the hole cell is skipped."""
    for r, row in enumerate(t):
        vals = [row[c] for c in range(len(row)) if (r, c) != (hr, hc)]
        if any(a >= b for a, b in zip(vals, vals[1:])):
            return False
    width = max(len(r) for r in t)
    for c in range(width):
        vals = [t[r][c] for r in range(len(t)) if c < len(t[r]) and (r, c) != (hr, hc)]
        if any(a >= b for a, b in zip(vals, vals[1:])):
            return False
    return True


def delta(t, trace=None):
    """Delete the least entry (at (0,0)), slide the hole out.
    Returns (new tableau, vacated cell). trace(before, after, kind, r, c) per move."""
    t = [list(r) for r in t]
    r, c = 0, 0
    t[0][0] = None
    while True:
        right = t[r][c + 1] if c + 1 < len(t[r]) else None
        up = t[r + 1][c] if r + 1 < len(t) and c < len(t[r + 1]) else None
        if right is None and up is None:
            t[r].pop(c)
            if not t[r]:
                t.pop(r)
            return t, (r, c)
        before = [list(x) for x in t]
        if MUT["always_up"]:
            go_up = up is not None
        elif MUT["larger"]:
            go_up = up is not None and (right is None or up > right)
        else:
            go_up = up is not None and (right is None or up < right)
        if go_up:
            t[r][c] = up; t[r + 1][c] = None; r += 1; kind = "V"
        else:
            t[r][c] = right; t[r][c + 1] = None; c += 1; kind = "H"
        if trace:
            trace(before, [list(x) for x in t], kind, r, c)


def strip(t):
    return [[x for x in row if x is not None] for row in t if any(x is not None for x in row)]


def evac(t):
    m = sum(shape(t))
    out = [[None] * L for L in shape(t)]
    cur = t
    for k in range(1, m + 1):
        cur, (r, c) = delta(cur)
        out[r][c] = k if MUT["label_k"] else m + 1 - k
    return out


# ---------- words ----------
def revcomp(w, N):
    if MUT["plain_rev"]:
        return list(reversed(w))
    return [N + 1 - x for x in reversed(w)]


def std(w):
    if MUT["std_rl"]:
        order = sorted(range(len(w)), key=lambda i: (w[i], -i))
    else:
        order = sorted(range(len(w)), key=lambda i: (w[i], i))
    s = [0] * len(w)
    for rank, i in enumerate(order, 1):
        s[i] = rank
    return s


def inverse(p):
    inv = [0] * len(p)
    for i, x in enumerate(p, 1):
        inv[x - 1] = i
    return inv


def des(w):
    return frozenset(i for i in range(1, len(w)) if w[i - 1] > w[i])


def rec(t):
    pos = {v: r for r, row in enumerate(t) for v in row}
    m = len(pos)
    return frozenset(i for i in range(1, m) if pos[i + 1] > pos[i])


def partitions(m, mx=None):
    if mx is None:
        mx = m
    if m == 0:
        yield ()
        return
    for k in range(min(m, mx), 0, -1):
        for rest in partitions(m - k, k):
            yield (k,) + rest


def stabs(lam):
    """All standard tableaux of shape lam (French rows)."""
    m = sum(lam)
    res = []

    def rec_fill(t, k):
        if k > m:
            res.append([list(r) for r in t]); return
        for r in range(len(lam)):
            c = len(t[r])
            if c < lam[r] and (r == 0 or len(t[r - 1]) > c):
                t[r].append(k); rec_fill(t, k + 1); t[r].pop()

    rec_fill([[] for _ in lam], 1)
    return res


def all_stab(maxm):
    for m in range(0, maxm + 1):
        for lam in partitions(m):
            for t in stabs(lam):
                yield m, lam, t


# ---------- checks ----------
results = {}


def report(name, ok, n, detail=""):
    results[name] = ok
    print(f"{name}: {'PASS' if ok else 'FAIL'} over {n} instances {detail}".rstrip())
    sys.stdout.flush()


def E1():
    ok, n = True, 0
    for m, lam, t in all_stab(9):
        cur = t
        for _ in range(m):
            def tr(before, after, kind, r, c):
                nonlocal ok
                if not check_hole_invariant(after, r, c):
                    ok = False
            new, (r, c) = delta(cur, tr)
            n += 1
            # vacated cell is an outer corner: the result is a tableau of partition shape
            if not is_tableau(new) or sum(shape(new)) != m - 1 - _:
                ok = False
            cur = new
    report("E1", ok, n, "(deletions, m <= 9)")


def E2():
    ok, n, nv = True, 0, 0
    for m, lam, t in all_stab(9):
        cur = t
        for _ in range(m):
            least = cur[0][0]
            target = freeze(Pt([x for x in reading(cur) if x != least]))

            def tr(before, after, kind, r, c):
                nonlocal ok, nv
                if freeze(Pt(reading(strip(after)))) != target:
                    ok = False
                if kind == "V":
                    nv += 1
                    rr = r - 1  # lower row index of the move
                    U = [x for x in before[rr + 1] if x is not None]
                    L = [x for x in before[rr] if x is not None]
                    U2 = [x for x in after[rr + 1] if x is not None]
                    L2 = [x for x in after[rr] if x is not None]
                    two = [L2, U2] if U2 else [L2]
                    if not is_tableau(two):
                        ok = False
                    if freeze(Pt(U + L)) != freeze(two) or freeze(Pt(U2 + L2)) != freeze(two):
                        ok = False
            cur, _ = delta(cur, tr)
            n += 1
    report("E2", ok, n, f"(deletions, m <= 9; {nv} vertical moves)")


def relabel(t):
    vals = sorted(x for row in t for x in row)
    mp = {v: i for i, v in enumerate(vals, 1)}
    return [[mp[x] for x in row] for row in t]


def E3():
    ok, n = True, 0
    for m in range(1, 9):
        for s in itertools.permutations(range(1, m + 1)):
            d, _ = delta(Pt(list(s)))
            if freeze(d) != freeze(Pt([x for x in s if x != 1])):
                ok = False
            n += 1
    for N in range(1, 5):
        for L in range(1, min(N, 4) + 1):
            for w in itertools.permutations(range(1, N + 1), L):
                d, _ = delta(Pt(list(w)))
                if freeze(d) != freeze(Pt([x for x in w if x != min(w)])):
                    ok = False
                n += 1
    report("E3", ok, n, "(permutations m <= 8; distinct-letter words N <= 4)")


def E4():
    ok, n = True, 0
    for m in range(0, 10):
        for s in itertools.permutations(range(1, m + 1)):
            s = list(s)
            if freeze(evac(Pt(s))) != freeze(Pt(revcomp(s, m))):
                ok = False
            n += 1
    report("E4", ok, n, "(permutations m <= 9)")


def words():
    for N in range(1, 5):
        for L in range(0, 9):
            yield from ((N, list(w)) for w in itertools.product(range(1, N + 1), repeat=L))
    for L in range(0, 8):
        yield from ((5, list(w)) for w in itertools.product(range(1, 6), repeat=L))


def E5():
    ok_inv, ok_qp, n1 = True, True, 0
    for m in range(0, 10):
        for s in itertools.permutations(range(1, m + 1)):
            s = list(s)
            if freeze(Qt(s)) != freeze(Pt(inverse(s))):
                ok_inv = False
            if freeze(Qt(revcomp(s, m))) != freeze(evac(Qt(s))):
                ok_qp = False
            n1 += 1
    ok_w, n2 = True, 0
    for N, w in words():
        if std(revcomp(w, N)) != revcomp(std(w), len(w)):
            ok_w = False
        if freeze(Qt(revcomp(w, N))) != freeze(evac(Qt(w))):
            ok_w = False
        n2 += 1
    report("E5a", ok_inv, n1, "(Q = P of inverse, permutations m <= 9)")
    report("E5b", ok_qp, n1, "(Q(s#) = evac Q(s), permutations m <= 9)")
    report("E5c", ok_w, n2, "(std and Q-form on words, N <= 4 len <= 8, N = 5 len <= 7)")
    # E5d (amendment 07:20, after mutant M4 survived): the reduction step Q(w) = Q(std w)
    ok_s, n3 = True, 0
    for N, w in words():
        if freeze(Qt(w)) != freeze(Qt(std(w))):
            ok_s = False
        n3 += 1
    report("E5d", ok_s, n3, "(Q(w) = Q(std w) on the E5 word range)")


def E6():
    ok, n = True, 0
    for m, lam, t in all_stab(10):
        e = evac(t)
        if shape(e) != shape(t) or freeze(evac(e)) != freeze(t):
            ok = False
        if rec(e) != frozenset(m - i for i in rec(t)):
            ok = False
        n += 1
    ok2, n2 = True, 0
    for N, w in words():
        if des(w) != rec(Qt(w)):
            ok2 = False
        n2 += 1
    report("E6a", ok, n, "(evac involution, Rec reversal, m <= 10)")
    report("E6b", ok2, n2, "(Des = Rec Q on E5 word range)")


def main(selected=None):
    for f in (E1, E2, E3, E4, E5, E6):
        if selected is None or f.__name__ in selected:
            f()
    return results


if __name__ == "__main__":
    main(sys.argv[1:] or None)
