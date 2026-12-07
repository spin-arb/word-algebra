"""Non-vacuity checks for psnf.py: the smallest non-minimal admissible sequences."""
from psnf import admissible, k_of, run_construction
for w, p in [('ababab', 'ab'), ('aaa', 'a'), ('aaaa', 'a'), ('abaaba', 'aba'), ('ab', 'ab'), ('', 'a')]:
    print(repr(w), repr(p), 'normal form', run_construction(w, p), 'admissible', admissible(w, p))
