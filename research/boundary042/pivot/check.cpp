// Bounded pivot calculation, see README.md. No random choices or libraries
// beyond C++17. All graph vertices are 10 * block + corner.
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;

struct Return {
    int target, corner, departure, child, odd;
};

int p[15]; // Prefix contacts away from the pivot, when used.
vector<Return> choices[8];
Return selected[8];
int count_used;
long long leaves, survivors, nodes;

int dist(int a, int b = 0) {
    int t = abs(a-b);
    return min(t, 10-t);
}

// All calls have at most 17 turns, each contributing at most ten.
struct Ring {
    bitset<200> possible{1};
    int parity = 0;
    void turn(int d) {
        parity ^= (d+1) % 2;
        auto longer = d ? possible << (11-d) : bitset<200>{};
        possible = (possible << (1+d)) | longer;
    }
    bool hit() const {
        for (int q = 4; q < 200; q *= 2)
            if (possible[q]) return true;
        return false;
    }
};

void prepare(int slot) {
    int z = 2 + 2*(slot/2), h = slot%2;
    auto &list = choices[slot];
    list.clear();
    for (int x = 2-h; x <= 14; ++x) {
        for (int c = 1; c < 10; ++c) {
            Ring ring;
            ring.turn(dist(z));
            if (h) ring.turn(1);
            for (int j = 1; j < x; ++j) ring.turn(p[j]);
            ring.turn(dist(c));
            if (!ring.hit()) list.push_back({x,c,z,h,ring.parity});
        }
    }
}

bool compatible(Return a, Return b) {
    if (a.target > b.target) swap(a,b);
    int x = a.target, y = b.target;
    if (x == y) {
        if (a.departure == b.departure || !(a.child+b.child)
            || a.corner == b.corner) return false;
    } else if (a.corner == p[x]) return false;
    if (a.odd != b.odd) return true;

    Ring ring;
    if (x == y) ring.turn(dist(a.corner,b.corner));
    else {
        ring.turn(dist(a.corner,p[x]));
        for (int j = x+1; j < y; ++j) ring.turn(p[j]);
        ring.turn(dist(b.corner));
    }
    if (a.departure == b.departure) ring.turn(2);
    else {
        ring.turn(dist(a.departure,b.departure));
        if (a.child) ring.turn(1);
        if (b.child) ring.turn(1);
    }
    return !ring.hit();
}

// Recover the concrete links and compress each ten-cycle only between
// successive used contacts. This keeps both arcs when there are two.
struct Edge { int to, length; };
struct Graph {
    Edge edges[190][3];
    int degree[190]{};
    bool seen[190]{};
    int start[8], next[8];
    void edge(int u, int v, int length) {
        if (u == v || degree[u] == 3 || degree[v] == 3) abort();
        edges[u][degree[u]++] = {v,length};
        edges[v][degree[v]++] = {u,length};
    }
    void rim(int b) {
        int first = -1, last = -1;
        for (int u = 10*b; u < 10*b+10; ++u) if (degree[u]) {
            if (degree[u] != 1) abort();
            if (first < 0) first = u;
            else edge(last,u,u-last);
            last = u;
        }
        if (first < last) edge(last,first,10+first-last);
    }
    bool extend(int v, int target, int length) {
        if (length >= 64) return false;
        seen[v] = true;
        for (int j = 0; j < degree[v]; ++j) {
            auto [w,d] = edges[v][j];
            int total = length+d;
            bool found = w == target
                ? total >= 4 && total <= 64 && !(total & (total-1))
                : !seen[w] && extend(w,target,total);
            if (found) {
                seen[v] = false;
                return true;
            }
        }
        seen[v] = false;
        return false;
    }
    bool hit(int first_odd, int last) {
        for (int x = 0; x < last; ++x)
            if (x < 4 || x >= first_odd) edge(10*x+p[x],10*(x+1),1);
        for (int i = 0; i < count_used; ++i) {
            auto [x,c,z,h,odd] = selected[i];
            int v = z;
            if (h) {
                v = 10*(14+z/2);
                if (i == 0 || selected[i-1].departure != z) {
                    edge(z,v,1);
                    ++v;
                } else v += 9;
            }
            start[i] = v;
            next[i] = 10*x+c;
            edge(v,next[i],1);
        }
        for (int b = 0; b < 19; ++b) rim(b);
        for (int i = 0; i < count_used; ++i)
            if (extend(next[i],start[i],1)) return true;
        return false;
    }
};

bool expected() {
    if (count_used != 4 || p[2] != 2 || p[8] != 4) return false;
    for (int reflection : {1,-1}) for (int reverse : {0,1}) {
        int targets[] = {3,7,8,9}, corners[] = {5,6,2,5};
        bool match = true;
        for (int i = 0; i < 4; ++i) {
            auto [x,c,z,h,odd] = selected[i];
            int j = reflection > 0 ? i : 3-i;
            if (reverse && (j == 1 || j == 3)) j = 4-j;
            if (x != targets[j] || c != corners[j] || h || odd != (j!=0))
                match = false;
        }
        if (match) return true;
    }
    return false;
}

void finish() {
    int first_odd = 15, last = 0;
    for (int i = 0; i < count_used; ++i) {
        auto a = selected[i];
        if (a.odd) first_odd = min(first_odd,a.target);
        last = max(last,a.target);
    }
    if (first_odd != 15 && first_odd > 8) return;
    ++leaves;
    Graph graph;
    if (graph.hit(first_odd,last)) return;
    if (!expected()) {
        cerr << "Unclassified configuration\n";
        for (int x = 1; x <= 13; ++x) cerr << p[x];
        cerr << '\n';
        for (int i = 0; i < count_used; ++i) {
            auto [x,c,z,h,odd] = selected[i];
            cerr << x << ' ' << c << ' ' << z << ' ' << h << ' ' << odd << '\n';
        }
        exit(1);
    }
    ++survivors;
}

bool fits(Return a) {
    for (int i = 0; i < count_used; ++i)
        if (!compatible(a,selected[i])) return false;
    return true;
}

void visit(int k) {
    ++nodes;
    if (k == 4) { finish(); return; }
    for (Return a : choices[2*k]) if (fits(a)) {
        selected[count_used++] = a;
        visit(k+1);
        --count_used;
    }
    for (Return a : choices[2*k+1]) if (fits(a)) {
        selected[count_used++] = a;
        for (Return b : choices[2*k+1]) if (a.target < b.target && fits(b)) {
            selected[count_used++] = b;
            visit(k+1);
            --count_used;
        }
        --count_used;
    }
}

int main() {
    for (int word = 0; word < 64; ++word) {
        for (int i = 1; i <= 13; ++i)
            p[i] = i%2 ? 1 : 2+2*((word >> (i/2-1)) & 1);
        for (int k = 0; k < 8; ++k) prepare(k);
        visit(0);
    }
    cout << "64 words, " << nodes << " nodes, " << leaves
         << " concrete tests, " << survivors << " classified survivors\n";
    return survivors == 64 ? 0 : 1;
}
