"""R3: sharpness of acow Prop. 1.3.14 on Sturmian words versus bispecial lengths
(frozen in LOG.md).

S(n): some factor of length 2n - 1 has all of its n factors of length n
conservative (= not right special). B: lengths of bispecial factors.
Conjecture tested: S(n) iff n - 1 in B.
Windows are compared through a 64-bit polynomial hash; every count used is
checked against the Sturmian complexity k + 1, which a collision would break.
"""
import sys
import numpy as np

def standard(ds, L):
    """Characteristic word of the standard sequence s_{-1}=b, s_0=a,
    s_k = s_{k-1}^{d_k} s_{k-2} (d_k = ds[k], the last entry repeating),
    truncated to length L."""
    prev, cur, k = "b", "a", 0
    while len(cur) < L:
        d = ds[k] if k < len(ds) else ds[-1]  # the last partial quotient repeats
        prev, cur = cur, cur * d + prev
        k += 1
    return cur[:L]

B = np.uint64(1000003)

class Hasher:
    def __init__(self, w):
        n = len(w)
        h = [0] * (n + 1); M = (1 << 64) - 1; b = int(B)
        for i, c in enumerate(w.encode()):
            h[i + 1] = (h[i] * b + c) & M
        self.h = np.array(h, dtype=np.uint64)
        self.pw = [1]
        for _ in range(n + 1):
            self.pw.append((self.pw[-1] * b) & M)
        self.n = n

    def windows(self, k):
        with np.errstate(over="ignore"):
            return self.h[k:] - self.h[:self.n + 1 - k] * np.uint64(self.pw[k])

def analyse(w, nmax):
    H = Hasher(w)
    S, Bset, bad = set(), set(), []
    for n in range(1, nmax + 1):
        hn, hn1 = H.windows(n), H.windows(n + 1)
        # saturation: complexity k + 1 at k = n - 1, n, n + 1, 2n - 1
        for k, arr in ((n, hn), (n + 1, hn1), (2 * n - 1, H.windows(2 * n - 1))):
            if len(np.unique(arr)) != k + 1:
                bad.append((n, k, len(np.unique(arr))))
        # right special of length n: a length-n hash with two distinct successors
        pre = hn[:len(hn1)]
        pairs = np.unique(np.stack([pre, hn1]), axis=1)
        vals, cnt = np.unique(pairs[0], return_counts=True)
        rs = set(vals[cnt > 1].tolist())
        # left special of length n: two distinct predecessors
        suf = hn[1:len(hn1) + 1]
        pairs = np.unique(np.stack([suf, hn1]), axis=1)
        vals, cnt = np.unique(pairs[0], return_counts=True)
        ls = set(vals[cnt > 1].tolist())
        if rs & ls:
            Bset.add(n)
        # S(n): n consecutive window starts whose length-n factor is not right special
        isrs = np.isin(hn, np.array(sorted(rs), dtype=np.uint64))
        run = best = 0
        for v in isrs[: len(hn) - 0]:
            run = 0 if v else run + 1
            if run > best: best = run
            if best >= n: break
        if best >= n:
            S.add(n)
    Bset.add(0)  # the empty word is bispecial in any Sturmian word
    return S, Bset, bad

CASES = [
    ("fibonacci [1,1,1,...]", [1], 200, 30000),
    ("[2,1,1,...]", [2, 1], 120, 30000),
    ("[1,2,1,2,...]", [1, 2] * 12, 120, 30000),
    ("[3,3,3,...]", [3], 120, 30000),
    ("[1,1,2,3,1,4,1,1,...] (tail 1)", [1, 1, 2, 3, 1, 4, 1], 120, 30000),
]

def main():
    fails = 0
    for name, ds, nmax, L in CASES:
        w = standard(ds, L)
        S, Bs, bad = analyse(w, nmax)
        pred = {b + 1 for b in Bs if b + 1 <= nmax}
        ok = (S == pred) and not bad
        fails += not ok
        print(f"{name}: |w|={len(w)} n<={nmax}  S={sorted(S)}")
        print(f"   bispecial lengths={sorted(b for b in Bs if b < nmax)}  saturation problems={bad[:3]}  {'OK' if ok else 'FAIL'}")
        if not ok:
            print("   S - pred:", sorted(S - pred), " pred - S:", sorted(pred - S))
    print("failures", fails)
    return fails

if __name__ == "__main__":
    sys.exit(1 if main() else 0)
