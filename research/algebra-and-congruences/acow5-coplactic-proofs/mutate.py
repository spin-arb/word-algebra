"""Mutation runs: each perturbs one ingredient and must make the named check fail."""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("ck", os.path.join(HERE, "check.py"))
ck = importlib.util.module_from_spec(spec); spec.loader.exec_module(ck)
B = ck.B

def wrong_unpaired(w, i):  # bracket factors i (i+1) instead of (i+1) i
    stack, free_b = [], []
    for k, x in enumerate(w):
        if x == i:
            stack.append(k)
        elif x == i + 1:
            if stack: stack.pop()
            else: free_b.append(k)
    return stack, free_b

results = []
def run(name, check, patch):
    saved = {k: getattr(ck, k) for k in patch}
    for k, v in patch.items(): setattr(ck, k, v)
    ck.FAIL.clear(); check()
    results.append((name, bool(ck.FAIL)))
    for k, v in saved.items(): setattr(ck, k, v)

def f_wrong(w, i):
    a, b = wrong_unpaired(w, i)
    if not a: return None
    w = list(w); w[a[-1]] = i + 1; return tuple(w)
def e_wrong(w, i):
    a, b = wrong_unpaired(w, i)
    if not b: return None
    w = list(w); w[b[0]] = i; return tuple(w)
run("C1 with brackets i(i+1)", ck.C1, {"f_op": f_wrong, "e_op": e_wrong, "unpaired": wrong_unpaired})

_orig_labels = ck.labels_dominant
def labels_right(w):
    lab, rnd = _orig_labels(tuple(reversed(w)))
    return list(reversed(lab)), list(reversed(rnd))
run("C7 with rightward scan", ck.C7, {"labels_dominant": labels_right})

def kappa_top(t):  # move the top row instead of the bottom row
    return B.P(tuple(t[-1]) + B.reading(t[:-1]))
run("C5 with the top row moved", ck.C5, {"kappa": kappa_top})

def f2(w, i): return B.f_op(w, i + 1 if i == 1 else i)
run("C8 with f_2 in place of f_1", ck.C8, {"f_op": f2})

print()
for name, failed in results:
    print(f"{'DISCRIMINATES' if failed else 'DOES NOT DISCRIMINATE'}: {name}")
sys.exit(0 if all(f for _, f in results) else 1)
