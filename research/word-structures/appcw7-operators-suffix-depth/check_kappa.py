"""H10, Problem 7.6.3 (p. 395) for real u > 0: no root of 1 = u sum p_i^(1-s) has Re s < kappa(u).
Newton from a grid of complex starting points left of kappa; any converged root with Re s < kappa is reported."""
import math


def roots_left(ps, u):
    f = lambda s: u * sum(pi ** (1 - s) for pi in ps) - 1
    lo, hi = -50.0, 50.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            hi = mid
        else:
            lo = mid
    kappa = (lo + hi) / 2
    found, conv = 0, 0
    for i in range(60):
        for j in range(1, 161):
            s = complex(kappa - 3 + 0.05 * i, 0.25 * j)
            try:
                for _ in range(40):
                    fs = u * sum(pi ** (1 - s) for pi in ps) - 1
                    dfs = -u * sum(pi ** (1 - s) * math.log(pi) for pi in ps)
                    s = s - fs / dfs
                ok = abs(u * sum(pi ** (1 - s) for pi in ps) - 1) < 1e-12
            except (ZeroDivisionError, OverflowError):
                continue
            if ok:
                conv += 1
                if s.real < kappa - 1e-9:
                    found += 1
    return kappa, conv, found


for ps in ([1 / 3, 2 / 3], [1 / 2, 1 / 3, 1 / 6]):
    for u in (0.5, 0.9, 1.0, 1.5):
        kappa, conv, found = roots_left(ps, u)
        print(f"p={ps} u={u}: kappa={kappa:.12f}; converged starts {conv}; roots with Re < kappa: {found}")
