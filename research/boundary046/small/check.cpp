// Exhaustive rooted triangle-free cubic check. See README.md.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
constexpr int limit = 18;
using Mask = unsigned;
constexpr Mask bit(int i) { return 1u << i; }
constexpr Mask all = bit(limit);
int sizeOf[all], first[all];
int n;
Mask adj[limit];
std::uint64_t generated, canonical, steps, sixRejections, survivors;

// Possible labels at the last vertex of a cycle given counts of the
// previous four labels. Index by the numbers of 1, 3, 7, 15 respectively.
Mask choices[limit][limit][limit][limit];
void prepare() {
    for (Mask m = 1; m < all; ++m) {
        sizeOf[m] = int(m & 1) + sizeOf[m >> 1];
        first[m] = (m & 1) ? 0 : 1 + first[m >> 1];
    }
    constexpr int lower[] = {1,2,4,6}, upper[] = {1,3,7,15};
    for (int s = 0; s < limit; ++s)
    for (int t = 0; t < limit; ++t)
    for (int r = 0; r < limit; ++r)
    for (int w = 0; w < limit; ++w)
    for (int u = 0; u < 4; ++u) {
        int a = s + 2*t + 4*r + 6*w + lower[u];
        int b = s + 3*t + 7*r + 15*w + upper[u];
        bool ok = true;
        for (int p : {4,8,16,32})
            if (a <= p && p <= b) ok = false;
        if (ok) choices[s][t][r][w] |= bit(u);
    }
}

// Extend a simple path with smallest vertex s and current end v.
// The bit masks are sets of vertices. They never contain the root.
std::vector<Mask> cycles;
std::uint64_t stamp[all];
void walk(int s, int v, Mask path) {
    if ((adj[v] & bit(s)) && sizeOf[path] >= 3 && stamp[path] != canonical) {
        stamp[path] = canonical;
        cycles.push_back(path);
    }
    Mask next = adj[v] & ~path & ~(bit(s)-1);
    for (; next; next &= next-1) {
        int u = first[next];
        walk(s,u,path | bit(u));
    }
}

Mask selected[4], site[limit];
std::vector<Mask> last[limit];

// An induced six-cycle of six 15s can use at most one distinguished
// incidence if it misses 32. With one 7 and five 15s it can use none
// at its 15s. Both common intervals contain 64.
bool tooManyTurns() {
    int capacity = 0;
    int hits[limit][limit]{};
    for (Mask c : cycles) {
        if (sizeOf[c] != 6 || sizeOf[c & selected[3]] < 5 ||
            (c & (selected[0] | selected[1]))) continue;
        bool induced = true;
        for (Mask b = c; b; b &= b-1)
            if (sizeOf[adj[first[b]] & c] != 2) induced = false;
        if (!induced) continue;
        if (!(c & selected[2])) ++capacity;
        for (Mask b = c & selected[3]; b; b &= b-1) {
            int i = first[b];
            for (Mask h = adj[i] & c; h; h &= h-1) ++hits[i][first[h]];
        }
    }
    int forced = 0;
    for (Mask b = selected[3]; b; b &= b-1) {
        int i = first[b], least = hits[i][first[adj[i]]];
        for (Mask h = adj[i]; h; h &= h-1)
            least = std::min(least,hits[i][first[h]]);
        forced += least;
    }
    return forced > capacity;
}

bool assign(int k) {
    ++steps;
    if (k == n) {
        if (!tooManyTurns()) return true;
        ++sixRejections;
        return false;
    }
    Mask possible = 15;
    for (Mask c : last[k]) {
        possible &= choices[sizeOf[selected[0]&c]][sizeOf[selected[1]&c]]
                           [sizeOf[selected[2]&c]][sizeOf[selected[3]&c]];
        if (!possible) return false;
    }
    for (; possible; possible &= possible-1) {
        int t = first[possible];
        selected[t] |= site[k];
        bool found = assign(k+1);
        selected[t] &= ~site[k];
        if (found) return true;
    }
    return false;
}

void test() {
    ++canonical;
    cycles.clear();
    for (int s = 1; s < n; ++s) walk(s,s,bit(s));

    // Prefer vertices completing many nearly finished cycles. This
    // affects only order. Check each cycle at its last assigned site.
    Mask todo = bit(n)-2;
    for (int k = 1; k < n; ++k) {
        std::uint64_t score[limit]{};
        for (Mask c : cycles) {
            Mask pending = c & todo;
            Mask weight = bit(limit - sizeOf[pending]);
            for (Mask b = pending; b; b &= b-1)
                score[first[b]] += weight;
        }
        int best = first[todo];
        for (Mask b = todo; b; b &= b-1)
            if (score[first[b]] > score[best]) best = first[b];
        site[k] = bit(best);
        last[k].clear();
        for (Mask c : cycles)
            if ((c & todo) == site[k]) last[k].push_back(c);
        todo &= ~site[k];
    }
    if (assign(1)) {
        ++survivors;
        if (n != 6) throw std::logic_error("surviving rooted assignment");
    }
}

// An alternative discovery numbering lists original vertex order[i]
// in position i. Its first k positions are fixed and contain used.
// Only original vertices through done have all their neighbors known.
int order[limit];
bool smaller(int i, int k, Mask used, int done) {
    if (i > done || order[i] > done) return false;
    Mask neighbors = adj[order[i]], fresh = neighbors & ~used;
    Mask row = (bit(sizeOf[fresh])-1) << k;
    for (int j = 0; j < k; ++j)
        if (neighbors & bit(order[j])) row |= bit(j);
    if (row != adj[i]) return row < adj[i];
    int end = k;
    for (Mask b = fresh; b; b &= b-1) order[end++] = first[b];
    do {
        if (smaller(i+1,end,used|fresh,done)) return true;
    } while (std::next_permutation(order+k,order+end));
    return false;
}

// Number the root 0, then process vertices in discovery order.
// v is the current vertex. k is the first undiscovered label.
// Further neighbors of v have label at least start.
void generate(int v, int k, int start) {
    if (v == n) {
        ++generated;
        if (!smaller(0,1,1,n-1)) test();
        return;
    }
    if (v == k) return;
    if (sizeOf[adj[v]] == 3) {
        if ((v == 3 || v == 7) && smaller(0,1,1,v)) return;
        generate(v+1,k,v+2);
        return;
    }
    for (int j = start; j <= k && j < n; ++j) {
        if (sizeOf[adj[j]] == 3 || (adj[v] & adj[j])) continue;
        adj[v] |= bit(j);
        adj[j] |= bit(v);
        generate(v,std::max(k,j+1),j+1);
        adj[j] &= ~bit(v);
        adj[v] &= ~bit(j);
    }
}
} // namespace

int main(int argc, char **argv) {
    bool quick = argc == 2 && std::string(argv[1]) == "--through-16";
    if (argc != 1 && !quick) return 2;
    prepare();
    for (n = 6; n <= (quick ? 16 : limit); n += 2) {
        generated = canonical = steps = sixRejections = survivors = 0;
        std::fill(stamp,stamp+all,0);
        generate(0,1,1);
        if (canonical == 0 || survivors != (n == 6 ? 1u : 0u))
            throw std::logic_error("unexpected census");
        std::cout << n << " generated " << generated << " canonical "
                  << canonical << " assignments " << steps
                  << " six-rejections " << sixRejections
                  << " surviving graphs " << survivors << '\n';
    }
}
