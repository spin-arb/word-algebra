/* Exhaustive constrained completion for sp maximisers (investigation sp-maximiser-classification).
 *
 * Input (stdin): N r s m target, then the m*m table of K (labels 0..m-1).
 * Elements: A = 0..r-1 (index i is a^(i+1)), G = r..r+s-1 (Z_s, r is the identity),
 * K = r+s..N-1 (the given table shifted by r+s).
 * Fixed: a^i a^j = a^(i+j) for i+j <= r; the tables of Z_s and K.
 * Free: a^i a^j (i+j > r) and A x G, G x A in I = G u K; A x K, K x A, G x K, K x G in K.
 * Every associative completion is found; sp is computed for each.
 * Output: "T <row-major table>" for each completion with sp == target, then
 * "STAT completions=<n> maxsp=<v> hits=<h>" and a histogram line "H sp:count ...".
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 14
static int N, R, S, M, TARGET;
static int T[MAXN][MAXN];
static unsigned dom[MAXN][MAXN];
static long long ncomp = 0, nhits = 0;
static int maxsp = 0;
static long long hist[1 << 12];

/* trail for undo */
static int trail_x[MAXN * MAXN * 4], trail_y[MAXN * MAXN * 4], ntrail = 0;

static int setcell(int x, int y, int v) {
    if (T[x][y] >= 0) return T[x][y] == v;
    if (!(dom[x][y] >> v & 1)) return 0;
    T[x][y] = v;
    trail_x[ntrail] = x; trail_y[ntrail] = y; ntrail++;
    return 1;
}

static void undo(int to) {
    while (ntrail > to) { ntrail--; T[trail_x[ntrail]][trail_y[ntrail]] = -1; }
}

static int propagate(void) {
    int changed = 1;
    while (changed) {
        changed = 0;
        for (int x = 0; x < N; x++)
            for (int y = 0; y < N; y++) {
                int xy = T[x][y];
                if (xy < 0) continue;
                for (int z = 0; z < N; z++) {
                    int yz = T[y][z];
                    if (yz < 0) continue;
                    int L = T[xy][z], Rv = T[x][yz];
                    if (L >= 0 && Rv >= 0) { if (L != Rv) return 0; }
                    else if (L >= 0) { if (!setcell(x, yz, L)) return 0; changed = 1; }
                    else if (Rv >= 0) { if (!setcell(xy, z, Rv)) return 0; changed = 1; }
                }
            }
    }
    return 1;
}

/* sp: 1 + longest sequence with no idempotent factor. State = set of suffix products. */
static int idem_mask;
static int memo[1 << MAXN];
static unsigned char onpath[1 << MAXN];

static int L(int P) {
    if (memo[P] >= 0) return memo[P];
    if (onpath[P]) { fprintf(stderr, "cycle\n"); exit(2); }
    onpath[P] = 1;
    int best = 0;
    for (int x = 0; x < N; x++) {
        int Q = 1 << x;
        for (int i = 0; i < N; i++) if (P >> i & 1) Q |= 1 << T[i][x];
        if (Q & idem_mask) continue;
        int v = 1 + L(Q);
        if (v > best) best = v;
    }
    onpath[P] = 0;
    memo[P] = best;
    return best;
}

static int compute_sp(void) {
    idem_mask = 0;
    for (int e = 0; e < N; e++) if (T[e][e] == e) idem_mask |= 1 << e;
    for (int i = 0; i < (1 << N); i++) { memo[i] = -1; onpath[i] = 0; }
    return L(0) + 1;
}

static int full_assoc(void) {
    for (int x = 0; x < N; x++) for (int y = 0; y < N; y++) for (int z = 0; z < N; z++)
        if (T[T[x][y]][z] != T[x][T[y][z]]) return 0;
    return 1;
}

static void search(void) {
    int bx = -1, by = -1, bc = 99;
    for (int x = 0; x < N; x++) for (int y = 0; y < N; y++) if (T[x][y] < 0) {
        int c = __builtin_popcount(dom[x][y]);
        if (c < bc) { bc = c; bx = x; by = y; }
    }
    if (bx < 0) {
        if (!full_assoc()) { fprintf(stderr, "assoc fail at leaf\n"); exit(3); }
        ncomp++;
        int v = compute_sp();
        hist[v]++;
        if (v > maxsp) maxsp = v;
        if (v == TARGET) {
            nhits++;
            printf("T");
            for (int x = 0; x < N; x++) for (int y = 0; y < N; y++) printf(" %d", T[x][y]);
            printf("\n");
        }
        return;
    }
    for (int v = 0; v < N; v++) if (dom[bx][by] >> v & 1) {
        int mark = ntrail;
        if (setcell(bx, by, v) && propagate()) search();
        undo(mark);
    }
}

int main(void) {
    if (scanf("%d %d %d %d %d", &N, &R, &S, &M, &TARGET) != 5) return 1;
    if (N != R + S + M || N > MAXN || S < 1) return 1;
    for (int x = 0; x < N; x++) for (int y = 0; y < N; y++) { T[x][y] = -1; dom[x][y] = 0; }
    unsigned Imask = 0, Kmask = 0;
    for (int v = R; v < N; v++) Imask |= 1u << v;
    for (int v = R + S; v < N; v++) Kmask |= 1u << v;
    int Kt[MAXN][MAXN];
    for (int i = 0; i < M; i++) for (int j = 0; j < M; j++) if (scanf("%d", &Kt[i][j]) != 1) return 1;
    /* domains */
    for (int x = 0; x < N; x++) for (int y = 0; y < N; y++) {
        int xa = x < R, ya = y < R, xg = x >= R && x < R + S, yg = y >= R && y < R + S;
        if (xa && ya) dom[x][y] = Imask;              /* overwritten below when fixed */
        else if (xa && yg) dom[x][y] = Imask;
        else if (xg && ya) dom[x][y] = Imask;
        else if (xg && yg) dom[x][y] = 1u << (R + ((x - R) + (y - R)) % S);
        else dom[x][y] = Kmask;                       /* any pair involving K */
    }
    for (int i = 0; i < R; i++) for (int j = 0; j < R; j++)
        if (i + j + 2 <= R) dom[i][j] = 1u << (i + j + 1);
    for (int i = 0; i < M; i++) for (int j = 0; j < M; j++)
        dom[R + S + i][R + S + j] = 1u << (R + S + Kt[i][j]);
    for (int x = 0; x < N; x++) for (int y = 0; y < N; y++)
        if (__builtin_popcount(dom[x][y]) == 1) setcell(x, y, __builtin_ctz(dom[x][y]));
    if (propagate()) search();
    printf("STAT completions=%lld maxsp=%d hits=%lld\n", ncomp, maxsp, nhits);
    printf("H");
    for (int v = 0; v < (1 << 12); v++) if (hist[v]) printf(" %d:%lld", v, hist[v]);
    printf("\n");
    return 0;
}
