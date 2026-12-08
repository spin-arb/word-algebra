"""appcw ch. 8 sec. 8.8.2-8.8.3 (manuscript pp. 432-439): Lemma 8.8.5, Process-Block,
K-Repetitions end to end, Mismatch-Right-Subruns, K-runs and K-squares (Corollary 8.8.8). Rules
G7-G8 of LOG.md, frozen before running. Theorem 8.8.3 is used in the form repaired by the draws-on
investigation (LS^(K-k)(p) + LP^(k)(p+1) >= p; repetition [l - LS^(K-k)(p) + 1 .. l + p + LP^(k)(p+1)]).
Words are u# (unique last letter), as Lemma 8.8.4 requires. 1-based positions."""
from math import ceil, log2
from words import words, lz_factorisation, hamming, fib

fails = 0
def report(name, ok, detail=''):
    global fails
    fails += (not ok)
    print(('PASS ' if ok else 'FAIL ') + name + (' :: ' + detail if detail else ''))

def is_Krep(r, p, K):
    return 2 * p <= len(r) and hamming(r[:len(r) - p], r[p:]) <= K

def is_Krun(r, p, K):
    return 2 * p <= len(r) and all(hamming(r[i:i + p], r[i + p:i + 2 * p]) <= K for i in range(len(r) - 2 * p + 1))

def maximal(w, p, K, pred):
    n = len(w); out = set()
    for i in range(n):
        for j in range(i + 2 * p - 1, n):
            if not pred(w[i:j + 1], p, K): continue
            if i > 0 and pred(w[i - 1:j + 1], p, K): continue
            if j < n - 1 and pred(w[i:j + 2], p, K): continue
            out.add((i + 1, j + 1, p))
    return out

