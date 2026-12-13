// Generate path witnesses in the 92-vertex control. check.py validates every use.
#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;

using Mask = __uint128_t;
constexpr int n = 92;
const int centers[] = {28, 33, 43, 48, 53, 58, 63, 68, 73};
vector<int> adj[n];
vector<Mask> paths[n][n];
Mask deg3;
bool needed[n];
struct Return { int p, q, d; };

Mask bit(int v) { return Mask(1) << v; }
int length(Mask support) {
    return __builtin_popcountll(support) + __builtin_popcountll(support >> 64) - 1;
}
bool power(int k) { return k >= 4 && !(k & (k-1)); }

void search(int s, int v, Mask seen) {
    if (needed[v]) paths[s][v].push_back(seen);
    for (int w : adj[v])
        if (!(seen & bit(w))) search(s, w, seen | bit(w));
}

// Reconstruct the actual vertex order after choosing a path by its support.
bool recover(int v, int end, Mask seen, vector<int>& out) {
    out.push_back(v);
    seen ^= bit(v);
    if (v == end && !seen) return true;
    if (v != end)
        for (int w : adj[v])
            if ((seen & bit(w)) && recover(w, end, seen, out)) return true;
    out.pop_back();
    return false;
}

void emit(int u, int v, Mask support) {
    vector<int> out;
    if (!recover(u, v, support, out)) throw runtime_error("bad support");
    cout << ' ' << out.size();
    for (int w : out) cout << ' ' << w;
}

vector<Return> initial() {
    vector<Return> r;
    fill(begin(needed), end(needed), true);
    for (int p : centers) {
        search(p, p, bit(p));
        for (int q = 0; q < n; q++) if (p != q) {
            array<Mask,n> witness{};
            for (Mask m : paths[p][q]) witness[length(m)] = m;
            paths[p][q] = {};
            const bool center = find(begin(centers), end(centers), q) != end(centers);
            int bound = center ? 23 : (adj[q].size() == 2 ? 13 : 12);
            for (int d = 1; d <= bound; d++) {
                if (d == 1 && witness[1]) continue;
                Mask good = 0;
                for (int b = 4; b <= 128; b *= 2)
                    if (b > d && b-d < n && witness[b-d]) good = witness[b-d];
                if (good) {
                    cout << "S " << p << ' ' << q << ' ' << d;
                    emit(p, q, good);
                    cout << '\n';
                } else {
                    if (center || d > 12) throw runtime_error("unexpected short return");
                    r.push_back({p, q, d});
                }
            }
        }
        paths[p][p].clear();
    }
    return r;
}

// Avoid both endpoints of the opposite connector. If the paths still meet,
// following any shared degree-two interior in both directions must reach
// a shared branch or one of the forbidden endpoints.
struct Group {
    Mask key;
    vector<Mask> examples;
};
vector<Group> options(int u, int v, int p, int q) {
    if (u == v) return {{0, {bit(u)}}};
    Mask banned = bit(p) | bit(q);
    vector<Group> groups;
    for (Mask s : paths[min(u,v)][max(u,v)]) if (!(s & banned)) {
        Mask key = s & deg3;
        auto it = find_if(groups.begin(), groups.end(),
                          [&](auto &g) { return g.key == key; });
        if (it == groups.end()) {
            groups.push_back({key,{s}});
        } else {
            auto& reps = it->examples;
            int d = length(s);
            if (none_of(reps.begin(), reps.end(), [&](Mask x) { return length(x) == d; }))
                reps.push_back(s);
        }
    }
    return groups;
}

bool pair_witness(int i, int j, int p, int q, int u, int v, int d) {
    auto a = options(p, q, u, v), b = options(u, v, p, q);
    for (auto &x : a) for (auto &y : b) if (!(x.key & y.key))
        for (Mask l : x.examples) for (Mask r : y.examples)
            if (!(l & r) && power(d + length(l) + length(r))) {
                cout << "P " << i << ' ' << j;
                emit(p, q, l);
                emit(u, v, r);
                cout << '\n';
                return true;
            }
    return false;
}

int main() {
    int u, v;
    while (cin >> u >> v) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    for (int i = 0; i < n; i++) {
        sort(adj[i].begin(), adj[i].end());
        if (adj[i].size() == 3) deg3 |= bit(i);
    }
    auto r = initial();
    fill(begin(needed), end(needed), false);
    for (auto [p, q, d] : r) needed[p] = needed[q] = true;
    for (int i = 0; i < n; i++) if (needed[i]) {
        needed[i] = false;
        search(i, i, bit(i));
    }
    for (int i = 0; i < int(r.size()); i++) for (int j = 0; j < i; j++) {
        auto [p,q,d] = r[i];
        auto [s,t,e] = r[j];
        if (p == s || pair_witness(i,j,p,s,q,t,d+e)) continue;
        if (q != t) pair_witness(i,j,p,t,q,s,d+e);
    }
}
