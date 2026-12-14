// Install the possible remaining diagonals in the order forced by 32-cycles.
#include <cstdlib>
#include <iostream>
#include <vector>

using namespace std;
using Mask = __uint128_t;
Mask bit(int i) { return Mask(1) << i; }

struct Site {
    int arm, fresh, x, y;
};
vector<Site> slots;
int n, calls;

struct Graph {
    int deg[128]{}, adj[128][3]{};

    void add(int x, int y) {
        if (x == y || deg[x] >= 3 || deg[y] >= 3)
            abort();
        adj[x][deg[x]++] = y;
        adj[y][deg[y]++] = x;
    }

    Mask cycle = 0;
    bool dfs(int i, int v, int d, Mask seen) {
        for (int j = 0; j < deg[v]; j++) {
            int x = adj[v][j];
            if (x == i && d >= 3) {
                if (d < 10 || d == 16)
                    return false;
                if (d == 32) {
                    cycle = seen;
                    return true;
                }
            } else if (x > i && d < 32 && !(seen & bit(x))) {
                if (!dfs(i, x, d + 1, seen | bit(x)))
                    return false;
                if (cycle)
                    return true;
            }
        }
        return true;
    }

    void reject(int mask) {
        ++calls;
        for (int i = 0; i < n && !cycle; i++)
            if (!dfs(i, i, 1, bit(i)))
                return;
        if (!cycle)
            abort();
        for (auto [a, fresh1, x, y] : slots) {
            if (a >= 2 || !(mask & (1 << a)) || !(cycle & bit(x)))
                continue;
            for (auto [b, fresh2, s, t] : slots) {
                if (b != a + 2 || !(cycle & bit(s)) || !(fresh1 || fresh2))
                    continue;
                for (int r : {0, 1}) {
                    int p = r ? t : s, q = r ? s : t;
                    auto image = [&](int v) { return v == p ? x : v == q ? y : v; };
                    Graph g;
                    for (int i = 0; i < n; i++) {
                        for (int j = 0; j < deg[i]; j++) {
                            int u = adj[i][j];
                            if (i < u && !(i == p && u == q) && !(i == q && u == p))
                                g.add(image(i), image(u));
                        }
                    }
                    g.reject(mask ^ (1 << a));
                }
            }
        }
    }
};

int main() {
    int count;
    if (!(cin >> count) || count <= 0)
        return 2;
    for (int i = 0; i < count; ++i) {
        int edges, sites, mask;
        if (!(cin >> n >> edges >> sites >> mask) || n <= 0 || n > 128)
            return 2;
        Graph g;
        slots.resize(sites);
        for (int j = 0; j < edges; ++j) {
            int x, y;
            if (!(cin >> x >> y))
                return 2;
            g.add(x, y);
        }
        for (auto &s : slots) {
            if (!(cin >> s.arm >> s.fresh >> s.x >> s.y) || g.deg[s.x] != 2 || g.deg[s.y] != 2)
                return 2;
        }
        g.reject(mask);
    }
    cout << "extensions " << count << " recursive calls " << calls << " survivors 0" << endl;
}
