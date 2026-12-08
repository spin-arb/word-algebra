"""R4: independent re-check of certificates, sharing no code with cert.c.

For each certificate (pattern, morphism file, beta, n, source S and alpha):
 - (a) synchronizing, re-derived by substring search;
 - (b) for EVERY alpha+-free source word of length < L(q, beta), the image has no
   repetition of period >= n and exponent > beta (exact fractions; brute force);
 - (d) for every alpha+-free source word of length m = ceil((M-1)/q)+1 the image has
   no occurrence of the pattern, found by a backreference regular expression
   (any nonempty variable images), where M is taken from cert.c's output;
 - a long screening image h(t[:T]) for a backtracked alpha+-free t has no regex
   occurrence of the pattern (evidence only).
usage: python3 crosscheck.py PATTERN FILE NUM DEN N M [S AN AD]
"""
import re
import sys
from fractions import Fraction
from math import ceil


def max_exp_ok(x, n, beta):
    """no factor of period p >= n and length p + r with (p + r)/p > beta; the
    longest run r of agreements at distance p is computed for every p."""
    N, a, b = len(x), beta.numerator, beta.denominator
    for p in range(n, N):
        r = best = 0
        for i in range(p, N):
            r = r + 1 if x[i] == x[i - p] else 0
            if r > best:
                best = r
        if (p + best) * b > a * p:
            return False
    return True


def src_words(S, alpha, maxlen):
    """all alpha+-free words over range(S) of length 1..maxlen, by length."""
    out = {0: [""]}
    for l in range(1, maxlen + 1):
        out[l] = []
        for w in out[l - 1]:
            for c in "0123456789"[:S]:
                v = w + c
                ok = True
                for p in range(1, l):
                    r = 0
                    while l - 1 - r - p >= 0 and v[l - 1 - r] == v[l - 1 - r - p]:
                        r += 1
                    if Fraction(p + r, p) > alpha:
                        ok = False
                        break
                if ok:
                    out[l].append(v)
    return out


def regex_for(pat):
    seen, parts = {}, []
    for ch in pat:
        if ch in seen:
            parts.append("\\%d" % seen[ch])
        else:
            seen[ch] = len(seen) + 1
            parts.append("(.+)")
    return re.compile("".join(parts))


def main():
    pat, fn, num, den, n, M = sys.argv[1:7]
    S, an, ad = (int(v) for v in (sys.argv[7:10] or (3, 7, 4)))
    beta, alpha, n, M = Fraction(int(num), int(den)), Fraction(an, ad), int(n), int(M)
    H = [l.strip() for l in open(fn) if l.strip() and not l.startswith("#")][:S]
    q = len(H[0])
    assert all(len(h) == q for h in H)
    # (a)
    sync = True
    for a in range(S):
        for b in range(S):
            ab = H[a] + H[b]
            for c in range(S):
                for o in range(q + 1):
                    if ab[o:o + q] == H[c] and not ((o == 0 and a == c) or (o == q and b == c)):
                        sync = False
    # (b)
    L = max(2 * beta / (beta - alpha), Fraction(2 * (q - 1) * (2 * beta - 1)) / (q * (beta - 1)))
    lb = ceil(L) - 1
    m = ceil(Fraction(M - 1, q)) + 1
    words = src_words(S, alpha, max(lb, m))
    img = lambda w: "".join(H[int(c)] for c in w)
    allb = [w for l in range(1, lb + 1) for w in words[l]]
    k = int(__import__("os").environ.get("CC_SAMPLE", "0"))
    if k:  # sampled (b): seeded random subset, (R4 deviation: a full Python (b) is too slow for S = 4)
        import random
        random.seed(20261208)
        allb = random.sample(allb, min(k, len(allb)))
    nb = len(allb)
    bad_b = [w for w in allb if not max_exp_ok(img(w), n, beta)]
    # (d)
    rx = regex_for(pat)
    bad_d = [w for w in words[m] if rx.search(img(w))]
    print(f"{pat} q={q} beta={beta} n={n} S={S} alpha={alpha}: sync={sync} "
          f"(b) {nb} words len<={lb}, failures {len(bad_b)}; (d) {len(words[m])} words len {m}, occurrences {len(bad_d)}")
    print("PASS" if sync and not bad_b and not bad_d else "FAIL")


if __name__ == "__main__":
    main()
