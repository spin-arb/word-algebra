"""Shortest factor satisfying Theorem 4.4.5 (ii) in fixed words, versus the
factor produced by the proof's tower (tower.py).  Exhaustive over distinct
factors of a prefix, by increasing length."""
from tower import morphic, tower
from sesq import compositions, is_nseq, is_lyndon

def dv(s, n):
    for c in compositions(s, n):
        if all(c[t] > c[t+1] for t in range(n-1)) and is_nseq(c) and all(map(is_lyndon, c)):
            return c
    return None

L = 3000
fib = morphic({"a": "ab", "b": "a"}, "a", L)
tm = morphic({"a": "ab", "b": "ba"}, "a", L)
vtm = morphic({"a": "abc", "b": "ac", "c": "b"}, "a", L)
for name, x in (("fibonacci(a<b)", fib), ("fibonacci(b<a)", fib.translate(str.maketrans("ab", "ba"))),
                ("thue-morse(a<b)", tm), ("vtm-squarefree(a<b<c)", vtm)):
    for n in (2, 3, 4, 5):
        tw = "".join(tower(morphic({"a": "ab", "b": "a"}, "a", 1) if False else x * 1, n)[0])
        found = None
        for l in range(n, 80):
            for s in sorted({x[i:i+l] for i in range(len(x) - l)}):
                c = dv(s, n)
                if c:
                    found = c; break
            if found: break
        print(f"{name} n={n}: shortest (ii)-factor {found} len={len(''.join(found)) if found else '>79'}; tower len={len(tw)}")
