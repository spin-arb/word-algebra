"""R2: acow Problem 8.2.13 from the Duval-extension bound (frozen in LOG.md).

For each binary unbordered u of length n (up to exchanging letters), extend
u by depth-first search while every unbordered factor of the current word
has length <= n (it suffices to test factors ending at the new letter).
Record, at lengths 2n - 2 and 2n - 1, whether a survivor has least period
> n.
"""
import sys

def border_free(x):
    # unbordered iff its failure function at the end is 0
    f = [0] * len(x); k = 0
    for i in range(1, len(x)):
        while k and x[i] != x[k]: k = f[k - 1]
        if x[i] == x[k]: k += 1
        f[i] = k
    return f[-1] == 0

def period(x):
    f = [0] * len(x); k = 0
    for i in range(1, len(x)):
        while k and x[i] != x[k]: k = f[k - 1]
        if x[i] == x[k]: k += 1
        f[i] = k
    return len(x) - f[-1]

def ok_end(w, n):
    L = len(w)
    for s in range(0, L - n - 1 + 1):  # factors w[s:L] of length > n
        if border_free(w[s:L]):
            return False
    return True

def run(n):
    res = {2 * n - 2: [0, 0], 2 * n - 1: [0, 0]}  # [survivors, with period > n]
    for bits in range(1 << (n - 1)):
        u = "a" + "".join("ab"[(bits >> i) & 1] for i in range(n - 1))
        if not border_free(u):
            continue
        stack = [u]
        while stack:
            w = stack.pop()
            if len(w) in res:
                res[len(w)][0] += 1
                if period(w) > n: res[len(w)][1] += 1
            if len(w) == 2 * n - 1:
                continue
            for c in "ab":
                x = w + c
                if ok_end(x, n):
                    stack.append(x)
    return res

def main(N=11):
    bad = 0
    for n in range(2, N + 1):
        r = run(n)
        s1, p1 = r[2 * n - 1]; s2, p2 = r[2 * n - 2]
        expect2 = n >= 6
        flag = (p1 != 0) or ((p2 > 0) != expect2)
        bad += flag
        print(f"n={n:2d}  len 2n-1: {s1} survivors, {p1} with period > n   "
              f"len 2n-2: {s2} survivors, {p2} with period > n{'  FAIL' if flag else ''}")
    print("failures", bad)
    return bad

if __name__ == "__main__":
    sys.exit(1 if main(int(sys.argv[1]) if len(sys.argv) > 1 else 11) else 0)
