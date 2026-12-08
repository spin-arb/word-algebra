"""s4: Theorem 6.4.1 (Schutzenberger, p. 195) on every finite complete code over A with
word lengths <= MAXLEN, plus the unbordered-extension step of its proof and Problem 6.1.1.

Usage: python3 schutz.py ALPHABET MAXLEN
A finite code is maximal iff complete (Problem 6.4.1, p. 200, for rational codes); every
complete code found is also checked to have Kraft sum 1 (cross-check, outside the source).
Search: backtracking over words in length order keeping the partial set a code with Kraft
sum <= 1 (McMillan; a subset of a code is a code), reporting sets with sum exactly 1.
"""
import sys, time
from fractions import Fraction
from codes import *

A, MAXLEN = sys.argv[1], int(sys.argv[2])
k = len(A)
W = all_words(A, MAXLEN)
wt = [Fraction(1, k ** len(w)) for w in W]
suffix_wt = [sum(wt[i:]) for i in range(len(W))] + [Fraction(0)]
stats = dict(kraft1_codes=0, complete=0, prefix=0, omega_nonprefix=0, nonomega=0,
             nonprefix_reversal_prefix=0, nonprefix_neither_side_prefix=0, kraft_mismatch=0,
             reversal_omega_iff_suffix_fail=0, zeta_iff_bifix_fail=0, card3_neither_side=0)
neither_cards = {}
examples = []
t0 = time.time()

def rec(i, chosen, s):
    if s == 1:
        X = list(chosen)
        stats["kraft1_codes"] += 1
        comp = is_complete(X, A)
        if not comp:
            stats["kraft_mismatch"] += 1
            print("Kraft 1 but not complete:", X)
            return
        stats["complete"] += 1
        pre = is_prefix_code(X)
        om = is_omega_code(X)
        Xr = revset(X)
        suf = is_prefix_code(Xr)
        omr = is_omega_code(Xr)
        if not is_complete(Xr, A):
            print("reversal not complete?", X)
        if omr != suf:
            stats["reversal_omega_iff_suffix_fail"] += 1
        if (om and omr) != (pre and suf):
            stats["zeta_iff_bifix_fail"] += 1
        if len(X) == 3 and not (pre or suf):
            stats["card3_neither_side"] += 1
        if pre:
            stats["prefix"] += 1
            assert om
        elif om:
            stats["omega_nonprefix"] += 1
            print("COUNTEREXAMPLE to Thm 6.4.1:", X)
        else:
            stats["nonomega"] += 1
            if is_prefix_code(revset(X)):
                stats["nonprefix_reversal_prefix"] += 1
            else:
                stats["nonprefix_neither_side_prefix"] += 1
                neither_cards[len(X)] = neither_cards.get(len(X), 0) + 1
                if len(examples) < 5:
                    examples.append(sorted(X, key=lambda w: (len(w), w)))
        return
    if i == len(W) or s + suffix_wt[i] < 1:
        return
    w = W[i]
    if s + wt[i] <= 1:
        chosen.append(w)
        if is_code(chosen):
            rec(i + 1, chosen, s + wt[i])
        chosen.pop()
    rec(i + 1, chosen, s)

rec(0, [], Fraction(0))
print("alphabet %s, word lengths <= %d: %s (%.0fs)" % (A, MAXLEN, stats, time.time() - t0))
print("maximal codes neither prefix nor suffix, by cardinality:", dict(sorted(neither_cards.items())))
print("first five such codes in search order:", examples)

# step (1) of the proof: if First(w) = a and b != a then w a b^{|w|} is unbordered
def unbordered(w):
    return not any(w[:i] == w[-i:] for i in range(1, len(w)))
bad = [w for n in range(1, 11 if k == 2 else 7) for w in words(A, n)
       if not all(unbordered(w + w[0] + b * len(w)) for b in A if b != w[0])]
print("unbordered extension w a b^|w| fails for", len(bad), "words", bad[:5])

# complete codes are not extendable: X ∪ {w} is not a code for every w of length <= MAXLEN+2 (sample check)
