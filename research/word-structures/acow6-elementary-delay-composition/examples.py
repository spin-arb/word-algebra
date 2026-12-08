"""S0: source examples and the explicit witnesses of the law record."""
import lib
out = []
def chk(name, got, want):
    out.append((name, got, want, got == want)); print(name, got, want, "ok" if got == want else "FAIL")
for d in range(0, 7):
    chk(f"Ex 6.1.8 delay {{a, a^{d}b}}", lib.delay_graph({"a", "a" * d + "b"}), d)
chk("Ex 6.1.8 {a,ab} delay", lib.delay_graph({"a", "ab"}), 1)
chk("Ex 6.1.2 {a,ab,bb} delay", lib.delay_graph({"a", "ab", "bb"}), lib.INF)
chk("Ex 6.2.8 {a,abc,abcbc} omega-code", lib.is_omega_code({"a", "abc", "abcbc"}), True)
chk("Ex 6.2.8 {a,abc,abcbc} rank", lib.rank({"a", "abc", "abcbc"}), 2)
chk("L5 sharp {a,ab}o{a,ab}", sorted(lib.compose({"a", "ab"}, {"a", "ab"})), ["a", "aab"])
chk("L5 sharp delay", lib.delay_graph({"a", "aab"}), 2)
for L in range(4, 10):
    chk(f"L6 ternary {{a,b,a^{L-3}c}} delay", lib.delay_graph({"a", "b", "a" * (L - 3) + "c"}), L - 3)
    chk(f"L6 ternary elementary L={L}", lib.is_elementary({"a", "b", "a" * (L - 3) + "c"}), True)
# L2: truncations of X = {a,b} u ab*c have delay growing with the truncation
for N in range(1, 7):
    T = {"a", "b"} | {"a" + "b" * k + "c" for k in range(N + 1)}
    chk(f"L2 truncation N={N} code", lib.is_code(T), True)
    chk(f"L2 truncation N={N} delay", lib.delay_graph(T), N + 1)
for n in range(1, 7):
    Xn = {"a", "b", "b" * n + "c"} | {"a" + "b" * k + "c" for k in range(n)}
    d = lib.delay_graph(Xn)
    chk(f"L2 X_{n} code", lib.is_code(Xn), True)
    chk(f"L2 X_{n} delay <= n", d <= n, True)
print("S0 failures", sum(not r[3] for r in out))
