// Exhaust root ten-cycle contact patterns with four missing turns.
// See README.md for the coverage argument. C++17, no external libraries.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <sstream>
#include <string>

namespace {
constexpr int root = 10;
constexpr int max_n = root + 20 * 8 + 10; // at most two returns per edge, each <= 9 edges
using Set = std::array<bool, max_n>;

struct Search {
    int n = root;
    int degree[max_n]{};
    int adj[max_n][3]{};
    Set visited{};
    std::uint64_t counts[21]{};
    static constexpr int endbit = 1 << 20;
    std::bitset<2*endbit> valid;

    // Prefixes are stored with one leading sentinel bit, including the empty prefix.
    void initialize() {
        for (int m=0; m<endbit; ++m) {
            if (std::bitset<20>(m).count() != 4) continue;
            int reflected = 0;
            for (int j=0; j<20; ++j)
                reflected |= ((m >> j)&1) << (19-j);
            int best=m;
            for (int x : {m,reflected}) {
                for (int k=0; k<10; ++k) {
                    best=std::min(best,x);
                    x=(x >> 2) | ((x & 3) << 18);
                }
            }
            if (best==m)
                for (int k=m+endbit;k;k>>=1) valid.set(k);
        }
    }

    void insert(int a, int b) {
        assert(0 <= a && a < n && 0 <= b && b < n && a != b);
        assert(degree[a] < 3 && degree[b] < 3);
        adj[a][degree[a]++] = b;
        adj[b][degree[b]++] = a;
    }

    void erase(int a, int b) {
        --degree[a];
        --degree[b];
        assert(adj[a][degree[a]] == b && adj[b][degree[b]] == a);
    }

    Search() {
        for (int i = 0; i < root; ++i) insert(i, (i+1)%root);
    }

    // Would a new edge close a simple cycle shorter than ten or of length
    // 16 or 32? A pre-existing edge also fails the test (total length two).
    bool conflict(int x, int end, int used) {
        if (used >= 31) return false;
        visited[x] = true;
        bool found = false;
        for (int i = 0; i < degree[x] && !found; ++i) {
            const int z = adj[x][i];
            if (z == end) {
                const int length = used + 2;
                found = length < 10 || length == 16 || length == 32;
            } else if (!visited[z]) {
                found = conflict(z, end, used+1);
            }
        }
        visited[x] = false;
        return found;
    }

    bool available(int x, int y) {
        return degree[x] < 3 && degree[y] < 3 && !conflict(x, y, 0);
    }

    // Existing simple return with the specified number of edges still to go.
    bool has(int x, int end, int left) {
        if (left == 0) return x == end;
        if (x == end) return false;
        visited[x] = true;
        bool found = false;
        for (int i = 0; i < degree[x] && !found; ++i) {
            const int z = adj[x][i];
            if ((z >= root || z == end) && !visited[z]) found = has(z, end, left-1);
        }
        visited[x] = false;
        return found;
    }

    // Stage 2*i requests a return starting at i, stage 2*i+1 one ending
    // at i+1. The current return has its own set of visited vertices.
    void extend(int x, int end, int left, Set& path, int next, int code) {
        if (left == 1) {
            for (int j = 0; j < degree[x]; ++j) {
                if (adj[x][j] == end) {
                    step(next, code);
                    return;
                }
            }
            if (available(x, end)) {
                insert(x, end);
                step(next, code);
                erase(x, end);
            }
            return;
        }

        path[x] = true;
        for (int j = 0; j < degree[x]; ++j) {
            const int z = adj[x][j];
            if (z >= root && !path[z]) extend(z, end, left-1, path, next, code);
        }
        if (degree[x] < 3) {
            for (int z = root; z < n; ++z) {
                if (!path[z] && available(x, z)) {
                    insert(x, z);
                    extend(z, end, left-1, path, next, code);
                    erase(x, z);
                }
            }
            assert(n < max_n);
            const int z = n++;
            insert(x, z);
            extend(z, end, left-1, path, next, code);
            erase(x, z);
            --n;
        }
        path[x] = false;
    }

