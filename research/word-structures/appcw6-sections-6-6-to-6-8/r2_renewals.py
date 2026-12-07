"""Competing renewals (appcw sec. 6.6.3, pp. 302-304) and mixed clumps (p. 301).

(a) the worked example of p. 302;
(b) the stationary rate of competing renewals of each w^r against the printed
    (mu_R^c)^T = Lambda K with Q_{r,r'}(z) = 1 + sum_{p in P(w^r,w^r')} z^p P_{r'}(p),
    and against the derived renewal system
        mu(w^s) = sum_r rho_r [ delta_{rs} + sum_{p in P(w^r,w^s)} P_s(l_s - l_r + p) ];
(c) the mixed-clump expectation (6.6.6) E(N^c) = (n - l + 1) sum_r y_r, with
    sum_r y_r e_{r,s} = mu(w^s), against brute force.
The exact stationary rate is computed from the stationary law of a finite Markov
chain on (last L-1 letters, letters since the last counted renewal, capped at L).
"""
from fractions import Fraction as F
from itertools import product, combinations
import models as m


def competing_renewals(x, fam):
    """Greedy left-to-right: an occurrence is counted iff it does not overlap the last
    counted one (under (A1) start order = end order). Returns {w: [start positions]}."""
    out = {w: [] for w in fam}
    last_end = 0
    for t in range(1, len(x) + 1):         # t = end position (1-based)
        for w in fam:
            s = t - len(w) + 1
            if s >= 1 and x[s - 1:t] == w and s > last_end:
                out[w].append(s)
                last_end = t
                break                     # at most one word ends at t under (A1)
    return out


def stationary_rate(M, fam):
    L = max(map(len, fam))
    A = M.A
    # states: (window of last L-1 letters (fewer at start not needed: stationary), gap)
    wins = [''.join(t) for t in product(A, repeat=L - 1)] if L > 1 else ['']
    states = [(wd, g) for wd in wins for g in range(0, L + 1) if M.mu(wd) > 0]
    idx = {s: i for i, s in enumerate(states)}
    T = {}
    for wd, g in states:
        for b in A:
            pr = M.pi[wd[-1], b] if wd else M.mu1[b]
            if pr == 0:
                continue
            full = wd + b
            g2 = min(g + 1, L)
            hit = None
            for w in fam:
                if full.endswith(w) and g + 1 >= len(w):   # start > last counted end
                    hit = w
                    break
            if hit:
                g2 = 0
            nw = full[1:] if L > 1 else ''
            T.setdefault(idx[wd, g], []).append((idx[nw, g2], pr, hit))
    k = len(states)
    # stationary law: solve pi T = pi
    Mx = [[F(0)] * k for _ in range(k)]
    for i, lst in T.items():
        for j, pr, _ in lst:
            Mx[j][i] += pr
    for i in range(k):
        Mx[i][i] -= 1
    Mx[-1] = [F(1)] * k
    rhs = [F(0)] * (k - 1) + [F(1)]
    # chain may be reducible on unreachable states; drop states with no in-flow by iteration
    pi = m.solve(Mx, rhs)
    rate = {w: F(0) for w in fam}
    for i, lst in T.items():
        for j, pr, hit in lst:
            if hit:
                rate[hit] += pi[i] * pr
    return rate


def Pr(M, w, j):
    return M.mu(w) / M.mu(w[:len(w) - j])


def printed_rates(M, fam):
    q = len(fam)
    D = [[F(1) + sum(Pr(M, fam[s], p) for p in m.P(fam[r], fam[s])) for s in range(q)] for r in range(q)]
    K = [M.mu1[w[0]] * Pr(M, w, len(w) - 1) for w in fam]
    # Lambda K = (D^{-1})^T K  <=>  D^T rho = K
    DT = [[D[r][s] for r in range(q)] for s in range(q)]
    if m.det(DT) == 0:
        return None
    return m.solve(DT, K)


def delta_p_rates(M, fam):
    """Variant: Kronecker delta on the diagonal only, printed index p kept."""
    q = len(fam)
    E = [[F(1 if r == s else 0) + sum(Pr(M, fam[s], p) for p in m.P(fam[r], fam[s]) if p < len(fam[s]))
          for s in range(q)] for r in range(q)]
    ET = [[E[r][s] for r in range(q)] for s in range(q)]
    if m.det(ET) == 0:
        return None
    return m.solve(ET, [M.mu1[w[0]] * Pr(M, w, len(w) - 1) for w in fam])


def derived_rates(M, fam):
    q = len(fam)
    E = [[F(1 if r == s else 0) + sum(Pr(M, fam[s], len(fam[s]) - len(fam[r]) + p) for p in m.P(fam[r], fam[s]))
          for s in range(q)] for r in range(q)]
    ET = [[E[r][s] for r in range(q)] for s in range(q)]
    return m.solve(ET, [M.mu(w) for w in fam])


