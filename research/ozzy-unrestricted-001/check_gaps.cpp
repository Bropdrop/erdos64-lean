// Finite extension check for SPACING.md. Compile with C++17.
// Any uncovered case or size limit exits with an error. There is no
// graph-order cutoff in the proof. Every ear adds fresh internal vertices.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <tuple>
#include <utility>
#include <vector>

namespace {
using Mask = std::uint64_t;
using Ear = std::tuple<int,int,int>;
constexpr Mask bit(int i) { return Mask{1} << i; }
constexpr bool power(int x) { return x >= 4 && (x & (x-1)) == 0; }

struct Graph {
    int order = 0;
    Mask adj[64]{};

    void link(int a, int b) {
        if (a == b || (adj[a] & bit(b))) throw std::runtime_error("invalid link");
        adj[a] |= bit(b);
        adj[b] |= bit(a);
    }

    void add(Ear ear) {
        auto [a,b,len] = ear;
        if (order + len - 1 > 64) throw std::runtime_error("mask exhausted");
        for (int i = 1; i < len; ++i) {
            link(a,order);
            a = order++;
        }
        link(a,b);
    }

    // With gap=0 test all cycles through a proposed ear of length extra.
    // Otherwise test a path between ports, with two attachment edges.
    bool bad(int a, int b, int dist, Mask used, int extra, int gap) const {
        if (a == b) return (gap && dist + 2 > gap) || power(dist + extra);
        Mask next = adj[a] & ~used;
        while (next) {
            int v = __builtin_ctzll(next);
            next &= next - 1;
            if (bad(v,b,dist+1,used | bit(v),extra,gap)) return true;
        }
        return false;
    }

    bool legal(int a, int b, int len, int port, int gap) const {
        if (len == 1 && (adj[a] & bit(b))) return false;
        if (bad(a,b,0,bit(a),len,0)) return false;
        Graph h = *this;
        h.add({a,b,len});
        return !h.bad(0,port,0,bit(0),gap+2,gap);
    }
};

struct Search {
    const int gap;
    std::array<long long,40> count{};
    int largest = 0;

    void visit(const Graph &g, int port, int depth) {
        if (depth >= int(count.size())) throw std::runtime_error("depth exhausted");
        ++count[depth];
        largest = std::max(largest,g.order);
        auto needs = [&](int i) { return __builtin_popcountll(g.adj[i]) == 2; };
        std::vector<int> active;
        for (int a=1; a<g.order; ++a)
            if (a != port && needs(a)) active.push_back(a);
        if (active.size() < 2) throw std::runtime_error("unresolved subgraph");

        std::vector<std::vector<Ear>> options(g.order);
        for (int a=1; a<g.order; ++a) {
            if (a == port) continue;
            for (int b=a+1; b<g.order; ++b) {
                if (b == port || !(needs(a) || needs(b))) continue;
                for (int len=1; len<=gap-4; ++len) {
                    if (!g.legal(a,b,len,port,gap)) continue;
                    options[a].emplace_back(a,b,len);
                    options[b].emplace_back(a,b,len);
                }
            }
        }
        // In a completion at most one active vertex can stay degree two.
        auto rank = [&](int v) { return std::make_pair(options[v].size(),v); };
        std::sort(active.begin(),active.end(),[&](int x,int y) { return rank(x)<rank(y); });
        for (int i=0; i<2; ++i) {
            for (auto ear : options[active[i]]) {
                auto [a,b,len] = ear;
                if (i==1 && (a==active[0] || b==active[0])) continue;
                Graph h = g;
                h.add({a,b,len});
                visit(h,port,depth+1);
            }
        }
    }

    void run(long long expected) {
        for (int p=1; p<=gap-2; ++p) {
            for (int q=p; q<=gap-2; ++q) {
                // Length three would put both degree-two ports in a triangle.
                if (p+q<=3 || power(p+q) || power(p+2+gap) || power(q+2+gap)) continue;
                Graph g;
                g.order = p+q;
                for (int i=0; i<g.order; ++i) g.link(i,(i+1)%g.order);
                visit(g,p,0);
            }
        }
        std::cout << "Gap " << gap << "  counts by depth";
        long long total = 0;
        for (auto n : count) if (n) {
            std::cout << ' ' << n;
            total += n;
        }
        std::cout << "  total " << total << "  largest order " << largest << std::endl;
        if (total != expected) throw std::runtime_error("unexpected tree count");
    }
};
} // namespace

int main() {
    Search{8}.run(36);
    Search{9}.run(838);
    Search{10}.run(6928);
    Search{11}.run(79823);
}
