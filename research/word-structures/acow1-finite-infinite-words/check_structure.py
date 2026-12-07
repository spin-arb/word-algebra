"""Example 1.6.17 (acow-ms pp. 34-35): the binary unavoidable n-sets, n <= 4, are the
n-sections of the printed simple families F_1..F_n; and Problem 1.5.5(1) (p. 38): up to
exchange of letters and reversal, the only irreducible unavoidable 4-set is
{aa, aba, abb, bbb}. Both checked exhaustively inside a word-length window."""
import itertools, sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
from unavoidable import *

A = "ab"
srt = lambda X: tuple(sorted(X, key=lambda w: (len(w), w)))
swap = lambda w: w.translate(str.maketrans("ab", "ba"))

# a simple set is ('w', u) for {u} or ('s', u) for u*
def in_F(w, S):
    kind, u = S
    if kind == "w":
        return w in factors_of(u)
    return w == "" or w in u * (len(w) // len(u) + 2)

def fam(spec):
    out = []
    for t in spec:
        out.append(("s", t[:-1]) if t.endswith("*") else ("w", t))
    return tuple(out)

F = {1: [fam([""])],
     2: [fam(["a", "b*"])],
     3: [fam(["aa", "bb", "ab*"]), fam(["aa", "b*", "bab"]), fam(["a*", "b*", "ab"])],
     4: [fam(["aa", "bbb", "babbab", "ab*"]), fam(["aa", "bbb", "babab", "abb*"]),
         fam(["aa", "b*", "babab", "bbabb"]), fam(["aaa", "b*", "bab", "baab"]),
         fam(["a*", "b*", "bab", "baa"]), fam(["a*", "b*", "bab", "aab"])]}
for n in (2, 3, 4):  # add the letter exchange
    F[n] = F[n] + [tuple((k, swap(u)) for k, u in f) for f in F[n]]
F[1] = F[1]

def is_section(X):
    return any(all(any(in_F(x, S) for x in X) for S in f) for i in F for f in F[i])

def run(n, L):
    t0 = time.time()
    W = words(A, L)
    only_unav, only_sec, both = [], [], 0
    for X in itertools.combinations(W, n):
        u = ac_unavoidable(set(X), A)
        s = is_section(X)
        if u and not s:
            only_unav.append(srt(X))
        elif s and not u:
            only_sec.append(srt(X))
        both += u and s
    k = lambda X: (sum(map(len, X)), X)
    print(f"n={n}, words of length <= {L}: unavoidable and a section {both}; "
          f"unavoidable but no section {len(only_unav)} {sorted(only_unav, key=k)[:6]}; "
          f"section but avoidable {len(only_sec)} {sorted(only_sec, key=k)[:6]} ({time.time()-t0:.0f}s)")

def irreducible_4(L):
    t0 = time.time()
    W = words(A, L, 1)
    found = set()
    for X in itertools.combinations(W, 4):
        X = set(X)
        if not minimal_unavoidable(X, A):
            continue
        ok = True
        for x in X:
            for y in factors_of(x):
                if y == x:
                    continue
                Y = (X - {x}) | {y}
                if minimal_unavoidable(Y, A):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            orb = [frozenset(X), frozenset(map(swap, X)), frozenset(w[::-1] for w in X),
                   frozenset(swap(w)[::-1] for w in X)]
            found.add(min(srt(o) for o in orb))
    print(f"Prob 1.5.5(1): irreducible unavoidable 4-sets of nonempty binary words of length <= {L}, "
          f"up to exchange and reversal: {sorted(found)} ({time.time()-t0:.0f}s)")

if __name__ == "__main__":
    run(2, 8)
    run(3, 6)
    run(4, 5)
    irreducible_4(6)
