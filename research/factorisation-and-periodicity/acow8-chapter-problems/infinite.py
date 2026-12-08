"""Infinite-word Problems of acow ch. 8 (rules Q5, Q9-Q14 of LOG.md).
Run: python3 -I infinite.py > infinite.out
"""
import sys
from itertools import product
from math import isqrt, gcd


def out(*a):
    print(*a)
    sys.stdout.flush()


def fib_word(N):
    s = 'a'
    while len(s) < N:
        s = ''.join('ab' if c == 'a' else 'a' for c in s)
    return s[:N]


def tm_word(N):
    return ''.join('ab'[bin(i).count('1') % 2] for i in range(N))


def trib_word(N):
    s = 'a'
    m = {'a': 'ab', 'b': 'ac', 'c': 'a'}
    while len(s) < N:
        s = ''.join(m[c] for c in s)
    return s[:N]


def sturm_sqrt2(N):
    # characteristic word of slope alpha = sqrt2 - 1: c_n = floor((n+1)alpha) - floor(n alpha), n >= 1
    fl = lambda n: isqrt(2 * n * n) - n
    return ''.join('b' if fl(n + 1) - fl(n) else 'a' for n in range(1, N + 1))


def least_period(w):
    n = len(w)
    for p in range(1, n + 1):
        if all(w[t] == w[t + p] for t in range(n - p)):
            return p
    return n


