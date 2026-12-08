"""Floor geometry of evaluation quotients on the forward LF wavefront (LOG.md section 0).

Independent of research/explore/synthesis-51c970/check.py: rows, L and LF are recomputed here.
Standard library only. `python3 check.py > check.out` reproduces check.out.
"""

import itertools
import random


def rows_of(text):
    n = len(text)
    starts = sorted(range(n), key=lambda i: (text[i:] + text[:i], i))
    pos = {s: r for r, s in enumerate(starts)}
    col = [text[(s - 1) % n] for s in starts]
    lf = [pos[(s - 1) % n] for s in starts]
    return col, lf


def floors(text, lo, hi):
    """floor k -> {row: past}, past read text-forward (newest letter first)."""
    col, lf = rows_of(text)
    out = {}
    for b in range(lo, hi):
        x, past = b, ""
        while True:
            past = col[x] + past
            x = lf[x]
            if lo <= x < hi:
                break
            out.setdefault(len(past), {})[x] = past
    return out


# ---- RLE1 transcription (cut-cocycle README section 1: eager counting automaton) ----
def rle_step(state, x):
    if state == "I":
        return (x, 1)
    c, k = state
    if k == 4:
        return "I"
    return (c, k + 1) if x == c else (x, 1)


def rle_tag(u):
    b = u[0]
    m = len(u) - len(u.lstrip(b))
    exits = []
    for start in ["I", (b, 1), (b, 2), (b, 3), (b, 4)]:
        s = start
        for x in u:
            s = rle_step(s, x)
        exits.append(s)
    return (b, m % 5, tuple(exits))


def head_run(u):
    return len(u) - len(u.lstrip(u[0]))


EVALS = {
    # name: (phi, bounded prefix m or None)
    "length": (lambda u: len(u), 0),
    "first": (lambda u: u[0], 1),
    "prefix2": (lambda u: u[:2], 2),
    "first_ge_b": (lambda u: u[0] >= "b", 1),
    "first_nonmono": (lambda u: u[0] in "ac", 1),
    "a_star": (lambda u: set(u) == {"a"}, None),
    "rle_head": (lambda u: (u[0], head_run(u) % 5), None),
    "rle_tag": (rle_tag, None),
    "last": (lambda u: u[-1], None),
    "parity_a": (lambda u: u.count("a") % 2, None),
}


def runs(seq):
    return sum(1 for i, v in enumerate(seq) if i == 0 or seq[i - 1] != v)


def all_row_intervals(rows):
    rows = sorted(rows)
    return sum(1 for i, r in enumerate(rows) if i == 0 or rows[i - 1] + 1 != r)


