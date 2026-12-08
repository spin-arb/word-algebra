"""R5 (Claim 1, exhaustive for k <= 3) and R6 (the k <= 3 base cases of Theorem 2 against verdicts on master).
Patterns in first-occurrence normal form over a, b, c, d."""
import csv, sys
from itertools import product
ROOT = "../acow3-ternary-pattern-indices/final.tsv"
RESID = {"ababcbc", "abacbbc", "abbacbc", "abbcabc", "abbccab", "abcabbc", "abccaab"}  # law.ternary-pattern-residual-indices: index 2

def norm(p):
    m = {}; out = []
    for ch in p:
        if ch not in m: m[ch] = "abcd"[len(m)]
        out.append(m[ch])
    return "".join(out)

def patterns(nvars, L):
    seen = set()
    for t in product(range(nvars), repeat=L):
        s = norm("".join("abcd"[i] for i in t))
        if s not in seen:
            seen.add(s); yield s

# index table on master
IDX3 = {}
for r in csv.DictReader(open(ROOT), delimiter="\t"):
    IDX3[r["pattern"]] = r["index"]
BIN3 = {"aa", "aab", "abb", "aaba", "abaa", "abba", "aabb", "abab", "aabaa", "aabab", "ababb"}
BININF = {"a", "ab", "aba"}
def index(p, use_resid=True):
    """known index of a normalised pattern, or None if not decided on master."""
    v = len(set(p))
    if v == 1:
        return "inf" if len(p) == 1 else ("3" if len(p) == 2 else "2")
    if v == 2:
        return "inf" if p in BININF else ("3" if p in BIN3 else "2")
    if v == 3 and p in IDX3:
        x = IDX3[p]
        if x == "2 or 3":
            return "2" if (use_resid and p in RESID) else "2or3"
        return x
    return None

def factors(p):
    for i in range(len(p)):
        for j in range(i + 1, len(p) + 1):
            yield norm(p[i:j])

out = []
def say(*a):
    s = " ".join(str(z) for z in a); print(s); out.append(s)

# sanity: final.tsv covers every 3-variable pattern of length 3..7
for L in range(3, 8):
    pats = [p for p in patterns(3, L) if len(set(p)) == 3]
    say(f"census coverage L={L}: 3-variable patterns {len(pats)}, in final.tsv {sum(p in IDX3 for p in pats)}")

# R5: Claim 1
def doubled(p): return all(p.count(c) >= 2 for c in set(p))
def balanced(p):
    if not doubled(p): return False
    h = len(p) // 2
    return all(c in p[:h] and c in p[len(p) - h:] for c in set(p))
for f in (2, 3):
    for k in (1, 2, 3):
        L = f * 2**(k - 1); n = 0; bad = []
        for p in patterns(k, L):
            n += 1
            ok = any(balanced(norm(p[i:j])) and (j - i) >= f * 2**(len(set(p[i:j])) - 1)
                     for i in range(L) for j in range(i + 1, L + 1))
            if not ok: bad.append(p)
        say(f"R5 Claim 1 f={f} k<={k} length {L}: patterns {n}, without a balanced factor of length >= f*2^(k'-1): {len(bad)}", bad[:5])

# R6a: Theorem 2(a) k<=3 base: every pattern on <=3 variables of length 2^k' ... check exactly-3-variable length 8
for use_resid in (True, False):
    n = 0; bad = []
    for p in patterns(3, 8):
        if len(set(p)) != 3: continue
        n += 1
        if not any((index(q, use_resid) in ("2", "3", "2or3")) for q in factors(p)): bad.append(p)
    say(f"R6a (residual record {'used' if use_resid else 'not used'}) 3-variable patterns of length 8: {n}; without a factor of index <= 3 on master: {len(bad)}", bad[:5])

# R6b: Theorem 2(b) k<=3 base: every pattern on exactly 3 variables of length 12 has a 2-avoidable factor known on master
for use_resid in (True, False):
    n = 0; bad = []
    for p in patterns(3, 12):
        if len(set(p)) != 3: continue
        n += 1
        if not any(index(q, use_resid) == "2" for q in factors(p)): bad.append(p)
    say(f"R6b (residual record {'used' if use_resid else 'not used'}) 3-variable patterns of length 12: {n}; without a factor known 2-avoidable on master: {len(bad)}", bad[:8])

# beyond the theorem: lengths 8..11, how many 3-variable patterns lack a known 2-avoidable factor (expect R_3 = aabaacaabaa at 11)
for L in range(8, 12):
    bad = [p for p in patterns(3, L) if len(set(p)) == 3 and not any(index(q) == "2" for q in factors(p))]
    say(f"R6c 3-variable patterns of length {L} without a factor known 2-avoidable on master: {len(bad)}", bad[:6] if len(bad) <= 6 else bad[:3] + ["..."])
open("runs/basecases.out", "w").write("\n".join(out) + "\n")
