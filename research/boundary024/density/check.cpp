// Exhaust root ten-cycle contact patterns costing at most three missing turns.
// See README.md for the coverage argument. C++17, no external libraries.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>

namespace {
constexpr int root = 10;
constexpr int max_n = root + 20 * 8; // at most two returns per edge, each <= 9 edges
using Set = std::array<bool, max_n>;

struct Search {
    int n = root;
    int degree[max_n]{};
    int adj[max_n][3]{};
    Set visited{};
    std::uint64_t counts[11][4]{};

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
    void extend(int x, int end, int left, Set& path, int next, int missed) {
        if (left == 1) {
            for (int j = 0; j < degree[x]; ++j) {
                if (adj[x][j] == end) {
                    step(next, missed);
                    return;
                }
            }
            if (available(x, end)) {
                insert(x, end);
                step(next, missed);
                erase(x, end);
            }
            return;
        }

        path[x] = true;
        for (int j = 0; j < degree[x]; ++j) {
            const int z = adj[x][j];
            if (z >= root && !path[z]) extend(z, end, left-1, path, next, missed);
        }
        if (degree[x] < 3) {
            for (int z = root; z < n; ++z) {
                if (!path[z] && available(x, z)) {
                    insert(x, z);
                    extend(z, end, left-1, path, next, missed);
                    erase(x, z);
                }
            }
            assert(n < max_n);
            const int z = n++;
            insert(x, z);
            extend(z, end, left-1, path, next, missed);
            erase(x, z);
            --n;
        }
        path[x] = false;
    }

    void step(int stage, int missed) {
        assert(missed <= 3 && stage <= 20);
        const int i = stage/2;
        const bool right = stage%2;
        Set path{};
        if (!right) {
            ++counts[i][missed];
            if (i == root) return;
            // A one-edge contact covers both requests at this position.
            if (has(i, (i+1)%root, 9)) {
                step(stage+2, missed);
                return;
            }
            extend(i, (i+1)%root, 9, path, stage+2, missed);
        }

        // In the alternative where the host has no one-edge contact,
        // each request needs its own longer interval or costs one miss.
        const auto start = [&](int k) { return right ? (i+11-k)%root : i; };
        const auto end = [&](int k) { return right ? (i+1)%root : (i+k)%root; };
        for (int k : {3, 4, 5}) {
            if (has(start(k), end(k), 10-k)) {
                step(stage+1, missed);
                return;
            }
        }
        for (int k : {3, 4, 5})
            extend(start(k), end(k), 10-k, path, stage+1, missed);
        if (i >= 3 && missed < 3) step(stage+1, missed+1);
    }
};
} // namespace

int main() {
    Search search;
    search.step(0, 0);
    for (int i = 0; i <= root; ++i) {
        std::cout << "edges " << i << " costs";
        for (auto count : search.counts[i]) std::cout << ' ' << count;
        std::cout << '\n';
    }
    for (auto count : search.counts[root]) {
        if (count != 0) return 1;
    }
}
