"""Executable realisations of the constructions of cow ch. 10 (Foata, Rearrangements).

Every function cites the printed page of the 1983 printing (cow-ch10-scan).
Words are tuples of integers. Two-row matrices are pairs (top, bottom) of equal-length tuples,
top row first, as written in the source (p. 189).
"""
from collections import Counter
from itertools import permutations


# ---------- statistics (pp. 185-186, 200, 212) ----------

def nu(w, a, b):
    """nu_{a,b}(w): positions i with sorted(w)[i] = a and w[i] = b (p. 185)."""
    s = sorted(w)
    return sum(1 for x, y in zip(s, w) if x == a and y == b)


def xi(w, a, b):
    """xi_{a,b}(w): factors w[i]w[i+1] equal to b a (p. 185)."""
    return sum(1 for i in range(len(w) - 1) if w[i] == b and w[i + 1] == a)


def E(w):
    s = sorted(w)
    return sum(1 for x, y in zip(s, w) if x < y)


def D(w):
    return sum(1 for i in range(len(w) - 1) if w[i] > w[i + 1])


def INV(w):
    return sum(1 for i in range(len(w)) for j in range(i + 1, len(w)) if w[i] > w[j])


def DOWN(w):
    return {i + 1 for i in range(len(w) - 1) if w[i] > w[i + 1]}


def MAJ(w):
    return sum(DOWN(w))


def inverse_perm(w):
    inv = [0] * len(w)
    for i, a in enumerate(w, 1):
        inv[a - 1] = i
    return tuple(inv)


def IDOWN(w):
    return DOWN(inverse_perm(w))


def IMAJ(w):
    return sum(IDOWN(w))


# ---------- increasing factorisation (p. 186, Lemma 10.2.1) ----------

def dominated(w):
    """Initially dominated: first letter strictly greater than all others (p. 186)."""
    return len(w) >= 1 and all(w[0] > x for x in w[1:])


def increasing_factorisation(w):
    """Cut before each outstanding letter: a_i >= a_j for all j < i (proof of Lemma 10.2.1)."""
    if not w:
        return []
    out, cur, mx = [], [w[0]], w[0]
    for x in w[1:]:
        if x >= mx:
            out.append(tuple(cur))
            cur, mx = [x], x
        else:
            cur.append(x)
    out.append(tuple(cur))
    return out


def all_increasing_factorisations(w):
    """Brute force: every factorisation into dominated words with weakly increasing first letters."""
    m = len(w)
    res = []
    for mask in range(1 << max(m - 1, 0)):
        parts, start = [], 0
        for i in range(1, m):
            if mask >> (i - 1) & 1:
                parts.append(w[start:i])
                start = i
        parts.append(w[start:])
        if all(dominated(p) for p in parts) and all(parts[i][0] <= parts[i + 1][0] for i in range(len(parts) - 1)):
            res.append(parts)
    return res


# ---------- first fundamental transformation, permutation case (pp. 186-188) ----------

def fft_perm(w):
    """w = a_1..a_n standard word of a permutation (w(i) = a_i). Returns w-hat (p. 187)."""
    n = len(w)
    seen, orbits = set(), []
    for i in range(1, n + 1):
        if i not in seen:
            orb, j = [], i
            while j not in seen:
                seen.add(j)
                orb.append(j)
                j = w[j - 1]
            orbits.append(orb)
    orbits.sort(key=max)
    out = []
    for B in orbits:
        M, m = max(B), len(B)
        # q(tau) = tau^m(M) tau^{m-1}(M) ... tau(M)
        word, x = [], M
        powers = [M]
        for _ in range(m - 1):
            x = w[x - 1]
            powers.append(x)  # powers[k] = tau^k(M)
        word = [M] + [powers[k] for k in range(m - 1, 0, -1)]
        out.extend(word)
    return tuple(out)


