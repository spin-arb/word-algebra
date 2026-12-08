"""H-fig: construction snapshots of appcw ch. 2 from the literal code.

Figures 2.1-2.3 (pp. 103-106), 2.6 (p. 109), 2.8-2.9 (pp. 114-115),
2.13 (p. 124), 2.14-2.17 (pp. 127-129).  Each check prints PASS or FAIL
with the computed value."""
import algos
import oracles as O

RES = []


def chk(name, got, exp):
    ok = got == exp
    RES.append(ok)
    print('%s  %s  got=%r  expected=%r' % ('PASS' if ok else 'FAIL', name, got, exp))


# ---- Figures 2.1-2.3: T(ababbb) ----------------------------------------
y = 'ababbb'
snaps = {}
for name, build in (('SuffixTrie', lambda: algos.suffix_trie(y)),
                    ('SuffixTrie-bis', lambda: algos.suffix_trie_bis(y, snapshots=snaps))):
    M = build()
    word = O.trie_words(M.adj)
    chk('Fig 2.1 %s state words' % name,
        [word[p] for p in range(16)],
        ['', 'a', 'ab', 'aba', 'abab', 'ababb', 'ababbb', 'b', 'ba', 'bab', 'babb',
         'babbb', 'abb', 'abbb', 'bb', 'bbb'])
    chk('Fig 2.1 %s outputs' % name,
        {p: M.output[p] for p in range(16) if M.output[p] is not None},
        {6: 0, 11: 1, 13: 2, 15: 3, 14: 4, 7: 5, 0: 6})
adj2, out2, sl2 = snaps[2]
chk('Fig 2.2 after abbb: states', len(adj2), 14)
chk('Fig 2.2 fork of abbb is state 2, tail 12-13',
    (adj2[2].get('b'), adj2[12].get('b'), out2[13]), (12, 13, 2))
M = algos.suffix_trie_bis(y)
chk('Fig 2.3 suffix links (dashed arrows, read from a render of p. 106)',
    {p: s for p, s in M.sl.items() if p != 0}, {1: 0, 2: 7, 7: 0, 14: 7})

# ---- Figure 2.6: S(ababbb) with labels -----------------------------------
T = algos.suffix_tree('ababbb')
edges = sorted((p, lab, q) for p in range(len(T.adj)) for lab, q in T.adj[p].items())
print('S(ababbb) edges (p, (i, len), q):', edges)
print('S(ababbb) outputs:', {p: o for p, o in enumerate(T.output) if o is not None})
chk('Fig 2.6 edge (3, 1) label', T.label(3, 1), (2, 4))
chk('Fig 2.6 edge (0, 3) label', T.label(0, 3), (0, 2))
chk('Fig 2.6 edge (3, 4) label', T.label(3, 4), (4, 2))
chk('Fig 2.6 edge (0, 5) label', T.label(0, 5), (1, 1))
chk('Fig 2.6 edge (5, 2) label', T.label(5, 2), (2, 4))
chk('Fig 2.6 edge (5, 7) label', T.label(5, 7), (4, 1))
chk('Fig 2.6 edge (7, 6) label', T.label(7, 6), (5, 1))
chk('Fig 2.6 outputs', {p: o for p, o in enumerate(T.output) if o is not None},
    {1: 0, 2: 1, 4: 2, 6: 3, 7: 4, 5: 5, 0: 6})

# ---- Figures 2.8-2.9: S(abababbb) during construction ---------------------
y = 'abababbb'
snaps = {}
ev = []
T = algos.suffix_tree(y, snapshots=snaps, events=ev)


def words_of(adj):
    return {p: u for p, u in O.tree_words(y, adj).items()}


adj, out, sl, fork = snaps[1]
w = words_of(adj)
chk('Fig 2.8(a) after abababbb, bababbb', sorted((p, w[p], out[p]) for p in w),
    [(0, '', None), (1, 'abababbb', 0), (2, 'bababbb', 1)])
chk('Fig 2.8(a) current fork is 0', fork, 0)
adj, out, sl, fork = snaps[2]
w = words_of(adj)
chk('Fig 2.8(b) ababbb added: fork 3 = abab, leaf 4',
    (w.get(3), w.get(4), out[4], fork, 3 in sl), ('abab', 'ababbb', 2, 3, False))
