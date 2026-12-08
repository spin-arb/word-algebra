"""Helpers shared by classify.py and compare.py (copied verbatim from classify.py)."""
def match(p, s, i=0, j=0, h=None):
    """does s == h(p) for a non-erasing h (h extends the partial binding)"""
    h = {} if h is None else h
    if i == len(p):
        return j == len(s)
    v = p[i]
    if v in h:
        x = h[v]
        return s.startswith(x, j) and match(p, s, i + 1, j + len(x), h)
    rest = len(p) - i - 1
    for L in range(1, len(s) - j - rest + 1):
        h[v] = s[j:j + L]
        if match(p, s, i + 1, j + L, h):
            del h[v]; return True
        del h[v]
    return False

def divides(p, q):
    return any(match(p, q[a:b]) for a in range(len(q)) for b in range(a + len(p), len(q) + 1))

def has_square(q):
    return any(q[a:a + L] == q[a + L:a + 2 * L] for L in range(1, len(q) // 2 + 1) for a in range(len(q) - 2 * L + 1))

def normal(p):
    m = {}
    return ''.join(m.setdefault(c, 'abcdefgh'[len(m)]) for c in p)
