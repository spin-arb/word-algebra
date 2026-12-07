"""Non-vacuity: deliberately broken variants of the implementation must be
caught by the H8 guided-run checks (d <= 4).  Run: python3 mutants.py"""
import makanin
import check

ORIG_STEPS = makanin.apply_rule4_steps




def run(name):
    check.STATS.clear()
    check.OUT.clear()
    check.H8(max_d=4, per_eq=3, budget=120)
    res = [l for l in check.OUT if l.startswith("H8 guided")][0]
    print("MUTANT", name, "->", "caught" if "FAIL" in res else "NOT caught", "|", res.split(":", 1)[1].strip()[:160])


def mutant_convexity_without_bar():
    src = makanin.convex_chain_condition

    def ccc(sysm, F=None):
        F = sysm.F if F is None else F
        flipped = makanin.System(sysm.I, sysm.val, sysm.left, sysm.B, sysm.F)
        # compare left(x_p) instead of left(xbar_p): conjugate labels in a copy
        L = dict(sysm.left)
        byi = makanin.successors(sysm)
        bad = []
        for b0 in sysm.B:
            seen = {(b0, 0)}
            stack = [(b0, 0)]
            ok = False
            while stack:
                b, ph = stack.pop()
                if b[2] in F:
                    ok = True
                    break
                for nb in byi.get(b[2], []):
                    lb, lnb = L[b[0]], L[nb[0]]
                    sts = []
                    if ph == 0:
                        if lnb <= lb:
                            sts.append((nb, 0))
                        if lnb >= lb:
                            sts.append((nb, 1))
                    elif lnb >= lb:
                        sts.append((nb, 1))
                    for s in sts:
                        if s not in seen:
                            seen.add(s)
                            stack.append(s)
            if not ok:
                bad.append(b0)
        return bad
    check.convex_chain_condition = ccc
    run("convexity read without the bar (left(x_p) vs left(x_{p+1}))")
    check.convex_chain_condition = src


def mutant_step4_drop_starred():
    def steps(sysm, S, st, Istar, valstar, star):
        new, info = ORIG_STEPS(sysm, S, st, Istar, valstar, star)
        keep = {i for i in sysm.F if st.c <= i}
        new.F = new.F & keep
        info["F4"] = set(keep)
        return new, info
    check.apply_rule4_steps = steps
    run("Step 4 without the transported final indices i*")
    check.apply_rule4_steps = ORIG_STEPS


def mutant_step3_first_index_only():
    def steps(sysm, S, st, Istar, valstar, star):
        new, info = ORIG_STEPS(sysm, S, st, Istar, valstar, star)
        # undo the transport of second indices where it differs
        moved = {x for x in sysm.left if sysm.left[x] < st.c}
        inv = {v: k for k, v in star.items()}
        B = set()
        for (x, i, j) in new.B:
            if makanin.dual(x) in moved and j in inv and inv[j] in new.I:
                B.add((x, i, inv[j]))
            else:
                B.add((x, i, j))
        new.B = B
        return new, info
    check.apply_rule4_steps = steps
    run("Step 3 transporting only first indices")
    check.apply_rule4_steps = ORIG_STEPS


def mutant_no_step2():
    def steps(sysm, S, st, Istar, valstar, star):
        new, info = ORIG_STEPS(sysm, S, st, Istar, valstar, star)
        x = info["xnu"]
        new.B = {b for b in new.B if b[0] not in (x, x + 1)}
        new.left = {k: v for k, v in new.left.items() if k not in (x, x + 1)}
        return new, info
    check.apply_rule4_steps = steps
    run("Rule 4 without the new variable of Step 2")
    check.apply_rule4_steps = ORIG_STEPS


if __name__ == "__main__":
    mutant_convexity_without_bar()
    mutant_step4_drop_starred()
    mutant_step3_first_index_only()
    mutant_no_step2()


def witness_convexity_without_bar():
    """The convexity misreading is first exposed at d = 7: xxx = yyxy, v = a^9
    (Lemma 12.3.25 then fails).  Run the guided check on that witness alone."""
    import itertools
    S = makanin.null_semigroup("ab")
    lhs, rhs = list("xxx"), list("yyxy")
    sig = {"x": "aaa", "y": "aa"}
    L2, R2, psi, sig2 = check.setup_equation(lhs, rhs, sig, S)
    cuts = [0]
    for c in L2 + R2:
        cuts.append(cuts[-1] + len(sig2[c]))
    for label, patched in (("correct reading", False), ("convexity read without the bar", True)):
        saved = check.convex_chain_condition
        if patched:
            mutant_convexity_without_bar.__globals__["check"].convex_chain_condition = _ccc_nobar
        sysm, _ = makanin.reduce_equation(L2, R2, psi, positions=cuts)
        err = check.guided_run(sysm, S, "a" * 9 + "a" * 9, {}, check_clean=False)
        print("WITNESS xxx = yyxy, v = a^9,", label, "->", err or "pass")
        check.convex_chain_condition = saved


def _ccc_nobar(sysm, F=None):
    F = sysm.F if F is None else F
    L = sysm.left
    byi = makanin.successors(sysm)
    bad = []
    for b0 in sysm.B:
        seen = {(b0, 0)}
        stack = [(b0, 0)]
        ok = False
        while stack:
            b, ph = stack.pop()
            if b[2] in F:
                ok = True
                break
            for nb in byi.get(b[2], []):
                lb, lnb = L[b[0]], L[nb[0]]
                sts = []
                if ph == 0:
                    if lnb <= lb:
                        sts.append((nb, 0))
                    if lnb >= lb:
                        sts.append((nb, 1))
                elif lnb >= lb:
                    sts.append((nb, 1))
                for s in sts:
                    if s not in seen:
                        seen.add(s)
                        stack.append(s)
        if not ok:
            bad.append(b0)
    return bad


if __name__ == "__main__":
    witness_convexity_without_bar()
