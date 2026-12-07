"""Check implementations against the worked examples of appcw-ms ch. 2."""
from idx import *
ok = True
def chk(name, got, want):
    global ok
    r = got == want
    ok &= r
    print(f"{'PASS' if r else 'FAIL'} {name}: got {got} want {want}")

a = sa_by_definition("ababbb"); b = sa_online("ababbb")
chk("Fig 2.10 A(ababbb) states (0..6, 2', 5')", a["states"], 9)
chk("A(ababbb) two constructions isomorphic", canon(a) == canon(b), True)
t = trie_stats("ababbb")
chk("Fig 2.1 T(ababbb) nodes (0..15)", t["trie"], 16)
chk("Fig 2.5 S(ababbb) nodes (0..7)", t["stree"], 8)
chk("S(ababbb) by explicit compaction", stree_by_compaction("ababbb")["nodes"], 8)
chk("Fig 2.4 position tree of ababbb (0,1,2,3,7,8,12,14,15)", position_tree_size("ababbb"), 9)
c = compact_sa(b); d = compact_sa_by_minimising_stree("ababbb")
chk("Fig 2.18/2.19 AC(ababbb) states (0,1,2,2',3)", c["states"], 5)
chk("Fig 2.19 AC(ababbb) edges", c["edges"], 7)
chk("AC(ababbb) via minimised S(ababbb)", (d["states"], d["edges"]), (5, 7))
a = sa_by_definition("aabbabb"); b = sa_online("aabbabb")
chk("Fig 2.13 A(aabbabb) states (0..7, 3', 3'', 4'')", a["states"], 11)
chk("A(aabbabb) isomorphic", canon(a) == canon(b), True)
# suffix path of last = terminal states; Fig 2.13 says SP(7) = <7,4'',3',0> (4 states)
p = b["last"]; sp = []
while p != -1: sp.append(p); p = b["link"][p]
chk("Fig 2.13 suffix path of last has 4 states", len(sp), 4)
chk("Cor 2.4.6 on aabbabb: terminal = SP(last)", set(sp) == b["terminal"], True)
y = "abbbbbb"; a = sa_by_definition(y)
chk("Fig 2.11 A(ab^6) states = 2n-1", a["states"], 13)
y = "abbbbbc"; a = sa_by_definition(y)
chk("Fig 2.12 A(ab^5c) edges = 3n-4", len(a["edges"]), 17)
chk("p.124 A(ab^5c) states = 2n-2", a["states"], 12)
I = minimal_forbidden("aabbabb", "abc")
chk("Fig 2.22 babba in I(aabbabb)", "babba" in I, True)
chk("Fig 2.22 c in I(aabbabb)", "c" in I, True)
print("I(aabbabb) over {a,b,c} =", sorted(I, key=lambda w:(len(w),w)))
print("ALL PASS" if ok else "SOME FAIL")
