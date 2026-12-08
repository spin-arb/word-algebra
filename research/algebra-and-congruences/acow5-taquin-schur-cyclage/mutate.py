import sys, importlib.util
spec = importlib.util.spec_from_file_location("chk", sys.argv[1]); chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk)
which = sys.argv[2]
if which == "bracket":   # pair i before i+1 instead of (i+1) before i
    def unpaired(w, i):
        st=[]; fb=[]
        for k,x in enumerate(w):
            if x==i: st.append(k)
            elif x==i+1:
                if st: st.pop()
                else: fb.append(k)
        return st, fb
    chk.unpaired = unpaired
    chk.S9(); chk.S10()
elif which == "lr":      # wrong independent LR: transpose mu
    orig = chk.lr_independent
    def bad(lam, mu):
        mt = tuple(sum(1 for x in mu if x > j) for j in range(mu[0])) if mu else ()
        return orig(lam, mt)
    chk.lr_independent = bad
    chk.S4()
elif which == "charge":  # use cocharge instead of charge
    orig = chk.n_of
    chk.n_of = lambda mu: 2*orig(mu) - orig(mu) if False else 0
    chk.S14()
elif which == "knuth":   # strict first relation
    orig = chk.rewrites
    def rw(p,q,r):
        out=[]
        if p < r < q: out.append(((p,q,r),(q,p,r)))
        if q < r < p: out.append(((p,q,r),(q,p,r)))
        if q < p <= r: out.append(((p,q,r),(p,r,q)))
        if r < p <= q: out.append(((p,q,r),(p,r,q)))
        return out
    chk.rewrites = rw
    chk.S7(); chk.S12()
print("FAILS:", chk.FAIL)
