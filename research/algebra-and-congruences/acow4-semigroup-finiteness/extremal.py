#!/usr/bin/env python3
"""Which classes attain the maximum sp at orders 4 and 5, and the largest d2 - c2 gap (LOG.md, addendum 2)."""
import finiteness as f

for n in (3, 4, 5):
    _, cls = f.iso_classes(n)
    sps = [f.sp_inv(f.Semigroup(t))[0] for t in cls]
    mx = max(sps)
    ext = sorted(f.canon(t) for t, s in zip(cls, sps) if s == mx)
    kfam = {f.canon(f.kq_r(q, n - q).t): f"K({q},{n - q})" for q in range(1, n + 1)}
    print(f"order {n}: max sp {mx}, attained by {len(ext)} classes: {[kfam.get(t, t) for t in ext]}")
    gaps = [f.d_inv(f.Semigroup(t), 2)[0] - f.c_inv(f.Semigroup(t), 2)[0] for t in cls]
    print(f"order {n}: max d2 - c2 = {max(gaps)}")
