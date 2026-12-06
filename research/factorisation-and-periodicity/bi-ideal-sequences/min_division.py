#!/usr/bin/env python3
"""Shortest n-sequences (canonical factorisations of sesquipowers of order n) that are n-divisions.

Exact search by iterative deepening on the product length L: an n-sequence is built backwards
(w_n, then w_{n-1} = w_n x, ..., w_i = (w_{i+1}..w_n) x_i), pruning each step by the adjacent
condition w_{i+1} w_i < w_i w_{i+1}, which is necessary (Prop. 4.2.5) and, with all n-1 of them,
sufficient. Also lists every minimal witness. Run: python3 min_division.py ALPHABET NMAX LMAX
"""
import itertools
import sys
import time

def words(alpha, n):
    return ("".join(t) for t in itertools.product(alpha, repeat=n))

def search(alpha, n, L, inverse=False):
    """All n-sequences with product length exactly L that are n-divisions (inverse: inverse n-divisions)."""
    out = []
    def ok(a, b):  # a = w_i, b = w_{i+1}
        return (b + a < a + b) if not inverse else (b + a > a + b)
    def rec(ws, used):
        if len(ws) == n:
            if used == L:
                out.append(tuple(ws))
            return
        tail = "".join(ws)
        remaining_terms = n - len(ws)
        # the new first term has length >= |tail|; later terms each at least as long as everything after them
        for xl in range(0, L - used - len(tail) + 1):
            w = tail + "" if xl == 0 else None
            for x in words(alpha, xl):
                w = tail + x
                new_used = used + len(w)
                # lower bound on the rest: each further term at least doubles the running product
                rest = 0
                run = new_used
                for _ in range(remaining_terms - 1):
                    rest += run
                    run += run
                if new_used + rest > L:
                    break
                if ok(w, ws[0]):
                    rec([w] + ws, new_used)
    for m in range(1, L + 1):
        if m * 2 ** (n - 1) > L:
            break
        for w in words(alpha, m):
            rec([w], m)
    return out

if __name__ == "__main__":
    alpha, nmax, lmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    for n in range(2, nmax + 1):
        t0 = time.time()
        for L in range(2 ** (n - 1), lmax + 1):
            sols = search(alpha, n, L)
            if sols:
                inv = search(alpha, n, L, inverse=True)
                print(f"alphabet {alpha} n={n}: minimal product length {L}, {len(sols)} witnesses, e.g. {sorted(sols)[:4]}; "
                      f"inverse n-divisions at this length {len(inv)}  [{time.time()-t0:.1f}s]", flush=True)
                break
        else:
            print(f"alphabet {alpha} n={n}: none with product length <= {lmax}  [{time.time()-t0:.1f}s]", flush=True)
