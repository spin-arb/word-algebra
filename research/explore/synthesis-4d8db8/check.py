"""Synthesis 4d8db8: bispecial chain vs s-factorisation of characteristic Sturmian words.

Frozen rules: research/explore/synthesis-4d8db8/LOG.md. Nothing compared is computed
from the P1 formula or from Theorem 1; B is brute force, E from brute B, blocks from B and E.
Usage: python3 check.py [--mutants]
"""
import itertools, math, sys
from math import gcd

NLONG = 40000
BMAX = 4500  # repaired after run 1 (was 1500): E must be determined on [0, CMP]; see LOG.md
L = 3000
CMP = 1400


def char_word(dirs, n=NLONG):
    s_prev, s = "b", "a"
    i = 0
    while len(s) < n:
        d = dirs[i] if i < len(dirs) else dirs[-1]
        s_prev, s = s, s * d + s_prev
        i += 1
    return s


def directive(head, tail):
    return list(head) + [tail] * 60


def brute_B(c):
    B = []
    for n in range(BMAX):
        w = c[:n]
        if c.find(w + "a") >= 0 and c.find(w + "b") >= 0:
            B.append(n)
    return B


def brute_E(B):
    return {B[i] for i in range(len(B) - 2) if B[i + 2] == B[i + 1] + B[i] + 2}


def blocks(B, E):
    starts = [0] + [B[i + 1] for i in range(len(B) - 1) if B[i] in E]
    bl = []
    for k, s in enumerate(starts):
        nxt = starts[k + 1] if k + 1 < len(starts) else None
        if nxt is None:
            break  # last block may be incomplete within BMAX
        bl.append([b for b in B if s <= b < nxt])
    return starts, bl


def sfact(w, overlap=True):
    x, bounds, phrases = 0, [0], []
    n = len(w)
    while x < n:
        l = 0
        while x + l < n:
            sub = w[x:x + l + 1]
            hi = (x + l) if overlap else x  # occurrence start < x (overlap) / inside w[:x]
            if w.find(sub, 0, hi) >= 0:
                l += 1
            else:
                break
        ln = max(l, 1)
        phrases.append((x, ln, l == 0))
        x += ln
        bounds.append(x)
    return bounds, phrases


def has_period(u, p):
    return all(u[i] == u[i + p] for i in range(len(u) - p))


def returns(c, w):
    pos, out, i = [], set(), c.find(w)
    while i >= 0 and i < len(c) - 2 * len(w) - 10:
        pos.append(i)
        i = c.find(w, i + 1)
    return {pos[t + 1] - pos[t] for t in range(len(pos) - 1)}


def lcp(u, v):
    k = 0
    while k < min(len(u), len(v)) and u[k] == v[k]:
        k += 1
    return k


