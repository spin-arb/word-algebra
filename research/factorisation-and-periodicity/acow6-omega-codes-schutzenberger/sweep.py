"""s2: exhaustive finite checks of sec. 6.3 (pp. 184-194) and Problems 6.1.1, 6.3.5.

Usage: python3 sweep.py ALPHABET MAXTOTAL CARD
Enumerates every set X of CARD distinct nonempty words over ALPHABET with total length
Lg(X) <= MAXTOTAL, and checks, on the codes among them:
  M   three omega-code implementations agree (codes.py (i), (ii); certified-free-hulls)
  C14 Card 3: X or reversal is an omega-code                       (Corollary 6.3.14)
  P15 Card 3: at most one infinite word with two factorisations     (Proposition 6.3.15)
      starting with distinct words; and the u^{-1}Xu reduction of its proof
  H   under Hypothesis 6.3.7: x proper prefix of y; Amb_X = Pref(sigma) (Prop 6.3.9),
      sigma = the unique ambiguous infinite word; X* closed under ∧ up to length 12 (via adjacent pairs in lexicographic order)
      (Lemma 6.3.10); sigma != t^w for t in X+ (Lemma 6.3.11); if the reversal also
      satisfies 6.3.7, sigma_X and sigma_X~ purely periodic (Lemma 6.3.12)
  P6  Card(Alph) = Card - 1, Alph = First = Last: X or reversal omega (Prop 6.3.6)
  T4  code, neither X nor reversal omega: zeta-hull base has Card <= Card(X) - 2 (Thm 6.3.4)
  many  (informative) Card != 3 non-omega codes with >= 2 ambiguous infinite words
  S5  Card 2: Amb_X = Pref(xy ∧ yx)                                    (Problem 6.3.5)
"""
import sys, os, time
from itertools import combinations
from codes import *
from codes import _nfa_has_cycle
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "../../equations-and-constraints/certified-free-hulls"))
import hulls

A, MAXT, CARD = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
LCPLEN = 12
cnt = {k: 0 for k in "sets codes M C14 P15 P15red H P6 T4 S5 nonomega many".split()}
fails = []

def fail(tag, X, info=""):
    fails.append((tag, sorted(X), info))
    print("FAIL", tag, sorted(X), info, flush=True)

W = all_words(A, MAXT - (CARD - 1))
W.sort(key=len)

def gen(start, chosen, lg):
    if len(chosen) == CARD:
        yield chosen
        return
    for i in range(start, len(W)):
        w = W[i]
        if lg + len(w) + (CARD - len(chosen) - 1) * len(w) > MAXT:
            break  # words sorted by length; remaining ones at least as long
        yield from gen(i + 1, chosen + [w], lg + len(w))

def check_hyp(X):
    """Hypothesis 6.3.7 checks; X a code, not omega, Card(First) = Card - 1."""
    same = [(x, y) for x in X for y in X if x != y and x[0] == y[0]]
    pair = sorted(same, key=lambda p: (len(p[0]), p))[0]
    x, y = pair if len(pair[0]) <= len(pair[1]) else pair[::-1]
    if not y.startswith(x) or x == y:
        fail("H:x<y", X, (x, y)); return None
    s, d = amb_automaton(set(X), x, y)
    br, inf, wd = subset_chain(s, d)
    if br or not inf:
        fail("H:6.3.9", X, (br, inf)); return None
    k, wd2 = ambiguous_infinite_words(X)
    sig = normalise_up(*wd)
    if k != "one" or normalise_up(*wd2) != sig:
        fail("H:sigma", X, (k, wd, wd2)); return None
    # every pairwise lcp of a set is the lcp of some lexicographically adjacent pair
    S = sorted(star_words(X, LCPLEN))
    for u, v in zip(S, S[1:]):
        if not in_star(lcp(u, v), X):
            fail("H:6.3.10", X, (u, v)); return None
    pre, per = sig
    if pre == "" and some_power_in_star(per, X):
        fail("H:6.3.11", X, sig); return None
    return sig

t0 = time.time()
for X in gen(0, [], 0):
    cnt["sets"] += 1
    if not is_code(X):
        continue
    cnt["codes"] += 1
    om = is_omega_code(X)          # asserts (i) == (ii)
    Xr = revset(X)
    omr = is_omega_code(Xr)
    if hulls.is_omega_code(X) != om or hulls.is_omega_code(list(Xr)) != omr:
        fail("M", X)
    cnt["M"] += 1
    if not om:
        cnt["nonomega"] += 1
    if not om and CARD != 3:
        if ambiguous_infinite_words(X)[0] == "many":
            cnt["many"] += 1
    if CARD == 3:
        cnt["C14"] += 1
        if not (om or omr):
            fail("C14", X)
        k, wd = ambiguous_infinite_words(X)
        cnt["P15"] += 1
        if k == "many" or (k == "none") != om:
            fail("P15", X, k)
        if not om and len(first(X)) == 1:
            cnt["P15red"] += 1
            u = lcp(lcp(X[0] * 40, X[1] * 40), X[2] * 40)
            mins = min(len(X[0]) + len(X[1]), len(X[1]) + len(X[2]), len(X[0]) + len(X[2]))
            ok = 0 < len(u) < mins and all((x + u).startswith(u) for x in X)
            if ok:
                Xp = {(x + u)[len(u):] for x in X}
                ok = len(Xp) == 3 and is_code(Xp) and not is_omega_code(Xp) and len(first(Xp)) == 2
                if ok:
                    kp, wdp = ambiguous_infinite_words(Xp)
                    th = normalise_up(*wd)
                    ok = kp == "one" and normalise_up(u + wdp[0], wdp[1]) == th
            if not ok:
                fail("P15red", X, u)
    if not om and len(first(X)) == len(X) - 1:
        cnt["H"] += 1
        sig = check_hyp(X)
        if sig is not None and not omr and len(first(Xr)) == len(X) - 1:
            sigr = check_hyp(sorted(Xr))
            if sigr is not None and (sig[0] != "" or sigr[0] != ""):
                fail("H:6.3.12", X, (sig, sigr))
    if len(alph(X)) == len(X) - 1 and alph(X) == first(X) == last(X):
        cnt["P6"] += 1
        if not (om or omr):
            fail("P6", X)
    if not om and not omr:
        cnt["T4"] += 1
        Y, _ = hulls.hull(X, "zeta")
        if len(Y) > len(X) - 2:
            fail("T4", X, Y)
    if CARD == 2:
        cnt["S5"] += 1
        x, y = X
        s, d = amb_automaton(set(X), x, y)
        if not _nfa_has_cycle(s, d):
            got = amb_words(X, x, y, len(d) + 2)
            m = lcp(x + y, y + x)
            want = {m[:i] for i in range(len(m) + 1)}
            if got != want:
                fail("S5", X, (sorted(got), m))
        else:
            fail("S5:infinite", X)
print("domain: alphabet %s, Card %d, total length <= %d; %.0fs" % (A, CARD, MAXT, time.time() - t0))
print("counts:", cnt)
print("failures:", len(fails))
