/* Second-reading enumerator: every associative table on {0..n-1}, written out
   one per line as n*n digits. Independent of the first reading's spmax.c.
   Usage: enum2 n  > tables ; prints the count on stderr. */
#include <stdio.h>
#include <stdlib.h>
static int n, t[8][8];
static long long count;
static int ok(void) {
  for (int x = 0; x < n; x++) for (int y = 0; y < n; y++) {
    int xy = t[x][y]; if (xy < 0) continue;
    for (int z = 0; z < n; z++) {
      int yz = t[y][z]; if (yz < 0) continue;
      int a = t[xy][z], b = t[x][yz];
      if (a >= 0 && b >= 0 && a != b) return 0;
    }
  }
  return 1;
}
static void rec(int c) {
  if (c == n * n) {
    count++;
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) putchar('0' + t[i][j]);
    putchar('\n');
    return;
  }
  int i = c / n, j = c % n;
  for (int v = 0; v < n; v++) { t[i][j] = v; if (ok()) rec(c + 1); }
  t[i][j] = -1;
}
int main(int argc, char **argv) {
  n = atoi(argv[1]);
  for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) t[i][j] = -1;
  rec(0);
  fprintf(stderr, "n=%d labelled=%lld\n", n, count);
  return 0;
}
