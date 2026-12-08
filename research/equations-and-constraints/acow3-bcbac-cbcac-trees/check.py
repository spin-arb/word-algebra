"""check.py FORMULA WORD...: independent direct check (R3), written here without reference to ftree*.c.
A word w encounters F1.F2 iff some non-erasing assignment h of the variables makes h(F1) and h(F2)
both factors of w. Enumerates every occurrence of the longer fragment by trying all variable
lengths at every start, then tests the other fragment's image against the set of factors.
Prints 'avoids' or 'encounters' per word."""
import sys

def occurrences(frag, w):
    """all assignments (dict var -> string) with frag's image a factor of w."""
    n = len(w)
    def rec(i, pos, h):
        if i == len(frag):
            yield dict(h); return
        v = frag[i]
        if v in h:
            s = h[v]
            if w.startswith(s, pos): yield from rec(i + 1, pos + len(s), h)
            return
        for e in range(pos + 1, n + 1):
            h[v] = w[pos:e]
            yield from rec(i + 1, e, h)
            del h[v]
    for start in range(n):
        yield from rec(0, start, {})

def encounters(formula, w):
    frags = formula.split(".")
    big = max(frags, key=lambda f: len(set(f)))
    others = [f for f in frags if f is not big]
    assert all(set(f) <= set(big) for f in others)
    for h in occurrences(big, w):
        if all("".join(h[v] for v in f) in w for f in others):
            return True
    return False

if __name__ == "__main__":
    F = sys.argv[1]
    for w in sys.argv[2:]:
        print(F, w, "encounters" if encounters(F, w) else "avoids")
