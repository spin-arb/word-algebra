"""H4: Assous-Pouzet family; H5 supplement: the equality family of maximum Duval
extensions with 3i = |u|. tau via failure functions of every suffix (O(n^2)),
pi via the failure function of the whole word.  usage: python3 -I families.py"""

def failure(s):
    f = [-1] + [0] * len(s)
    k = -1
    for i, c in enumerate(s):
        while k >= 0 and s[k] != c:
            k = f[k]
        k += 1
        f[i + 1] = k
    return f

def tau(w):
    best = 0
    for i in range(len(w)):
        f = failure(w[i:])
        for j in range(1, len(f)):
            if f[j] == 0 and j > best:
                best = j
    return best

def period(w):
    return len(w) - failure(w)[len(w)]

def ap(n):  # Assous-Pouzet word, hn-es-2009 p. 2
    a, b = 'a', 'b'
    return a*n + b + a*(n+1) + b + a*n + b + a*(n+2) + b + a*n + b + a*(n+1) + b + a*n

def last_run(u):
    i = 0
    while i < len(u) and u[-1 - i] == u[-1]:
        i += 1
    return i

def eq_family(j):  # u, v with |u| = 3j, last run b^j (letters as found by duval.c)
    n = j - 2
    u = 'a' + 'b'*(n+1) + 'a' + 'b'*n + 'a' + 'b'*(n+2)
    v = 'a' + 'b'*n + 'a' + 'b'*(n+1) + 'a' + 'b'*n
    return u, v

def W(x, y, z):  # seven-block family; ap(n) == W(n, n+1, n+2)
    return 'a'*x + 'b' + 'a'*y + 'b' + 'a'*x + 'b' + 'a'*z + 'b' + 'a'*x + 'b' + 'a'*y + 'b' + 'a'*x

def main():
    bad = 0
    print("# H4 Assous-Pouzet: n, |w|, tau, pi, expected (7n+10, 3n+6, 4n+7)")
    for n in range(0, 31):
        w = ap(n)
        t, p = tau(w), period(w)
        ok = (len(w), t, p) == (7*n + 10, 3*n + 6, 4*n + 7)
        bad += not ok
        print(n, len(w), t, p, "ok" if ok else "FAIL")
    print("# equality family: j, |u|, |v|, u unbordered, tau(uv), pi(uv), last run i, occurrences of b^i, AP-suffix")
    for j in range(2, 41):
        u, v = eq_family(j)
        w = u + v
        m = len(u)
        i = last_run(u)
        occ = sum(1 for s in range(len(w) - i + 1) if w[s:s+i] == 'b'*i)
        unb = failure(u)[m] == 0
        t, p = tau(w), period(w)
        apw = ap(j - 2).translate(str.maketrans('ab', 'ba'))
        suffix = apw.endswith(w) and len(apw) - len(w) == j - 2
        ok = unb and m == 3*j and len(v) == m - 2 and t == m and p > m and i == j and occ == 1 and suffix
        bad += not ok
        print(j, m, len(v), unb, t, p, i, occ, suffix, "ok" if ok else "FAIL")
    print("# seven-block subfamilies W(n,n+1,n+2), W(n,n+1,n+3), W(n,n+2,n+3): n, |w|, tau, pi, expected")
    for n in range(0, 41):
        for (dy, dz, L, T, P) in ((1, 2, 10, 6, 7), (1, 3, 11, 7, 8), (2, 3, 13, 8, 9)):
            w = W(n, n + dy, n + dz)
            t, p = tau(w), period(w)
            ok = (len(w), t, p) == (7*n + L, 3*n + T, 4*n + P)
            bad += not ok
            print(n, (dy, dz), len(w), t, p, "ok" if ok else "FAIL")
    print("# failures:", bad)

if __name__ == '__main__':
    main()