def mixed_clumps(x, fam):
    lmin = min(map(len, fam))
    cnt = 0
    for i in range(1, len(x) - lmin + 2):
        here = [w for w in fam if x[i - 1:i - 1 + len(w)] == w]
        if not here:
            continue
        # some word occurs at i; is there an occurrence of any word at j < i overlapping i?
        ok = True
        for w in fam:
            pass
        # Y_i^c printed: sum_r Y_i(w^r) prod_{j=i-l_r+1}^{i-1} (1 - sum_r' Y_j(w^r'))
        val = 0
        for w in here:
            if all(not any(x[j - 1:j - 1 + len(v)] == v for v in fam) for j in range(max(1, i - len(w) + 1), i)):
                val += 1
        cnt += val
    return cnt


def mixed_rate_system(M, fam):
    q = len(fam)
    e = [[sum(M.mu(fam[s][len(fam[r]) - p - 1:]) / M.mu1[fam[r][-1]] for p in m.P(fam[r], fam[s]))
          for s in range(q)] for r in range(q)]
    eT = [[e[r][s] for r in range(q)] for s in range(q)]
    if m.det(eT) == 0:
        return None
    return m.solve(eT, [M.mu(w) for w in fam])


if __name__ == '__main__':
    x = 'cgtatattaaaaatattaga'
    print('(a) p. 302 example:', competing_renewals(x, ['tat', 'tta', 'aa']))
    print('    all occurrences:', {w: m.occ(x, w) for w in ['tat', 'tta', 'aa']})

    print('\n(b) stationary competing-renewal rates: exact chain vs printed Lambda K vs derived system')
    for name, mk in m.MODELS.items():
        M = mk()
        pool = [''.join(t) for L in (1, 2, 3) for t in product(M.A, repeat=L)]
        fams = [f for q in (1, 2, 3) for f in combinations(pool, q)
                if all(u == v or (u not in v and v not in u) for u in f for v in f)]
        agree_p = agree_d = sing = agree_v = 0
        neq = [0, 0]
        eq_len_p = eq_len_tot = 0
        ex = []
        for f in fams:
            f = list(f)
            ex_rate = stationary_rate(M, f)
            ex_v = [ex_rate[w] for w in f]
            d = derived_rates(M, f)
            p = printed_rates(M, f)
            agree_d += d == ex_v
            v = delta_p_rates(M, f)
            agree_v += v == ex_v
            if len(set(map(len, f))) == 1:
                neq[0] += 1; neq[1] += v == ex_v
            if p is None:
                sing += 1
            elif p == ex_v:
                agree_p += 1
            elif len(ex) < 3 and len(f) > 1:
                ex.append((f, [str(v) for v in ex_v], [str(v) for v in p]))
        print(f'  {name}: {len(fams)} reduced families (q = 1..3, word lengths 1..3)')
        print(f'    derived system = exact rate: {agree_d}/{len(fams)}')
        print(f'    variant (delta on diagonal, printed index p) = exact rate: {agree_v}/{len(fams)}; among equal-length families: {neq[1]}/{neq[0]}')
        print(f'    printed Lambda K = exact rate: {agree_p}/{len(fams)}; printed Delta singular: {sing}')
        for f, a, b in ex:
            print(f'    e.g. {f}: exact {a}, printed {b}')
        q1 = [f for f in fams if len(f) == 1]
        print(f'    q = 1 families where printed = exact: {sum(printed_rates(M, list(f)) == [stationary_rate(M, list(f))[f[0]]] for f in q1)}/{len(q1)}')

    print('\n(c) mixed clumps (6.6.6) against brute force, M0 binary and M1 binary')
    for name in ['M0 binary (1/3,2/3)', 'M1 binary [[1,2],[3,1]]']:
        M = m.MODELS[name]()
        pool = [''.join(t) for L in (2, 3) for t in product(M.A, repeat=L)]
        fams = [list(f) for q in (1, 2) for f in combinations(pool, q)
                if all(u == v or (u not in v and v not in u) for u in f for v in f)]
        exact_hits = lim_hits = 0
        rows = []
        for f in fams:
            y = mixed_rate_system(M, f)
            l = max(map(len, f))
            # brute E N^c at n and n+1; the stationary per-position rate is the increment
            n = 11
            En = sum(p * mixed_clumps(x, f) for x, p in M.words(n))
            En1 = sum(p * mixed_clumps(x, f) for x, p in M.words(n + 1))
            pred = None if y is None else (n - l + 1) * sum(y)
            exact_hits += pred == En
            lim_hits += y is not None and (En1 - En) == sum(y)
            if len(rows) < 4 and len(f) == 2:
                rows.append((f, str(En), None if pred is None else str(pred), str(En1 - En), None if y is None else str(sum(y))))
        print(f'  {name}: {len(fams)} families; (n-l+1) sum y = E N^c exactly at n=11: {exact_hits}; increment E N^c_(12) - E N^c_(11) = sum y: {lim_hits}')
        for r in rows:
            print('    ', r)
