"""R7: AvoidPattern (Ochem-Pinlou sec. 4.1-4.2) and the Lemma 4 decoder, executed."""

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

# R7: AvoidPattern (sec. 4.1-4.2) and the decoder of Lemma 4, for doubled patterns; letters as '0'/'1'
def avoid_pattern(V, p):
    vs = sorted(set(p)); k = len(vs)            # an arbitrary fixed order of the variables
    cnt = {v: p.count(v) for v in vs}
    w = ""; D = []; Ls = []; Xs = []
    for x in V:
        w += x
        hit = None
        for ell in range(len(p), len(w) + 1):
            img = occurs_at_suffix(w, p, ell)
            if img: hit = (ell, img); break
        if not hit:
            D.append("0")
        else:
            ell, img = hit
            lens = [len(img[v]) for v in vs]
            Lset = tuple(sum(lens[:j + 1]) for j in range(k - 1))
            X = "".join(img[v] for v in vs); assert len(X) <= ell // 2
            X = X + "0" * (ell // 2 - len(X))
            D.append("0" + "1" * ell); Ls.append(Lset); Xs.append(X)
            w = w[:len(w) - ell]
    return "".join(D), Ls, Xs, w

def decode(D, Ls, Xs, w, p):
    vs = sorted(set(p)); k = len(vs); cnt = {v: p.count(v) for v in vs}
    D = list(D); Ls = list(Ls); Xs = list(Xs); V = []
    while D:
        if D[-1] == "0":
            D.pop(); V.append(w[-1]); w = w[:-1]
        else:
            ell = 0
            while D[-1] == "1": D.pop(); ell += 1
            assert D.pop() == "0"
            Lset = Ls.pop(); X = Xs.pop()
            lens = ([Lset[0]] + [Lset[j] - Lset[j - 1] for j in range(1, k - 1)]) if k > 1 else []
            rest = ell - sum(cnt[vs[j]] * lens[j] for j in range(k - 1))
            assert rest % cnt[vs[-1]] == 0; lens.append(rest // cnt[vs[-1]])
            img = {}; pos = 0
            for j, v in enumerate(vs): img[v] = X[pos:pos + lens[j]]; pos += lens[j]
            f = "".join(img[x] for x in p); assert len(f) == ell
            V.append(f[-1]); w = w + f[:-1]
    return "".join(reversed(V)), w

# printed example (k = 3, p = ACBBCBBABCAB, V of 26 letters), steps 24-25
p = "ACBBCBBABCAB"
V = "00100110011100110111000110"
D24, L24, X24, w24 = avoid_pattern(V[:24], p)
say("R7 example step 24: w =", w24, "D = 0^%d" % len(D24) if set(D24) == {"0"} else D24, "L =", L24)
D25, L25, X25, w25 = avoid_pattern(V[:25], p)
say("R7 example step 25: w =", w25, "D =", "0^%d 1^%d" % (D25.index("1"), D25.count("1")), "L =", L25, "X =", X25)
# paper: w25 = 0010, L = [{2,3}], X = [0111000000], D = 0^25 1^21
say("R7 printed values reproduced:", w25 == "0010" and L25 == [(2, 3)] and X25 == ["0111000000"] and D25 == "0" * 25 + "1" * 21)
# roundtrip on random inputs for several doubled patterns
rng = random.Random(3); fails = 0; runs = 0; erased = 0
for p in ("AA", "ABAB", "AABB", "ABBA", "AABBA", "ABCABC", "ABCCBA", "ACBBCBBABCAB"):
    for _ in range(60):
        V = "".join(rng.choice("01") for _ in range(rng.randint(1, 120)))
        D, Ls, Xs, w = avoid_pattern(V, p)
        V2, w0 = decode(D, Ls, Xs, w, p)
        runs += 1; erased += len(Ls)
        if V2 != V or w0 != "": fails += 1
        if contains(w, p): fails += 1
say(f"R7 decode(AvoidPattern(V)) == V and output avoids p: {runs} runs over 8 doubled patterns, {erased} erasures, failures {fails}")
open("runs/r7.out", "w").write("\n".join(out) + "\n")
