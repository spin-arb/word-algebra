"""S8: Problem 6.2.11(b) for n = 4. Compose alternating chains of small nontrivial prefix
and suffix codes ending in a 4-element code over {a,b}, keep results with Lg <= LMAX, and
compute ps_min; report the largest found. Randomised, seeded; finite search, no claim of
completeness. Usage: python3 tight4.py LMAX samples seed EXTRA (pool codes have Lg <= card + EXTRA)"""
import sys, random, time
import lib

LMAX, N, seed, EXTRA = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed)
t0 = time.time()

def small_codes(k, card, L, kind):
    B = lib.LETTERS[:k]
    out = []
    for l in range(card, L + 1):
        for Z in lib.sets_by_total_length(B, card, l):
            if lib.alph(Z) != frozenset(B) or lib.is_letters(Z):
                continue
            if (kind == "P" and lib.is_prefix(Z)) or (kind == "S" and lib.is_suffix(Z)):
                out.append(Z)
    return out

pool = {}
def get(k, card, kind):
    key = (k, card, kind)
    if key not in pool:
        pool[key] = small_codes(k, card, card + EXTRA, kind)
    return pool[key]

best, seen = (0, None, None), set()
for s in range(N):
    # cardinalities 2 -> c1 -> ... -> 4 nondecreasing, length 5 chain, alternating kinds
    cards = sorted(rng.choice([2, 3, 3, 4, 4]) for _ in range(4)) + [4]
    kinds = ["S", "P"] if rng.random() < .5 else ["P", "S"]
    X = frozenset({"a", "b"})
    ok = True
    for i, c in enumerate(cards):
        cand = get(len(X), c, kinds[i % 2])
        if not cand:
            ok = False; break
        X = lib.compose(X, rng.choice(cand))
        if lib.Lg(X) > LMAX:
            ok = False; break
    if not ok or len(X) != 4 or X in seen:
        continue
    seen.add(X)
    m = lib.ps_min(X)
    if m != lib.INF and m > best[0]:
        best = (m, sorted(X), [sorted(F) for F in lib.ps_witness(X)])
        print("new best", best, f"{time.time()-t0:.0f}s", flush=True)
    if time.time() - t0 > 1100:
        print("cut at 1100 s after", s, "samples"); break
print("distinct results", len(seen), "best", best)
print(f"S8 LMAX={LMAX} N={N} seed={seed} EXTRA={EXTRA} time={time.time()-t0:.1f}s")
