"""Source examples of acow ch. 6, pp. 184-197, checked one by one (s1)."""
import sys
from codes import *

def show(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    return cond

ok = True
# Example 6.1.2 continued (p. 185): {a,ab,bb} code, not omega-code, reversal {a,ba,bb} omega-code
X = {"a", "ab", "bb"}
ok &= show("6.1.2c code, not omega, reversal omega", is_code(X) and not is_omega_code(X) and is_omega_code(revset(X)))
ok &= show("6.1.2c satisfies Prop 6.3.6 hypotheses", len(alph(X)) == len(X) - 1 and alph(X) == first(X) == last(X))
# Example 6.3.3 (p. 184)
X = {"ab", "ababbb", "bab"}
ok &= show("6.3.3 X zeta-code", is_zeta_code(X))
Y = {"ab", "ababbb", "bbbb"}
ok &= show("6.3.3 Y code but not zeta-code", is_code(Y) and not is_zeta_code(Y))
# the two factorisations of abab(bb)^w quoted: (ab,ab,bbbb,...) and (ababbb,bbbb,...)
ok &= show("6.3.3 quoted factorisations agree as words", ("ab"+"ab"+"bbbb"*8)[:30] == ("ababbb"+"bbbb"*8)[:30])
ok &= show("6.3.3 {ab,bb} zeta-code and Y ⊆ {ab,bb}*", is_zeta_code({"ab","bb"}) and all(in_star(y,{"ab","bb"}) for y in Y))
# Example 6.3.5 (p. 185)
X = {"a", "ab", "bbab", "bbbb"}
ok &= show("6.3.5 code, neither X nor reversal omega", is_code(X) and not is_omega_code(X) and not is_omega_code(revset(X)))
# the four quoted factorisations
ok &= show("6.3.5 ab^w factorisations", ("a"+"bbbb"*5)[:15] == ("ab"+"bbbb"*5)[:15] == ("a"+"b"*20)[:15])
ok &= show("6.3.5 bab^w reversal factorisations", ("ba"+"bbbb"*5)[:15] == ("babb"+"bbbb"*5)[:15] == ("ba"+"b"*20)[:15] and {"ba","babb","bbbb"} <= revset(X))
# Example 6.3.16 (p. 194)
X = {"ba", "bab", "bb"}
ok &= show("6.3.16 code, Card First < Card-1", is_code(X) and len(first(X)) < len(X) - 1)
u = "b"  # x^w ∧ y^w ∧ z^w
xs = sorted(X)
w1 = lcp(lcp(xs[0]*10, xs[1]*10), xs[2]*10)
ok &= show("6.3.16 u = x^w∧y^w∧z^w = b", w1 == "b")
Xp = {x[1:] + "b" for x in X}
ok &= show("6.3.16 X' = b^-1 X b = {ab,abb,bb}", Xp == {"ab", "abb", "bb"})
k, wd = ambiguous_infinite_words(Xp)
ok &= show("6.3.16 sigma_X' = ab^w (unique)", k == "one" and normalise_up(*wd) == ("a", "b"))
k, wd = ambiguous_infinite_words(X)
ok &= show("6.3.16 unique theta = bab^w", k == "one" and normalise_up(*wd) == ("ba", "b"))
# Example 6.3.17 (p. 194)
X = {"ba", "bab", "abaa", "aabaab"}
k, wd = ambiguous_infinite_words(X)
ok &= show("6.3.17 code, not omega-code; more than one ambiguous infinite word (%s)" % k, is_code(X) and not is_omega_code(X) and k == "many")
# Figure 6.18 path: ba -> b -> a -> baa -> a -> abaab -> b -> a -> baa -> a ...
starts, edges, eps = dangling(X)
path = ["b", "a", "baa", "a", "abaab", "b", "a", "baa", "a"]
good = ("bab", "b") in starts
for s, t in zip(path, path[1:]):
    good &= any(n == t for n, _ in edges.get(s, []))
ok &= show("6.3.17 the quoted path exists in the dangling graph (start node 'b' from ba<bab)", good)
# Example 6.4.2 (p. 195)
X = {"a", "ab", "bb"}
ok &= show("6.4.2 maximal (complete) code, not prefix, not omega, reversal prefix",
           is_code(X) and is_complete(X, "ab") and kraft(X, 2) == 1 and not is_prefix_code(X) and not is_omega_code(X) and is_prefix_code(revset(X)))
ok &= show("6.4.2 every word in X* ∪ bX* (len ≤ 12)", all(in_star(w, X) or (w[0] == "b" and in_star(w[1:], X)) for n in range(1, 13) for w in words("ab", n)))
# Example 6.4.4 (p. 195)
X = {"a", "aba"}
ok &= show("6.4.4 code, not complete, X∪{bb} code, X and reversal omega, not prefix",
           is_code(X) and not is_complete(X, "ab") and is_code(X | {"bb"}) and is_omega_code(X) and is_omega_code(revset(X)) and not is_prefix_code(X) and not is_prefix_code(revset(X)))
print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
