/* Exhaustive maximum of sp(S) over all labelled semigroups of order n.
 * sp(S): least m such that every m-sequence has an idempotent factor
 * (acow-ms p. 137).  Usage: spmax N [maxdump [c00 c01]]
 * With c00 c01 the cells t[0][0], t[0][1] are fixed, so that a run can be split
 * into n*n independent parts whose labelled counts sum to the total.
 * Prints the labelled count, the distribution of sp, and the tables
 * attaining the maximum (up to maxdump of them).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 8
static int n;
static int t[MAXN][MAXN]; /* -1 = undefined */
static long long count = 0;
static long long hist[4096];
static int best = 0;
static long long nbest = 0;
static int maxdump = 50;
static int dumped = 0;
static long long cycles = 0;

/* sp search */
static int memo[1 << MAXN];
static int onpath[1 << MAXN];
static int idem;

static int step(int st, int s) {
    int r = 1 << s;
    for (int x = 0; x < n; x++)
        if (st >> x & 1) r |= 1 << t[x][s];
    return r;
}

static int longest(int st) {
    if (memo[st] >= 0) return memo[st];
    if (onpath[st]) { cycles++; return 0; }
    onpath[st] = 1;
    int b = 0;
    for (int s = 0; s < n; s++) {
        int nx = step(st, s);
        if (nx & idem) continue;
        int v = 1 + longest(nx);
        if (v > b) b = v;
    }
    onpath[st] = 0;
    memo[st] = b;
    return b;
}

static int sp(void) {
    idem = 0;
    for (int x = 0; x < n; x++)
        if (t[x][x] == x) idem |= 1 << x;
    for (int i = 0; i < (1 << n); i++) memo[i] = -1;
    return 1 + longest(0);
}

static void dump(int v) {
    printf("max-candidate sp=%d table=", v);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) printf("%d", t[i][j]);
        if (i < n - 1) printf("/");
    }
    printf("\n");
}

static void found(void) {
    count++;
    int v = sp();
    hist[v]++;
    if (v > best) { best = v; nbest = 0; dumped = 0; }
    if (v == best) {
        nbest++;
        if (dumped < maxdump) { dump(v); dumped++; }
    }
}

/* incremental associativity check after setting t[a][b] = c */
static int ok(int a, int b, int c) {
    for (int z = 0; z < n; z++) { /* (a b) z = a (b z) */
        int l = t[c][z], bz = t[b][z];
        if (l < 0 || bz < 0) continue;
        int r = t[a][bz];
        if (r >= 0 && l != r) return 0;
    }
    for (int x = 0; x < n; x++) { /* x (a b) = (x a) b */
        int r = t[x][c], xa = t[x][a];
        if (r < 0 || xa < 0) continue;
        int l = t[xa][b];
        if (l >= 0 && l != r) return 0;
    }
    for (int x = 0; x < n; x++) /* (x y) b with x y = a: c' = t[a][b] = c vs x (y b) */
        for (int y = 0; y < n; y++) {
            if (t[x][y] != a) continue;
            int yb = t[y][b];
            if (yb < 0) continue;
            int r = t[x][yb];
            if (r >= 0 && r != c) return 0;
        }
    for (int y = 0; y < n; y++) /* a (y z) with y z = b vs (a y) z */
        for (int z = 0; z < n; z++) {
            if (t[y][z] != b) continue;
            int ay = t[a][y];
            if (ay < 0) continue;
            int l = t[ay][z];
            if (l >= 0 && l != c) return 0;
        }
    return 1;
}

static int fix[2] = {-1, -1};

static void rec(int cell) {
    if (cell == n * n) { found(); return; }
    int a = cell / n, b = cell % n;
    for (int c = 0; c < n; c++) {
        if (cell < 2 && fix[cell] >= 0 && c != fix[cell]) continue;
        t[a][b] = c;
        if (ok(a, b, c)) rec(cell + 1);
        t[a][b] = -1;
    }
}

int main(int argc, char **argv) {
    n = atoi(argv[1]);
    if (argc > 2) maxdump = atoi(argv[2]);
    if (argc > 4) { fix[0] = atoi(argv[3]); fix[1] = atoi(argv[4]); }
    memset(t, -1, sizeof t);
    rec(0);
    printf("order %d labelled %lld max_sp %d attained_by_labelled %lld cycles %lld\n",
           n, count, best, nbest, cycles);
    printf("sp distribution:");
    for (int v = 0; v < 4096; v++)
        if (hist[v]) printf(" %d:%lld", v, hist[v]);
    printf("\n");
    return 0;
}
