"""Forced copy phrases of Sturmian words: checks V1-V4 of LOG.md.

Definitions as in library/laws/copy-and-factor-complexity.md: the s-factorisation
takes a fresh letter or the longest factor with an earlier copy (overlapping:
an occurrence starting before the factor; non-overlapping: one ending by its
start).  A phrase of length >= 2 is forced if it has no non-overlapping copy.
"""
import itertools, sys, time

def std_word(ds, n):
    """s_-1=b, s_0=a, s_k = s_{k-1}^{d_k} s_{k-2}; also returns the s_k."""
    S = ['b', 'a']           # S[k+1] = s_k
    k = 0
    while len(S[-1]) < n or k < 3:
        d = ds[k] if k < len(ds) else ds[-1]
        S.append(S[-1] * d + S[-2]); k += 1
    return S[-1][:n], S

def longest(w, i, overlap):
    lo, hi = 0, len(w) - i
    while lo < hi:
        m = (lo + hi + 1) // 2
        f = w[i:i + m]
        found = (w.find(f, 0, i + m - 1) if overlap else w.find(f, 0, i)) != -1
        if found: lo = m
        else: hi = m - 1
    return lo

def sfact(w, overlap=True):
    i, out = 0, []
    while i < len(w):
        l = max(longest(w, i, overlap), 1)
        out.append((i, l)); i += l
    return out

def brute_sfact(w, overlap=True):
    i, out = 0, []
    while i < len(w):
        best = 0
        for s in range(i):
            k = 0
            while i + k < len(w) and w[s + k] == w[i + k] and (overlap or s + k < i):
                k += 1
            best = max(best, k)
        l = max(best, 1); out.append((i, l)); i += l
    return out

def is_forced(w, i, l):
    return l >= 2 and w.find(w[i:i + l], 0, i) == -1

def least_dist(w, i, l):
    for d in range(1, i + 1):
        if w[i - d:i - d + l] == w[i:i + l]: return d
    return None

def predicted(ds, S, n):
    """Berstel-Savelli phrases (list of (length, least copy distance or None))
    up to total length >= n, and their predicted forcedness."""
    d = lambda k: ds[k - 1] if k - 1 < len(ds) else ds[-1]
    rev = lambda x: x[::-1]
    P = [(1, None, False)]
    if d(1) > 1: P.append((d(1) - 1, 1, d(1) >= 3))
    P.append((1, None, False))
    P.append((d(1) + (d(2) - 1) * len(S[2]), len(S[2]), d(2) >= 2))
    k = 2
    while sum(p[0] for p in P) < n:
        sk = S[k + 1]
        P.append((d(k + 1) * len(sk), len(sk), d(k + 1) >= 2)); k += 1
    return P

def refine(P):
    """Non-overlapping prediction: each forced phrase (length L, distance p)
    becomes pieces p, 2p, 4p, ... truncated to total L."""
    out = []
    for L, p, f in P:
        if not f: out.append(L); continue
        t, piece = 0, p
        while t < L:
            q = min(piece, L - t); out.append(q); t += q; piece *= 2
    return out

def complete(fs, n):
    return [l for (i, l) in fs if i + l < n]   # last (possibly truncated) phrase dropped

def check_dir(ds, n):
    w, S = std_word(ds, n)
    fs = sfact(w); fn = sfact(w, False)
    P = predicted(ds, S, n)
    got = complete(fs, n)
    pred = [p[0] for p in P][:len(got)]
    v1 = got == pred
    forced_got = [is_forced(w, i, l) for (i, l) in fs if i + l < n]
    v2 = forced_got == [p[2] for p in P][:len(got)]
    dist_ok = all(least_dist(w, i, l) == P[j][1] for j, (i, l) in enumerate(fs[:len(got)])
                  if P[j][2])
    # V3: every non-overlapping phrase start up to the end E of the complete
    # c-phrases is a predicted start and vice versa (E itself included)
    E = sum(got)
    starts_no = [i for (i, l) in fn if i <= E]
    acc, pstarts = 0, []
    for L in refine(P):
        if acc > E: break
        pstarts.append(acc); acc += L
    gotn = [l for (i, l) in fn if i + l <= E]
    v3 = starts_no == pstarts and E in starts_no
    # run lemma: for the base phrase and every later phrase, with p its
    # copy distance, the prefix w[0, end) has period p and the period breaks
    # at end
    base = 3 if ds[0] > 1 else 2
    acc = 0
    for j, (L, pp, f) in enumerate(P[:len(got)]):
        if j >= base and acc + L < n:
            e = acc + L
            if w[pp:e] != w[0:e - pp] or w[e] == w[e - pp]:
                dist_ok = False
        acc += L
    return v1, v2 and dist_ok, v3, len(got), sum(forced_got), len(gotn)

def main():
    t0 = time.time()
    # brute-force cross-check of the fast factorisation
    bad = 0; cnt = 0
    for ds in itertools.product(range(1, 4), repeat=4):
        w, _ = std_word(list(ds) + [2], 300)
        for ov in (True, False):
            cnt += 1
            if sfact(w, ov) != brute_sfact(w, ov): bad += 1
    for L in range(1, 13):
        for t in itertools.product('ab', repeat=L):
            w = ''.join(t)
            for ov in (True, False):
                cnt += 1
                if sfact(w, ov) != brute_sfact(w, ov): bad += 1
    print(f"X0 fast vs brute s-factorisation: {cnt} cases, {bad} failures")
    # V1-V3
    for tail in (1, 2):
        f1 = f2 = f3 = 0; tot = 0; totforced = 0; maxph = 0
        for ds in itertools.product(range(1, 6), repeat=6):
            ds = list(ds) + [tail]
            v1, v2, v3, nph, nf, nno = check_dir(ds, 20000)
            tot += 1; f1 += not v1; f2 += not v2; f3 += not v3
            totforced += nf
            if not (v1 and v2 and v3) and f1 + f2 + f3 <= 5: print("  FAIL", ds, v1, v2, v3)
        print(f"V1-V3 tail {tail}: {tot} directive prefixes, length 20000; "
              f"failures V1 {f1}, V2 {f2}, V3 {f3}; forced phrases seen {totforced}")
    print(f"time {time.time() - t0:.1f}s")

if __name__ == '__main__':
    main()
