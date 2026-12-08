"""Bijective Burrows-Wheeler transform (Gil-Scott) composed from trilogy parts.

Words are tuples of nonnegative integers with the natural order.
  lyndon_factorisation  : appcw sec. 1.2.5 (Algorithm LyndonFactorization, manuscript pp. 14-15)
  ebwt / omega order    : acow sec. 11.5, order (11.5.1) and Lemma 11.5.4 (manuscript pp. 332-333)
  T (Problem 1.8.3)     : appcw manuscript pp. 94-95
Run: python3 bbwt.py > bbwt.out
"""
import itertools, sys
from collections import Counter

def lyndon_factorisation(w):
    """Duval / Fredricksen-Maiorana; returns list of tuples l1 >= l2 >= ... (lex)."""
    n = len(w); i = 0; out = []
    while i < n:
        j = i + 1; k = i
        while j < n and w[k] <= w[j]:
            k = i if w[k] < w[j] else k + 1
            j += 1
        while i <= k:
            out.append(tuple(w[i:i + j - k])); i += j - k
    return out

def is_lyndon(u):
    return len(u) > 0 and all(u < u[i:] + u[:i] for i in range(1, len(u)))

def omega_key(c, n):
    # for words of total length <= n, comparing c^omega on 2n letters decides the omega order
    # (Fine-Wilf: two periodic infinite words with periods p, q agree everywhere if they agree on p+q-gcd letters)
    r = 2 * n // len(c) + 2
    return (c * r)[:2 * n]

def ebwt(factors):
    """Extended BWT of a multiset of primitive words: last letters of all conjugates sorted by omega order.
    Ties (equal conjugates of equal factors) are irrelevant to the output."""
    n = sum(len(f) for f in factors)
    rows = []
    for f in factors:
        for i in range(len(f)):
            c = f[i:] + f[:i]
            rows.append((omega_key(c, n), c[-1]))
    rows.sort()
    return tuple(r[1] for r in rows)

def bbwt(w):
    w = tuple(w)
    return ebwt(lyndon_factorisation(w))

def standard_permutation(L):
    """j -> position in L of the j-th letter of the stable sort of L (0-based); the LF/FL inverse pair."""
    return sorted(range(len(L)), key=lambda i: (L[i], i))

def min_conjugate(u):
    return min(u[i:] + u[:i] for i in range(len(u)))

def ibbwt(L):
    """Inverse: cycles of the standard permutation spell necklaces; take Lyndon representatives,
    sort nonincreasingly, concatenate (CFL uniqueness, appcw sec 1.2.5 / acow Thm 11.5.1)."""
    L = tuple(L); n = len(L); st = standard_permutation(L)
    seen = [False] * n; facs = []
    for s in range(n):
        if seen[s]:
            continue
        cyc = []; j = s
        while not seen[j]:
            seen[j] = True; cyc.append(L[st[j]]); j = st[j]
        facs.append(min_conjugate(tuple(cyc)))
    facs.sort(reverse=True)
    return tuple(x for f in facs for x in f)

def cycle_type(perm):
    n = len(perm); seen = [False] * n; t = []
    for s in range(n):
        if seen[s]:
            continue
        c = 0; j = s
        while not seen[j]:
            seen[j] = True; j = perm[j]; c += 1
        t.append(c)
    return tuple(sorted(t, reverse=True))

def T(w):
    """appcw Problem 1.8.3: last column of the sorted list of cyclic shifts (with multiplicity)."""
    w = tuple(w); n = len(w)
    rows = sorted(w[i:] + w[:i] for i in range(n))
    return tuple(r[-1] for r in rows)

def gessel_sigma(w):
    """acow sec. 11.5: Gessel normalisation sigma (1-based permutation as tuple), per (11.5.1)."""
    w = tuple(w); n = len(w)
    facs = lyndon_factorisation(w); pos = []; start = 0
    keys = {}
    for f in facs:
        for t in range(len(f)):
            c = f[t:] + f[:t]
            keys[start + t + 1] = omega_key(c, n)
        start += len(f)
    # a before b iff p(a) > p(b), or equal and a < b ; pi(a) = rank
    order = sorted(range(1, n + 1), key=lambda a: (tuple(-x for x in keys[a]), a))
    pi = [0] * (n + 1)
    for r, a in enumerate(order, 1):
        pi[a] = r
    word = pi[1:]
    # Lyndon factorisation of word pi for the reversed order of [n]
    rf = lyndon_factorisation(tuple(-x for x in word))
    sigma = [0] * (n + 1)
    for f in rf:
        cyc = [-x for x in f]
        for k in range(len(cyc)):
            sigma[cyc[k]] = cyc[(k + 1) % len(cyc)]
    return tuple(sigma[1:])

def words(q, n):
    return itertools.product(range(q), repeat=n)

def run_count(u):
    return sum(1 for i in range(len(u)) if i == 0 or u[i] != u[i - 1])
