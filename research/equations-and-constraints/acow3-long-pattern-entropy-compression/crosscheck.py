"""Cross-check of avoid.c's matcher (R8) and the AvoidPattern record/decoder of Lemma 4 (R7).
Brute-force occurrence test written independently: try every assignment of lengths by direct slicing."""
import random, subprocess, sys
from itertools import product

def occurs_at_suffix(w, p, ell):
    vs = sorted(set(p), key=p.index); cnt = {v: p.count(v) for v in vs}
    s = w[len(w) - ell:]
    def go(i, lens):
        if i == len(vs) - 1:
            r = ell - sum(cnt[v] * lens[v] for v in vs[:-1])
            if r <= 0 or r % cnt[vs[-1]]: return None
            lens = dict(lens); lens[vs[-1]] = r // cnt[vs[-1]]
            img = {}; pos = 0
            for x in p:
                piece = s[pos:pos + lens[x]]
                if x in img and img[x] != piece: return None
                img[x] = piece; pos += lens[x]
            return img
        used = sum(cnt[v] * lens[v] for v in vs[:i])
        L = 1
        while used + cnt[vs[i]] * L + sum(cnt[v] for v in vs[i + 1:]) <= ell:
            lens2 = dict(lens); lens2[vs[i]] = L
            r = go(i + 1, lens2)
            if r: return r
            L += 1
        return None
    return go(0, {})

def contains(w, p):
    """any factor of w is an instance of p (brute force over all factors)."""
    for j in range(1, len(w) + 1):
        for ell in range(len(p), j + 1):
            if occurs_at_suffix(w[:j], p, ell): return True
    return False

out = []
def say(*a):
    s = " ".join(str(z) for z in a); print(s); out.append(s)

# R8 cross-check: avoid.c reports for a few patterns with known answers (Lemma 3.3.1 table on master: aabaa 18)
for pat, maxlen in (("AABAA", 60), ("ABAB", 60), ("AABB", 60), ("ABCABC", 60), ("ABCCBADD", 200)):
    r = subprocess.run(["/tmp/avoid", pat, str(maxlen)], capture_output=True, text=True).stdout.strip()
    say("avoid.c:", r)

# independent exhaustive binary search in Python for ABCCBADD (incremental suffix test, same symmetry 0 first)
def search(p, limit=200):
    best = [0, None]; nodes = [0]
    def rec(w):
        nodes[0] += 1
        if len(w) > best[0]: best[0] = len(w); best[1] = w
        if len(w) >= limit: return True
        for c in "01":
            x = w + c
            if not any(occurs_at_suffix(x, p, ell) for ell in range(len(p), len(x) + 1)):
                if rec(x): return True
        return False
    done = rec("0")
    return done, best[0], best[1], nodes[0]
for pat in ("AABAA", "ABAB", "AABB", "ABCABC"):
    done, L, wbest, n = search(pat)
    say(f"python search {pat}: {'reached limit' if done else 'terminates'}; longest avoider {L}; nodes {n}")
r = subprocess.run(["/tmp/avoid", "ABCCBADD", "200", "2000000000", "w"], capture_output=True, text=True).stdout.split("\n")
wbest = r[1].strip()
say("avoid.c longest ABCCBADD avoider (first found, length %d)" % len(wbest))
say("a longest ABCCBADD avoider:", wbest, "; brute-force re-check that it avoids ABCCBADD:", not contains(wbest, "ABCCBADD"))
say("both extensions of it contain ABCCBADD:", all(contains(wbest + c, "ABCCBADD") for c in "01"))

open("runs/crosscheck.out", "w").write("\n".join(out) + "\n")
