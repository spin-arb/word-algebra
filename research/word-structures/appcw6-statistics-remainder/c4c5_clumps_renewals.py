"""C4 mixed clumps (6.6.6, p. 301) and C5 competing renewals (pp. 302-303). See LOG.md."""
from fractions import Fraction as F
from itertools import product
from chains import CHAINS
from pat import P, occ, families, solve

def suffix(w, k):
    return w[len(w) - k:]

# ---------- definitions on a text ----------
def mixed_clump_starts_verbal(text, fam):
    """i (1-based) with an occurrence of some word at i and no earlier occurrence (start j < i) of any family word covering i."""
    occs = [(j, len(w)) for w in fam for j in occ(text, w)]
    out = []
    for i in sorted({j for j, _ in occs}):
        if not any(j < i and j + l - 1 >= i for j, l in occs):
            out.append(i)
    return out

def mixed_clump_starts_printed(text, fam):
    """Y^c_i as typeset: sum_r Y_i(w^r) prod_{j=i-l_r+1}^{i-1} (1 - sum_r' Y_j(w^r'))."""
    n = len(text)
    Y = {(j, w): 1 if text[j - 1:j - 1 + len(w)] == w and j + len(w) - 1 <= n else 0 for w in fam for j in range(1, n + 1)}
    out = []
    for i in range(1, n + 1):
        val = 0
        for w in fam:
            if Y[(i, w)]:
                prod = 1
                for j in range(max(1, i - len(w) + 1), i):  # j < 1 lies outside the text: no occurrence there
                    prod *= 1 - sum(Y[(j, x)] for x in fam)
                val += prod
        if val:
            out.append((i, val))
    return out

def competing_renewals(text, fam):
    """Greedy left to right by start: an occurrence counts if it starts after the end of the last counted one."""
    occs = sorted((j, w) for w in fam for j in occ(text, w))
    out, end = [], 0
    for j, w in occs:
        if j > end:
            out.append((j, w))
            end = j + len(w) - 1
    return out

# ---------- printed formulas ----------
def e_rs(ch, wr, ws):
    return sum(ch.prob(suffix(ws, len(ws) - len(wr) + p + 1)) / ch.prob(wr[-1]) for p in P(wr, ws))

def y_printed(ch, fam, delta=False):
    q = len(fam)
    # system sum_r y_r e_{r,s} = mu(w^s): matrix A[s][r] = e_{r,s}
    A = [[e_rs(ch, fam[r], fam[s]) + (1 if delta and r == s else 0) for r in range(q)] for s in range(q)]
    return solve(A, [ch.prob(w) for w in fam])

def Pr(ch, w, j):
    return ch.prob(w) / ch.prob(w[:len(w) - j])

def lambdaK(ch, fam, offdiag_one=True, shift_fix=False):
    q = len(fam)
    D = [[F(0)] * q for _ in range(q)]
    for r in range(q):
        for t in range(q):
            base = 1 if (offdiag_one or r == t) else 0
            D[r][t] = base + sum(Pr(ch, fam[t], (len(fam[t]) - len(fam[r]) + p) if shift_fix else p) for p in P(fam[r], fam[t]))
    K = [ch.mu1[w[0]] * Pr(ch, w, len(w) - 1) for w in fam]
    # Lambda K = (Delta^{-1})^T K, i.e. solve Delta^T x = K
    DT = [[D[t][r] for t in range(q)] for r in range(q)]
    return solve(DT, K)

# ---------- exact limits ----------
def window_rate(ch, fam, indicator):
    """Stationary per-position probability of a local event at the centre of a window of length 2L-1."""
    L = max(map(len, fam))
    tot = F(0)
    for t in product(ch.alpha, repeat=2 * L - 1):
        s = ''.join(t)
        if indicator(s, L):
            tot += ch.prob(s)
    return tot

def clump_rate_verbal(ch, fam):
    return window_rate(ch, fam, lambda s, L: L in mixed_clump_starts_verbal(s, fam))

