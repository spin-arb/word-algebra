"""C3: Lemma 3.3.2 witnesses (acow-ms p. 110) on finite prefixes; uses the C helper findpat.c
(compile: gcc -O2 -o /tmp/findpat findpat.c)."""
import subprocess, sys
FP = sys.argv[1] if len(sys.argv) > 1 else "/tmp/findpat"

def fix(morph, a, L):
    w = a
    while len(w) < L:
        w = "".join(morph[c] for c in w)
    return w

def img(morph, w):
    return "".join(morph[c] for c in w)

def find(p, w):
    return subprocess.run([FP, p], input=w, capture_output=True, text=True).stdout.strip()

tm = fix({"a": "ab", "b": "ba"}, "a", 3000)[:3000]
u = fix({"a": "aab", "b": "bba"}, "a", 3000)[:3000]
mu = {"a": "abc", "b": "ac", "c": "b"}
mw = fix(mu, "a", 2000)
psi = {"a": "aaa", "b": "bbb", "c": "ababab"}
chi = {"a": "aa", "b": "aba", "c": "abbb"}
v1 = img(psi, mw)[:2000]
v2 = img(chi, mw)[:2000]
cases = [("Thue-Morse", tm, ["aaa", "ababa"]), ("u = nu^w(a)", u, ["ababba", "aababb"]),
         ("psi(mu^w(a))", v1, ["abaab"]), ("chi(mu^w(a))", v2, ["aabba"])]
for name, w, ps in cases:
    for p in ps:
        print(f"{name:14} |prefix|={len(w)} pattern {p}: {find(p, w)}")
# mu^w(a) square-free (Prop 3.1.1 premise) on the prefix used
print("mu^w(a) prefix", len(mw), "square:", find("aa", mw[:1000]), "(first 1000 letters)")

def squares(w, maxper):
    S = set()
    n = len(w)
    for per in range(1, maxper + 1):
        for i in range(n - 2 * per + 1):
            if w[i:i + per] == w[i + per:i + 2 * per]:
                S.add(w[i:i + per])
    return S

Su = squares(u[:1500], 300)
bad = sorted({x for x in Su if len(x) % 3 and x not in ("a", "b")}, key=len)
print("u squares (prefix 1500, period <= 300): roots of length not divisible by 3, other than a, b:", bad[:10], "count", len(bad))
Sv = squares(v1[:1500], 300)
print("psi(mu^w(a)) square roots (prefix 1500, period <= 300):", sorted(Sv, key=lambda s: (len(s), s)),
      "printed: a b aa ab ba bb baba")
Sw = squares(v2[:1500], 60)
print("chi(mu^w(a)) square root lengths (prefix 1500, period <= 60):", sorted({len(x) for x in Sw}))

def sync(morph, base, w, minlen, maxlen):
    """For each factor x of w with minlen <= |x| <= maxlen, count the triples (s, y, p) with
    x = s morph(y) p, d y e a factor of base, s proper suffix of morph(d), p proper prefix of morph(e).
    y may be empty (then d e is a two-letter factor of base)."""
    fb = set()
    B = base[:600]
    for i in range(len(B)):
        for j in range(i + 2, min(len(B), i + 2 + maxlen) + 1):
            fb.add(B[i:j])
    letters = sorted(morph)
    viol = 0
    checked = 0
    facs = set()
    for i in range(len(w) - maxlen):
        for L in range(minlen, maxlen + 1):
            facs.add(w[i:i + L])
    for x in facs:
        trip = set()
        for f in fb:
            d, y, e = f[0], f[1:-1], f[-1]
            my = img(morph, y)
            if len(my) > len(x):
                continue
            for k in range(len(x) - len(my) + 1):
                if x[k:k + len(my)] != my:
                    continue
                s, pp = x[:k], x[k + len(my):]
                if len(s) < len(morph[d]) and morph[d].endswith(s) and len(pp) < len(morph[e]) and morph[e].startswith(pp):
                    trip.add((s, y, pp))
        checked += 1
        if len(trip) != 1:
            viol += 1
    return checked, viol

c, vv = sync(psi, mw, v1[:400], 7, 14)
print(f"psi synchronisation, factors of length 7..14 of the first 400 letters: {c} factors, {vv} without a unique triple")
c, vv = sync(chi, mw, v2[:400], 5, 12)
print(f"chi synchronisation, factors of length 5..12 of the first 400 letters: {c} factors, {vv} without a unique triple")
c, vv = sync(psi, mw, v1[:400], 6, 6)
print(f"psi sharpness, factors of length 6: {c} factors, {vv} without a unique triple")
c, vv = sync(chi, mw, v2[:400], 4, 4)
print(f"chi sharpness, factors of length 4: {c} factors, {vv} without a unique triple")
