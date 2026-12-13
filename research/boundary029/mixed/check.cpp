// Exhaust the types of rooted neighborhoods in README.md and the
// clean type C configuration described in ../hubs/README.md.
#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

namespace {
constexpr int limit = 160;  // 30 initial vertices + at most 15 * 8 fresh
using Counts = std::vector<long long>;

class Search {
    const std::vector<int> requests;
    int hub = -1;
    Counts counts;
    int n = 0;
    int degree[limit]{}, neighbor[limit][3]{}, multiplicity[limit][limit]{};
    bool seen[limit]{};
    int path[33]{};
    std::vector<std::pair<int, int>> changes;

    bool edge(int u, int v) const {
        return std::find(neighbor[u], neighbor[u]+degree[u], v)
               != neighbor[u]+degree[u];
    }

    // Appending the proposed edge from target to path[1] makes the length
    // equal to the current depth. Stop on the first forbidden cycle.
    bool forbidden(int v, int target, int depth) {
        path[depth] = v;
        if (v == target) {
            if (depth < 10 || depth == 16 || depth == 32) return true;
            if (depth == 10) {
                for (int i = 0; i < depth; ++i) {
                    int a = path[i], b = path[i+1];
                    changes.emplace_back(a, b);
                    ++multiplicity[a][b];
                    if (++multiplicity[b][a] > ((a == hub || b == hub) ? 2 : 3)) return true;
                }
            }
            return false;
        }
        if (depth == 32) return false;
        seen[v] = true;
        for (int i = 0; i < degree[v]; ++i) {
            int w = neighbor[v][i];
            if (!seen[w] && forbidden(w, target, depth+1)) {
                seen[v] = false;
                return true;
            }
        }
        seen[v] = false;
        return false;
    }

    bool insert(int a, int b) {
        if (a == b || edge(a,b) || degree[a] >= 3 || degree[b] >= 3)
            throw std::logic_error("invalid insertion");
        path[0] = b;
        if (degree[a] && degree[b] && forbidden(a, b, 1)) return false;
        neighbor[a][degree[a]++] = b;
        neighbor[b][degree[b]++] = a;
        return true;
    }

    void restore(std::size_t oldSize) {
        while (changes.size() > oldSize) {
            auto [a,b] = changes.back();
            changes.pop_back();
            --multiplicity[a][b];
            --multiplicity[b][a];
        }
    }

    void arc(int a, int b, int length) {
        if (length <= 0) throw std::logic_error("empty arc");
        while (length > 1) {
            if (!insert(a, n)) throw std::logic_error("initial arc");
            a = n++;
            --length;
        }
        if (!insert(a,b)) throw std::logic_error("forbidden seed");
    }

    // Traverse the requested ten-cycle from its old first edge.
    // The missing third edge is reserved for the closing step.
    void walk(std::size_t level, int v, int root, int left, bool used[]) {
        if (left > 1) {
            for (int i = 0; i < degree[v]; ++i) {
                int w = neighbor[v][i];
                if (used[w] || multiplicity[v][w] == 3) continue;
                used[w] = true;
                walk(level, w, root, left-1, used);
                used[w] = false;
            }
        }
        if (degree[v] == 3) return;
        int first = left == 1 ? root : 0;
        int last = left == 1 ? root : n;
        if (last >= limit) throw std::logic_error("vertex capacity");
        for (int w = first; w <= last; ++w) {
            if ((left > 1 && used[w]) || degree[w] == 3 || edge(v,w)) continue;
            bool fresh = w == n;
            n += fresh;
            auto oldSize = changes.size();
            if (insert(v,w)) {
                if (left == 1) {
                    extend(level+1);
                } else {
                    used[w] = true;
                    walk(level, w, root, left-1, used);
                    used[w] = false;
                }
                --degree[v];
                --degree[w];
            }
            restore(oldSize);
            n -= fresh;
        }
    }

    void extend(std::size_t level) {
        ++counts[level];
        for (int i = 0; i < n; ++i) {
            if (degree[i] == 2 && multiplicity[i][neighbor[i][0]] == 3) return;
        }
        if (level == requests.size()) throw std::logic_error("survivor");
        int u = requests[level];
        if (u >= n || degree[u] < 2) throw std::logic_error("invalid request");
        if (degree[u] == 3) {
            extend(level+1);
            return;
        }
        bool used[limit]{};
        used[u] = true;
        for (int i = 0; i < 2; ++i) {
            int v = neighbor[u][i];
            used[v] = true;
            walk(level, v, u, 9, used);
            used[v] = false;
        }
    }

public:
    Search() : requests{1,23,7,9,15,17}, hub(24), counts(requests.size()+1) {
        n = 25;
        for (int i = 0; i < 24; ++i) arc(i,(i+1)%24,1);
        for (int i = 0; i < 24; i += 8) arc(i,24,1);
        extend(0);
        std::cout << "C 1 1 1 |";
        for (long long c : counts) std::cout << ' ' << c;
        std::cout << '\n';
    }

    Search(int k, int t, int r, std::vector<int> roots)
        : requests(std::move(roots)), counts(requests.size()+1) {
        n = k+1;
        for (int i = 0; i < k; ++i) arc(i,i+1,1);
        arc(0,k,10-k);
        arc(0,k,10-k);
        int tip = n++;
        int center = t == 0 ? 2 : 1;
        int other = t == 0 ? 1 : k+t-1;
        arc(center,tip,r);
        arc(tip,center+1,9-r);
        arc(tip,other,t == 0 ? 9-r : 10-t-r);
        extend(0);
        std::cout << k << ' ' << t << ' ' << r << " |";
        for (long long c : counts) std::cout << ' ' << c;
        std::cout << '\n';
    }
};
}

int main() {
    Search(4,3,1,{3,5,7,8,9,10,11});
    Search(4,3,4,{3,5,16,17,18,7,8,9,10});
    Search(3,3,1,{4,10,11,12,13,14});
    Search(3,3,4,{4,17,18,19,6,7,8,9,10,11,12,13,14,15,20});
    Search(3,4,1,{4,5,7,8,9,10,11});
    Search(4,0,1,{5,6,7});
    Search(5,0,1,{4,6,7});
    Search();
}
