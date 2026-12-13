// Propose finite certificates. Only check.py gives the acceptance test.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
using Mask = std::uint64_t;
Mask bit(int x) { return Mask(1) << x; }
int take(Mask &m) {
    int x = __builtin_ctzll(m);
    m &= m - 1;
    return x;
}
int n, m, length;
bool distinct, seam;
Mask adj[64];
int cost[64][64], path[64];
void link(int a, int b, int d) {
    adj[a] |= bit(b);
    adj[b] |= bit(a);
    cost[a][b] = cost[b][a] = d;
}
int witness(int u, int v, Mask seen, int steps, int total) {
    if (adj[u] & bit(v)) {
        int k = total + cost[u][v] + length;
        if (k == 4 || k == 8 || k == 16 || (!seam && k == 32)) return steps+1;
    }
    if (total + length >= (seam ? 15 : 31)) return 0;
    Mask choices = adj[u] & ~seen;
    while (choices) {
        int t = take(choices);
        path[steps] = t;
        int k = witness(t, v, seen | bit(t), steps+1, total+cost[u][t]);
        if (k) return k;
    }
    return 0;
}
void exclude(Mask required, Mask used) {
    if (!required) throw std::logic_error("no certificate");
    int u = __builtin_ctzll(required);
    std::cout.put(char(u));
    int bound = seam ? std::max(14, u/2+12) : m-1;
    for (int j=0; j<=bound; ++j) {
        int v = seam ? 2*j+1-u%2 : n+j;
        if ((adj[u] & bit(v)) || (distinct && (used & bit(v)))) continue;
        int k = witness(u, v, bit(u) | bit(v), 0, 0);
        std::cout.put(char(k));
        if (k) {
            for (int a=0; a<k-1; ++a) std::cout.put(char(path[a]));
        } else {
            link(u, v, length);
            exclude(required & ~(bit(u)|bit(v)), used | bit(u) | bit(v));
            adj[u] &= ~bit(v);
            adj[v] &= ~bit(u);
        }
    }
}
int main(int argc, char **argv) {
    if (argc!=6) return 1;
    n=std::atoi(argv[1]); m=std::atoi(argv[2]); length=std::atoi(argv[3]);
    distinct=std::atoi(argv[4]); seam=std::atoi(argv[5]);
    if (n<1 || m<1 || n+m>60 || length<1 || length>3) return 1;
    if (seam) {
        link(0,1,1);
        for (int i=0; i<34; ++i) link(i,i+2,1);
    } else {
        for (int i=1; i<n+m; ++i) if (i!=n) link(i-1,i,1);
    }
    exclude(bit(seam ? 12 : n)-1, 0);
    return std::cout ? 0 : 1;
}
