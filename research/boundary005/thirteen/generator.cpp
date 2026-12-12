// Produce a checkable refutation for one rooted square-lift partition.
// The independent checker needs neither this branching rule nor its pruning.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <stdexcept>
#include <vector>

namespace {
#ifdef LONG_PATHS
using Mask = __uint128_t;
constexpr int limit = 31;
int head(Mask m) {
    return std::uint64_t(m) ? __builtin_ctzll(m) : 64 + __builtin_ctzll(m >> 64);
}
int size(Mask m) { return __builtin_popcountll(m) + __builtin_popcountll(m >> 64); }
#else
using Mask = std::uint64_t;
constexpr int limit = 15;
int head(Mask m) { return __builtin_ctzll(m); }
int size(Mask m) { return __builtin_popcountll(m); }
#endif
constexpr int cap = 8 * sizeof(Mask);
constexpr Mask bit(int i) { return Mask(1) << i; }
int n, adj[cap][3]; // previous / next along a lifted square, then chord or -1
Mask possible[cap / 2 + 1][cap], allowed[cap], colours[4], component[cap];

// Update undirected candidate pairs invalidated by a new chord xy.
// Grow a simple path outwards from x, then y. The two legs together
// must use 2, 6, 14 or (in long mode) 30 edges besides xy. Both legs are nonempty
// since the candidate endpoints must still be unmatched.
struct Route {
    Mask seen;
    int endpoint, next;
};
std::vector<Route> routes; // fewer than 2^(limit - 1) simple paths
int first[limit - 1][4];
Mask chord;

void collect(int v, int step, Mask seen) {
    if (adj[v][2] < 0) {
        int &start = first[step][v % 4];
        routes.push_back({seen ^ chord, v, start});
        start = int(routes.size()) - 1;
    }
    if (step < limit - 2)
        for (int w : adj[v])
            if (w >= 0 && !(seen & bit(w)))
                collect(w, step + 1, seen | bit(w));
}

void join(int v, int step, Mask seen, Mask *ok) {
    if (adj[v][2] < 0) {
        for (int cycle = 4; cycle <= limit + 1; cycle *= 2) {
            int total = cycle - 2;
            if (step >= total) continue;
            for (int i = first[total - step][(v + 2) % 4]; i >= 0; i = routes[i].next) {
                if (seen & routes[i].seen) continue;
                int a = routes[i].endpoint;
                ok[a] &= ~bit(v);
                ok[v] &= ~bit(a);
            }
        }
    }
    if (step < limit - 2)
        for (int w : adj[v])
            if (w >= 0 && !(seen & bit(w)))
                join(w, step + 1, seen | bit(w), ok);
}

// For each forbidden endpoint, explicitly find one simple path from x.
// Bit i chooses the i-th turn from the two non-backtracking options
// (only one at a degree-two internal vertex). A leading 1 records length.
unsigned witness[cap];
void paths(int prev, int v, unsigned length, unsigned code, Mask seen, Mask &wanted) {
    if ((wanted & bit(v)) && (length == 3 || length == 7 || length == 15 || length == 31)) {
        witness[v] = code | (1u << length);
        wanted &= ~bit(v);
    }
    if (length == limit) return;
    unsigned turn = 0;
    for (int w : adj[v]) {
        if (!wanted) return;
        if (w < 0 || w == prev) continue;
        if (!(seen & bit(w)))
            paths(v, w, length + 1, code | (turn << length), seen | bit(w), wanted);
        ++turn;
    }
}

void search(int depth, Mask unused);

void extend(int depth, Mask unused, int x, int y) {
    adj[x][2] = y;
    adj[y][2] = x;
    auto *ok = possible[depth + 1];
    std::memcpy(ok, possible[depth], sizeof(possible[0]));
    chord = bit(x) | bit(y);
    routes.clear();
    std::memset(first, -1, sizeof(first));
    collect(x, 0, chord);
    join(y, 0, chord, ok);
    search(depth + 1, unused ^ bit(x) ^ bit(y));
    adj[x][2] = adj[y][2] = -1;
}

void search(int depth, Mask unused) {
    if (!unused) {
        std::fprintf(stderr, "Unrefuted completion, chord array follows\n");
        for (int i = 0; i < n; ++i) std::fprintf(stderr, "%d ", adj[i][2]);
        std::fprintf(stderr, "\n");
        std::exit(1);
    }
    int x = -1, best = cap;
    for (Mask m = unused; m; m &= m - 1) {
        int v = head(m);
        int count = size(possible[depth][v] & unused);
        if (count < best) {
            x = v;
            best = count;
            if (!best) break;
        }
    }
    std::putchar(x);
    Mask partners = allowed[x] & unused;
    if (limit == 31) {
        // Chord-free cycles away from x still admit rotations by four
        // and permutations amongst themselves at each fixed size.
        bool represented[cap + 1] = {};
        for (Mask m = partners; m; m &= m - 1) {
            int y = head(m);
            Mask target = component[y];
            if (target == component[x] || (target & ~unused)) continue;
            int k = size(target);
            if (represented[k]) partners &= ~bit(y);
            represented[k] = true;
        }
    }
    const Mask valid = possible[depth][x] & partners;
    Mask wanted = partners & ~valid;
    if (wanted) paths(-1, x, 0, 0, bit(x), wanted);
    if (wanted) throw std::logic_error("pruning failed to produce a witness");

    // Store the entire row before the recursive subtrees in partner order.
    for (Mask m = partners; m; m &= m - 1) {
        const unsigned code = (valid & bit(head(m))) ? 0 : witness[head(m)];
        for (int shift = 0; shift < limit; shift += 8)
            std::putchar((code >> shift) & 255);
    }
    for (Mask m = valid; m; m &= m - 1)
        extend(depth, unused, x, head(m));
}
}

int main(int argc, char **argv) {
    if (argc < 3) return 2; // partner followed by the parts of the partition
    const int y = std::atoi(argv[1]);
    routes.reserve(1024);
    Mask all = 0;
    for (int arg = 2; arg < argc; ++arg) {
        const int m = std::atoi(argv[arg]);
        if (m < 3 || m > cap / 4 || n + 4 * m > cap || m == 4 || (limit == 31 && m == 8)) return 2;
        const int len = 4 * m;
        for (int i = 0; i < len; ++i) {
            const int v = n + i;
            adj[v][0] = n + (i + len - 1) % len;
            adj[v][1] = n + (i + 1) % len;
            adj[v][2] = -1;
            colours[v % 4] |= bit(v);
            all |= bit(v);
        }
        Mask members = 0;
        for (int v = n; v < n + len; ++v) members |= bit(v);
        for (int v = n; v < n + len; ++v) component[v] = members;
        n += len;
    }
    if (y < 0 || y >= n || y % 4 != 2) return 2;
    for (int v = 0; v < n; ++v) {
        allowed[v] = colours[(v + 2) % 4];
        if (argc == 3) {
            // The rooted chord minimizes circular distance.
            if (y > n / 2) return 2;
            for (int distance = 2; distance < y; distance += 4)
                allowed[v] &= ~(bit((v + distance) % n) | bit((v + n - distance) % n));
        }
        possible[0][v] = allowed[v];
    }
    extend(0, all, 0, y);
    return std::fflush(stdout) || std::ferror(stdout);
}
