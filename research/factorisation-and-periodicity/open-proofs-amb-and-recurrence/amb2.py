"""Q1 check: for every two-element set {x, y} with xy != yx, every word of
x{x,y}^omega begins with z c and every word of y{x,y}^omega begins with z d,
where z = xy ^ yx and c != d.  This implies Amb_X = Pref(z) (proof in the record).
Independent of the acow6 investigation's codes.py: it enumerates, for each
starting word, the set of length-(|z|+1) prefixes of all concatenations."""
import itertools, sys, math

def lcp(u, v):
    i = 0
    while i < len(u) and i < len(v) and u[i] == v[i]:
        i += 1
    return u[:i]

def prefixes(start, X, L):
    """all length-L prefixes of start X^omega (exact: frontier search)."""
    out, stack = set(), [start]
    while stack:
        w = stack.pop()
        if len(w) >= L:
            out.add(w[:L]); continue
        for x in X:
            stack.append(w + x)
    return out

def amb_bruteforce(x, y, Lmax):
    """Pref(xX^w) & Pref(yX^w) by explicit enumeration at every length <= Lmax."""
    X = (x, y)
    res = set()
    for L in range(Lmax + 1):
        res |= prefixes(x, X, L) & prefixes(y, X, L)
    return res

def words(alpha, n):
    for t in itertools.product(alpha, repeat=n):
        yield "".join(t)

def run(alpha, total):
    pairs = fails = noncodes = 0
    maxratio = (-10**9, None)
    for tx in range(1, total):
        for ty in range(tx, total - tx + 1):
            for x in words(alpha, tx):
                for y in words(alpha, ty):
                    if tx == ty and y <= x:
                        continue
                    if x + y == y + x:
                        noncodes += 1; continue
                    pairs += 1
                    z = lcp(x + y, y + x)
                    L = len(z) + 1
                    px, py = prefixes(x, (x, y), L), prefixes(y, (x, y), L)
                    ok = (len(px) == 1 and len(py) == 1 and px != py
                          and next(iter(px))[:-1] == z == next(iter(py))[:-1])
                    if total <= 12 or (tx + ty) % 3 == 0:
                        # full enumeration of Amb up to |xy|+2 on a subsample
                        ok = ok and amb_bruteforce(x, y, len(x + y) + 2) == {z[:i] for i in range(len(z) + 1)}
                    if not ok:
                        fails += 1; print("FAIL", x, y, z)
                    r = len(z) - (len(x) + len(y) - math.gcd(len(x), len(y)))
                    if r > maxratio[0] or maxratio[1] is None:
                        maxratio = (r, (x, y, z))
    print(f"alphabet={alpha} |x|+|y|<={total}: pairs={pairs} (xy!=yx), commuting skipped={noncodes}, failures={fails}; max |z| - (|x|+|y|-gcd(|x|,|y|)) = {maxratio[0]} at {maxratio[1]}")

if __name__ == "__main__":
    run("ab", int(sys.argv[1])); run("abc", int(sys.argv[2]))
