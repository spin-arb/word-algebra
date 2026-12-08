#!/usr/bin/env python3
"""Combine the 36 order-6 parts of spmax and classify the maximising tables up to isomorphism.

Run: python3 -I classify.py PATH_TO_stack.py PART_FILE...
"""
import importlib.util
import itertools
import re
import sys
from collections import Counter


def canon(t):
    n = len(t)
    best = None
    for p in itertools.permutations(range(n)):
        inv = [0] * n
        for i, x in enumerate(p):
            inv[x] = i
        u = tuple(tuple(inv[t[p[i]][p[j]]] for j in range(n)) for i in range(n))
        if best is None or u < best:
            best = u
    return best


def transpose(t):
    return tuple(tuple(t[j][i] for j in range(len(t))) for i in range(len(t)))


def main(argv):
    spec = importlib.util.spec_from_file_location("stack", argv[1])
    st = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(st)
    total, best, nbest, cyc = 0, 0, 0, 0
    hist = Counter()
    tables = {}
    for f in argv[2:]:
        for line in open(f):
            m = re.match(r"order 6 labelled (\d+) max_sp (\d+) attained_by_labelled (\d+) cycles (\d+)", line)
            if m:
                total += int(m[1])
                cyc += int(m[4])
            elif line.startswith("sp distribution:"):
                for kv in line.split()[2:]:
                    k, v = kv.split(":")
                    hist[int(k)] += int(v)
            elif line.startswith("max-candidate"):
                v = int(re.search(r"sp=(\d+)", line)[1])
                tb = tuple(tuple(int(c) for c in row) for row in line.split("table=")[1].strip().split("/"))
                tables.setdefault(v, set()).add(tb)
    best = max(hist)
    print(f"parts {len(argv) - 2}; labelled total {total} (A023814(6) = 17061118: {'match' if total == 17061118 else 'MISMATCH'}); cycles {cyc}")
    print("sp distribution:", " ".join(f"{k}:{hist[k]}" for k in sorted(hist)))
    print(f"maximum sp {best}, attained by {hist[best]} labelled tables")
    classes = Counter()
    for tb in tables.get(best, ()):
        assert st.sp([list(r) for r in tb]) == best
        classes[canon(tb)] += 1
    print(f"dumped maximisers {len(tables.get(best, ()))}, re-checked by stack.sp; isomorphism classes among them {len(classes)}")
    ref = canon(tuple(tuple(r) for r in st.build((("G", 2), ("C", 1), ("G", 2), ("C", 1)))))
    for c, k in classes.items():
        tag = "stack Z2,a,Z2,a" if c == ref else ("anti-isomorphic to that stack" if canon(transpose(c)) == ref else "other")
        print(f"  class {'/'.join(''.join(map(str, r)) for r in c)}: {k} dumped labellings; {tag}")


if __name__ == "__main__":
    main(sys.argv)
