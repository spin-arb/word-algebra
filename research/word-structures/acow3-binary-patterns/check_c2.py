"""C2: Theorem 3.3.3 (acow-ms pp. 110-111), finite part, over all words on {a,b} of length <= 6."""
import itertools, subprocess, pat
AV = "/tmp/avoid"  # gcc -O2 -o /tmp/avoid avoid.c

def c_avoiders(p, cap):
    out = subprocess.run([AV, "2", p, str(cap), "200"], capture_output=True, text=True).stdout.split()
    return out[0] == "finite", int(out[1].split("=")[1]), int(out[2].split("=")[1])

UNAV = {"", "a", "b", "ab", "ba", "aba", "bab"}
IDX3 = set("aa bb aab abb baa bba aaba aabb abaa abab abba baab baba babb bbaa bbab "
           "aabaa aabab ababb babaa bbaba bbabb".split())
L332 = ["aaa", "ababa", "ababba", "aababb", "abaab", "aabba"]
L332M = sorted(set(L332) | {x[::-1] for x in L332})
assert len(IDX3) == 22
res = {}
for n in range(0, 7):
    for t in itertools.product("ab", repeat=n):
        p = "".join(t)
        red = pat.reducible(p)
        div = [q for q in L332M if pat.divides(q, p)]
        if red:
            unav2 = True
        else:
            fin, cnt, mx = c_avoiders(p, 200000)
            unav2 = fin if fin else "unknown"
        res[p] = (red, unav2, div)
unavoidable = {p for p, r in res.items() if r[0]}
two_unav_avoidable = {p for p, r in res.items() if not r[0] and r[1] is True}
unknown = {p for p, r in res.items() if r[1] == "unknown"}
print("unavoidable (Zimin) =", sorted(unavoidable, key=lambda s: (len(s), s)))
print("  equals printed 7:", unavoidable == UNAV)
print("avoidable and 2-unavoidable:", len(two_unav_avoidable))
print("  equals printed 22:", two_unav_avoidable == IDX3,
      "missing", sorted(IDX3 - two_unav_avoidable), "extra", sorted(two_unav_avoidable - IDX3))
print("search unknown (cap hit):", sorted(unknown))
len6 = [p for p in res if len(p) == 6]
nodiv6 = [p for p in len6 if not res[p][2]]
print("length 6 patterns:", len(len6), "not divisible by a Lemma 3.3.2 pattern or mirror:", nodiv6)
rest = [p for p in res if len(p) <= 5 and p not in UNAV and p not in IDX3]
nodiv = [p for p in rest if not res[p][2]]
print("length <=5 avoidable outside the 22:", len(rest), "not divisible:", nodiv)
# all 2-unavoidable checks, independent of divisibility
bad = [p for p in rest + len6 if res[p][1] is True]
print("2-unavoidable among the 'index 2' patterns:", bad)
# each of the 22 is divisible by aa or bb (so 3-avoidable via a square-free ternary word)
print("each of the 22 divisible by aa:", all(pat.divides("aa", p) for p in IDX3))
# the 22 = Lemma 3.3.1 list closed under mirror and renaming
L331 = ["aa", "aab", "aaba", "abba", "aabb", "abab", "aabaa", "aabab"]
sw = str.maketrans("ab", "ba")
clos = set()
for q in L331:
    for x in (q, q[::-1]):
        clos |= {x, x.translate(sw)}
print("Lemma 3.3.1 closed under mirror and a<->b equals the 22:", clos == IDX3)
# l_{n,k} from the classification
def ell(vars_, k_ok):
    # least l such that every pattern with exactly the given variables of length >= l (checked to 6) is in k_ok
    for l in range(1, 7):
        if all(k_ok(p) for p in res if len(p) >= l and set(p) == set(vars_)):
            return l
print("l_{1,2} =", ell("a", lambda p: not p in UNAV and p not in IDX3),
      " l_{2,2} =", ell("ab", lambda p: p not in UNAV and p not in IDX3),
      " l_{2,3} =", ell("ab", lambda p: p not in UNAV))
