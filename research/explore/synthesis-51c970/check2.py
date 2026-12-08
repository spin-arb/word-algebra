"""H6 of LOG.md section 2: equal-past classes of exterior rows are intervals of all rows."""

import itertools
import random

from check import bwt_column, lf_map, direct, wavefront


def main():
    cases = fails = sub = trie = 0
    witness = None
    jobs = [("ab", n) for n in range(1, 12)] + [("abc", n) for n in range(1, 8)] + \
           [("abcd", n) for n in range(1, 6)]
    texts = ["".join(t) for a, n in jobs for t in itertools.product(a, repeat=n)]
    rng = random.Random(1)
    rand = []
    for _ in range(2000):
        t = "".join(rng.choice('ab"0{}:,xyz') for _ in range(rng.randint(10, 300)))
        lo = rng.randrange(len(t))
        rand.append((t, [(lo, rng.randint(lo + 1, len(t)))]))
    for text, ivs in [(t, None) for t in texts] + rand:
        col = bwt_column(text)
        lf = lf_map(col)
        n = len(col)
        for lo, hi in ivs or [(a, b) for a in range(n) for b in range(a + 1, n + 1)]:
            cases += 1
            _, past, _ = direct(col, lf, lo, hi)
            cls = {}
            for y, u in past.items():
                cls.setdefault(u, []).append(y)
            trie += len(cls)
            sub += sum(1 for nd in wavefront(col, lf, lo, hi)[1] if nd[0] >= 1)
            for ys in cls.values():
                if max(ys) - min(ys) + 1 != len(ys):
                    fails += 1
                    witness = witness or (text, lo, hi, sorted(ys))
    print(f"cases {cases} nonconvex_past_classes {fails} trie_nodes {trie} sub_pieces {sub}")
    if witness:
        print("witness", witness)


if __name__ == "__main__":
    main()