def run(dirs, mut=None):
    fails = []
    c = char_word(dirs)
    d1 = dirs[0]
    B = brute_B(c)
    E = brute_E(B)
    # E is determined for b_i only when b_{i+2} < BMAX is known (repair after run 1)
    assert sum(1 for b in B if b > CMP) >= 2, ("E undetermined on [0, CMP]", dirs[:6])
    starts, bl = blocks(B, E)
    keep = set(B) - E
    w = c[:L]
    ob, oph = sfact(w, True)
    nb, nph = sfact(w, False)
    # K1
    if mut == "m1":
        st = {0} | {e for e in E}
    else:
        st = set(starts)
    pred1 = {x for x in st | {1, d1 + 1} if x <= CMP}
    got1 = {x for x in ob if x <= CMP}
    if pred1 != got1:
        fails.append(("K1", sorted(pred1 ^ got1)[:6]))
    for b in bl:
        gaps = {b[i + 1] - b[i] for i in range(len(b) - 1)}
        if len(gaps) > 1:
            fails.append(("K1gap", b[:4]))
    def block_of(x):
        for k, s in enumerate(starts):
            if k + 1 < len(starts) and s <= x < starts[k + 1]:
                return k
        return None
    # K2
    nforced, charge = 0, 0
    for (x, ln, fresh) in oph:
        if fresh or ln < 2 or x + ln > CMP:
            continue
        forced = w.find(w[x:x + ln], 0, x) < 0
        k = block_of(x)
        if k is None or k >= len(bl):
            continue
        if mut == "m2":
            meets = any(b in E for b in bl[k])
        else:
            meets = any(b in keep for b in bl[k])
        if forced:
            nforced += 1
            # least copy distance
            dist = min(x - j for j in range(x) if w[j:j + ln] == w[x:x + ln])
            ef = (ln + dist) / dist
            charge += math.ceil(math.log2(ef) - 1e-12) - 1
        if forced != meets:
            if x == 1 and d1 == 2 and meets and not forced:
                fails.append(("K2-exception", x))
            else:
                fails.append(("K2", x, ln, forced, meets))
    # K3
    extra = set()
    for n, b in enumerate(bl):
        j = 1
        while 2 ** j <= len(b):
            m = 2 ** j + (1 if mut == "m3" else 0)
            if m <= len(b):
                if n >= 2:
                    extra.add(b[m - 1])
                elif n == 1:
                    extra.add(b[m - 1] + 1)
            j += 1
    j = 1
    while 2 ** j < d1:
        extra.add(2 ** j)
        j += 1
    pred3 = {x for x in pred1 | extra if x <= CMP}
    got3 = {x for x in nb if x <= CMP}
    if pred3 != got3:
        fails.append(("K3", sorted(pred3 ^ got3)[:6]))
    # K4
    for k in range(2, len(starts)):
        x = starts[k]
        if x >= CMP:
            break
        r = returns(c, c[:x])
        if len(r) != 2:
            fails.append(("K4ret", x, sorted(r)))
            continue
        p, q = sorted(r)
        u, v = c[:q], c[:p]
        ok = gcd(p, q) == 1 and p + q == x + 2 and has_period(c[:x], p) and has_period(c[:x], q)
        if mut == "m4":
            ok = ok and has_period(c[:x + 1], p)
        else:
            ok = ok and has_period(c[:x + 1], q) and not has_period(c[:x + 1], p)
        ok = ok and lcp(u + v, v + u) == x
        if not ok:
            fails.append(("K4", x, p, q))
    # K5
    nblk = sum(1 for k in range(1, len(bl)) if bl[k][0] < CMP and any(b in keep for b in bl[k]))
    # count only forced phrases ending <= CMP; blocks whose phrase ends past CMP are excluded alike
    nblk = sum(1 for k in range(1, len(bl)) if any(b in keep for b in bl[k])
               and (starts[k + 1] if k + 1 < len(starts) else 10 ** 9) <= CMP)
    if nforced != nblk + (1 if d1 >= 3 else 0):
        fails.append(("K5count", nforced, nblk, d1))
    # repair after run 2: compare up to the last overlapping boundary <= CMP, so a forced
    # phrase straddling CMP contributes neither its cuts nor its charge
    top = max(x for x in ob if x <= CMP)
    diff = len([x for x in nb if x <= top]) - len([x for x in ob if x <= top])
    if diff != charge:
        fails.append(("K5charge", diff, charge))
    return fails, len(B), len(E), sum(1 for (x, ln, fr) in oph if x + ln <= CMP)


def main():
    mut_mode = "--mutants" in sys.argv
    heads = list(itertools.product([1, 2, 3, 4], repeat=4))
    words = [directive(h, t) for h in heads for t in (1, 2)]
    words += [[1] * 60, [2] + [1] * 60, [3] * 60, [1, 4, 1, 1] + [2] * 60]
    muts = ["m1", "m2", "m3", "m4"] if mut_mode else [None]
    for mut in muts:
        tot = {}
        exc = 0
        nb = ne = nph = 0
        for dirs in words:
            f, a, b, cph = run(dirs, mut)
            nb += a; ne += b; nph += cph
            for x in f:
                if x[0] == "K2-exception":
                    exc += 1
                    if dirs[0] != 2:
                        tot["K2-exception-off-d1=2"] = tot.get("K2-exception-off-d1=2", 0) + 1
                else:
                    tot[x[0]] = tot.get(x[0], 0) + 1
                    if tot[x[0]] <= 2 and not mut:
                        print("FAIL", dirs[:6], x)
        d1two = sum(1 for d in words if d[0] == 2)
        label = mut or "frozen"
        print(f"[{label}] words={len(words)} bispecial lengths={nb} E={ne} phrases compared={nph}")
        print(f"[{label}] K2 exception occurrences={exc} (expected {d1two}, the d_1 = 2 words)")
        print(f"[{label}] failures by check: {tot if tot else 'none'}")
        if mut:
            print(f"[{label}] {'CAUGHT' if tot or exc != d1two else 'SURVIVED'}")


if __name__ == "__main__":
    main()
