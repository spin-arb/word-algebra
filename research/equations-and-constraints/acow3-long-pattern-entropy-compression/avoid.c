/* R8: exhaustive binary backtracking for words avoiding a pattern (non-erasing instances).
   usage: avoid PATTERN [maxlen] [nodecap]. Prints max avoider length and node count, or "cap".
   Occurrence test: only suffixes of the current word ending at the new letter are tested
   (every shorter prefix was already free). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static char P[64]; static int m, nv, cnt[26], first[26], vid[64];
static unsigned char w[1<<16]; static long long nodes, cap; static int best, maxlen; static unsigned char bw[1<<16];
static int lens[26];
static int match_suffix(int n, int ell, int v) { /* assign lengths for vars 0..nv-1 recursively */
  if (v == nv - 1) {
    int used = 0; for (int i = 0; i < nv - 1; i++) used += cnt[i] * lens[i];
    int r = ell - used; if (r <= 0 || r % cnt[v]) return 0; lens[v] = r / cnt[v];
    int start = n - ell, pos = start, off[26]; for (int i = 0; i < nv; i++) off[i] = -1;
    for (int k = 0; k < m; k++) { int x = vid[k], L = lens[x];
      if (off[x] < 0) off[x] = pos; else if (memcmp(w + off[x], w + pos, L)) return 0;
      pos += L; }
    return 1;
  }
  int used = 0; for (int i = 0; i < v; i++) used += cnt[i] * lens[i];
  int rest = 0; for (int i = v + 1; i < nv; i++) rest += cnt[i];
  for (int L = 1; used + cnt[v] * L + rest <= ell; L++) { lens[v] = L; if (match_suffix(n, ell, v + 1)) return 1; }
  return 0;
}
static int bad(int n) { for (int ell = m; ell <= n; ell++) if (match_suffix(n, ell, 0)) return 1; return 0; }
static int rec(int n) {
  nodes++; if (n > best) { best = n; memcpy(bw, w, n); } if (nodes > cap) return -1; if (n >= maxlen) return 1;
  for (int c = 0; c < 2; c++) { w[n] = c; if (!bad(n + 1)) { int r = rec(n + 1); if (r) return r; } }
  return 0;
}
int main(int argc, char **argv) {
  strcpy(P, argv[1]); m = strlen(P); maxlen = argc > 2 ? atoi(argv[2]) : 60000; cap = argc > 3 ? atoll(argv[3]) : 2000000000LL;
  memset(first, -1, sizeof first);
  for (int k = 0; k < m; k++) { int c = P[k] - 'A'; if (first[c] < 0) first[c] = nv++; vid[k] = first[c]; cnt[vid[k]]++; }
  w[0] = 0; /* by symmetry 0<->1 the first letter is 0 */
  int r = bad(1) ? 0 : rec(1);
  if (r == 0) { printf("%s: terminates; longest binary avoider %d; nodes %lld\n", P, best, nodes);
    if (argc > 4) { for (int i = 0; i < best; i++) putchar('0' + bw[i]); putchar('\n'); } }
  else if (r == 1) printf("%s: reached length %d (avoider exists to that length); nodes %lld\n", P, maxlen, nodes);
  else printf("%s: node cap %lld hit; longest so far %d (unknown)\n", P, cap, best);
  return 0;
}