def renewal_rates(ch, fam):
    """Exact stationary rate of competing renewals of each word, by the product chain (window of L-1 letters, blocked count)."""
    L = max(map(len, fam))
    states = [(''.join(t), k) for t in product(ch.alpha, repeat=L - 1) for k in range(L)]
    idx = {s: i for i, s in enumerate(states)}
    N = len(states)
    T = [[F(0)] * N for _ in range(N)]
    hit = [[F(0)] * len(fam) for _ in range(N)]
    for (win, k), i in idx.items():
        for b in ch.alpha:
            pr = ch.P[win[-1]][b] if win else ch.mu1[b]
            W = win + b
            r = next((r for r, w in enumerate(fam) if W.startswith(w)), None) if k == 0 else None
            if r is not None:
                k2 = len(fam[r]) - 1
                hit[i][r] += pr
            else:
                k2 = max(k - 1, 0)
            T[i][idx[(W[1:], k2)]] += pr
    # stationary: pi T = pi, sum pi = 1; restrict to states reachable from a k = 0 state
    reach, stack = set(), [idx[(states[0][0], 0)]]
    while stack:
        i = stack.pop()
        if i in reach:
            continue
        reach.add(i)
        stack += [j for j in range(N) if T[i][j] and j not in reach]
    R = sorted(reach)
    A = [[T[R[c]][R[r]] - (1 if r == c else 0) for c in range(len(R))] for r in range(len(R))]
    A[-1] = [F(1)] * len(R)
    b = [F(0)] * (len(R) - 1) + [F(1)]
    pi = solve(A, b)
    return [sum(pi[a] * hit[R[a]][r] for a in range(len(R))) for r in range(len(fam))]

def main():
    out = []
    # C5 (a) the p. 302 example
    ex = competing_renewals('cgtatattaaaaatattaga', ['tat', 'tta', 'aa'])
    out.append(f'C5a example: {ex}')
    # sanity: q = 1 renewal rate = mu/Q(1) (6.5.1 as a limit) and clump rate = (1-A)mu-type single-word declumped rate
    stats = {k: [0, 0] for k in ['sanity_q1_renewal', 'C4a_printed_vs_verbal_texts', 'C4b_finite_n', 'C4c_printed', 'C4c_delta',
                                 'C4c_printed_vs_renewal', 'C5b_printed', 'C5b_offdiag_delta', 'C5b_shift_fix', 'C5b_both']}
    first = {}
    def rec(key, ok, info):
        stats[key][0] += 1
        if not ok:
            stats[key][1] += 1
            first.setdefault(key, info)
    for ch in CHAINS:
        lmax = 4 if len(ch.alpha) == 2 else 3
        for w in (''.join(t) for l in range(2, lmax + 1) for t in product(ch.alpha, repeat=l)):
            Q1 = 1 + sum(ch.prob(w) / ch.prob(w[:len(w) - p]) for p in P(w, w))
            rec('sanity_q1_renewal', renewal_rates(ch, [w])[0] == ch.prob(w) / Q1, (ch.name, w))
        for q in (1, 2, 3):
            for fam in families(ch.alpha, 2, lmax, q):
                if q == 3 and max(map(len, fam)) > 3:
                    continue
                # C4a on texts
                for n in range(2, (9 if len(ch.alpha) == 2 else 6) + 1):
                    for s, _ in ch.texts(n):
                        a = mixed_clump_starts_verbal(s, fam)
                        b = [i for i, v in mixed_clump_starts_printed(s, fam)]
                        bad = [v for i, v in mixed_clump_starts_printed(s, fam) if v != 1]
                        rec('C4a_printed_vs_verbal_texts', a == b and not bad, (ch.name, fam, s, a, b))
                    if n >= max(map(len, fam)):
                        En = sum(pr * len(mixed_clump_starts_verbal(s, fam)) for s, pr in ch.texts(n))
                        y = y_printed(ch, fam)
                        pred = None if y is None else (n - max(map(len, fam)) + 1) * sum(y)
                        rec('C4b_finite_n', pred == En, (ch.name, fam, n, pred, En))
                rate = clump_rate_verbal(ch, fam)
                rr = renewal_rates(ch, fam)
                y, yd = y_printed(ch, fam), y_printed(ch, fam, delta=True)
                rec('C4c_printed', y is not None and sum(y) == rate, (ch.name, fam, y and sum(y), rate))
                rec('C4c_delta', yd is not None and sum(yd) == rate, (ch.name, fam, yd and sum(yd), rate))
                rec('C4c_printed_vs_renewal', yd is not None and yd == rr, (ch.name, fam, yd, rr))
                for key, kw in [('C5b_printed', {}), ('C5b_offdiag_delta', {'offdiag_one': False}),
                                ('C5b_shift_fix', {'shift_fix': True}), ('C5b_both', {'offdiag_one': False, 'shift_fix': True})]:
                    lk = lambdaK(ch, fam, **kw)
                    rec(key, lk == rr, (ch.name, fam, lk, rr))
    for k, (c, f) in stats.items():
        out.append(f'{k}: {c} cases, {f} failures' + (f'; first failure {first[k]}' if k in first else ''))
    print('\n'.join(map(str, out)))

if __name__ == '__main__':
    main()
