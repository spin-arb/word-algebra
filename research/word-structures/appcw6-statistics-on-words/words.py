"""Word-level notions of appcw ch. 6 sec. 6.2 (definitions only)."""
def periods(w):
    l = len(w)
    return [p for p in range(1, l) if all(w[i] == w[i + p] for i in range(l - p))]

def principal(w):
    P = periods(w)
    if not P:
        return []
    p0 = P[0]
    return [p for p in P if p % p0 != 0 or p == p0]

def occ(text, w):
    """1-based start positions of occurrences of w in text."""
    l = len(w)
    return [i + 1 for i in range(len(text) - l + 1) if text[i:i + l] == w]

def clumps(text, w):
    """Maximal chains of overlapping occurrences: list of lists of start positions."""
    o, l, out = occ(text, w), len(w), []
    for i in o:
        if out and i - out[-1][-1] < l:
            out[-1].append(i)
        else:
            out.append([i])
    return out

def renewals(text, w):
    l, out = len(w), []
    for i in occ(text, w):
        if not out or i - out[-1] >= l:
            out.append(i)
    return out
