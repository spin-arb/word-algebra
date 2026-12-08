"""Added after the freeze while writing the records: boundary cases of p_k. Output: extra.out."""
from itertools import product
from rearr import p_k, rho, Pi_mk
W = [w for m in range(1, 7) for w in product((-2, -1, 0, 1, 2), repeat=m)]
print("p_0 = identity:", all(p_k(w, 0) == w for w in W))
print("p_0 = rho:", all(p_k(w, 0) == rho(w) for w in W), f"({len(W)} sequences, length <= 6, letters -2..2)")
print("p_m = identity:", all(p_k(w, len(w)) == w for w in W))
