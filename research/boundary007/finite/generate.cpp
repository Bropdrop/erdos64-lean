// Adapted from ../../boundary005/bipartite/generate.cpp for up to three degree-two points.
// Search heuristic only. verify.cpp checks the generated proof independently.
// In each row the direct and sharing arrays hold binary path codes.
// paired includes the diagonal for introduced points to exclude self-pairs.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <stdexcept>
#include <vector>
using Mask = std::uint64_t;
constexpr int N = 64;
Mask bit(int i) { return Mask{1} << i; }
struct Row {
    int direct[N], share[N];
    Mask blocked = 0;
};
struct Generator {
    bool terminal[64]{};
    int remaining = 3;
    int cap, pts = 6, n = 0;
    int deg[N]{}, at[N][3], block[N][3];
    Mask paired[N]{};
    std::uint64_t states = 0, cuts = 0;
    FILE *out;
    void byte(int i) {
        if (i < 0 || i >= 256 || std::putc(i, out) == EOF) throw std::runtime_error("output");
    }
    void code(int v) { byte(v & 255); byte(v >> 8); }
    void add(int p, int q, int r) {
        block[n][0] = p; block[n][1] = q; block[n][2] = r;
        for (int a : block[n]) {
            at[a][deg[a]++] = n;
            paired[a] |= bit(p) | bit(q) | bit(r);
        }
        n++;
    }
    void pop() {
        --n;
        for (int a : block[n]) {
            --deg[a];
            for (int b : block[n]) if (a != b) paired[a] ^= bit(b);
        }
    }
    // Extend a simple incidence path by a block and a point. Each step
    // appends two neighbor indices to the code, even for nonlexicographic p.
    void paths(Row& row, int p, int prev, int t, int enc, Mask seen, Mask blocks) const {
        int x = 0;
        for (int i = 0; i < deg[p]; ++i) {
            int b = at[p][i];
            if (b == prev) continue;
            int prefix = enc * 2 + x++;
            if (blocks & bit(b)) continue;
            int y = 0;
            for (int q : block[b]) {
                if (q == p) continue;
                int w = prefix * 2 + y++;
                if (seen & bit(q)) continue;
                if (t == 3 || t == 7) {
                    if (!row.direct[q]) row.direct[q] = w;
                    row.blocked |= bit(q);
                }
                if (t == 2 || t == 6) {
                    if (!row.share[q]) row.share[q] = w;
                }
                if (t < 7) paths(row, q, b, t + 1, w, seen | bit(q), blocks | bit(b));
            }
        }
    }
    void visit(int forced = -1, int last = -1) {
        ++states;
        Mask active = 0;
        for (int i = 0; i < pts; i++) if (!terminal[i] && deg[i] < 3) active |= bit(i);
        if (!active) throw std::runtime_error("completion");
        Row rows[N];
        Mask done = 0;
        auto compute = [&](int i) {
            if (done & bit(i)) return;
            done |= bit(i);
            rows[i] = Row{};
            rows[i].blocked = paired[i];
            paths(rows[i], i, -1, 1, 1, bit(i), 0);
        };
        auto emit = [&](int i) {
            byte(i);
            for (int j = 0; j < pts; ++j)
                if (!terminal[j] && deg[j] < 3 && !(paired[i] & bit(j))) code(rows[i].direct[j]);
        };
        int p = forced, best = 999;
        if (p >= 0) compute(p);
        std::vector<int> chosen;
        int sum = 0, ones = 0, twos = 0;
        // Choose a pivot with few old partners. In parallel, greedily
        // accumulate pairwise incompatible points for the packing bound.
        for (int i = 0; i < pts; ++i) if (!terminal[i] && deg[i] < 3) {
            compute(i);
            int avail = __builtin_popcountll(active & ~rows[i].blocked);
            int need = 2 * (3 - deg[i]) - avail;
            if (forced < 0 && avail * 4 - deg[i] < best) {
                p = i;
                best = avail * 4 - deg[i];
            }
            if (need <= 0) continue;
            bool ok = true;
            for (int j : chosen)
                if (!(rows[i].blocked & bit(j)) || !rows[i].share[j]) ok = false;
            if (!ok && need > sum) { chosen.clear(); sum = ones = twos = 0; ok = true; }
            if (!ok) continue;
            chosen.push_back(i);
            sum += need;
            if (need >= 2) ++twos; else ++ones;
            int saved = 2 * std::min(remaining, twos)
                      + std::min(ones, std::max(0, remaining - twos));
            if (sum - saved > cap - pts) {
                ++cuts;
                byte(chosen.size());
                for (int a : chosen) {
                    emit(a);
                    for (int b : chosen) {
                        if (a == b) break;
                        code(rows[a].share[b]);
                    }
                }
                return;
            }
        }
        byte(0);
        emit(p);
        if (deg[p] == 2 && remaining) {
            terminal[p] = true;
            --remaining;
            visit();
            ++remaining;
            terminal[p] = false;
        }
        // Keep one eligible degree-one partner per incident block. New
        // points, when used, must start with the first unused label.
        int possible[N], end = 0;
        Mask twin = 0;
        for (int i = last + 1; i < pts; ++i) if (!terminal[i] && deg[i] < 3 && !(rows[p].blocked & bit(i))) {
            if (deg[i] == 1) {
                if (twin & bit(at[i][0])) continue;
                twin |= bit(at[i][0]);
            }
            possible[end++] = i;
        }
        int old = pts;
        if (old < cap) possible[end++] = old;
        if (old + 1 < cap) possible[end++] = old + 1;
        for (int u = 0; u < end; ++u) for (int v = u+1; v < end; ++v) {
            int q = possible[u], r = possible[v];
            if (r == old+1 && q != old) continue;
            if (r < old) {
                if (paired[q] & bit(r)) continue;
                compute(q);
                code(rows[q].direct[r]);
                if (rows[q].direct[r]) continue;
            }
            add(p, q, r);
            pts = std::max(old, r+1);
            if (deg[p] == 3) visit();
            else visit(p, q);
            pop();
            pts = old;
        }
    }
    void run(int limit, int root, const char *name) {
        cap = limit;
        if (cap < 10 || cap > N || root < 1 || root > 2) throw std::runtime_error("arguments");
        out = std::fopen(name, "wb");
        if (!out) throw std::runtime_error("output path");
        byte(cap); byte(root);
        add(0,1,3); add(1,2,4); add(0,2,5);
        if (root == 1) { add(0,4,6); pts = 7; }
        else { add(0,6,7); pts = 8; }
        visit();
        if (std::fclose(out)) throw std::runtime_error("write");
        std::printf("cap %d root %d states %llu cuts %llu\n", cap, root,
                    (unsigned long long)states, (unsigned long long)cuts);
    }
};
int main(int argc, char **argv) {
    if (argc != 4) return 1;
    Generator{}.run(std::atoi(argv[1]), std::atoi(argv[2]), argv[3]);
}
