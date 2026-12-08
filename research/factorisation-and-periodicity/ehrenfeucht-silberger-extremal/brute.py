"""Independent brute force for H0: tau and pi by definition, every word.
usage: python3 -I brute.py k maxlen  -> prints E_k(tau) table restricted to length <= maxlen
(same normal form as es.c: first-occurrence normal form) and counts."""
import sys
from itertools import product

def bordered(u):
    return any(u[:j] == u[-j:] for j in range(1, len(u)))

def tau(w):
    n = len(w)
    best = 0
    for i in range(n):
        for j in range(i + 1, n + 1):
            if j - i > best and not bordered(w[i:j]):
                best = j - i
    return best

def period(w):
    n = len(w)
    for p in range(1, n + 1):
        if all(w[i] == w[i + p] for i in range(n - p)):
            return p

def normal(w):
    seen = {}
    for c in w:
        if c not in seen:
            if c != len(seen):
                return False
            seen[c] = 1
    return True

def main():
    k, L = int(sys.argv[1]), int(sys.argv[2])
    best, cnt, wit = {}, {}, {}
    for n in range(1, L + 1):
        for w in product(range(k), repeat=n):
            if not normal(w):
                continue
            t, p = tau(w), period(w)
            assert t <= p
            if p > t:
                if n > best.get(t, 0):
                    best[t], cnt[t], wit[t] = n, 0, ''.join('abc'[c] for c in w)
                if n == best[t]:
                    cnt[t] += 1
    print(f"# brute k={k} maxlen={L}")
    print("tau\tE\tcount_nf\twitness")
    for t in sorted(best):
        print(f"{t}\t{best[t]}\t{cnt[t]}\t{wit[t]}")

main()
