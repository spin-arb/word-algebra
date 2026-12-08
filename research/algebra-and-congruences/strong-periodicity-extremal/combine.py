#!/usr/bin/env python3
"""Combine the completed order-6 parts of spmax (LOG.md addendum 3).

Part (a, b) fixes t[0][0] = a, t[0][1] = b. Relabelling by a permutation of {2, 3, 4, 5} that
fixes 0 and 1 maps part (a, b) bijectively onto part (pi a, pi b) and preserves sp, so a part
that was not run is read from a completed part in its orbit. Completed parts in one orbit must
agree exactly. Run: python3 -I combine.py runs/order6/part-*.txt
"""
import os
import re
import sys
from collections import Counter


def rep(a, b):
    mp, nxt = {}, 2
    for x in (a, b):
        if x >= 2 and x not in mp:
            mp[x] = nxt
            nxt += 1
    return (mp.get(a, a), mp.get(b, b))


def main(paths):
    done = {}
    for p in paths:
        s = open(p).read()
        m = re.search(r"^order 6 labelled (\d+) max_sp (\d+)", s, re.M)
        if not m:
            continue
        a, b = map(int, re.findall(r"part-(\d+)-(\d+)", os.path.basename(p))[0])
        h = Counter({int(k): int(v) for k, v in re.findall(r"(\d+):(\d+)", s.split("sp distribution:")[1].splitlines()[0])})
        done[(a, b)] = (int(m[1]), h)
    orbits = {}
    for k, v in done.items():
        orbits.setdefault(rep(*k), []).append(v)
    bad = [r for r, l in orbits.items() if any(v != l[0] for v in l)]
    tot, H, inferred = 0, Counter(), []
    for a in range(6):
        for b in range(6):
            if (a, b) in done:
                c, h = done[(a, b)]
            else:
                c, h = done[rep(a, b)]
                inferred.append((a, b))
            tot += c
            H += h
    print(f"completed parts {len(done)}; orbit disagreements {len(bad)}; inferred parts {len(inferred)}: {inferred}")
    print(f"labelled total {tot} (A023814(6) = 17061118: {'match' if tot == 17061118 else 'MISMATCH'})")
    print("sp distribution:", " ".join(f"{k}:{H[k]}" for k in sorted(H)))
    print(f"maximum sp {max(H)}, attained by {H[max(H)]} labelled tables")


if __name__ == "__main__":
    main(sys.argv[1:])