def fft_perm_inverse(v):
    """Increasing factorisation of v, each factor x_1..x_m read as the cycle tau(x_{k+1}) = x_k, tau(x_1) = x_m (p. 188)."""
    n = len(v)
    img = [0] * n
    for f in increasing_factorisation(v):
        m = len(f)
        for k in range(m):
            src = f[(k + 1) % m]
            img[src - 1] = f[k]
    return tuple(img)


# ---------- flow monoid (pp. 189-193) ----------

def flow_nf(top, bottom):
    """Normal form of Theorem 10.3.2: stable sort of the columns by top letter."""
    cols = sorted(zip(top, bottom), key=lambda c: c[0])
    return tuple(c[0] for c in cols), tuple(c[1] for c in cols)


def flow_mul(f, g):
    return flow_nf(f[0] + g[0], f[1] + g[1])


def W_sub(top, bottom, a):
    """W^a: subword of the bottom row under the columns with top a (p. 190)."""
    return tuple(b for t, b in zip(top, bottom) if t == a)


# ---------- circuit monoid (pp. 193-197) ----------

def Gamma(v):
    """Gamma(v) = [vbar over v] (10.4.3)."""
    return (tuple(sorted(v)), tuple(v))


def Pi(c):
    """Pi(c): bottom row of the normal form (10.4.2), equivalently concatenation of W^{a_i} (10.4.6)."""
    return flow_nf(*c)[1]


def delta(w):
    return tuple(w[1:]) + (w[0],)


def gamma_circ(w):
    """gamma(w) = [delta w over w] for w dominated (10.4.8)."""
    return (delta(w), tuple(w))


def Delta(w):
    """Delta(w): product of gamma(w_i) over the increasing factorisation (10.5.1)."""
    top, bot = (), ()
    for f in increasing_factorisation(w):
        t, b = gamma_circ(f)
        top += t
        bot += b
    return flow_nf(top, bot)


def dominated_circuit_factorisation(c):
    """Peel dominated circuits from the right, as in the proof of Theorem 10.4.1 / Lemma 10.4.2.

    Walk from the maximum letter M: take the rightmost remaining column with top cur, record its
    bottom, continue from that bottom until the bottom is M. The recorded bottoms, reversed, are
    the dominated word of the last factor."""
    top, bot = flow_nf(*c)
    cols = {}
    for t, b in zip(top, bot):
        cols.setdefault(t, []).append(b)
    factors = []
    while any(cols.values()):
        M = max(t for t, l in cols.items() if l)
        seq, cur = [], M
        while True:
            b = cols[cur].pop()
            seq.append(b)
            cur = b
            if b == M:
                break
        # seq = x_k, x_{k-1}, ..., x_1 = M
        factors.append(tuple(reversed(seq)))
    factors.reverse()
    return factors


def fft_word(w):
    """w-hat = Delta^{-1}(Gamma(w)) (10.5.4)."""
    out = ()
    for f in dominated_circuit_factorisation(Gamma(w)):
        out += f
    return out


def fft_word_inverse(v):
    """w = Gamma^{-1}(Delta(v)) = Pi(Delta(v)) (Example 10.5.3, p. 200)."""
    return Pi(Delta(v))


def eta(c, a, b):
    """eta_{a,b}(c): vertical occurrences of (a over b), i.e. top a'_i = a and bottom a_i = b (p. 198)."""
    return sum(1 for t, x in zip(*c) if t == a and x == b)


def intercalation(w, wp):
    """w tau w' = Pi(Gamma(w) Gamma(w')) (Problem 10.4.1)."""
    return Pi(flow_mul(Gamma(w), Gamma(wp)))


def intercalation_formula(w, wp):
    letters = sorted(set(w) | set(wp))
    sw, swp = sorted(w), sorted(wp)
    out, i, j = [], 0, 0
    cw, cwp = Counter(w), Counter(wp)
    for a in letters:
        out += list(w[i:i + cw[a]]) + list(wp[j:j + cwp[a]])
        i += cw[a]
        j += cwp[a]
    return tuple(out)


