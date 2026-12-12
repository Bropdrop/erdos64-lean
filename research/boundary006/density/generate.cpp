// Generate one preorder pivot stream for the given insertion representatives.
#include <algorithm>
#include <cstdint>
#include <cstring>
#include <iostream>
#include <stdexcept>
#include <vector>

using Mask = std::uint64_t;
constexpr Mask bit(int i) { return Mask{1} << i; }
int count(Mask x) { return __builtin_popcountll(x); }
int first(Mask x) { return __builtin_ctzll(x); }

int h, n;
Mask incidence[50], partners[50];
struct Path { Mask vertices; int endpoint; };
std::vector<Path> paths[50][15];
Mask banned[50][50][50];
bool ready[50][50];

void extend(int start, int v, Mask used, int length) {
    if (v >= h) paths[start][length].push_back({used, v});
    if (length == 14) return;
    for (Mask s = incidence[v] & ~used; s; s &= s - 1) {
        int w = first(s);
        extend(start, w, used | bit(w), length + 1);
    }
}

// A new low edge ab forbids a second low edge between the other ends
// of two disjoint paths of total length 2, 6 or 14 in the incidence graph.
void exclusions(int a, int b) {
    if (ready[a][b]) return;
    ready[a][b] = true;
    for (int total : {2, 6, 14})
        for (int d = 0; d <= total; d += 2)
            for (auto p : paths[a][d]) {
                if (p.vertices & bit(b)) continue;
                for (auto q : paths[b][total-d]) {
                    if (p.vertices & q.vertices) continue;
                    banned[a][b][p.endpoint] |= bit(q.endpoint);
                    banned[a][b][q.endpoint] |= bit(p.endpoint);
                }
            }
}

struct State {
    Mask possible[50], chosen[50];
    int need[50];

    void add(int a, int b) {
        exclusions(a, b);
        for (int i = h; i < n; ++i) {
            if (chosen[i] & banned[a][b][i])
                throw std::logic_error("conflicting selected edges");
            possible[i] &= ~banned[a][b][i];
        }
        --need[a]; --need[b];
        possible[a] &= ~bit(b); possible[b] &= ~bit(a);
        chosen[a] |= bit(b); chosen[b] |= bit(a);
        for (int i : {a, b}) {
            if (need[i]) continue;
            for (Mask s = possible[i]; s; s &= s - 1)
                possible[first(s)] &= ~bit(i);
            possible[i] = 0;
        }
    }

    bool reduce() {
        bool changed = true;
        while (changed) {
            changed = false;
            for (int i = h; i < n; ++i) {
                if (count(possible[i]) < need[i]) return false;
                for (Mask s = possible[i]; s; s &= s - 1) {
                    int j = first(s);
                    if ((chosen[j] & ~partners[i]) ||
                        count(possible[j] & partners[i]) < need[j]-1) {
                        possible[i] &= ~bit(j);
                        possible[j] &= ~bit(i);
                        changed = true;
                    }
                }
            }
        }
        return true;
    }
};

void write_tree(State s) {
    if (!s.reduce()) {
        std::cout.put(static_cast<char>(255));
        return;
    }
    int a = -1, score = 100;
    for (int i = h; i < n; ++i) {
        if (!s.need[i]) continue;
        int slack = count(s.possible[i]) - s.need[i];
        if (slack < score) { a = i; score = slack; }
    }
    if (a < 0) throw std::runtime_error("surviving completion");
    std::cout.put(static_cast<char>(a));
    for (Mask t = s.possible[a]; t; t &= t - 1) {
        State child = s;
        child.add(a, first(t));
        write_tree(child);
    }
}

int main() {
    int id, m;
    while (std::cin >> h >> id >> m) {
        if (h < 11 || h > 13 || 2*h-m < 7 || 2*h-m > 8) return 1;
        int degree[50] = {};
        for (int k = 0; k < m; ++k) {
            int i, j;
            if (!(std::cin >> i >> j) || i < 0 || j >= h || i >= j) return 1;
            incidence[h+k] = bit(i) | bit(j);
            ++degree[i]; ++degree[j];
        }
        for (int raised = -1; raised < h; ++raised) {
            n = h+m;
            bool valid = true;
            for (int i = 0; i < h; ++i) {
                int copies = 4 + (raised == i) - degree[i];
                if (copies < 0) { valid = false; break; }
                while (copies-- > 0) incidence[n++] = bit(i);
            }
            if (!valid) continue;
            if (2*h-m == 7) incidence[n++] = 0;
            std::fill(incidence, incidence+h, 0);
            for (int i = h; i < n; ++i)
                for (Mask s = incidence[i]; s; s &= s - 1)
                    incidence[first(s)] |= bit(i);
            std::memset(ready, 0, sizeof(ready));
            std::memset(banned, 0, sizeof(banned));
            State initial = {};
            for (int i = h; i < n; ++i) {
                for (auto& list : paths[i]) list.clear();
                extend(i, i, bit(i), 0);
                partners[i] = (bit(n) - bit(h)) ^ bit(i);
                for (int d : {2, 6, 14})
                    for (auto p : paths[i][d]) partners[i] &= ~bit(p.endpoint);
                initial.need[i] = 3-count(incidence[i]);
                for (int j = h; j < n; ++j)
                    if (i != j && (count(incidence[i]) + count(incidence[j]) < 4 ||
                                   (incidence[i] & incidence[j])))
                        initial.possible[i] |= bit(j);
            }
            write_tree(initial);
        }
    }
    return !std::cout.good();
}
