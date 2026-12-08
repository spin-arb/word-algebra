"""C1: Lemma 3.3.1 table (acow-ms p. 109) by exhaustive binary search."""
import pat
TABLE = [  # pattern, printed w, |w|, N   (read from the render of p. 109)
    ("aa", "aba", 3, 7),
    ("aab", "abab", 4, 13),
    ("aaba", "abababaaa", 9, 91),
    ("abba", "aabbbaaabb", 10, 93),
    ("aabb", "abaaabaaaba", 11, 147),
    ("abab", "abaabbaaabbbaabbab", 18, 477),
    ("aabaa", "abaaaabbbbabababab", 18, 1699),
    ("aabab", "ababababaabbaaabbbaaaabbbbaaabbbaabbab", 38, 26241),
]
fails = 0
for p, w, L, N in TABLE:
    fin, cnt, mx, best = pat.avoiders(p, "ab")
    w_avoids = not pat.encounters(w, p)
    maxw = pat.all_maxwords(p, "ab", mx)
    ok = fin and cnt == N and mx == L and len(w) == L and w_avoids and w in maxw
    fails += not ok
    print(f"{p:6} finite={fin} N={cnt} (printed {N}) max={mx} (printed {L}) |w|={len(w)} "
          f"w avoids p={w_avoids} w among {len(maxw)} longest={w in maxw} -> {'PASS' if ok else 'FAIL'}")
print("C1 failures:", fails)
