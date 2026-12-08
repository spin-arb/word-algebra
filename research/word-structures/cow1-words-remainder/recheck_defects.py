"""Second, separately written re-verification of every counterexample reported in LOG.md (no shared code)."""

def longest_border(x):
    return max([b for b in range(len(x)) if x[:b] == x[len(x) - b:]])

# Problem 1.3.4 literal reading on w = aa: two representations with |s| = 0 give different u
w = 'aa'
reps = []
for p in range(1, 3):
    st = w[:p]
    k1 = len(w) // p
    if st * k1 == w:          # s empty
        reps.append(st * (k1 - 1))
print('1.3.4 w=aa, |s|=0 representations give u in', sorted(set(reps), key=len), '; phi(aa) =', w[:longest_border(w)])

# Problem 1.3.5 line 6 literal on w = ab
def psi_from_def(x):
    out = {}
    for i in range(1, len(x) + 1):
        out[i] = 0
        for j in range(i - 1, 0, -1):
            if x[:j - 1] == x[i - j:i - 1] and x[i - 1] != x[j - 1]:
                out[i] = j
                break
    return out
def literal_135(x):
    ps = {1: 0}; i, j = 1, 0
    while i < len(x):
        while j > 0 and x[i - 1] != x[j - 1]:
            j = ps[j]
        i += 1; j += 1
        ps[i] = ps[j]          # both branches identical as printed
    return ps
print('1.3.5 w=ab: definition', psi_from_def('ab'), 'literal algorithm', literal_135('ab'))

# Problem 1.4.2 (a.1) for W = {a, ba}: coefficient of 'ba'
W = ['a', 'ba']
def avoids(x):
    return not any(u in x for u in W)
lhs = sum(1 for k in range(len('ba')) if 'ba'[:k + 1] == 'ba' and avoids('ba'[:-1]))  # 'ba' in P.A
in_P = avoids('ba')
in_X = [u for u in W if 'ba'.endswith(u) and avoids('ba'[:-1])]
print("1.4.2 (a.1) W={a,ba} coefficient of 'ba': left", lhs, 'right', int(in_P) + len(in_X), '(X_u containing it:', in_X, ')')

# Problem 1.1.3c naive criteria
def bord_table(x):
    return {i: longest_border(x[:i]) for i in range(1, len(x) + 1)}
for u, v in (('aa', 'a'), ('aba', 'bab')):
    t = bord_table(u + v)
    c1 = any(t[i] >= len(u) for i in t if i > len(u))
    c2 = any(t[i] >= len(u) for i in t if i >= 2 * len(u))
    print(f'1.1.3c u={u} v={v}: u in v = {u in v}; criterion phi(i) >= |u| for i > |u|: {c1}; for i >= 2|u|: {c2}; table {t}')
