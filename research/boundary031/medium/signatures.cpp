// O, T, P orders five and six. The signature and averaging tests
// extend boundary030/lengths/check.cpp to the generated table.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using namespace std;
using U = uint64_t;
struct Arc {
    int x, y, w, mask;  // ends, length and extra marks
};
#include "paths.hpp"

// A word runs from a chosen end of the anchor via two or three pieces.
// Bit i of end[b] records the possibility of cost i ending on side b.
struct Word {
    int code;
    U end[2];
};
vector<Word> words(int n) {
    vector<Word> result = {{0, {1, 0}}};
    for (int i = 0; i < n; ++i) {
        vector<Word> next;
        for (const auto &p : result)
            for (int k = 0; k < 86; ++k) {
                Word q{128 * p.code + k, {0, 0}};
                for (Arc a : paths[k / 2]) {
                    const int t = a.x ^ (k & 1);
                    q.end[a.y] |= (p.end[t] | p.end[1-t] << 1) << a.w;
                }
                next.push_back(q);
            }
        result.swap(next);
    }
    return result;
}

// For each attainable partial length i forbid costs target - i on the other side.
U forbid(U bits, int s) {
    U out = 0;
    for (; bits; bits &= bits-1) {
        int i = s + __builtin_ctzll(bits);
        for (int target : {2,4,6,8,10,16,32,64})
            if (target >= i) out |= U(1) << (target - i);
    }
    return out;
}

int m, n, piece[8], twist[8];
int total, unchorded, paired;
U common;
vector<U> single, twice;

// Intersect mark masks of all direct hits. A chord must block each hit.
bool direct(int i, int y, int x0, int cost, U used) {
    if (i == m) {
        cost += y ^ x0 ^ twist[m-1];
        if (cost % 2) abort();
        if (cost <= 10 || cost == 16 || cost == 32 || cost == 64) {
            common &= used;
            if (!common) return true;
        }
        if (cost == 48) twice.push_back(used);
        if (cost == 24 || cost == 56) single.push_back(used);
        return false;
    }
    for (Arc a : paths[piece[i]]) {
        if (i > n) swap(a.x, a.y);
        int join = i ? (a.x ^ y ^ twist[i-1]) : 0;
        if (direct(i+1, a.y, i ? x0 : a.x, cost + a.w + join,
                   used | (U(a.mask) << (7*i)))) return true;
    }
    return false;
}

// Each nonempty signature must be paired, with at most one link between
// any two positions via an outside piece. Even a prefix gives this test.
bool one_detour(U chord) {
    vector<U> groups;
    U all = 0;
    for (U z : single) {
        if (chord && (z & chord) == chord) continue;
        z &= ~chord;
        if (__builtin_popcountll(z) % 2) return true;
        int size = groups.size();
        for (int i = 0; i < size; ++i) {
            U u = groups[i] & z;
            if (!u || u == groups[i]) continue;
            if (__builtin_popcountll(u) % 2) return true;
            groups[i] ^= u;
            groups.push_back(u);
        }
        if (z & ~all) groups.push_back(z & ~all);
        all |= z;
    }
    for (U g : groups) {
        int positions = 0, most = 0;
        for (; g; g >>= 7) {
            int k = __builtin_popcountll(g & 127);
            if (k) ++positions;
            most = max(most, k);
        }
        if (most >= positions) return true;
    }
    return false;
}

