#!/usr/bin/env python3
"""3-chops whose 2-chop is unavoidable (the only 3-chops the 2-chop theorem does not decide,
because c_2(p) divides c_3(p)). Run: python3 chop3.py > runs/chop3.out

D1  on the family of check.py (|p| <= 9, <= 5 variables): count distinct 3-chops with c_2 unavoidable,
    split by the source verdict on c_3 (Theorem 3.2.1 via the Problem 3.1.2 pattern).
D2  for the avoidable ones: w(1) occurrences with |h(x)| <= 6 on 2^14 letters (exact witness if found).
D3  for the avoidable ones: exhaustive backtracking over k letters (k = 2, 3) for words avoiding c_3(p)
    with |h(x)| unrestricted; a search that terminates proves k-unavoidability; one that reaches
    length 300 is reported as 'long word found' (evidence of k-avoidability, not proof); node cap.
"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check as C  # noqa: E402
import zimin  # noqa: E402

W14 = C.w1(1 << 14)
FAC14 = C.factor_sets(W14, 18)
BY14 = {}
for f in FAC14:
    BY14.setdefault(len(f), []).append(f)


def name(p):
    return ''.join('abcde'[x] for x in p)


def ends_with_encounter(frags, w):
    """does w have an occurrence of the formula, with some fragment image ending at the end of w,
    the other fragment images anywhere in w? (sufficient for incremental avoidance search:
    w avoids f iff no prefix has a new occurrence ending at its end.)"""
    n = len(w)
    vs = sorted({x for f in frags for x in f})
    # occurrences are searched by binding the fragment that ends at the end first
    for last in frags:
        # bind lengths for variables of `last` so that h(last) is a suffix of w
        lv = []
        for x in last:
            if x not in lv:
                lv.append(x)
        others = [x for x in vs if x not in lv]

        def bind_last(i, pos_end, h):
            # assign last[i-1], ..., backwards so that h(last) ends at pos_end
            if i == 0:
                return extend(h)
            x = last[i - 1]
            if x in h:
                u = h[x]
                if pos_end - len(u) >= 0 and w[pos_end - len(u):pos_end] == u:
                    return bind_last(i - 1, pos_end - len(u), h)
                return False
            for L in range(1, pos_end + 1):
                h[x] = w[pos_end - L:pos_end]
                if bind_last(i - 1, pos_end - L, h):
                    return True
                del h[x]
            return False

        def extend(h):
            # remaining fragments must occur somewhere; other variables bound by search
            rest = [f for f in frags if f != last]
            return place(rest, h)

        def place(rest, h):
            if not rest:
                return True
            f = rest[0]
            for start in range(n):
                hh = dict(h)
                if match(f, 0, start, hh) and place(rest[1:], hh):
                    return True
            return False

        def match(f, i, pos, h):
            if i == len(f):
                return True
            x = f[i]
            if x in h:
                u = h[x]
                if w[pos:pos + len(u)] == u:
                    return match(f, i + 1, pos + len(u), h)
                return False
            for L in range(1, n - pos + 1):
                h[x] = w[pos:pos + L]
                if match(f, i + 1, pos + L, h):
                    return True
                del h[x]
            return False

        if bind_last(len(last), n, {}):
            return True
    return False


def avoid_search(frags, k, target=300, node_cap=200000, deadline=None):
    """DFS over words on k letters (first letter fixed 0, new letters introduced in order).
    returns ('unavoidable', maxlen) if the tree is finite, ('long', w) if target reached,
    ('cap', maxlen) if the node cap or deadline is hit."""
    nodes = [0]
    best = [0]

    def rec(w, used):
        nodes[0] += 1
        if nodes[0] > node_cap or (deadline and time.time() > deadline):
            raise TimeoutError
        best[0] = max(best[0], len(w))
        if len(w) >= target:
            return w
        for a in range(min(used + 1, k)):
            w2 = w + (a,)
            if not ends_with_encounter(frags, w2):
                r = rec(w2, max(used, a + 1))
                if r:
                    return r
        return None
    try:
        r = rec((0,), 1)
    except TimeoutError:
        return ('cap', best[0])
    return ('long', r) if r else ('unavoidable', best[0])


def main():
    t0 = time.time()
    pats = [p for p in zimin.patterns(5, 9) if len(p) >= 3]
    seen = {}
    for p in pats:
        c3 = C.chop(p, 3)
        key = C.formula_pattern(c3)
        if key in seen:
            continue
        c2 = C.chop(p, 2)
        vs = {x for f in c2 for x in f}
        _, core, _ = C.peel(vs, c2)
        if core:
            continue  # c_2 avoidable, so c_3 4-avoidable by the theorem
        seen[key] = (p, c3, zimin.reducible(key))
    av = [(p, c) for p, c, red in seen.values() if not red]
    print(f"D1 distinct 3-chops with unavoidable 2-chop: {len(seen)}; source verdict avoidable: {len(av)}, "
          f"unavoidable: {len(seen) - len(av)}")
    av.sort(key=lambda e: (len(e[0]), e[0]))
    for p, c in av[:40]:
        print("   ", name(p), sorted(name(f) for f in c))
    if len(av) > 40:
        print(f"    ... {len(av) - 40} more")
    t1 = time.time()
    enc = []
    for p, c in av:
        h = C.encounter(c, 6, FAC14, BY14)
        if h is not None:
            enc.append((p, c, h))
    print(f"D2 avoidable ones encountered by w(1) with |h(x)| <= 6 on 16384 letters: {len(enc)} "
          f"({time.time() - t1:.1f}s)")
    for p, c, h in enc[:10]:
        print("   ENCOUNTER", name(p), {'abcde'[x]: h[x] for x in h})
    t2 = time.time()
    def xyxy(p):
        return any(p[i] == p[i + 2] and p[i + 1] == p[i + 3] and p[i] != p[i + 1] for i in range(len(p) - 3))
    nx = [e for e in av if not xyxy(e[0])]
    print(f"D1' avoidable ones containing a factor xyxy (x != y): {len(av) - len(nx)}; without: {len(nx)}")
    minimal = [e for e in av if e[0] == (0, 1, 0, 1)] + [e for e in nx if len(e[0]) == 8]
    print("D3 runs on aba.bab (the 3-chop of abab) and the", len(minimal) - 1, "shortest xyxy-free ones")
    for k in (2, 3):
        res = {}
        ex = {}
        for p, c in minimal:
            r = avoid_search(sorted(c), k, target=100, node_cap=20000, deadline=time.time() + 20)
            res[r[0]] = res.get(r[0], 0) + 1
            ex.setdefault(r[0], []).append((name(p), r[1] if r[0] != 'long' else len(r[1])))
        print(f"D3 k={k}: {res}  ({time.time() - t2:.1f}s)")
        for kind, lst in ex.items():
            print(f"   {kind}: {lst}")
    print(f"total {time.time() - t0:.1f}s")


if __name__ == '__main__':
    main()
