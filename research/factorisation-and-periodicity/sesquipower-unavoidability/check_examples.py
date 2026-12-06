"""R1: reproduce the source's worked examples (acow-ms pp. 120-123)."""
from sesq import *

ok = True
def chk(name, got, want):
    global ok
    res = got == want
    ok &= res
    print(("PASS" if res else "FAIL"), name, got if not res else "")

f = "abababababa"
chk("deg(abababababa)=3 (p.120)", degree(f), 3)
chk("order-3 sequences of abababababa (p.120)", sorted(biideal_sequences(f, 3)),
    sorted([("a", "aba", f), ("a", "ababa", f)]))
chk("its canonical factorisations (p.122)",
    sorted(canonical(s) for s in biideal_sequences(f, 3)),
    sorted([("abababab", "ab", "a"), ("ababab", "abab", "a")]))
s = ("a", "aba", "ababaaba")
chk("Ex 4.2.1 gaps", gaps(s), ["b", "ba"])
chk("Ex 4.2.1 canonical", canonical(s), ("ababa", "ab", "a"))
chk("Ex 4.2.1 inverse canonical", inverse_canonical(s), ("a", "ba", "baaba"))
w = "ababbaba"
chk("Ex 4.2.3 3-divisions", ndivisions(w, 3), [("ababb", "ab", "a")])
chk("Ex 4.2.3 inverse 3-division listed is one",
    is_ndivision(("a", "ba", "bbaba"), lambda x, y: x > y), True)
chk("Ex 4.2.3 no 4-division", ndivisions(w, 4), [])
# Example 4.1.1: Fibonacci f0=b, f1=a, f_{n+1}=f_n f_{n-1}
fib = ["b", "a"]
for _ in range(16):
    fib.append(fib[-1] + fib[-2])
ev = [fib[2 * k] for k in range(1, 8)]
od = [fib[2 * k + 1] for k in range(0, 8)]
def is_biideal(seq):
    return all(b.startswith(a) and b.endswith(a) and 2 * len(a) <= len(b)
               for a, b in zip(seq, seq[1:]))
chk("Ex 4.1.1 even-index terms bi-ideal", is_biideal(ev), True)
chk("Ex 4.1.1 odd-index terms bi-ideal", is_biideal(od), True)
chk("Ex 4.1.1 f_2k = f_2k-2 f_2k-3 f_2k-2",
    all(fib[2*k] == fib[2*k-2] + fib[2*k-3] + fib[2*k-2] for k in range(2, 8)), True)
chk("Ex 4.1.1 f_2k+1 = f_2k-1 f_2k-2 f_2k-1",
    all(fib[2*k+1] == fib[2*k-1] + fib[2*k-2] + fib[2*k-1] for k in range(1, 8)), True)
print("ALL PASS" if ok else "SOME FAIL")
