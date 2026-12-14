// Cover third incidences in a specified union of faces, as in README.md.
// Simple graphs of at most 32 original vertices, each new face adds <= 8.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

namespace {
constexpr int MAX = 32 * 9;
using Mask = std::array<unsigned, MAX>;
struct Gap { int x, y, k; };
using Extension = std::vector<Gap>;

struct Graph {
    int root, n;
    bool no_five = false;
    int targets[MAX]{};

    bool three_paths(int x, int left) {
        if (!left) return ++targets[x] >= 3;
        bool hit = false;
        seen[x] = true;
        for (int j = 0; j < deg[x] && !hit; ++j) {
            int z = adj[x][j];
            if (!seen[z]) hit = three_paths(z, left-1);
        }
        seen[x] = false;
        return hit;
    }

    bool rail_theta() {
        for (int x = 0; x < n; ++x) {
            if (deg[x] < 3) continue;
            std::fill(targets, targets+n, 0);
            if (three_paths(x, 5)) return true;
        }
        return false;
    }

    int deg[MAX]{}, adj[MAX][3]{};
    bool used[MAX]{}, seen[MAX]{};
    bool cached[MAX]{};
    Mask allowed[MAX];
    std::array<unsigned, 33> visits{};

    void add(int x, int y) {
        assert(0 <= x && x < n && 0 <= y && y < n && x != y);
        assert(deg[x] < 3 && deg[y] < 3);
        adj[x][deg[x]++] = y;
        adj[y][deg[y]++] = x;
    }

    void erase(int x, int y) {
        --deg[x];
        --deg[y];
        assert(adj[x][deg[x]] == y && adj[y][deg[y]] == x);
    }

    void insert(Gap g) {
        for (int j = 1; j < g.k; ++j) {
            assert(n < MAX);
            ++n;
            add(g.x, n-1);
            g.x = n-1;
        }
        add(g.x, g.y);
    }

    void drop(Gap g) {
        for (int j = 1; j < g.k; ++j) {
            erase(n-1, g.y);
            g.y = --n;
        }
        erase(g.x, g.y);
    }

    // From a fixed start forbid gap lengths by all old simple path lengths.
    void prune(int x, int d, Mask& m) {
        if (d && deg[x] == 2) {
            if (d < 9) m[x] &= ~((1u << (10-d)) - 1);
            if (d >= 7 && d < 16) m[x] &= ~(1u << (16-d));
            if (d >= 23 && d < 32) m[x] &= ~(1u << (32-d));
        }
        if (d == 31) return;
        seen[x] = true;
        for (int j = 0; j < deg[x]; ++j) {
            int y = adj[x][j];
            if (!seen[y]) prune(y, d+1, m);
        }
        seen[x] = false;
    }

    bool blocked(int x, int y, int total) {
        if (x == y) return total < 10 || total == 16 || total == 32;
        if (total >= 32) return false;
        seen[x] = true;
        bool bad = false;
        for (int j = 0; j < deg[x] && !bad; ++j) {
            int z = adj[x][j];
            if (!seen[z]) bad = blocked(z, y, total+1);
        }
        seen[x] = false;
        return bad;
    }

    bool consistent(const Extension& paths) {
        std::size_t done = 0;
        for (auto g : paths) {
            if (done && blocked(g.x, g.y, g.k)) break;
            insert(g);
            ++done;
        }
        bool ok = done == paths.size() && !(no_five && rail_theta());
        while (done) drop(paths[--done]);
        return ok;
    }

    // Generate faces through the third incidence at start, gap first.
    void walk(int x, int start, int left, bool gap_ok, Extension& paths,
              std::vector<Extension>& out, std::size_t limit) {
        if (!paths.empty()) {
            for (int i = 0; i < deg[x] && out.size() < limit; ++i) {
                int z = adj[x][i];
                if (z == start && left == 1 && consistent(paths))
                    out.push_back(paths);
                else if (left > 1 && !used[z]) {
                    used[z] = true;
                    walk(z, start, left-1, true, paths, out, limit);
                    used[z] = false;
                }
            }
        }
        if (left <= 1 || !gap_ok || deg[x] != 2 || out.size() >= limit) return;
        auto& options = allowed[x];
        if (!cached[x]) {
            options.fill(1022); // bits 1 through 9
            prune(x, 0, options);
            cached[x] = true;
        }
        for (int y = 0; y < n && out.size() < limit; ++y) {
            if (deg[y] != 2 || used[y]) continue;
            for (int t = 1; t < left && out.size() < limit; ++t) {
                if (!(options[y] & (1u << t))) continue;
                used[y] = true;
                paths.push_back({x, y, t});
                walk(y, start, left-t, false, paths, out, limit);
                paths.pop_back();
                used[y] = false;
            }
        }
    }

    bool covered(int depth) {
        ++visits[depth];
        std::fill(cached, cached+n, false);
        std::vector<Extension> fewest;
        bool complete = true;
        for (int x = 0; x < root; ++x) {
            if (deg[x] != 2) continue;
            std::vector<Extension> list;
            Extension gaps;
            used[x] = true;
            walk(x, x, 10, true, gaps, list,
                 complete ? list.max_size() : fewest.size());
            used[x] = false;
            if (list.empty()) return false;
            if (complete || list.size() < fewest.size()) fewest.swap(list);
            complete = false;
        }
        if (complete) return true;
        for (const auto& e : fewest) {
            for (auto g : e) insert(g);
            if (covered(depth+1)) return true;
            for (auto i = e.rbegin(); i != e.rend(); ++i) drop(*i);
        }
        return false;
    }
};
}

int main() {
    int n, e, a, b;
    std::string name;
    while (std::cin >> name >> n >> e) {
        assert(0 < n && n <= 32);
        Graph g;
        g.root = g.n = n;
        g.no_five = name == "no5_4LC34";
        for (int i = 0; i < e; ++i) {
            if (!(std::cin >> a >> b)) return 2;
            g.add(a, b);
        }
        for (int j = 0; j < n; ++j) assert(g.deg[j] >= 2);
        if (g.covered(0)) return 1;
        std::cout << name;
        for (auto c : g.visits) if (c) std::cout << ' ' << c;
        std::cout << std::endl;
    }
}
