/* findpat: report the first instance h(p) (h non-erasing) inside word w.
   usage: findpat PATTERN < word ; prints "none" or "start len img..." */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const char *w; static int n; static const char *p; static int m;
static int st[26], ln[26];
static int rec(int i, int pos) {
  if (i == m) return 1;
  int v = p[i] - 'a';
  if (ln[v]) {
    if (pos + ln[v] > n || memcmp(w + st[v], w + pos, ln[v])) return 0;
    return rec(i + 1, pos + ln[v]);
  }
  int restmin = 0; for (int j = i + 1; j < m; j++) { int x = p[j]-'a'; restmin += ln[x] ? ln[x] : (x==v ? 0 : 1); }
  int cnt = 0; for (int j = i; j < m; j++) if (p[j]==p[i]) cnt++;
  for (int l = 1; pos + l*cnt + restmin <= n; l++) {
    st[v] = pos; ln[v] = l;
    if (rec(i + 1, pos + l)) return 1;
  }
  ln[v] = 0; return 0;
}
int main(int argc, char **argv) {
  p = argv[1]; m = strlen(p);
  static char buf[1<<22]; n = fread(buf, 1, sizeof buf - 1, stdin);
  while (n && (buf[n-1]=='\n')) n--; buf[n] = 0; w = buf;
  for (int s = 0; s < n; s++) {
    memset(ln, 0, sizeof ln);
    if (rec(0, s)) {
      printf("found start=%d", s);
      for (int v = 0; v < 26; v++) if (ln[v]) printf(" %c=%.*s", 'a'+v, ln[v], w+st[v]);
      printf("\n"); return 0;
    }
  }
  printf("none in %d letters\n", n); return 0;
}
