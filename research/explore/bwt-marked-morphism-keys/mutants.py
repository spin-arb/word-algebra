"""Mutation test for the K1 predictor: each mutant must fail K1 on the small range."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check
from check import Keys, bwt, apply, lyndon, marked_morphisms, orders

def run(name, mutate):
    orig = Keys.predict
    mutate()
    fails = 0
    for A, B, maxv, nmax in [((0, 1, 2), (0, 1, 2), 3, 5), ((0, 1), (0, 1), 3, 7)]:
        W = lyndon(list(B), nmax)
        for x, phi in marked_morphisms(A, B, maxv):
            for rank in orders(A):
                K = Keys(phi, x, rank, B)
                for w in W:
                    if bwt(apply(phi, w), rank) != K.predict(w)[0]:
                        fails += 1
    Keys.predict = orig
    print(f'{name}: K1 failures {fails} ({"caught" if fails else "NOT caught"})')

def m1():  # L under the ambient order instead of <_phi
    o = Keys.predict
    def p(self, w):
        save = self.rank_phi
        self.rank_phi = {b: self.rank[b] for b in self.B}
        r = o(self, w); self.rank_phi = save; return r
    Keys.predict = p
def m2():  # all interior keys after the block part
    o = Keys.predict
    def p(self, w):
        save = self.rank
        self.rank = dict(save); self.rank[self.x] = -1
        r = o(self, w); self.rank = save; return r
    Keys.predict = p
def m3():  # interior keys sorted by s alone, not s x^omega
    o = Keys.predict
    def p(self, w):
        save = self.order
        self.order = sorted(save, key=lambda s: [self.rank[c] for c in s])
        r = o(self, w); self.order = save; return r
    Keys.predict = p
def m4():  # block part not relabelled by lambda
    o = Keys.predict
    def p(self, w):
        save = self.lam
        self.lam = {b: b for b in self.B}
        r = o(self, w); self.lam = save; return r
    Keys.predict = p

for n, m in [('M1 L under <', m1), ('M2 keys all after block', m2), ('M3 key order without x-padding', m3), ('M4 no lambda', m4)]:
    run(n, m)
