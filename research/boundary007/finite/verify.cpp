// Adapted from ../../boundary005/bipartite/verify.cpp for up to three degree-two points.
// Independent checker. Nothing about the generator's path search or choice
// of saturation order is assumed, including whether it finds all exclusions.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

void require(bool ok, const char *message) {
    if (!ok) throw std::runtime_error(message);
}

class Checker {
    bool terminal[64]{};
    int remaining = 3;
    int cap, m = 0;
    std::istream &in;
    using Triple = std::array<int,3>;
    std::vector<Triple> triples;
    std::vector<std::vector<int>> graph;
    unsigned long long states = 0, cuts = 0, witnesses = 0;

    int byte() {
        int c = in.get();
        require(c != std::char_traits<char>::eof(), "short stream");
        return c;
    }
    bool deficient(int p) const { return !terminal[p] && graph[p].size() < 3; }

    bool paired(int p, int q) const {
        for (int a : graph[p])
            for (int b : graph[q])
                if (a == b) return true;
        return false;
    }

    void insert(Triple t) {
        int b = cap + int(triples.size());
        require(b < 2*cap, "too many blocks");
        for (int p : t)
            require(0 <= p && p < cap && deficient(p), "invalid point");
        for (int j = 0; j < 3; ++j)
            for (int i = 0; i < j; ++i)
                require(t[i] != t[j] && !paired(t[i],t[j]), "repeated pair");
        triples.push_back(t);
        for (int p : t) {
            m = std::max(m, p+1);
            graph[p].push_back(b);
            graph[b].push_back(p);
        }
    }

    void undo(int before) {
        for (int p : triples.back()) graph[p].pop_back();
        graph[cap+triples.size()-1].clear();
        triples.pop_back();
        m = before;
    }

    // One start bit, then one choice per edge among neighbors in insertion
    // order excluding the previous vertex. Zero leaves the pair unblocked.
    bool path(int p, int q, bool sharing = false) {
        int code = byte();
        code += 256 * byte();
        if (code == 0) return false;
        int len = 0;
        while ((code >> (len+1)) != 0) ++len;
        require(sharing ? (len == 4 || len == 12) : (len == 6 || len == 14),
                "wrong length");
        std::array<bool,128> seen{};
        seen[p] = true;
        int prev = -1;
        for (int i = len-1; i >= 0; --i) {
            int choice = (code >> i) & 1;
            int next = -1;
            for (int a : graph[p])
                if (a != prev && choice-- == 0) { next = a; break; }
            require(next != -1 && !seen[next], "absent edge or repeated vertex");
            seen[next] = true;
            prev = p;
            p = next;
        }
        require(p == q, "wrong endpoint");
        ++witnesses;
        return true;
    }

    std::vector<int> partners(int p) {
        std::vector<int> candidates;
        for (int j = 0; j < m; ++j)
            if (p != j && deficient(j) && !paired(p,j) && !path(p,j))
                candidates.push_back(j);
        return candidates;
    }

    void cut(int k) {
        int fresh = 0;
        std::vector<int> U, discounts;
        for (int i = 0; i < k; ++i) {
            int p = byte();
            require(p < m && deficient(p), "bad cut point");
            auto possible = partners(p);
            for (int q : U) {
                require(p != q && std::find(possible.begin(), possible.end(), q) == possible.end(),
                        "cut pair might lie in a single new block");
                require(path(p,q,true), "cut pair might share a new point");
            }
            U.push_back(p);
            int need = std::max(0, 2*(3-int(graph[p].size())) - int(possible.size()));
            fresh += need;
            discounts.push_back(std::min(2, need));
        }
        std::sort(discounts.rbegin(), discounts.rend());
        for (int j = 0; j < std::min(k, remaining); ++j)
            fresh -= discounts[j];
        require(fresh > cap-m, "packing fits within budget");
        ++cuts;
    }

    void visit(int forced = -1, int last = -1) {
        ++states;
        int k = byte();
        if (k > 0) { cut(k); return; }
        int p = byte();
        require(p < m && deficient(p), "invalid point or complete configuration");
        require(forced < 0 || p == forced, "premature point change");
        std::vector<int> options;
        for (int q : partners(p)) {
            if (q <= last) continue;
            bool twin = false;
            for (int a : options)
                if (graph[q].size() == 1 && graph[q] == graph[a]) twin = true;
            if (!twin) options.push_back(q);
        }
        if (remaining > 0 && graph[p].size() == 2) {
            terminal[p] = true;
            --remaining;
            visit();
            ++remaining;
            terminal[p] = false;
        }
        int before = m;
        if (m < cap) options.push_back(m);
        if (m+1 < cap) options.push_back(m+1);
        for (int q : options) for (int r : options) {
            if (q >= r || (r == m+1 && q != m)) continue;
            if (r < m && (paired(q,r) || path(q,r))) continue;
            insert({p,q,r});
            if (deficient(p)) visit(p,q);
            else visit();
            undo(before);
        }
    }

public:
    Checker(int limit, std::istream &stream) : cap(limit), in(stream), graph(2*cap) {}
    void verify(int root) {
        require(byte() == cap && byte() == root, "wrong cap or root");
        insert({0,1,3}); insert({1,2,4}); insert({0,2,5});
        if (root == 1) insert({0,4,6});
        else insert({0,6,7});
        visit();
        require(in.get() == std::char_traits<char>::eof() && !in.bad(), "trailing data or I/O error");
        std::cout << "VERIFIED cap " << cap << " root " << root
                  << " states " << states << " cuts " << cuts
                  << " paths " << witnesses << '\n';
    }
};

int main(int argc, char **argv) {
    try {
        require(argc == 4, "expected CAP ROOT CERTIFICATE");
        int cap = std::atoi(argv[1]), root = std::atoi(argv[2]);
        require(cap >= 10 && cap <= 64 && 1 <= root && root <= 2, "bad cap or root");
        std::ifstream in(argv[3], std::ios::binary);
        require(bool(in), "missing certificate");
        Checker(cap,in).verify(root);
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
