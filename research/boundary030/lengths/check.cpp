// Orders five through eight of a shortest balanced circuit on O and T pieces.
// seven.py independently checks the path table against the marked graphs.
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
const vector<Arc> paths[] = {
    {{0,0,1,0}, {1,1,7,28}},
    {{0,0,3,2}, {1,1,5,24}},
    {{0,0,2,0}, {0,1,13,124}, {1,0,9,112}, {1,1,6,12}},
    {{0,0,4,8}, {0,1,11,114}, {1,0,11,120}, {1,1,4,2}},
    {{0,0,4,2}, {0,1,11,114}, {1,0,11,120}, {1,1,4,8}},
    {{0,0,2,0}, {0,1,9,112}, {1,0,13,124}, {1,1,6,12}},
    {{0,0,1,0}, {1,1,7,9}, {1,1,11,120}},
    {{0,0,3,4}, {1,1,5,1}, {1,1,9,112}},
    {{0,0,2,0}, {0,1,9,97}, {1,0,9,13}, {1,1,10,108}},
    {{0,0,4,16}, {0,1,7,65}, {1,0,11,29}, {1,1,8,76}},
    {{0,0,5,1}, {0,1,6,48}, {1,0,6,12}, {1,1,13,61}},
    {{0,0,4,2}, {0,1,11,99}, {1,0,7,9}, {1,1,8,104}},
    {{0,0,6,18}, {0,1,9,67}, {1,0,9,25}, {1,1,6,72}},
};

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
            for (int k = 0; k < 26; ++k) {
                Word q{32 * p.code + k, {0, 0}};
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
    cerr << "Unresolved at order " << m << " with chord " << ip << ' ' << jp << endl;
    exit(1);
}

U marks(int z) {
    U slots = 0;
    for (Arc a : paths[z]) slots |= a.mask;
    return slots;
}

void test(int a, int b, int link, int s) {
    for (int i = n; i > 0; --i, a >>= 5) {
        piece[i] = (a & 31) / 2;
        twist[i-1] = a & 1;
    }
    for (int i = n+1; i < m; ++i, b >>= 5) {
        piece[i] = (b & 31) / 2;
        twist[i] = b & 1;
    }
    twist[n] = link;
    int f = twist[0], g = twist[m-1];
    for (int z = 0; z < 13; ++z) {
        piece[0] = z;
        for (int ip = -1; ip < 7; ++ip) {
            if (ip >= 0 && !(marks(z) >> ip & 1)) continue;
            Arc first = {0,0,100,0};
            for (Arc r : paths[z])
                if ((ip < 0 || !(r.mask >> ip & 1)) && first.w > r.w) first = r;
            if (first.w != s) continue;
            twist[0] = f ^ first.y;
            twist[m-1] = g ^ first.x;
            twice.clear();
            single.clear();
            common = ip < 0 ? 0 : ~U(0);
            ++total;
            if (ip < 0) ++unchorded;
            if (direct(0,0,0,0,0)) continue;
            if (ip < 0) examine(-1,-1);
            else for (int j = 2; j <= m-2; ++j)
                for (int k = 0; k < 7; ++k)
                    if (marks(piece[j]) >> k & 1) examine(ip, 7*j+k);
        }
    }
}

// Orders seven and eight when every position outside the possible chord
// ends is an ordinary piece with gaps three and five.
U chord_marks, attainable;
bool residual(int i, int y, int x0, int cost, U used) {
    if (chord_marks && (used & chord_marks) == chord_marks) return false;
    if (m < 7 || m > 8) abort();
    if (i == m) {
        cost += y ^ x0 ^ twist[m-1];
        if (cost % 2) abort();
        if (cost <= 10 || cost == 16 || cost == 32 || cost == 64) return true;
        if (cost == 24 || cost == 48 || cost == 56) attainable |= used & ~chord_marks;
        return false;
    }
    for (Arc a : paths[piece[i]]) {
        int join = i ? (a.x ^ y ^ twist[i-1]) : 0;
        if (residual(i+1, a.y, i ? x0 : a.x, cost + a.w + join,
                     used | (U(a.mask) << (7*i)))) return true;
    }
    return false;
}

void rotations(int d) {
    int parity = 0;
    for (int i = 0; i < m; ++i) parity += paths[piece[i]][0].w;
    for (int b = 0; b < 1 << m; ++b) {
        if ((parity + __builtin_popcount(b)) % 2) continue;
        for (int i = 0; i < m; ++i) twist[i] = (b >> i) & 1;
        ++total;
        attainable = 0;
        if (residual(0,0,0,0,0)) continue;
        ++paired;
        bool ok = false;
        for (int i = 0; i < m; ++i) {
            int bound = 2;
            if (d > 0 && (i == 0 || i == d))
                bound = min(d,m-d) == 2 ? 1 : 0;
            if (__builtin_popcountll((attainable >> (7*i)) & 127) > bound)
                ok = true;
        }
        if (!ok) {
            cerr << "Unresolved ordinary case " << m << " chord distance " << d << endl;
            exit(1);
        }
    }
}

void ordinary() {
    for (m = 7; m <= 8; ++m) {
        total = paired = 0;
        fill(piece, piece+m, 1);
        chord_marks = 0;
        rotations(-1);
        for (int d = 2; d <= m/2; ++d) {
            for (piece[0] = 0; piece[0] < 13; ++piece[0])
                for (piece[d] = 0; piece[d] < 13; ++piece[d])
                    for (U i = 1; i <= 64; i *= 2) if (marks(piece[0]) & i)
                        for (U j = 1; j <= 64; j *= 2) if (marks(piece[d]) & j) {
                            chord_marks = i | (j << (7*d));
                            rotations(d);
                        }
            piece[0] = piece[d] = 1;
        }
        cout << "order " << m << " ordinary cases " << total
             << " needing detours " << paired << endl;
    }
}

int main() {
    n = 2;
    auto left = words(n);
    for (m = 5; m <= 6; ++m) {
        auto right = words(m-1-n);
        total = unchorded = paired = 0;
        for (int s = 1; s <= 7; ++s) {
            int residual = 0;
            for (const auto &a : left) {
                U x = forbid(a.end[0] | a.end[1] << 1, s);
                U y = forbid(a.end[1] | a.end[0] << 1, s);
                for (const auto &b : right) {
                    int bit = (__builtin_ctzll(a.end[0]) + __builtin_ctzll(b.end[0]) + s) % 2;
                    if ((b.end[0] & (bit ? y : x)) || (b.end[1] & (bit ? x : y))) continue;
                    ++residual;
                    test(a.code, b.code, bit, s);
                }
            }
            cout << "order " << m << " fixed cost " << s << " remaining words " << residual << endl;
        }
        cout << "tested " << total << " including chordless " << unchorded
             << " two-detour tests passed " << paired << endl;
    }
    ordinary();
}
