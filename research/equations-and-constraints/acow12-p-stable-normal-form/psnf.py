"""p-stable normal forms (Lothaire, Algebraic Combinatorics on Words, ch. 12, sec. 12.1.5).

Brute-force enumeration of admissible sequences straight from conditions (i)-(iii),
an independent run construction, and the checks H1-H7 of LOG.md.
Usage: python3 psnf.py  (prints a summary; exit status 1 on any failed hypothesis)
"""
import itertools
import sys
import time


def is_primitive(p):
    return len(p) > 0 and (p + p).find(p, 1) == len(p)


def admissible(w, p):
    """All sequences (u0, l1, u1, ..., lk, uk) satisfying (i)-(iii) for any k."""
    P2 = p + p
    m = len(p)
    out = []
    if P2 not in w:
        out.append((w,))

    def rec(pos, seq):
        l = 0
        while True:
            q = pos + l * m
            if q > len(w):
                break
            rest = w[q:]
            # last block u_k
            if rest.startswith(p) and P2 not in rest:
                out.append(tuple(seq + [l, rest]))
            # middle block u_i
            for end in range(q + m, len(w) + 1):
                u = w[q:end]
                if P2 in u:
                    break  # longer u only contain it too
                if u.startswith(p) and u.endswith(p):
                    rec(end, seq + [l, u])
            if w[q:q + m] != p:
                break
            l += 1

    for end in range(m, len(w) + 1):
        u0 = w[:end]
        if P2 in u0:
            break
        if u0.endswith(p):
            rec(end, [u0])
    return out


def k_of(seq):
    return (len(seq) - 1) // 2


def maximal_runs(w, p):
    """Maximal runs p^e (e >= 2) as (start, e), sorted by start."""
    m = len(p)
    occ = {i for i in range(len(w) - m + 1) if w[i:i + m] == p}
    runs = []
    for s in sorted(occ):
        if s - m in occ:
            continue  # not the start of its chain
        e = 1
        while s + e * m in occ:
            e += 1
        if e >= 2:
            runs.append((s, e))
    return runs


def run_construction(w, p):
    m = len(p)
    runs = maximal_runs(w, p)
    if not runs:
        return (w,)
    seq = []
    cut = 0  # start of the current u
    for idx, (s, e) in enumerate(runs):
        u_end = s + m  # end of the first p of this run
        seq.append(w[cut:u_end])
        seq.append(e - 2)
        cut = s + (e - 1) * m  # start of the last p of this run
    seq.append(w[cut:])
    return tuple(seq)


def reduced(seq, p):
    k = k_of(seq)
    return all(seq[2 * i] != p for i in range(1, k))


def check_word(w, p, fails):
    adm = admissible(w, p)
    kmin = min(k_of(s) for s in adm)
    mins = [s for s in adm if k_of(s) == kmin]
    nf = mins[0] if len(mins) == 1 else None
    if len(mins) != 1:
        fails['H1'].append((w, p, mins))
        return adm
    rc = run_construction(w, p)
    if rc != nf:
        fails['H2'].append((w, p, nf, rc))
    for s in adm:
        if (k_of(s) == kmin) != reduced(s, p):
            fails['H3'].append((w, p, s))
    lam = sum(nf[1::2])
    if len(adm) != 2 ** lam:
        fails['H4'].append((w, p, len(adm), lam))
    return adm


def words(alpha, n):
    for t in itertools.product(alpha, repeat=n):
        yield ''.join(t)


def least_period(w):
    for q in range(1, len(w) + 1):
        if all(w[i] == w[i + q] for i in range(len(w) - q)):
            return q


def exp_of(w):
    best = 0
    for i in range(len(w)):
        for q in range(1, len(w) - i + 1):
            e = 1
            while w[i + e * q:i + (e + 1) * q] == w[i:i + q]:
                e += 1
            best = max(best, e)
    return best


def tower_exists(w, h):
    """Brute force over border choices (x_1..x_{h-1}, with repetition)."""
    n = len(w)
    borders = [b for b in range(n) if w[:b] == w[n - b:]]  # |x| < |w|
    for choice in itertools.combinations_with_replacement(borders, h - 1):
        if sum(n - b for b in choice) <= n:
            return True
    return False


def main():
    t0 = time.time()
    fails = {k: [] for k in ['H1', 'H2', 'H3', 'H4', 'H5', 'H6', 'H7']}
    stats = {}
    # H6: Example 12.1.5 as printed
    p = 'aba'
    w = 'ab' + p * 5 + 'ba' + p * 4 + 'ba'
    adm = admissible(w, p)
    kmin = min(k_of(s) for s in adm)
    mins = [s for s in adm if k_of(s) == kmin]
    printed = ('ababa', 3, 'ababa', 3, 'ababa')
    print('H6 example 12.1.5: w =', w, 'len', len(w))
    print('   minimal admissible:', mins, 'runs:', maximal_runs(w, p), 'admissible count:', len(adm))
    if mins != [printed]:
        fails['H6'].append(mins)
    check_word(w, p, fails)
    # F1
    prims2 = [q for n in range(1, 5) for q in words('ab', n) if is_primitive(q)]
    n_pairs = 0
    maxk = 0
    for n in range(0, 15):
        for w in words('ab', n):
            for p in prims2:
                adm = check_word(w, p, fails)
                n_pairs += 1
                maxk = max(maxk, max(k_of(s) for s in adm))
    stats['F1 pairs'] = n_pairs
    stats['F1 primitive p'] = len(prims2)
    stats['F1 max k over admissible'] = maxk
    # F2
    n_pairs = 0
    for n in range(0, 10):
        for w in words('abc', n):
            for p in ['a', 'ab', 'aba', 'abc', 'aab']:
                check_word(w, p, fails)
                n_pairs += 1
    stats['F2 pairs'] = n_pairs
    # H5 towers
    n_tw = 0
    for n in range(1, 13):
        for w in words('ab', n):
            per = least_period(w)
            ex = exp_of(w)
            for h in range(2, n + 2):
                t = tower_exists(w, h)
                n_tw += 1
                if t != ((h - 1) * per <= n):
                    fails['H5'].append((w, h, 'criterion'))
                if t and ex < h - 1:
                    fails['H5'].append((w, h, 'lemma 12.1.4'))
            if ex < n // per:
                fails['H5'].append((w, 'exp >= floor(n/per)'))
    stats['H5 (word, h) pairs'] = n_tw
    # H7
    n7 = 0
    for alpha, top in (('ab', 8), ('abc', 5)):
        for n in range(1, top + 1):
            for p in words(alpha, n):
                if not is_primitive(p):
                    continue
                n7 += 1
                occ = [i for i in range(len(p) + 1) if (p + p)[i:i + len(p)] == p]
                if occ != [0, len(p)]:
                    fails['H7'].append(p)
    stats['H7 primitive words'] = n7
    for k, v in stats.items():
        print(k, v)
    bad = False
    for k in sorted(fails):
        print(k, 'PASS' if not fails[k] else 'FAIL %d e.g. %r' % (len(fails[k]), fails[k][:3]))
        bad |= bool(fails[k])
    print('cpu-wall seconds %.1f' % (time.time() - t0))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