// At order six, bound from below the total number of outside pieces
// meeting a length-48 lift at exactly one mark, summed over such lifts.
bool two_detours(U chord, int p) {
    int count = 0, visits = 0, together[42][42] = {};
    for (U s : twice) {
        if (chord && (s & chord) == chord) continue;
        s &= ~chord;
        ++count;
        visits += __builtin_popcountll(s);
        while (s) {
            int k = __builtin_ctzll(s);
            s &= s-1;
            for (U r = s; r; r &= r-1) ++together[k][__builtin_ctzll(r)];
        }
    }
    int loss = 0;
    for (int i = 0; i < 6; ++i) {
        vector<int> costs;
        for (int j = 0; j < 6; ++j) {
            if (j == i) continue;
            if (p > 0) {
                // Closing a two-step return at a chord end by that chord
                // and the remaining arc must take at least six steps.
                if (i == 0 && abs(j-p) < 3) continue;
                if (j == 0 && abs(i-p) < 3) continue;
                if (i == p && abs((j-p+6)%6 - (6-p)) < 3) continue;
                if (j == p && abs((i-p+6)%6 - (6-p)) < 3) continue;
            }
            int both = 0;
            for (int x = 0; x < 7; ++x)
                for (int y = 0; y < 7; ++y)
                    both = max(both, together[7*min(i,j)+x][7*max(i,j)+y]);
            costs.push_back(both);
        }
        sort(costs.rbegin(), costs.rend());
        for (int j = 0; j < 3 && j < int(costs.size()); ++j) loss += costs[j];
    }
    return visits - loss > 3*count;
}

void examine(int ip, int jp) {
    U chord = ip < 0 ? 0 : (U(1) << ip) | (U(1) << jp);
    if ((common & chord) != chord || one_detour(chord)) return;
    if (m == 6 && two_detours(chord, ip < 0 ? -1 : jp / 7)) {
        ++paired;
        return;
    }
    for (int i=0;i<m;++i) cerr << piece[i] << "/" << twist[i] << " ";
    cerr << "Unresolved at order " << m << " with chord " << ip << ' ' << jp << endl;
    exit(1);
}

U marks(int z) {
    U slots = 0;
    for (Arc a : paths[z]) slots |= a.mask;
    return slots;
}

struct Anchor { int type, mark, x, y; };
vector<Anchor> anchors[10];
int best[43][7];

void prepare() {
    for (int k = 0; k < 43; ++k) {
        for (int r = -1; r < 7; ++r) {
            if (r < 0 && k < 13) continue; // chordless, anchor chosen at P
            if (r >= 0 && !(marks(k) >> r & 1)) continue;
            Arc first = {0,0,100,0};
            for (Arc a : paths[k])
                if ((r < 0 || !(a.mask >> r & 1)) && a.w < first.w) first = a;
            if (first.w > 9) abort();
            if (r >= 0) best[k][r] = first.w;
            anchors[first.w].push_back({k,r,first.x,first.y});
        }
    }
}

// For the nonanchor string, lengths from each fixed end of the
// anchor to its other end, paying both joins. Skip one mark if requested.
struct Costs {
    U data[2][2];
    void build(int j, int k) {
        for (int u = 0; u < 2; ++u) {
            U p[2] = {U(u == 0), U(u == 1)};
            for (int i = 1; i < m; ++i) {
                U q[2] = {0,0};
                for (auto a : paths[piece[i]]) {
                    if (i == j && (a.mask >> k & 1)) continue;
                    if (i > n) swap(a.x,a.y);
                    int t = a.x ^ twist[i-1];
                    q[a.y] |= (p[t] | p[1-t] << 1) << a.w;
                }
                p[0] = q[0];
                p[1] = q[1];
            }
            for (int v = 0; v < 2; ++v) {
                int t = v ^ twist[m-1];
                data[u][v] = p[t] | p[1-t] << 1;
            }
        }
    }

    bool closes(Arc r, Anchor f) const {
        // The other string has positive cost, so retain only lengths below 64.
        U mask = ((U(1) << 11)-1) | (U(1) << 16) | (U(1) << 32);
        U need = (mask >> r.w) | (U(1) << (64-r.w));
        return need & data[r.y ^ f.y][r.x ^ f.x];
    }
};

