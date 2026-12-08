"""Part A: sp over every labelled semigroup of order <= 5 (tables from enum2.c);
sp2.sp against sp_naive on every table of order <= 3; per-order maxima."""
import sys
from multiprocessing import Pool
from collections import Counter
from sp2 import sp, sp_naive

def parse(line, n):
    return [[int(line[i * n + j]) for j in range(n)] for i in range(n)]

def work(args):
    line, n = args
    return sp(parse(line, n))

if __name__ == "__main__":
    for n in range(1, 6):
        lines = [l.strip() for l in open(f"/tmp/tables{n}.txt")]
        if n <= 3:
            mism = 0
            for l in lines:
                t = parse(l, n)
                a, b = sp(t), sp_naive(t, 10)
                if a != b:
                    mism += 1; print("MISMATCH", l, a, b)
            print(f"n={n}: sp vs naive on {len(lines)} tables, mismatches {mism}")
        with Pool(4) as p:
            vals = p.map(work, [(l, n) for l in lines], chunksize=500)
        c = Counter(vals)
        mx = max(vals)
        print(f"n={n}: tables {len(lines)}, max sp {mx}, labelled maximisers {c[mx]}, distribution {sorted(c.items())}")
        if n == 5:
            with open("runs/order5-maximisers.txt", "w") as f:
                for l, v in zip(lines, vals):
                    if v == mx:
                        f.write(l + "\n")
        sys.stdout.flush()