    void step(int stage, int code) {
        assert(valid[code]);
        ++counts[stage];
        if (stage == 20) {
            std::cout << (code-endbit) << ' ' << n;
            for (int i=0; i<n; ++i)
                for (int j=0; j<degree[i]; ++j)
                    if (i<adj[i][j]) std::cout << ' ' << i << ' ' << adj[i][j];
            std::cout << '\n';
            return;
        }
        const int i=stage/2;
        const bool right=stage%2;
        const auto start = [&](int k) { return right ? (i+11-k)%root : i; };
        const auto end = [&](int k) { return right ? (i+1)%root : (i+k)%root; };
        // A skipped bit is one. Give a one-edge contact priority when
        // both bits are zero, even if a longer contact already exists.
        if (valid[2*code+1]) step(stage+1,2*code+1);
        if (!valid[2*code]) return;
        if (has(i,(i+1)%root,9)) {
            step(stage+1,2*code);
            return;
        }
        Set path{};
        if (!right && valid[4*code])
            extend(i,(i+1)%root,9,path,stage+2,4*code);
        for (int k : {3,4,5}) {
            if (has(start(k),end(k),10-k)) {
                step(stage+1,2*code);
                return;
            }
        }
        for (int k : {3,4,5})
            extend(start(k),end(k),10-k,path,stage+1,2*code);
    }

    // Is there a simple extension of this path using at least one new
    // edge? For the extra-contact test stay off the root. For the test
    // of a missing turn, allow all vertices and require a new first step.
    bool extendible(int x, int end, int left, Set& path, bool added,
                    bool exterior, bool force_new = false) {
        if (x == end) return left == 0 && added;
        if (left == 0) return false;
        path[x] = true;
        bool good = false;
        if (!force_new) {
            for (int j = 0; j < degree[x] && !good; ++j) {
                const int y = adj[x][j];
                if ((!exterior || y >= root) && !path[y])
                    good = extendible(y, end, left-1, path, added, exterior);
            }
        }
        if (!good && degree[x] < 3) {
            // All ten vertices of the root are already cubic.
            const int begin = left == 1 ? end : root;
            const int limit = left == 1 ? end+1 : n;
            for (int z = begin; z < limit && !good; ++z) {
                if (!path[z] && available(x,z)) {
                    insert(x,z);
                    good = extendible(z, end, left-1, path, true, exterior);
                    erase(x,z);
                }
            }
            if (!good && left > 1) {
                assert(n < max_n);
                const int z = n++;
                insert(x,z);
                good = extendible(z, end, left-1, path, true, exterior);
                erase(x,z);
                --n;
            }
        }
        path[x] = false;
        return good;
    }

    void test(int target) {
        Set path{};
        for (int i = 0; i < root; ++i) {
            for (int k : {1, 3, 4, 5}) {
                const int x = adj[i][2], y = adj[(i+k)%root][2];
                std::cout << extendible(x, y, 8-k, path, false, true);
            }
        }
        if (target) {
            assert(target >= root && target < n && degree[target] == 2);
            std::cout << ' ';
            for (int j = 0; j < 2; ++j)
                std::cout << extendible(target, adj[target][j], 9, path, false, false, true);
        }
        std::cout << '\n';
    }
};
}

int main(int argc, char** argv) {
    if (argc == 1) {
        Search search;
        search.initialize();
        search.step(0,1);
        for (auto count : search.counts) std::cerr << count << ' ';
        std::cerr << '\n';
        return 0;
    }
    if (argc != 2 || std::string(argv[1]) != "--extend") return 2;
    // Each line is a chosen test vertex (zero to skip), then a core.
    std::string line;
    while (std::getline(std::cin, line)) {
        std::istringstream in(line);
        Search t;
        int target, mask, x, y;
        if (!(in >> target >> mask >> t.n) || t.n < root || t.n > max_n-10) return 2;
        while (in >> x >> y)
            if (y >= root) t.insert(x,y);
        for (int i = 0; i < root; ++i) assert(t.degree[i] == 3);
        t.test(target);
    }
}