# ---------- second fundamental transformation (pp. 200-203, 212) ----------

def gamma_a(w, a):
    """a-factorisation and gamma_a (p. 201)."""
    if not w:
        return w
    low = w[-1] <= a  # last letter <= a: b_i <= a, v_i letters > a
    blocks, cur = [], []
    for x in w:
        cur.append(x)
        if (x <= a) == low:
            blocks.append(cur)
            cur = []
    assert not cur
    out = []
    for blk in blocks:  # blk = v_i b_i -> b_i v_i
        out += [blk[-1]] + blk[:-1]
    return tuple(out)


def Phi(w):
    """(10.6.3)-(10.6.4)."""
    if len(w) <= 1:
        return tuple(w)
    v, a = w[:-1], w[-1]
    return gamma_a(Phi(v), a) + (a,)


def Phi_algorithm(w, trace=None):
    """Algorithm 10.6.1, implemented literally on the compartments."""
    wp = [w[0]]
    if trace is not None:
        trace.append(tuple(wp))
    for i in range(1, len(w)):
        a = w[i]
        low = wp[-1] <= a
        comps, cur = [], []
        for x in wp:
            cur.append(x)
            if (x <= a) == low:
                comps.append(cur)
                cur = []
        if cur:
            comps.append(cur)
        vp = []
        for cpt in comps:
            vp += [cpt[-1]] + cpt[:-1]
        wp = vp + [a]
        if trace is not None:
            trace.append(tuple(wp))
    return tuple(wp)


def Phi_inverse_algorithm(w):
    """Problem 10.6.1, implemented literally."""
    vp = list(w)
    bs = []
    while True:
        b = vp[-1]
        bs.append(b)
        if len(vp) == 1:
            break
        v = vp[:-1]
        high = v[0] > b  # first letter of v greater than b: split before each letter > b
        comps, cur = [], []
        for x in v:
            if cur and ((x > b) == high):
                comps.append(cur)
                cur = []
            cur.append(x)
        comps.append(cur)
        vp = []
        for cpt in comps:
            vp += cpt[1:] + [cpt[0]]
    return tuple(reversed(bs))


# ---------- Sparre-Andersen (pp. 203-207) ----------

def partial_sums(w):
    s, out = 0, [0]
    for x in w:
        s += x
        out.append(s)
    return out


def Pi_mk(w, k):
    """(10.7.2): i <= k-1 with sigma_i >= sigma_k, plus i >= k+1 with sigma_i > sigma_k."""
    s = partial_sums(w)
    m = len(w)
    return sum(1 for i in range(k) if s[i] >= s[k]) + sum(1 for i in range(k + 1, m + 1) if s[i] > s[k])


def first_max_index(w):
    s = partial_sums(w)
    M = max(s)
    return s.index(M)


def rho(w):
    """(10.7.4): rho(wa) = rho(w)a if sigma_{m+1}(wa) <= 0, else a rho(w)."""
    out = ()
    s = 0
    for a in w:
        s += a
        out = out + (a,) if s <= 0 else (a,) + out
    return out


def RS(w):
    """(10.7.6): w = rs with |r| = index of first maximum."""
    j = first_max_index(w)
    return w[:j], w[j:]


class RhoInv:
    def __init__(self):
        self.cache = {}

    def __call__(self, w):
        key = tuple(sorted(w))
        if key not in self.cache:
            d = {}
            for p in set(permutations(w)):
                d[rho(p)] = p
            self.cache[key] = d
        return self.cache[key][tuple(w)]


rho_inv = RhoInv()


def p_k(w, k):
    """Steps 1-4 of the construction of p_k (pp. 205-206)."""
    w1, w2 = w[:k], w[k:]
    r1, s1 = RS(rho(tuple(reversed(w1))))
    r2, s2 = RS(rho(w2))
    u1 = rho_inv(r2 + s1)
    u2 = rho_inv(r1 + s2)
    return tuple(reversed(u1)) + tuple(u2)