def primitive_words(k, n):
    for t in product('abc'[:k], repeat=n):
        w = ''.join(t)
        if w[0] != 'a':
            continue
        if least_period(w) == n or n % least_period(w):
            # primitive iff not a proper power
            if not any(n % d == 0 and w == w[:d] * (n // d) for d in range(1, n)):
                yield w


# ---------------- Q5 Problem 8.1.7 / Theorem 1.3.13 evidence
def complexity(s, n):
    return len({s[i:i + n] for i in range(len(s) - n + 1)})


def q5():
    bad = []
    for lw in range(0, 6):
        for w in (''.join(t) for t in product('ab', repeat=lw)):
            for lu in range(1, 6):
                for u in primitive_words(2, lu):
                    x = w + u * (80 // lu + 2)
                    B = lw + lu
                    Ps = [complexity(x[:len(x)], n) for n in range(1, B + 3)]
                    if max(Ps) > B or not any(Ps[n - 1] == Ps[n] for n in range(1, B + 1)):
                        bad.append((w, u, Ps))
    f = fib_word(5000)
    fib_ok = all(complexity(f, n) == n + 1 for n in range(1, 61))
    out(f"Q5 Problem 8.1.7 evidence (Thm 1.3.13 (i)=>(iv),(ii) on w u^omega; Fibonacci P(n)=n+1, n<=60): "
        f"{'PASS' if not bad and fib_ok else 'FAIL'} bad={bad[:2]} fib_ok={fib_ok}")


# ---------------- central squares on one-sided words (free letters left of x_0)
def rho2_onesided(x, j, pmax):
    """least p with a central square of period p at cut j (between x_j and x_{j+1}); None if > pmax or undetermined."""
    for p in range(1, pmax + 1):
        lo = max(0, j - p + 1)
        hi = j + p - p  # t ranges lo..j (t + p <= j + p)
        if j + p >= len(x):
            return None
        if all(x[t] == x[t + p] for t in range(lo, j + 1)):
            return p
    return None


# ---------------- Q10 Problem 8.3.2
def q10():
    bad, cnt = [], 0
    for k, nmax in ((2, 12), (3, 7)):
        for n in range(1, nmax + 1):
            for u in primitive_words(k, n):
                p = n
                x = u * 8
                rho = {}
                for r in range(p):
                    j = 2 * p + r
                    rho[r] = rho2_onesided(x, j, p)
                cnt += 1
                # cycles of r -> (r + rho[r]) mod p
                seen_cycle = set()
                for start in range(p):
                    path, r = [], start
                    pos = {}
                    while r not in pos:
                        pos[r] = len(path)
                        path.append(r)
                        r = (r + rho[r]) % p
                    cyc = path[pos[r]:]
                    if any(rho[c] != p for c in cyc):
                        bad.append((u, cyc, [rho[c] for c in cyc]))
                        break
    # reduction check: w u^omega, binary |w|<=4, |u|<=5: rho2 at cuts j >= |w|+2p equals the residue value of u^omega
    red_bad = 0
    for lw in range(0, 5):
        for w in (''.join(t) for t in product('ab', repeat=lw)):
            for lu in range(1, 6):
                for u in primitive_words(2, lu):
                    p = lu
                    # the full word w u^omega might have smaller eventual period only if u is not primitive: excluded
                    x = w + u * (40 // lu + 4)
                    y = u * (40 // lu + 4)
                    for j in range(lw + 2 * p, lw + 2 * p + 3 * p):
                        r = (j - lw) % p
                        if rho2_onesided(x, j, p) != rho2_onesided(y, 2 * p + r, p):
                            red_bad += 1
    out(f"Q10 Problem 8.3.2 (every cycle of r -> r + rho2(r) mod p has all steps = p): "
        f"{'PASS' if not bad else 'FAIL'} primitive u checked={cnt} bad={bad[:3]}; reduction mismatches={red_bad}")


# ---------------- Q9 Problem 8.2.7
def q9():
    import numpy as np
    N = 17711
    s = fib_word(N)
    a = np.frombuffer(s.encode(), dtype=np.uint8)
    fibs = [1, 2]
    while fibs[-1] < 5000:
        fibs.append(fibs[-1] + fibs[-2])
    fibset = set(fibs)
    # finite Fibonacci words f_m (|f_m| = fibs) are prefixes of f
    bad, nsq, lengths = [], 0, set()
    for L in range(1, 1001):
        eq = (a[:-L] == a[L:]).astype(np.int32)
        cs = np.concatenate(([0], np.cumsum(eq)))
        # square of half-length L at i iff eq[i..i+L-1] all 1, i + 2L <= N
        idx = np.arange(0, N - 2 * L + 1)
        if len(idx) == 0:
            break
        ok = (cs[idx + L] - cs[idx]) == L
        starts = idx[ok]
        if len(starts) == 0:
            continue
        us = {s[i:i + L] for i in starts.tolist()}
        lengths.add(L)
        nsq += len(us)
        if L not in fibset:
            bad.append(('length', L, sorted(us)[:1]))
            continue
        fm = s[:L]
        conj = {fm[t:] + fm[:t] for t in range(L)}
        for uu in us:
            if uu not in conj:
                bad.append(('not conjugate', L, uu[:20]))
    out(f"Q9 Problem 8.2.7 (square uu in f, |u|<=1000, prefix 17711): {'PASS' if not bad else 'FAIL'} "
        f"distinct squares={nsq} half-lengths={sorted(lengths)} bad={bad[:3]}")


# ---------------- Q11 Problem 8.3.5
def ell_two_sided(x, j, qmax):
    """least q such that the word of length floor(phi^2 q)+1 ending at x[j] has period q; None if none <= qmax."""
    for q in range(1, qmax + 1):
        # floor(phi^2 q) = floor(q (3 + sqrt5)/2) = (3q + isqrt(5q^2)) // 2
        need = (3 * q + isqrt(5 * q * q)) // 2 + 1
        st = j - need + 1
        if st < 0:
            raise ValueError('window too short')
        if all(x[t] == x[t + q] for t in range(st, j - q + 1)):
            return q
    return None


def q11():
    res = {'b': [], 'c': [], 'd_A': [], 'd_B': []}
    rel = {}
    cnt = 0
    for lu in range(1, 5):
        for u in primitive_words(2, lu):
            for lv in range(1, 5):
                for v in (''.join(t) for t in product('ab', repeat=lv)):
                    if any(lv % d == 0 and v == v[:d] * (lv // d) for d in range(1, lv)):
                        continue
                    for lw in range(0, 5):
                        for w in (''.join(t) for t in product('ab', repeat=lw)):
                            P1, P2 = lu, lv
                            left = u * (240 // lu)
                            x = left + w + v * (240 // lv)
                            s0 = len(left)
                            e0 = s0 + lw  # first index of the v part
                            qmax = lw + 4 * max(P1, P2) + 12
                            js = range(s0 - P1 - 1, e0 + 4 * P2 + 12)
                            ells = [ell_two_sided(x, j, qmax) for j in js]
                            cnt += 1
                            defined = [e for e in ells if e is not None]
                            LA = max(defined) if defined else None
                            LB = None if None in ells else LA
                            per = least_period(x[s0 - 3 * P1: e0 + 3 * P2]) if True else None
                            periodic = (P1 == P2) and all(x[t] == x[t + P1] for t in range(s0 - 3 * P1, e0 + 3 * P2 - P1))
                            key = (u, w, v)
                            if LB is not None:
                                if LB != P1:
                                    res['b'].append((key, P1, P2, LB))
                                if LB > P2:
                                    res['c'].append((key, P1, P2, LB))
                                rel.setdefault('max' if LB == max(P1, P2) else ('>max' if LB > max(P1, P2) else '<max'), []).append(key)
                            if P1 == P2 and not periodic:
                                if LA is not None:
                                    res['d_A'].append((key, P1, LA))
                                if LB is not None:
                                    res['d_B'].append((key, P1, LB))
    out(f"Q11 Problem 8.3.5 over {cnt} words ^w u . w . v^w (|u|,|v|,|w| <= 4, binary):")
    for c in ('b', 'c', 'd_A', 'd_B'):
        lst = sorted(res[c], key=lambda r: (len(r[0][0]) + len(r[0][1]) + len(r[0][2]), r))
        out(f"  clause {c}: {'PASS' if not lst else 'FAIL'} failures={len(lst)} smallest={lst[:2]}")
    out(f"  reading B (L finite): relation of L to max(P1,P2): " + str({k: len(v) for k, v in rel.items()})
        + f"; samples {[ (k, v[:2]) for k, v in rel.items()]}")


# ---------------- Q12 Problem 8.3.7 exact
def q12_graph(c, k):
    """vertices: words of length 2c-1 over k letters (encoded base k); edge appends a letter if the 2c-word ends with uu, |u|<=c."""
    m = 2 * c - 1
    K = k ** m
    succ = []
    letters = range(k)
    for code in range(K):
        digs = []
        t = code
        for _ in range(m):
            digs.append(t % k)
            t //= k
        digs.reverse()  # most significant first = oldest letter
        out_e = []
        for a in letters:
            word = digs + [a]
            L = len(word)
            ok = False
            for h in range(1, c + 1):
                if word[L - 2 * h:L - h] == word[L - h:]:
                    ok = True
                    break
            if ok:
                nxt = (code * k + a) % K
                out_e.append((nxt, a))
        succ.append(out_e)
    return succ


def tarjan(succ):
    n = len(succ)
    index = [-1] * n
    low = [0] * n
    onst = [False] * n
    st, comps, idx = [], [], 0
    for s in range(n):
        if index[s] != -1:
            continue
        work = [(s, 0)]
        index[s] = low[s] = idx
        idx += 1
        st.append(s)
        onst[s] = True
        while work:
            v, i = work[-1]
            if i < len(succ[v]):
                work[-1] = (v, i + 1)
                w = succ[v][i][0]
                if index[w] == -1:
                    index[w] = low[w] = idx
                    idx += 1
                    st.append(w)
                    onst[w] = True
                    work.append((w, 0))
                elif onst[w]:
                    low[v] = min(low[v], index[w])
            else:
                work.pop()
                if work:
                    u = work[-1][0]
                    low[u] = min(low[u], low[v])
                if low[v] == index[v]:
                    comp = []
                    while True:
                        w = st.pop()
                        onst[w] = False
                        comp.append(w)
                        if w == v:
                            break
                    comps.append(comp)
    return comps


def decode(code, k, m):
    digs = []
    for _ in range(m):
        digs.append('abcde'[code % k])
        code //= k
    return ''.join(reversed(digs))


def q12():
    results = {}
    witness = None
    for c in range(1, 7):
        for k in range(1, min(c, 4) + 1):
            if k ** (2 * c - 1) > 300000:
                out(f"Q12 c={c} k={k}: not run (graph has {k ** (2 * c - 1)} vertices; implied by monotonicity in c if c-1 already fails)")
                continue
            succ = q12_graph(c, k)
            comps = tarjan(succ)
            nontriv, noncycle = 0, []
            for comp in comps:
                cs = set(comp)
                inner = {v: [e for e in succ[v] if e[0] in cs] for v in comp}
                if len(comp) == 1 and not inner[comp[0]]:
                    continue
                nontriv += 1
                if any(len(inner[v]) != 1 for v in comp):
                    noncycle.append((comp, inner))
            results[(c, k)] = (nontriv, len(noncycle))
            out(f"Q12 c={c} k={k}: vertices={len(succ)} nontrivial SCCs={nontriv} non-cycle SCCs={len(noncycle)}")
            if noncycle and witness is None:
                comp, inner = min(noncycle, key=lambda ci: len(ci[0]))
                witness = (c, k, comp, inner)
    return results, witness


def build_witness(witness):
    c, k, comp, inner = witness
    m = 2 * c - 1
    cs = set(comp)
    # vertex with two inner out-edges; find two cycles back to it via BFS inside the SCC
    v0 = next(v for v in comp if len(inner[v]) >= 2)
    cycles = []
    for (nxt, a) in inner[v0][:2]:
        # BFS from nxt to v0 inside comp
        prev = {nxt: None}
        dq = [nxt]
        for x in dq:
            if x == v0:
                break
            for (y, b) in inner[x]:
                if y not in prev:
                    prev[y] = (x, b)
                    dq.append(y)
        labs = []
        x = v0
        while x != nxt:
            x2, b = prev[x]
            labs.append(b)
            x = x2
        labs.reverse()
        cycles.append('abcde'[a] + ''.join('abcde'[b] for b in labs))
    X, Y = cycles
    start = decode(v0, k, m)
    # Fibonacci choice sequence over {X, Y}
    choice = fib_word(3000)
    word = start + ''.join(X if ch == 'a' else Y for ch in choice)
    word = word[:max(6000, len(start) + 10)]
    # direct check: every prefix of length >= 2c ends with uu, |u| <= c
    badpos = [n for n in range(2 * c, len(word) + 1)
              if not any(word[n - 2 * h:n - h] == word[n - h:n] for h in range(1, c + 1))]
    # not eventually periodic on the prefix: no period <= 1000 holds on the last half
    tail = word[len(word) // 2:]
    small_per = [p for p in range(1, 1001) if all(tail[t] == tail[t + p] for t in range(len(tail) - p))]
    out(f"Q12 witness c={c} k={k}: start vertex {start}, cycles X={X} Y={Y} (Fibonacci choice X,Y,X,X,Y,...); "
        f"prefix length {len(word)}; prefixes without a square suffix |u|<={c}: {badpos[:5]}; "
        f"periods <= 1000 of the second half: {small_per[:5]}")
    out(f"Q12 witness prefix (first 120 letters): {word[:120]}")
    return X, Y, start


# ---------------- Q13 Problem 8.3.9
def recurrence(s, n):
    last = {}
    first = {}
    gap = {}
    for i in range(len(s) - n + 1):
        f = s[i:i + n]
        if f in last:
            g = i - last[f]
            if g > gap.get(f, 0):
                gap[f] = g
        else:
            first[f] = i
            gap[f] = i + 1
        last[f] = i
    return n - 1 + max(gap.values())


def ge_2_plus_phi(R, n):
    t = 2 * (R - 2 * n) - n
    return t >= 0 and t * t >= 5 * n * n


def q13():
    N = 100000
    for name, s in (('Fibonacci', fib_word(N)), ('Thue-Morse', tm_word(N)),
                    ('Tribonacci', trib_word(N)), ('Sturmian sqrt2-1', sturm_sqrt2(N))):
        Rs = {n: recurrence(s, n) for n in range(1, 101)}
        qs = {n: Rs[n] / n for n in Rs if n >= 20}
        hits = [n for n in Rs if n >= 20 and ge_2_plus_phi(Rs[n], n)]
        out(f"Q13 {name}: R(n)/n over 20<=n<=100: min {min(qs.values()):.4f} (n={min(qs, key=qs.get)}), "
            f"max {max(qs.values()):.4f} (n={max(qs, key=qs.get)}); n with R(n)/n >= 2+phi: {len(hits)} "
            f"(largest {hits[-3:] if hits else []}); R(1..12)={[Rs[n] for n in range(1, 13)]}")


# ---------------- Q14 Problem 8.3.6 evidence
def prefix_periods(s):
    n = len(s)
    fail = [0] * (n + 1)
    fail[0] = -1
    k = -1
    for i in range(n):
        while k >= 0 and s[k] != s[i]:
            k = fail[k]
        k += 1
        fail[i + 1] = k
    return [m - fail[m] for m in range(1, n + 1)]


def lt_phi2(m, p):
    t = 2 * (m - p) - p
    return t < 0 or t * t < 5 * p * p


def q14():
    for name, s in (('Fibonacci', fib_word(2000)), ('Thue-Morse', tm_word(2000))):
        pp = prefix_periods(s)
        bad = [m for m in range(1, 2001) if not lt_phi2(m, pp[m - 1])]
        mx = max(m / pp[m - 1] for m in range(1, 2001))
        out(f"Q14 Problem 8.3.6 evidence, w' = w = {name}: prefixes (<= 2000) of order >= 1+phi: {bad[:5]}; max order {mx:.4f}")


if __name__ == '__main__':
    q5()
    q10()
    q9()
    q11()
    res, wit = q12()
    if wit:
        build_witness(wit)
    q13()
    q14()
