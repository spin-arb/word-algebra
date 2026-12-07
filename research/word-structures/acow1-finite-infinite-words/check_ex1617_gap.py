"""The unavoidable 4-sets that are not n-sections of the printed F_1..F_4 (Example 1.6.17,
acow-ms pp. 34-35), confirmed by the independent deciders D-P (periodic words, Prop. 1.6.6)
and D-D (derivations, Prop. 1.6.11), and a test of the candidate repair that adds the
families {aa, b*, (ab)*, babb} and {aa, b*, (ab)*, bbab} with their letter exchanges.
(A first candidate with ababa in place of (ab)* covered length <= 5 but left 48 sets
uncovered at length <= 6, such as {aa, abb, bbbb, ababab}: check_ex1617_gap_first_candidate.out.)"""
import itertools, sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
from check_structure import *

def uncovered(L):
    return [srt(X) for X in itertools.combinations(words(A, L), 4)
            if ac_unavoidable(set(X), A) and not is_section(X)]

t0 = time.time()
U5 = uncovered(5)
print(f"unavoidable 4-sets of words of length <= 5 with no section in printed F_1..F_4: {len(U5)}", flush=True)
for X in U5:
    print("  ", X, "D-P (periods <= 14):", p_unavoidable(set(X), A, 14), "D-D greedy:", d_greedy(set(X), A)[0],
          "minimal:", minimal_unavoidable(set(X), A), flush=True)

extra = [fam(["aa", "b*", "ab*", "babb"]), fam(["aa", "b*", "ab*", "bbab"])]
extra += [tuple((k, swap(u)) for k, u in f) for f in extra]
F[4] = F[4] + extra
for L in (5, 6):
    t1 = time.time()
    W = words(A, L)
    only_u = only_s = both = 0
    ex = []
    for X in itertools.combinations(W, 4):
        u = ac_unavoidable(set(X), A); s = is_section(X)
        if u and not s:
            only_u += 1; ex.append(srt(X))
        elif s and not u:
            only_s += 1; ex.append(("avoidable section",) + srt(X))
        both += u and s
    print(f"with the two candidate families: length <= {L}: unavoidable and a section {both}; "
          f"unavoidable but no section {only_u}; section but avoidable {only_s}; examples {ex[:6]} ({time.time()-t1:.0f}s)", flush=True)
