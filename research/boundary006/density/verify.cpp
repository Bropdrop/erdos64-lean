// Check the exclusions without consulting the generator's path table or pivot rule.
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

using Set = std::uint64_t;
constexpr Set one(int x) { return Set{1} << x; }
using Rows = std::array<Set, 48>;

void require(bool ok) {
    if (!ok) throw std::runtime_error("invalid density certificate or input");
}

int size_of(Set s) { return __builtin_popcountll(s); }

struct Domain {
    Rows options{};  // includes edges already forced
    Rows forced{};
};

struct Verifier {
    int h, n;
    Rows incidence{}, allowed{};
    int required[48]{};
    std::vector<int> neighbors[48];
    Rows conflict[48][48]{};
    bool built[48][48]{};
    std::istream& proof;
    long long roots = 0, with_empty = 0, leaves = 0, branches = 0;

    explicit Verifier(std::istream& input) : proof(input) {}

    // One simple path, possibly zero-length. Its starting vertex a is
    // the first endpoint of a prospective edge ab. The second path
    // starts at b and must avoid every vertex used by the first one.
    void second(int c, int v, Set used, int length, Rows& blocked) {
        if (v >= h && (length == 2 || length == 6 || length == 14)) {
            blocked[c] |= one(v);
            blocked[v] |= one(c);
        }
        if (length == 14) return;
        for (int w : neighbors[v])
            if (!(used & one(w))) second(c, w, used | one(w), length+1, blocked);
    }

    void first(int v, int b, Set used, int length, Rows& blocked) {
        if (v >= h) second(v, b, used | one(b), length, blocked);
        if (length == 14) return;
        for (int w : neighbors[v])
            if (w != b && !(used & one(w)))
                first(w, b, used | one(w), length+1, blocked);
    }

    // Domains can only shrink. Directed support for i--j requires that
    // all other neighbors of j can be partners of i on a low two-path.
    bool reduce(Domain& d) const {
        bool modified;
        do {
            modified = false;
            for (int j = n-1; j >= h; --j) {
                if (size_of(d.options[j]) < required[j]) return false;
                Set free = d.options[j] & ~d.forced[j];
                while (free) {
                    int i = __builtin_ctzll(free);
                    free &= free-1;
                    if ((d.forced[j] & ~allowed[i]) ||
                        size_of(d.options[j] & allowed[i]) < required[j]-1) {
                        d.options[i] &= ~one(j);
                        d.options[j] &= ~one(i);
                        modified = true;
                    }
                }
            }
        } while (modified);
        return true;
    }

    void check(Domain d) {
        int pivot = proof.get();
        require(pivot != EOF);
        if (!reduce(d)) {
            require(pivot == 255);
            ++leaves;
            return;
        }
        require(h <= pivot && pivot < n);
        require(size_of(d.forced[pivot]) < required[pivot]);
        ++branches;
        for (int j = h; j < n; ++j) {
            if (!((d.options[pivot] & ~d.forced[pivot]) & one(j))) continue;
            Domain child = d;
            child.forced[pivot] |= one(j);
            child.forced[j] |= one(pivot);
            if (!built[pivot][j]) {
                built[pivot][j] = true;
                first(pivot, j, one(pivot), 0, conflict[pivot][j]);
            }
            for (int i = h; i < n; ++i) {
                child.options[i] &= ~conflict[pivot][j][i];
                require(!(child.forced[i] & ~child.options[i]));
                for (int v : {pivot, j}) {
                    if (size_of(child.forced[v]) == required[v] &&
                        !(child.forced[v] & one(i))) {
                        child.options[i] &= ~one(v);
                        child.options[v] &= ~one(i);
                    }
                }
            }
            check(child);
        }
    }

    void assignment(const std::vector<Set>& types) {
        ++roots;
        n = h + static_cast<int>(types.size());
        require(n == 3*h+8 || n == 3*h+9);
        require(n <= 48);
        for (auto& ns : neighbors) ns.clear();
        for (int i = h; i < n; ++i) {
            incidence[i] = types[i-h];
            if (!incidence[i]) ++with_empty;
            for (int j = 0; j < h; ++j)
                if (incidence[i] & one(j)) {
                    neighbors[i].push_back(j);
                    neighbors[j].push_back(i);
                }
            required[i] = 3-size_of(incidence[i]);
            for (int j = h; j < n; ++j) {
                built[i][j] = false;
                conflict[i][j].fill(0);
            }
        }
        Domain d;
        for (int i = h; i < n; ++i) {
            Rows unavailable{};
            second(i, i, one(i), 0, unavailable);
            allowed[i] = ~unavailable[i] & ~one(i);
            for (int j = h; j < n; ++j) {
                if (j == i) continue;
                if (required[i] == 1 && required[j] == 1 &&
                    !(incidence[i] & incidence[j])) continue;
                d.options[i] |= one(j);
            }
        }
        check(d);
    }

    void graph(int m) {
        int D = 2*h-m;
        require(D == 7 || D == 8);
        std::vector<Set> edges;
        int degree[13]{};
        int previous = -1;
        for (int k = 0; k < m; ++k) {
            int x, y;
            require(bool(std::cin >> x >> y));
            require(0 <= x && x < y && y < h && x*h+y > previous);
            previous = x*h+y;
            edges.push_back(one(x) | one(y));
            ++degree[x]; ++degree[y];
        }
        // f=8 gives degree four everywhere on H. For f=9 there is
        // exactly one high vertex at degree five. Both have l0=8-D.
        for (int special = -1; special < h; ++special) {
            auto types = edges;
            bool valid = true;
            for (int i = 0; i < h; ++i) {
                int target = 4 + (i == special);
                if (degree[i] > target) valid = false;
                for (int k = degree[i]; k < target; ++k) types.push_back(one(i));
            }
            if (D == 7) types.push_back(0);
            if (valid) assignment(types);
        }
    }
};

int main(int argc, char** argv) {
    require(argc == 2);
    std::ifstream proof(argv[1], std::ios::binary);
    require(proof.good());
    Verifier v(proof);
    int seen = 0, id, m;
    while (std::cin >> v.h >> id >> m) {
        require(11 <= v.h && v.h <= 13 && id == seen++);
        v.graph(m);
    }
    require(seen > 0 && proof.peek() == EOF && !proof.bad());
    std::cout << seen << " graphs, " << v.roots << " degree assignments, "
              << v.with_empty << " with L0, " << v.branches << " branches, "
              << v.leaves << " leaves\n";
}