adj, out, sl, fork = snaps[3]
w = words_of(adj)
chk('Fig 2.9(c) suffix link of 3 is 5 = bab, by a fast find from 0',
    (sl.get(3), w.get(5), ('link', 3, 5) in ev,
     any(e[0] == 'split-fast' and e[3] == 5 for e in ev)), (5, 'bab', True, True))
chk('Fig 2.9(d) babbb: leaf 6, fork 5 current',
    (w.get(6), out[6], fork), ('babbb', 3, 5))

# ---- Figure 2.13: A(aabbabb) suffix links -----------------------------------
y = 'aabbabb'
A = algos.suffix_automaton(y)


def state_of(A, u):
    p = 0
    for a in u:
        p = A.adj[p][a]
    return p


sp = {i: state_of(A, y[:i]) for i in range(len(y) + 1)}
names = {v: str(k) for k, v in sp.items()}
names[state_of(A, 'b')] = "3'"
names[state_of(A, 'ab')] = "3''"
names[state_of(A, 'abb')] = "4''"
chk('Fig 2.13 number of states', len(A.adj), 11)
got = {names[p]: names[A.f[p]] for p in range(1, len(A.adj))}
chk('Fig 2.13 suffix links', got,
    {'1': '0', '2': '1', '3': "3''", "3''": "3'", "3'": '0', '4': "4''",
     "4''": "3'", '5': '1', '6': "3''", '7': "4''"})
path = []
p = sp[7]
while p is not None:
    path.append(names[p])
    p = A.f[p]
chk('Fig 2.13 suffix path of 7 and terminal states',
    (path, sorted(names[p] for p in A.terminal)), (['7', "4''", "3'", '0'], sorted(['7', "4''", "3'", '0'])))

# ---- Figures 2.14-2.17: A(ccccbbccc) and its three extensions ------------
base = 'ccccbbccc'
base_cnt = {}
A = algos.suffix_automaton(base, base_cnt)
sp = {i: state_of(A, base[:i]) for i in range(len(base) + 1)}
clones = [p for p in range(len(A.adj)) if p not in sp.values()]
chk("Fig 2.14 states: spine 0..9 and one clone 5'", (len(A.adj), len(clones)), (11, 1))
chk("Fig 2.14 clone 5' is the class of b", clones[0] == state_of(A, 'b'), True)
path = []
p = sp[9]
inv = {v: k for k, v in sp.items()}
while p is not None:
    path.append(inv.get(p, "5'"))
    p = A.f[p]
chk('Fig 2.15 suffix path of 9', path, [9, 3, 2, 1, 0])

for letter, fig in (('d', '2.15'), ('c', '2.16'), ('b', '2.17')):
    cnt = {}
    trace = []
    B = algos.suffix_automaton(base + letter, cnt)
    sp2 = {i: state_of(B, (base + letter)[:i]) for i in range(len(base) + 2)}
    if letter == 'd':
        srcs = sorted(sp2[i] for i in range(10) if B.adj[sp2[i]].get('d') == sp2[10])
        chk('Fig 2.15 d-edges from the suffix path into 10; case 1',
            (srcs, cnt['case1'] - base_cnt['case1']), ([sp2[i] for i in (0, 1, 2, 3, 9)], 1))
    if letter == 'c':
        chk('Fig 2.16 f[10] = delta(3, c) = 4, solid edge; case 2',
            (B.f[sp2[10]] == sp2[4], B.L[sp2[3]] + 1 == B.L[sp2[4]],
             cnt['case2'] - base_cnt['case2'] == 1, cnt['case3'] == base_cnt['case3']),
            (True, True, True, True))
    if letter == 'b':
        new_clone = [p for p in range(len(B.adj))
                     if p not in sp2.values() and p != state_of(B, 'b')]
        cl = new_clone[0] if len(new_clone) == 1 else None
        cls_words = sorted(u for u in O.factors(base + letter)
                           if u and state_of(B, u) == cl)
        redirected = sorted(i for i in (1, 2, 3) if B.adj[sp2[i]].get('b') == cl)
        chk("Fig 2.17 clone 5'' = {cccb, ccb, cb}; edges from 1, 2, 3 redirected; 5 keeps ccccb",
            (len(new_clone), cls_words, redirected,
             sorted(u for u in O.factors(base + letter) if u and state_of(B, u) == sp2[5])),
            (1, ['cb', 'ccb', 'cccb'], [1, 2, 3], ['ccccb']))

print('figure checks: %d, failures: %d' % (len(RES), RES.count(False)))
