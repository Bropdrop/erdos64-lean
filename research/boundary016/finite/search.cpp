// Complete a partial graph from the two terminals of a minimum failure.
// Usage: search CAP seed [prefix ...].  See README.md for the replay tree.
#include <algorithm>
#include <string>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>

using Mask = uint32_t;
static Mask bit(int v) { return Mask(1) << v; }
static int first(Mask s) { return __builtin_ctz(s); }
static int size(Mask s) { return __builtin_popcount(s); }
static Mask all(int n) { return bit(n) - 1; }

struct Graph {
    int n = 0;
    Mask nbr[32] = {};
    Mask high = 0;
    Mask full = 0;
    Mask locked = 0; // terminal, or neighbor of a terminal or of a high vertex

    void add(int u, int v) {
        nbr[u] |= bit(v);
        nbr[v] |= bit(u);
        for (int x : {u, v}) {
            int d = size(nbr[x]);
            if (d >= (x < 2 ? 2 : 3)) full |= bit(x);
            if (d >= 4) {
                high |= bit(x);
                locked |= nbr[x];
            }
        }
    }
    // All endpoints reachable at forbidden distances before adding a new edge.
    void avoid(int v, Mask seen, int depth, int limit, Mask &banned) const {
        if (depth == 3 || depth == 7 || depth == 15) banned |= bit(v);
        if (depth == limit) return;
        for (Mask m = nbr[v] & ~seen; m; m &= m-1) {
            int w = first(m);
            avoid(w, seen | bit(w), depth + 1, limit, banned);
        }
    }
};

struct Search {
    int cap;
    int frontier = -1;
    std::vector<int> prefix;
    uint64_t nodes = 0, leaves = 0;
    uint64_t depth_counts[50] = {};

    void explore(const Graph &g, int step) {
        if (step==frontier) {
            for (int x : prefix) std::cout << " " << x;
            std::cout << "\n";
            return;
        }
        ++nodes;
        ++depth_counts[step];
        Mask open = all(g.n) & ~g.full;
        if (!open) {
            std::cout << "CANDIDATE " << g.n << "\n";
            for (int x=0; x<g.n; ++x) std::cout << x << " " << g.nbr[x] << "\n";
            std::exit(2);
        }
        int v = first(open);
        int need = 3 - size(g.nbr[v]);
        Mask banned = bit(v) | g.nbr[v] | (g.full & g.locked);
        int limit = g.n >= 16 ? 15 : g.n >= 8 ? 7 : 3;
        g.avoid(v,bit(v),0,limit,banned);
        Mask choices = all(g.n) & ~banned;
        int children = 0;
        choose(g,step,v,choices,need,children);
        if (children==0) ++leaves;
        if (step < int(prefix.size()) && (prefix[step] < 0 || prefix[step] >= children))
            throw std::runtime_error("invalid branch prefix");
    }

    void choose(const Graph &g, int step, int v, Mask choices, int need, int &children) {
        if (size(choices) + cap - g.n < need) return;
        if (!need) {
            int slot = children++;
            if (step < int(prefix.size()) && prefix[step] != slot) return;
            if (frontier >= 0) prefix.push_back(slot);
            explore(g, step+1);
            if (frontier >= 0) prefix.pop_back();
            return;
        }
        for (Mask todo = choices; todo; todo &= todo-1) {
            int x = first(todo);
            if (g.full & bit(x)) {
                if (g.locked & bit(x)) continue;
                if (size(g.nbr[x]) >= (cap-1)/2) continue;
            }
            bool twin = false;
            for (Mask m = choices & all(x); m; m &= m-1) {
                int y = first(m);
                if ((g.nbr[x] & ~bit(y)) == (g.nbr[y] & ~bit(x))) {twin=true; break;}
            }
            if (twin) continue;
            Graph h = g;
            h.add(v,x);
            if (h.high & h.locked) continue;
            bool ok = true;
            for (Mask m = h.nbr[x] | bit(v) | bit(x); m; m &= m-1) {
                int w = first(m);
                if (w >= 2 && size(h.nbr[w] & (h.high | 3u)) >= 3) {ok=false; break;}
            }
            if (!ok) continue;
            Mask more = todo & ~bit(x);
            if (need > 1) {
                Mask forbidden = 0;
                h.avoid(v,bit(v),0,h.n >= 16 ? 15 : h.n >= 8 ? 7 : 3,forbidden);
                more &= ~forbidden;
            }
            choose(h,step,v,more,need-1,children);
        }
        if (g.n + need <= cap) {
            Graph h = g;
            for (int j=0; j<need; ++j) h.add(v,h.n++);
            choose(h,step,v,0,0,children);
        }
    }
};

int main(int argc, char **argv) {
    if (argc<3) return 1;
    Search search{};
    search.cap = std::stoi(argv[1]);
    int seed = std::stoi(argv[2]);
    if (search.cap < 6 || search.cap>31 || (seed!=0 && seed!=1)) return 1;
    if (argc == 5 && std::string(argv[3]) == "--frontier") {
        search.frontier = std::stoi(argv[4]);
    } else for (int i=3; i<argc; ++i) search.prefix.push_back(std::stoi(argv[i]));
    Graph g;
    g.n = 6-seed;
    g.add(0,2); g.add(0,3); g.add(1,4); g.add(1,5-3*seed);
    g.locked = all(g.n);
    search.explore(g,0);
    if (search.frontier >= 0) return 0;
    std::cout << "cap " << search.cap << " shared " << seed << " prefix";
    for (int x : search.prefix) std::cout << " " << x;
    std::cout << " nodes " << search.nodes << " leaves " << search.leaves << " by_step";
    for (auto d : search.depth_counts) if (d) std::cout << " " << d;
    std::cout << "\n";
}
