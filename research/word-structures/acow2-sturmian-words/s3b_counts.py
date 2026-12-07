"""S3b: rerun of Prop 2.2.12, 2.2.15, Cor 2.2.16 with the pair-generation bound fixed.
s3_standard.py generated standard pairs with |x|+|y| <= 60; a standard word of length m is a
component of a pair of total length < 2m, so its counts are complete only for m <= 30 (standard)
and m + 2 <= 30 (central). This run uses |x|+|y| <= 2*42."""
from fractions import Fraction as Fr
from sturm import *
LIM = 84
pairs, fr = {("0", "1")}, [("0", "1")]
while fr:
    x, y = fr.pop()
    for nx, ny in ((x, x + y), (y + x, y)):
        if len(nx) + len(ny) <= LIM and (nx, ny) not in pairs:
            pairs.add((nx, ny)); fr.append((nx, ny))
std = {w for p in pairs for w in p}
fails, cnt = [], {}
def note(k, ok, info=""):
    cnt[k] = cnt.get(k, 0) + 1
    if not ok: fails.append((k, info))
def z(hh, m): return lower(Fr(hh, m), 0, m)[1:-1]
for m in range(2, 41):
    for hh in range(1, m):
        if gcd(hh, m) != 1: continue
        zz = z(hh, m)
        k = next(k for k in range(1, m) if (k * hh) % m == 1); l = m - k
        per = set(periods(zz)) | set(range(m - 1, m + 2))
        note("Prop 2.2.12", (zz + "01") in std and k in per and l in per, (hh, m))
        sw = [w for w in std if len(w) == m and h(w) == hh]
        note("Prop 2.2.15", sorted(sw) == sorted([zz + "10", zz + "01"]), (hh, m, sw))
    note("Cor 2.2.16 standard 2phi(m)", len([w for w in std if len(w) == m]) == 2 * phi(m), m)
    note("Cor 2.2.16 central phi(m+2)", len([w for w in std if len(w) == m + 2 and w[-2:] == "01"]) == phi(m + 2), m)
for k, v in cnt.items(): print(f"{k}: {v} cases")
print("FAILURES", len(fails), fails[:10])
