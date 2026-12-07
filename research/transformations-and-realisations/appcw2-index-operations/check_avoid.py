"""H7 (Problem 2.7.3): the avoidance automaton of a finite set I accepts exactly
the words having no factor in I. All sets I of 1..3 words of length 1..4 over
{a, b}, compared on every word of length <= 9 (R3)."""
import itertools
from ops import avoidance_automaton, accepts, words

alphabet = "ab"
cands = [w for w in words(alphabet, 4) if w]
W = list(words(alphabet, 9))
sets = fails = 0
max_states = 0
for r in (1, 2, 3):
    for I in itertools.combinations(cands, r):
        sets += 1
        d, states = avoidance_automaton(set(I), alphabet)
        total = sum(len(w) for w in I)
        max_states = max(max_states, len(states) - (total + 1))
        for w in W:
            if accepts(d, w) != (not any(u in w for u in I)):
                fails += 1
                print("FAIL", I, w)
                break
print(f"sets {sets}, words per set {len(W)}, failures {fails}")
print(f"max (states - (total length of I + 1)) = {max_states}  (<= 0 means states <= ||I|| + 1)")
print("RESULT", "no failures" if not fails else "failures")
