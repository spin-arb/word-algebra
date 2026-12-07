"""Cross-check thresholds.py's dv_suffix against a brute force over all
compositions, on all words up to a length; then re-verify the witnesses of
the dv runs factor by factor (R3)."""
import sys, re, glob
from itertools import product
from sesq import compositions, is_nseq, is_lyndon, is_ndivision, has_power
sys.argv = ["x", "dv", "2", "3", "3"]
import importlib.util
spec = importlib.util.spec_from_file_location("t", "thresholds.py")
src = open("thresholds.py").read().split("best, wit, nodes")[0]
ns = {}
exec(src, ns)
dv_suffix = ns["dv_suffix"]


def brute_has_dv(s, n):
    for i in range(len(s)):
        for j in range(i + n, len(s) + 1):
            for c in compositions(s[i:j], n):
                if is_nseq(c) and all(map(is_lyndon, c)) and \
                        all(c[t] > c[t + 1] for t in range(n - 1)):
                    return True
    return False


def fast_has_dv(s, n):
    return any(dv_suffix(s[:j], n) for j in range(1, len(s) + 1))

mism = 0; tot = 0
for A, Lmax in (("ab", 13), ("abc", 8)):
    for n in (2, 3, 4):
        for L in range(1, Lmax + 1):
            for t in product(A, repeat=L):
                s = "".join(t); tot += 1
                if brute_has_dv(s, n) != fast_has_dv(s, n):
                    mism += 1
                    if mism < 5: print("MISMATCH", s, n)
print(f"dv detector vs brute force: {tot} (word,n) pairs, mismatches={mism}")

for f in sorted(glob.glob("runs/dv_*.txt")):
    head, wl = open(f).read().splitlines()[:2]
    k, n, p = (int(re.search(r"\b%s=(\d+)" % x, head).group(1)) for x in "knp")
    w = wl.split()[1] if len(wl.split()) > 1 else ""
    pw = any(has_power(w[:j], p) for j in range(1, len(w) + 1))
    print(f"{f}: witness length {len(w)}, has {p}-power: {pw}, "
          f"has DV-{n} factor (brute): {brute_has_dv(w, n)}")