def main():
    stats = {e: dict(floors=0, noncontig=0, runs=0, classes=0, maxrpc=0, rowint=0, h3fail=0, wit=None)
             for e in EVALS}
    h1_fail, h1_floors, cases = 0, 0, 0
    jobs = [("ab", n) for n in range(1, 11)] + [("abc", n) for n in range(1, 8)]
    texts = [("".join(t), None) for a, n in jobs for t in itertools.product(a, repeat=n)]
    rng = random.Random(98)
    for _ in range(1000):
        t, n = "", rng.randint(10, 200)
        while len(t) < n:
            t += rng.choice("abcd") * rng.choice([1, 1, 2, 3, 4, 5, 6, 9, 12])
        t = t[:n]
        lo = rng.randrange(n)
        texts.append((t, [(lo, rng.randint(lo + 1, n))]))
    for text, ivs in texts:
        n = len(text)
        for lo, hi in ivs or [(a, b) for a in range(n) for b in range(a + 1, n + 1)]:
            cases += 1
            for k, fl in floors(text, lo, hi).items():
                ys = sorted(fl)
                pasts = [fl[y] for y in ys]
                h1_floors += 1
                # H1: floor order = lex order of pasts, classes contiguous
                if any(pasts[i] > pasts[i + 1] for i in range(len(pasts) - 1)):
                    h1_fail += 1
                for e, (phi, m) in EVALS.items():
                    if e == "first_nonmono" and len(set(text)) < 3:
                        continue
                    st = stats[e]
                    vals = [phi(u) for u in pasts]
                    r, cl = runs(vals), len(set(vals))
                    st["floors"] += 1
                    st["runs"] += r
                    st["classes"] += cl
                    by = {}
                    for y, v in zip(ys, vals):
                        by.setdefault(v, []).append(y)
                    st["rowint"] += sum(all_row_intervals(v) for v in by.values())
                    starts_of = [v for i, v in enumerate(vals) if i == 0 or vals[i - 1] != v]
                    st["maxrpc"] = max(st["maxrpc"], max(starts_of.count(x) for x in set(vals)))
                    if r != cl:
                        st["noncontig"] += 1
                        if st["wit"] is None:
                            st["wit"] = (text, lo, hi, k, pasts)
                    if m is not None and r > len({u[:m] for u in pasts}):
                        st["h3fail"] += 1
    print(f"cases {cases} floors {h1_floors}")
    print(f"H1 floors whose row order is not lex order of pasts: {h1_fail}")
    print("eval            bounded_m floors noncontig_floors floor_runs classes max_runs_per_class "
          "all_row_intervals H3_fail")
    for e, (phi, m) in EVALS.items():
        st = stats[e]
        print(f"{e:15s} {str(m):9s} {st['floors']:6d} {st['noncontig']:6d} {st['runs']:8d} "
              f"{st['classes']:8d} {st['maxrpc']:4d} {st['rowint']:8d} {st['h3fail']}")
    for e in EVALS:
        w = stats[e]["wit"]
        if w:
            t, lo, hi, k, p = w
            print(f"first non-contiguous {e}: w={t} B=[{lo},{hi}) floor {k} pasts {p[:12]}")

    # H2: separator construction realises any past set
    h2_sets = h2_fail = 0
    for alph, k in [("ab", 1), ("ab", 2), ("ab", 3), ("abc", 2)]:
        words = ["".join(t) for t in itertools.product(alph, repeat=k)]
        for size in range(1, len(words) + 1):
            for S in itertools.combinations(words, size):
                h2_sets += 1
                text = "".join("#" + "a" + v for v in S)  # filler 'a' before each word
                starts = sorted(range(len(text)), key=lambda i: (text[i:] + text[:i], i))
                blk = [r for r, s in enumerate(starts) if text[s] == "#"]
                fl = floors(text, blk[0], blk[-1] + 1)
                if set(fl.get(k, {}).values()) != set(S):
                    h2_fail += 1
    print(f"H2 separator construction: {h2_sets} past sets, {h2_fail} not realised exactly")

    # H4 witness on the separator construction
    S = ["a", "b", "c"]
    text = "".join("#" + v for v in S)
    starts = sorted(range(len(text)), key=lambda i: (text[i:] + text[:i], i))
    blk = [r for r, s in enumerate(starts) if text[s] == "#"]
    fl = floors(text, blk[0], blk[-1] + 1)[1]
    vals = [EVALS["first_nonmono"][0](fl[y]) for y in sorted(fl)]
    print(f"H4 witness w={text} B=F_# floor 1 pasts {[fl[y] for y in sorted(fl)]} tag {vals} "
          f"runs {runs(vals)} classes {len(set(vals))}")

    # H6: RLE1 head tag on pasts a^m b a^(k-m-1)
    print("H6 k: floor_runs classes (rle_head) | (rle_tag) | (a_star)")
    out = []
    for k in list(range(2, 13)) + [20, 30, 40]:
        S = ["a" * m + "b" + "a" * (k - m - 1) for m in range(k)] + ["a" * k]
        text = "".join("#" + v for v in S)
        starts = sorted(range(len(text)), key=lambda i: (text[i:] + text[:i], i))
        blk = [r for r, s in enumerate(starts) if text[s] == "#"]
        fl = floors(text, blk[0], blk[-1] + 1)[k]
        pasts = [fl[y] for y in sorted(fl)]
        row = []
        for e in ["rle_head", "rle_tag", "a_star"]:
            vals = [EVALS[e][0](u) for u in pasts]
            row.append(f"{runs(vals)} {len(set(vals))}")
        out.append(f"  k={k}: " + " | ".join(row))
    print("\n".join(out))


if __name__ == "__main__":
    main()
