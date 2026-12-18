// Independent checks of the arithmetic and initial path tables in the
// public ordinary reader. Supply its directory with -I when compiling.
#include <array>
#include <iostream>
#include <set>
#include <vector>
#include <stdexcept>
// Renaming removes C++'s implicit return 0 for main. The renamed
// function is never called. Only the Replay methods are used.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main devine_reader_entry
#include <check_ordinary_bound.cpp>
#undef main
#pragma GCC diagnostic pop

namespace {
void expect(bool good, const char *problem) {
    if (!good) throw std::runtime_error(problem);
}

const std::set<int> prohibited{4, 8, 16, 32, 64};
bool by_inequalities(int a, int b, int room) {
    if ((a+b)%2 != 0) return false;
    for (int q : {2, 4, 8, 16, 32, 64}) {
        if (q >= std::abs(a-b)+2 && q <= a+b-2 && a+b+q <= 2*(room+2))
            return true;
    }
    return false;
}

long long partner_tests = 0, row_tests = 0, source_tests = 0, instances = 0;
using Graph = std::vector<std::vector<int>>;

void enumerate(const Graph &g, int x, int depth, std::vector<bool> &used,
               std::vector<std::set<int>> &lengths) {
    used[x] = true;
    lengths[x].insert(depth);
    for (int y : g[x])
        if (!used[y]) enumerate(g, y, depth+1, used, lengths);
    used[x] = false;
}

void test(int c, int d, int span) {
    Replay reader(64, c, d, span);
    ++instances;
    int n = c + (d == 2);
    Graph g(n);
    auto join = [&](int x, int y) {
        g.at(x).push_back(y);
        g.at(y).push_back(x);
    };
    for (int x=0; x<c; ++x) join(x, (x+1)%c);
    if (d == 1) join(0, span);
    if (d == 2) {
        join(0, c);
        join(c, span);
    }
    for (int x=0; x<n; ++x) {
        expect(reader.degree[x] == int(g[x].size()), "root degree");
        for (int y : g[x]) expect(reader.adj[x] & (1ULL<<y), "root edge");
    }
    // All distinct remaining budgets AT OR BELOW the current root.
    for (int b=0; b<=64-n; ++b) {
        for (int a=1; a<=b+1; ++a) {
            for (int k=1; k<=b+1; ++k) {
                bool got = (reader.partner[b][a] >> k) & 1;
                expect(got == by_inequalities(a,k,b), "partner");
                ++partner_tests;
            }
        }
    }

    const int allowance = 65-n;
    for (int u=0; u<n; ++u) {
        if (g[u].size() != 2) continue;
        ++source_tests;
        std::vector<bool> seen(n);
        std::vector<std::set<int>> lengths(n);
        enumerate(g,u,0,seen,lengths);
        // Pass all positive lengths (including beyond the actual order
        // budget) to the path routine. Compare each in-budget bit directly.
        std::array<Mask,64> permitted{};
        Mask live = 0;
        for (int v=0; v<n; ++v) {
            if (u == v) continue;
            permitted[v] = ~Mask{1};
            live |= (1ULL<<v);
        }
        bool ok = reader.paths(u, 1ULL<<u, 0, permitted.data(), live);
        expect(ok == (live != 0), "early stop");
        for (int v=0; v<n; ++v) {
            if (u == v) continue;
            expect(bool(live & (1ULL<<v)) == (permitted[v] != 0), "live");
            for (int a=1; a<=allowance; ++a) {
                bool can = true;
                for (int j : lengths[v])
                    if (a+j>c || prohibited.count(a+j)) can = false;
                expect(can == bool((permitted[v]>>a)&1), "path constraint");
                ++row_tests;
            }
        }
    }
}
} // namespace

int main() {
    for (int c=23; c<=64; ++c) {
        if (prohibited.count(c)) continue;
        for (int d : {1,2}) {
            if (c+d-1>64) continue;
            for (int s=2; 2*s<=c; ++s) {
                if (!prohibited.count(s+d) && !prohibited.count(c-s+d)) test(c,d,s);
            }
        }
        if (2*c<=64) test(c,3,0);
    }
    expect(instances == 1342, "root count");
    std::cout << "roots " << instances << ", sources " << source_tests
              << ", path bits " << row_tests << ", partner bits " << partner_tests << '\n';
}