def Kreps_brute(w, K):
    n = len(w); out = set()
    for p in range(1, n // 2 + 1):
        if hamming(w[:n - p], w[p:]) < K: continue      # excluded by the source (p. 429)
        out |= maximal(w, p, K, is_Krep)
    return out

def LPk(w, l, p, k):   # (8.8.1)
    n = len(w); j = 0; mm = 0
    while l + p + j <= n:
        if w[l + p + j - 1] != w[l + j]:
            if mm == k: break
            mm += 1
        j += 1
    return j

def LSk(w, l, p, k):   # (8.8.2)
    j = 0; mm = 0
    while l - j >= 1 and l + p - j <= len(w):
        if w[l + p - j - 1] != w[l - j - 1]:
            if mm == k: break
            mm += 1
        j += 1
    return j

def mm_right(w, l, K):
    """Mismatch-Right-Repetitions with the repaired Theorem 8.8.3; p from p0 = 1 to
    min(n - l + 1, n/2)."""
    n = len(w); out = set()
    for p in range(1, min(n - l + 1, n // 2) + 1):
        for k in range(K + 1):
            a = LSk(w, l, p, K - k); b = LPk(w, l, p + 1, k)
            if a + b >= p:
                out.add((l - a + 1, l + p + b, p))
    return out

def mm_left(w, l, K):
    n = len(w); wr = w[::-1]
    return {(n + 1 - j, n + 1 - i, p) for (i, j, p) in mm_right(wr, n + 1 - l, K)}

def exactK(w, t, K):
    i, j, p = t
    return j - i + 1 >= 2 * p and hamming(w[i - 1:j - p], w[i + p - 1:j]) == K

def touches(t, h):
    return t[0] - 1 <= h <= t[1] + 1

def lz_with_refs(w):
    f = lz_factorisation(w, True)
    b = [0]
    for x in f: b.append(b[-1] + len(x))
    refs = []
    for t in range(len(f)):
        st = b[t] + 1; L = len(f[t]) - 1
        q = None
        if L > 0:
            v = w[st - 1:st - 1 + L]
            q = next((q for q in range(1, st) if w[q - 1:q - 1 + L] == v), None)
        refs.append((st, L, q))
    return f, b, refs

def process_block(w, B0, B1, heads, K, discard, depth, stats):
    """Process-Block on the substring w[B0..B1] whose factor heads (global) are heads (the last is
    B1). B' = the first floor(s/2)+1 factors (the printed f_i .. f_{floor(s/2)} read as relative)."""
    s = len(heads) - 1
    if s <= 0: return set()
    stats['depth'] = max(stats['depth'], depth)   # levels at which some head is processed
    h = heads[s // 2]
    sub = w[B0 - 1:B1]
    hl = h - B0 + 1
    R = set()
    for (i, j, p) in mm_right(sub, hl, K) | mm_left(sub, hl, K):
        t = (i + B0 - 1, j + B0 - 1, p)
        if discard and ((B0 - 1 >= 1 and t[0] - 1 <= B0 - 1) or t[1] + 1 >= B1):
            continue    # touches the head just before the sub-block (if any) or the sub-block's own head
        R.add(t)
    R |= process_block(w, B0, h, heads[:s // 2 + 1], K, discard, depth + 1, stats)
    R |= process_block(w, h + 1, B1, heads[s // 2 + 1:], K, discard, depth + 1, stats)
    return R

def K_repetitions(w, K, discard=True, stats=None, stage_sets=None, last_head=False):
    if stats is None: stats = {'depth': 0}
    n = len(w)
    f, b, refs = lz_with_refs(w)
    m = len(f)
    blocks = [list(range(t, min(t + K + 2, m))) for t in range(0, m, K + 2)]   # factor indices 0-based
    bstart = [b[bl[0]] + 1 for bl in blocks]; bend = [b[bl[-1] + 1] for bl in blocks]
    R1 = set()
    for i in range(1, len(blocks)):
        lenprev = bend[i - 1] - bstart[i - 1] + 1; lencur = bend[i] - bstart[i] + 1
        vlen = min(2 * lenprev + lencur, bend[i - 1])
        W0 = bend[i - 1] - vlen + 1
        wi = w[W0 - 1:bend[i]]
        l = vlen
        for (x, y, p) in mm_right(wi, l, K) | mm_left(wi, l, K):
            t = (x + W0 - 1, y + W0 - 1, p)
            if touches(t, bend[i]): continue
            R1.add(t)
    if last_head:
        # repair: (i) at i = m', keep the outputs touching the head of B_{m'} (no later step finds
        # them); (ii) repetitions touching the last head n but not the head of B_{m'-1} lie inside
        # B_{m'}: Mismatch-Left-Repetitions on B_{m'} alone at its last position.
        i = len(blocks) - 1
        if i >= 1:
            lenprev = bend[i - 1] - bstart[i - 1] + 1; lencur = bend[i] - bstart[i] + 1
            vlen = min(2 * lenprev + lencur, bend[i - 1])
            W0 = bend[i - 1] - vlen + 1
            wi = w[W0 - 1:bend[i]]
            for (x, y, p) in mm_right(wi, vlen, K) | mm_left(wi, vlen, K):
                R1.add((x + W0 - 1, y + W0 - 1, p))
        B0 = bstart[-1]
        sub = w[B0 - 1:n]
        for (x, y, p) in mm_left(sub, len(sub), K):
            t = (x + B0 - 1, y + B0 - 1, p)
            if B0 - 1 >= 1 and touches(t, B0 - 1): continue
            R1.add(t)
    R2 = set()
    for i, bl in enumerate(blocks):
        heads = [b[t + 1] for t in bl]
        R2 |= process_block(w, bstart[i], bend[i], heads, K, discard, 1, stats)
    R12 = {t for t in R1 | R2 if exactK(w, t, K)}
    # third stage: copy repetitions lying inside v of f = v a (not containing its first position,
    # not touching its head) from the reference occurrence of v; sweep by start position
    R = set(R12)
    bystart = {}
    for t in R: bystart.setdefault(t[0], set()).add(t)
    for idx in range(m):
        st, L, q = refs[idx]
        if L <= 0 or q is None: continue
        head = b[idx + 1]
        D = st - q
        for s in range(st + 1, st + L):
            for (i, j, p) in sorted(bystart.get(s - D, ())):
                tt = (i + D, j + D, p)
                if tt[1] <= head - 2:
                    R.add(tt); bystart.setdefault(tt[0], set()).add(tt)
    if stage_sets is not None:
        stage_sets.update(R1=R1, R2=R2, R=R)
    return R

# --------------------------------------------------------------------------- K-squares and K-runs
def Ksquares_brute(w, K):
    n = len(w)
    return {(e, p) for p in range(1, n // 2 + 1) for e in range(2 * p, n + 1)
            if hamming(w[e - 2 * p:e - p], w[e - p:e]) <= K}

def mm_right_subruns(w, l, K, printed):
    """Mismatch-Right-Subruns (p. 435): list of (lbound, rbound, p) intervals of end positions.
    printed: line 9 test LP^(k)(p+1) + LS^(k)(p) >= p, lines 10-11 with LS^(k)(p) and LP^(k)(p).
    repaired: LS^(K-k)(p) throughout and LP^(k)(p+1) in line 11."""
    n = len(w); L = []
    for p in range(1, min(n - l + 1, n // 2) + 1):
        prev_r = None
        for k in range(K + 1):
            if printed:
                test = LPk(w, l, p + 1, k) + LSk(w, l, p, k) >= p
                lb = max(l + 2 * p - LSk(w, l, p, k), l + p); rb = min(l + p + LPk(w, l, p, k), l + 2 * p)
            else:
                test = LPk(w, l, p + 1, k) + LSk(w, l, p, K - k) >= p
                lb = max(l + 2 * p - LSk(w, l, p, K - k), l + p); rb = min(l + p + LPk(w, l, p + 1, k), l + 2 * p)
            if test:
                if prev_r is not None and lb <= prev_r + 1:
                    a, _, pp = L[-1]; L[-1] = (a, max(rb, L[-1][1]), p)
                else:
                    L.append((lb, rb, p))
                prev_r = rb
            else:
                prev_r = None
    return L

def subrun_truth(w, l, K):
    n = len(w)
    return {(e, p) for (e, p) in Ksquares_brute(w, K) if l + p <= e <= l + 2 * p}

def runs_from_squares(S):
    """maximal intervals of consecutive end positions per period -> K-runs (start, end, p)."""
    out = set()
    byp = {}
    for (e, p) in S: byp.setdefault(p, []).append(e)
    for p, es in byp.items():
        es.sort(); a = es[0]; prev = a
        for e in es[1:] + [None]:
            if e is None or e != prev + 1:
                out.add((a - 2 * p + 1, prev, p))
                if e is not None: a = e
            if e is not None: prev = e
    return out

def Kruns_brute(w, K):
    n = len(w); out = set()
    for p in range(1, n // 2 + 1):
        out |= maximal(w, p, K, is_Krun)
    return out

def Kruns_pipeline(w, K):
    """Stages 1-2 reduced to their output: K-squares touching every LZ head (non-overlapping LZ,
    sec. 8.8.3), from repaired Mismatch-Right-Subruns and its mirror on the whole word; stage 3:
    K-squares lying inside a factor without touching its head copied from the non-overlapping
    reference (sweep by end position); then assembly into maximal intervals."""
    n = len(w)
    f = lz_factorisation(w, False)
    b = [0]
    for x in f: b.append(b[-1] + len(x))
    S = set()
    wr = w[::-1]
    for h in b[1:]:
        for (lb, rb, p) in mm_right_subruns(w, h, K, False):
            for e in range(lb, rb + 1): S.add((e, p))
        # left-rooted squares touching h: mirror (squares of wr ending in [h'+p..h'+2p] with h' = n+1-h)
        hr = n + 1 - h
        for (lb, rb, p) in mm_right_subruns(wr, hr, K, False):
            for e in range(lb, rb + 1):
                start_r = e - 2 * p + 1
                S.add((n + 1 - start_r, p))
        # squares touching h with e in [h-1 .. h+p-1] are the left-rooted ones (mirror covers them)
    S = {(e, p) for (e, p) in S if 2 * p <= e <= n and hamming(w[e - 2 * p:e - p], w[e - p:e]) <= K}
    byend = {}
    for (e, p) in S: byend.setdefault(e, set()).add(p)
    for t in range(1, len(f)):
        st = b[t] + 1; L = len(f[t]) - 1; head = b[t + 1]
        if L <= 0: continue
        v = w[st - 1:st - 1 + L]
        q = next((q for q in range(1, st) if w[q - 1:q - 1 + L] == v and q + L - 1 < st), None)
        if q is None: continue
        D = st - q
        for e in range(st, head - 1):
            for p in sorted(byend.get(e - D, ())):
                if e - 2 * p + 1 >= st + 1:
                    S.add((e, p)); byend.setdefault(e, set()).add(p)
    return S

def run():
    RANGES = (('01', 11), ('012', 7))
    # ---- G7 Lemma 8.8.5
    for K in (1, 2):
        tot = bad = 0; ex = None; worst = -10**9
        for a, N in RANGES:
            for n in range(1, N + 1):
                for u in words(a, n):
                    w = u + '#'
                    f, b, refs = lz_with_refs(w)
                    m = len(f)
                    blocks = [list(range(t, min(t + K + 2, m))) for t in range(0, m, K + 2)]
                    bst = [b[bl[0]] + 1 for bl in blocks]; ben = [b[bl[-1] + 1] for bl in blocks]
                    for t in Kreps_brute(w, K):
                        for i in range(1, len(blocks)):
                            if touches(t, ben[i - 1]) and not touches(t, ben[i]):
                                tot += 1
                                pre = max(0, min(t[1], ben[i - 1]) - t[0] + 1)
                                bound = (ben[i] - bst[i] + 1) + 2 * (ben[i - 1] - bst[i - 1] + 1)
                                worst = max(worst, pre - bound)
                                if pre > bound:
                                    bad += 1; ex = ex or (w, K, t, f)
        report('G7 Lemma 8.8.5 (K = %d): prefix of r inside B_1..B_{i-1} has length <= |B_i| + 2|B_{i-1}| (%d cases; max pre - bound = %d)' % (K, tot, worst), bad == 0, str(ex) if ex else '')
    # ---- G7 K-Repetitions end to end
    for discard, lh in ((True, False), (False, False), (True, True)):
        for K in (1, 2):
            tot = bad = 0; ex = None; maxdepth = 0; nmiss = nextra = 0
            st = {'depth': 0}
            for a, N in RANGES:
                for n in range(1, N + 1):
                    for u in words(a, n):
                        w = u + '#'
                        tot += 1
                        got = K_repetitions(w, K, discard, st, last_head=lh); want = Kreps_brute(w, K)
                        if got != want:
                            bad += 1; nmiss += len(want - got); nextra += len(got - want)
                            if ex is None or len(w) < len(ex[0]): ex = (w, lz_factorisation(w, True), 'missing', sorted(want - got), 'extra', sorted(got - want))
            report('G7 K-Repetitions (K = %d, Process-Block %s%s) three stages = maximal K-repetitions (%d words)' % (K, 'discarding outputs that touch a processed head' if discard else 'literal, no discarding', '; first stage also run at the last block head (repair)' if lh else '', tot),
                   bad == 0, '%d words fail (missing %d, extra %d); smallest %s' % (bad, nmiss, nextra, ex) if bad else '')
            print('INFO K = %d: Process-Block recursion depth (levels) max %d; ceil(log2 K) = %d; ceil(log2 (K+2)) = %d' % (K, st['depth'], ceil(log2(K)) if K > 1 else 0, ceil(log2(K + 2))))
    for K in (1, 2):
        tot = alln = 0
        for a, N in RANGES:
            for n in range(1, N + 1):
                for u in words(a, n):
                    w = u + '#'
                    miss = Kreps_brute(w, K) - K_repetitions(w, K, True)
                    tot += len(miss); alln += sum(1 for t in miss if touches(t, len(w)))
        report('G7 (K = %d) every repetition missed by the printed stages (with discarding) touches the last position n, the head of the last block (%d missed, %d touch n)' % (K, tot, alln), tot == alln)
    for K in (1, 2, 3):
        fw = fib(13)[:120] + '#'
        report('G7 K-Repetitions (discarding, last-head repair), Fibonacci prefix of length 120 + #, K = %d' % K, K_repetitions(fw, K, True, last_head=True) == Kreps_brute(fw, K))
    # ---- G8 Mismatch-Right-Subruns
    for printed in (True, False):
        for K in (1, 2):
            tot = bad = 0; ex = None; overl = 0; exo = None
            for a, N in RANGES:
                for n in range(2, N + 1):
                    for w in words(a, n):
                        T = None
                        for l in range(1, n):
                            tot += 1
                            Ls = mm_right_subruns(w, l, K, printed)
                            got = {(e, p) for (lb, rb, p) in Ls for e in range(lb, rb + 1)}
                            want = subrun_truth(w, l, K)
                            if got != want:
                                bad += 1
                                if ex is None or len(w) < len(ex[0]): ex = (w, l, K, sorted(want - got), sorted(got - want))
                            byp = {}
                            for (lb, rb, p) in Ls: byp.setdefault(p, []).append((lb, rb))
                            for p, iv in byp.items():
                                iv.sort()
                                for (a1, b1), (a2, b2) in zip(iv, iv[1:]):
                                    if a2 <= b1 + 1:
                                        overl += 1; exo = exo or (w, l, K, p, iv)
            report('G8 Mismatch-Right-Subruns %s (K = %d): union of subruns = K-squares with end in [l+p..l+2p] (%d (w, l))' % ('as printed' if printed else 'repaired (LS^(K-k), LP^(k)(p+1))', K, tot), bad == 0, '%d failures, smallest (w, l, K, missing, extra) %s' % (bad, ex) if bad else '')
            report('G8 Mismatch-Right-Subruns %s (K = %d): the list holds pairwise non-adjacent subruns per period' % ('as printed' if printed else 'repaired', K), overl == 0, '%d overlapping or adjacent pairs, first %s' % (overl, exo) if overl else '')
    # ---- G8 K-runs pipeline and Corollary 8.8.8
    for K in (1, 2):
        tot = bad = bad2 = bad3 = 0; ex = None
        for a, N in RANGES:
            for n in range(1, N + 1):
                for u in words(a, n):
                    w = u + '#'
                    tot += 1
                    S = Kruns_pipeline(w, K); T = Ksquares_brute(w, K)
                    if S != T:
                        bad += 1
                        if ex is None or len(w) < len(ex[0]): ex = (w, lz_factorisation(w, False), sorted(T - S), sorted(S - T))
                    R = runs_from_squares(T)
                    if R != Kruns_brute(w, K): bad2 += 1
                    back = {(e, p) for (i, j, p) in R for e in range(i + 2 * p - 1, j + 1)}
                    if back != T: bad3 += 1
        report('G8 K-runs pipeline (K = %d): K-squares touching LZ heads + copies inside factors = all K-squares (%d words)' % (K, tot), bad == 0, '%d failures, smallest (w, factors, missing, extra) %s' % (bad, ex) if bad else '')
        report('G8 (K = %d) maximal runs of consecutive K-square end positions = brute-force maximal K-runs' % K, bad2 == 0, '%d failures' % bad2 if bad2 else '')
        report('G8 Corollary 8.8.8 (K = %d): the K-squares are exactly those read off the K-runs' % K, bad3 == 0, '%d failures' % bad3 if bad3 else '')
    print('FAILS', fails)

if __name__ == '__main__':
    run()
