"""Checks H1-H5 of LOG.md section 0 (frozen before running).

The BWT column, LF map and wavefront follow lmmx/mibz2
docs/journal/2026-12-08-forward-fibre-evaluation/fibre_prefix_check.py at db77c3a, rewritten to
record the sub-piece tree.  python3 check.py [mutant]
"""

import itertools
import random
import sys

MUTANT = sys.argv[1] if len(sys.argv) > 1 else ""


def bwt_column(text):
    n = len(text)
    order = sorted(range(n), key=lambda i: (text[i:] + text[:i], i))
    return [text[(p - 1) % n] for p in order]


def lf_map(col):
    starts, total = {}, 0
    for c in sorted(set(col)):
        starts[c] = total
        total += col.count(c)
    seen, lf = {}, []
    for c in col:
        lf.append(starts[c] + seen.get(c, 0))
        seen[c] = seen.get(c, 0) + 1
    return lf


def run_ends(col):
    ends, start = [0] * len(col), 0
    for i in range(1, len(col) + 1):
        if i == len(col) or col[i] != col[start]:
            for j in range(start, i):
                ends[j] = i
            start = i
    return ends


def runs(col):
    return sum(1 for i in range(len(col)) if i == 0 or col[i] != col[i - 1])


def direct(col, lf, lo, hi):
    """Base row -> (return word text-forward, return row); exterior row -> (past, future)."""
    out, past, fut = {}, {}, {}
    for b in range(lo, hi):
        word, path, x = [], [], b
        while True:
            word.append(col[x])
            path.append(x)
            x = lf[x]
            if lo <= x < hi:
                break
        out[b] = ("".join(reversed(word)), x)
        # path[j] for j >= 1 is an exterior row reached after j steps
        for j in range(1, len(path)):
            past[path[j]] = "".join(reversed(word[:j]))
            fut[path[j]] = "".join(reversed(word[j:]))
    return out, past, fut


def split_at_base(start, length, lo, hi):
    a, end = start, start + length
    while a < end:
        if lo <= a < hi:
            b = min(hi, end)
        elif a < lo:
            b = min(lo, end)
        else:
            b = end
        yield a, b, lo <= a < hi
        a = b


def wavefront(col, lf, lo, hi):
    """Returns (out, nodes, leaves, H1 failures); nodes are (depth, start, end, prefix)."""
    ends = run_ends(col)
    floor = [(lo, hi - lo, lo, "")]
    out, nodes, leaves, h1fail, depth = {}, [], 0, 0, 0
    while floor:
        buckets = {}
        for start, length, base, prefix in floor:
            nodes.append((depth, start, start + length, prefix))
            i = 0
            while i < length:
                x = start + i
                k = (length - i) if MUTANT == "nosplit" else min(ends[x], start + length) - x
                c, y = col[x], lf[x]
                # H1: L constant on [x, x+k) and LF a translation there
                if any(col[x + t] != c or lf[x + t] != y + t for t in range(k)):
                    h1fail += 1
                word = (prefix + c) if MUTANT == "append" else (c + prefix)
                for a, b, inside in split_at_base(y, k, lo, hi):
                    first = base + i + (a - y)
                    if inside:
                        leaves += 1
                        for j in range(b - a):
                            out[first + j] = (word, a + j)
                    else:
                        buckets.setdefault(c, []).append((a, b - a, first, word))
                i += k
        floor = [p for c in sorted(buckets) for p in buckets[c]]
        depth += 1
        if depth > 10 * len(col) + 5:
            break
    return out, nodes, leaves, h1fail


def max_intervals(rows, val):
    """Maximal runs of constant val along the sorted list rows (consecutive in that order)."""
    cnt, prev = 0, None
    for x in rows:
        if prev is None or val[x] != val[prev] or x != prev + 1:
            cnt += 1
        prev = x
    return cnt


def convex_classes(rows, val):
    """Number of classes, and number that are not convex in the order of `rows`."""
    pos = {x: i for i, x in enumerate(rows)}
    cls = {}
    for x in rows:
        cls.setdefault(val[x], []).append(pos[x])
    bad = sum(1 for v in cls.values() if max(v) - min(v) + 1 != len(v))
    return len(cls), bad


