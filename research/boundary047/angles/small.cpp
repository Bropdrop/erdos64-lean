// Independent verifier for SMALL.md. C++17, no external libraries.
#include <algorithm>
#include <array>
#include <bitset>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

struct Interval {
    int lo, hi;
    Interval operator+(Interval t) const { return {lo + t.lo, hi + t.hi}; }
    Interval operator-(Interval t) const { return {lo - t.lo, hi - t.hi}; }
    bool misses(int loss = 0) const {
        for (int p : {4,8,16,32,64})
            if (lo <= p && p <= max(lo, hi - loss)) return false;
        return true;
    }
};
constexpr Interval site[] = {{1,1},{2,3},{4,7},{6,15}};
struct Face {
    int d;
    array<int,4> count;
    int marks;
    Interval range;
    int loss;
    string word() const {
        string w;
        for (int i=0; i<4; ++i) w += string(count[i], '0'+i);
        return w + ":" + to_string(marks);
    }
};
vector<Face> labels;
vector<int> allowed;

void generate() {
    for (int n=4; n<=6; ++n)
    for (int a=0; a<=n; ++a)
    for (int b=0; a+b<=n; ++b)
    for (int c=0; a+b+c<=n; ++c) {
        int z = n-a-b-c;
        for (int k=0; k<=min(n,b+2*c+2*z); ++k) {
            Interval t{a+2*b+4*c+6*z-k, a+3*b+7*c+15*z-k};
            if (t.misses())
                labels.push_back({n,{a,b,c,z},k,t,b+c+z-max(0,k-2*c-2*z)});
        }
    }
}

constexpr int unknown = -1;
int d, center, U[6], V[6], W[6];
bitset<6> gap, spokeMark, rimMark;
Interval spoke[6], rim[6];
vector<int> choices[6];
long long nodes;

int nextPos(int i) { return (i+1)%d; }
int prevPos(int i) { return (i+d-1)%d; }

// W[i] has its spoke, and known incident rim edges of indices < fixed.
bool fits(int i, int x, int fixed) {
    if (x == unknown) return true;
    Face a = labels[x];
    int m = spokeMark[i], known = 1;
    for (int j : {prevPos(i), i}) {
        if (--a.count[U[j]] < 0) return false;
        if (fixed > 0 && j < fixed && !gap[j]) {
            if (--a.count[V[j]] < 0) return false;
            m += rimMark[j];
            ++known;
        }
    }
    return m <= a.marks && a.marks - m <= a.d - known;
}

// Test all patches of at least two rim vertices contained in the prefix.
// Until the last rim edge is assigned we omit sets needing that edge.
bool patches(int length, bool closed) {
    int available = 0;
    for (int j=0; j<length; ++j)
        if (W[j] != unknown) available |= 1<<j;
    for (int mask=available; mask; mask=(mask-1)&available) {
        if ((mask & (mask-1)) == 0) continue;
        if (!closed && (mask & 1) && (mask & (1<<(d-1)))) continue;
        bitset<6> selected(mask);
        Interval sum{}, spokes{};
        int loss = 0, edges = 0;
        for (int j=0; j<length; ++j) if (selected[j]) {
            const Face& w = labels[W[j]];
            sum = sum + w.range;
            loss += w.loss;
            spokes = spokes + spoke[j];
            if (!gap[j] && selected[nextPos(j)]) {
                sum = sum - rim[j];
                ++edges;
            }
        }
        const Face& s = labels[center];
        if (!(sum + s.range - spokes).misses(loss + s.loss)) return false;
        // Proper connected run without the center. Pairs have exact upper end.
        int n = int(selected.count());
        if (n < d && edges == n-1 && !sum.misses(n==2 ? 0 : loss)) return false;
    }
    return true;
}

// Add the rim edge from j to j+1. Return true if some completion survives.
bool extend(int i, int budget);
bool edge(int j, int budget) {
    int h = nextPos(j);
    for (int f=0; f<=1; ++f) for (int v=0; v<4; ++v) {
        if (gap[j] && (f || v)) continue;
        if (f && !U[j] && !v) continue;
        if (f && U[j]==1 && (spokeMark[j] || spokeMark[h])) continue;
        rimMark[j] = f;
        V[j] = v;
        rim[j] = site[U[j]] + site[v] - Interval{2*f,f};
        if (!fits(j,W[j],j+1) || !fits(h,W[h],j+1)) continue;
        if (h==0) {
            if (patches(d,true)) return true;
        } else if (patches(h+1,false) && extend(h+1,budget)) return true;
    }
    return false;
}
bool extend(int i, int budget) {
    ++nodes;
    if (i==d) return edge(d-1,budget);
    for (int x : choices[i]) {
        int left = budget - (x==unknown);
        if (left < 0) continue;
        W[i] = x;
        if (i==0 ? extend(1,left) : edge(i-1,left)) return true;
    }
    return false;
}

bool survivor(int budget) {
    const Face& s = labels[center];
    d = s.d;
    int n = 0;
    for (int i=0; i<4; ++i)
        for (int k=0; k<s.count[i]; ++k) U[n++] = i;
    do {
        // Start at a lexicographically least cyclic rotation of U.
        bool least = true;
        for (int j=1; j<d; ++j) for (int i=0; i<d; ++i) {
            int v = U[(i+j)%d];
            if (v==U[i]) continue;
            if (v<U[i]) least = false;
            break;
        }
        if (!least) continue;
        for (int mask=0; mask<(1<<d); ++mask) {
            spokeMark = mask;
            if (int(spokeMark.count()) != s.marks) continue;
            bool legal = true;
            for (int i=0; i<d; ++i) {
                int a = U[prevPos(i)], b = U[i], m = spokeMark[i];
                if (m && !a && !b) legal = false;
                if (b==1 && m && spokeMark[nextPos(i)]) legal = false;
                spoke[i] = site[a] + site[b] - Interval{2*m,m};
                choices[i] = {unknown};
                for (int x : allowed)
                    if (fits(i,x,0) && (s.range + labels[x].range - spoke[i]).misses())
                        choices[i].push_back(x);
            }
            if (!legal) continue;
            for (int g=0; g<(1<<d); ++g) {
                gap = g;
                bool good = true;
                for (int j=0; j<d; ++j)
                    if (gap[j] && (U[j] || gap[prevPos(j)])) good = false;
                if (good && extend(0,budget)) return true;
            }
        }
    } while (next_permutation(U,U+d));
    return false;
}

int main() {
    generate();
    const string bound = "33211" "535133023220000" "63335323233321120222211";
    if (labels.size() != bound.size()) return 1;
    for (int x=0; x<int(labels.size()); ++x) allowed.push_back(x);
    for (center=0; center<int(labels.size()); ++center) {
        int k = bound[center]-'0';
        cout << labels[center].word() << " " << k << "\n";
        if (k && survivor(k-1)) return 2;
    }
    cout << "checked " << labels.size() << " labels, " << nodes << " nodes\n";

    // For vertices at distance >=2, keep exactly the zero-bound labels.
    allowed.clear();
    for (int x=0; x<int(labels.size()); ++x)
        if (bound[x]=='0') allowed.push_back(x);
    for (string remove : {"00001:1","01111:0","00011:2"}) {
        nodes = 0;
        auto it = find_if(allowed.begin(), allowed.end(),
                          [&](int x){ return labels[x].word() == remove; });
        if (it==allowed.end()) return 3;
        center = *it;
        if (survivor(0)) return 4;
        cout << "excluded " << remove << " against " << allowed.size()
             << " labels, " << nodes << " nodes\n";
        allowed.erase(it);
    }
}