void test(int a, int b, int link, int s) {
    for (int i = n; i > 0; --i, a >>= 7) {
        piece[i] = (a & 127) / 2;
        twist[i-1] = a & 1;
    }
    for (int i = n+1; i < m; ++i, b >>= 7) {
        piece[i] = (b & 127) / 2;
        twist[i] = b & 1;
    }
    twist[n] = link;
    bool have_P = *max_element(piece+1,piece+m) >= 13;
    int slots[21], count = 0;
    for (int j = 2; j <= m-2; ++j)
        for (int k = 0; k < 7; ++k)
            if (best[piece[j]][k] >= s) slots[count++] = j*7+k;
    Costs all, avoid[42];
    bool ready[42] = {};
    all.build(-1,0);
    for (auto f : anchors[s]) {
        if ((f.type < 13 && !have_P) || (f.mark >= 0 && !count)) continue;
        piece[0] = f.type;
        bool hit = false;
        for (auto r : paths[f.type])
            if ((f.mark < 0 || !(r.mask >> f.mark & 1)) && all.closes(r,f)) {
                hit = true;
                break;
            }
        if (hit) continue;
        int options[21], needed = 0;
        for (int h = 0; h < count && f.mark >= 0; ++h) {
            int v = slots[h];
            if (!ready[v]) {
                avoid[v].build(v/7,v%7);
                ready[v] = true;
            }
            bool direct_hit = false;
            for (auto r : paths[f.type])
                if ((r.mask >> f.mark & 1) && avoid[v].closes(r,f)) {
                    direct_hit = true;
                    break;
                }
            if (!direct_hit) options[needed++] = v;
        }
        if (f.mark >= 0 && !needed) continue;
        twist[0] ^= f.y;
        twist[m-1] ^= f.x;
        twice.clear();
        single.clear();
        common = f.mark < 0 ? 0 : ~U(0);
        ++total;
        if (f.mark < 0) ++unchorded;
        if (direct(0,0,0,0,0)) abort();
        if (f.mark < 0) examine(-1,-1);
        for (int h = 0; h < needed; ++h) examine(f.mark, options[h]);
        twist[0] ^= f.y;
        twist[m-1] ^= f.x;
    }
}
// Bit j in present[t][h] stands for a right word offering length h
// with end t after relabeling by its parity. The unique balancing
// twist is the xor of the two parity offsets, including s on the left.
int main() {
    n=2;
    prepare();
    vector<Word> left = words(n);
    for(m=5; m<=6; ++m){
        vector<Word> right = words(m-1-n);
        total = unchorded = paired = 0;
        for (int s = 1; s <= 9; ++s) {
            long long residual = 0;
            vector<Word> filters;
            for (auto a : left) {
                U x = forbid(a.end[0] | a.end[1] << 1, s);
                U y = forbid(a.end[1] | a.end[0] << 1, s);
                int bit=(__builtin_ctzll(a.end[0])+s)%2;
                filters.push_back({a.code*2+bit,{bit?y:x,bit?x:y}});
            }
            for(int i=0; i<int(right.size()); i+=64) {
                U present[2][64]={};
                int z=min(64,int(right.size())-i);
                for(int j=0;j<z;++j){
                    auto &b=right[i+j];
                    int bit=__builtin_ctzll(b.end[0])%2;
                    for(int t=0;t<2;t++)
                        for(U p=b.end[bit^t];p;p&=p-1)
                            present[t][__builtin_ctzll(p)] |= U(1)<<j;
                }
                for(const auto&a:filters){
                    U live=~U(0)>>(64-z);
                    for(int t=0;t<2 && live;t++)
                        for(U p=a.end[t];p && live;p&=p-1)
                            live &= ~present[t][__builtin_ctzll(p)];
                    for(;live;live&=live-1){
                        auto &b=right[i+__builtin_ctzll(live)];
                        int bit=(a.code&1)^(__builtin_ctzll(b.end[0])%2);
                        ++residual;
                        test(a.code>>1,b.code,bit,s);
                    }
                }
            }
            cout << "order " << m << " fixed cost " << s << " remaining words " << residual << " tested " << total << " two " << paired << endl;
        }
        cout << "tested " << total << " including chordless " << unchorded
             << " two-detour tests passed " << paired << endl;
    }
}