def h2_check(col, lf):
    """Preimage of every interval J inside an F-block: #maximal intervals == #runs of c met."""
    fails = 0
    n = len(col)
    for c in sorted(set(col)):
        crow = [x for x in range(n) if col[x] == c]
        for a in range(len(crow)):
            for b in range(a + 1, len(crow) + 1):
                pre = crow[a:b]
                pieces = 1 + sum(1 for p, q in zip(pre, pre[1:]) if q != p + 1)
                runs_met = len({run_id(col, x) for x in pre})
                if pieces != runs_met:
                    fails += 1
    return fails


def run_id(col, x):
    while x > 0 and col[x - 1] == col[x]:
        x -= 1
    return x


def main():
    tot = dict(cases=0, k1=0, h1=0, h3=0, h3eq=0, h4noninj=0, h2=0, h5=0,
               S=0, Mpast=0, Dpast=0, Mfut=0, Dfut=0, pastnc=0, futnc=0, classes_past=0,
               classes_fut=0)
    witness = {}
    cols = [("ab", n) for n in range(1, 10)] + [("abc", n) for n in range(1, 7)]
    texts = ["".join(t) for a, n in cols for t in itertools.product(a, repeat=n)]
    rng = random.Random(1)
    rand = ["".join(rng.choice('ab"0{}:,xyz') for _ in range(rng.randint(10, 300)))
            for _ in range(2000)]
    rand_iv = []
    for t in rand:
        lo = rng.randrange(len(t))
        rand_iv.append((lo, rng.randint(lo + 1, len(t))))
    jobs = [(t, None) for t in texts] + list(zip(rand, rand_iv))
    for text, iv in jobs:
        col = bwt_column(text)
        lf = lf_map(col)
        n, r = len(col), runs(col)
        if iv is None and len(text) <= 7:
            tot["h2"] += h2_check(col, lf)
        ivs = [iv] if iv else [(lo, hi) for lo in range(n) for hi in range(lo + 1, n + 1)]
        for lo, hi in ivs:
            tot["cases"] += 1
            try:
                out, nodes, leaves, h1f = wavefront(col, lf, lo, hi)
            except IndexError:
                tot["k1"] += 1
                witness.setdefault("k1", (text, lo, hi, "IndexError"))
                continue
            ref, past, fut = direct(col, lf, lo, hi)
            if out != ref:
                tot["k1"] += 1
                witness.setdefault("k1", (text, lo, hi))
            tot["h1"] += h1f
            bound = r if MUTANT == "boundr" else (r - 1) + (lo > 0) + (hi < n) + 1
            if leaves > bound:
                tot["h3"] += 1
                witness.setdefault("h3", (text, lo, hi, leaves, bound))
            if leaves == bound:
                tot["h3eq"] += 1
            # H4: sub-pieces (exterior, depth >= 1) versus distinct (depth, prefix)
            ext = [nd for nd in nodes if nd[0] >= 1]
            keys = {(d, p) for d, _, _, p in ext}
            if len(keys) < len(ext):
                tot["h4noninj"] += 1
                witness.setdefault("h4", (text, lo, hi))
            E = sorted(past)
            tot["S"] += len(ext)
            tot["Mpast"] += max_intervals(E, past)
            tot["Mfut"] += max_intervals(E, fut)
            k, bad = convex_classes(E, past)
            tot["classes_past"] += k
            tot["pastnc"] += bad
            if bad:
                witness.setdefault("pastnc", (text, lo, hi))
            k, bad = convex_classes(E, fut)
            tot["classes_fut"] += k
            tot["futnc"] += bad
            if bad:
                witness.setdefault("futnc", (text, lo, hi))
        # H5: base = F-block of each letter
        if iv is None:
            for rl in sorted(set(text)):
                lo = sum(1 for ch in text if ch < rl)
                hi = lo + text.count(rl)
                got = sorted(w for w, _ in direct(col, lf, lo, hi)[0].values())
                pos = [i for i, ch in enumerate(text) if ch == rl]
                want = sorted((text + text)[p:p + ((q - p) % n or n)]
                              for p, q in zip(pos, pos[1:] + [pos[0]]))
                if got != want:
                    tot["h5"] += 1
                    witness.setdefault("h5", (text, rl, got, want))
    for k, v in tot.items():
        print(k, v)
    for k, v in witness.items():
        print("witness", k, v)


if __name__ == "__main__":
    main()
