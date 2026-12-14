// Regenerate irregular rooted graphs and all surviving common intervals.
// Vertices 0,...,k-1 are cubic, k,...,n-1 are high and independent.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
constexpr int limit = 14;
constexpr int lo[] = {1,2,4,6}, hi[] = {1,3,7,15};
constexpr int bit(int i) { return 1 << i; }
int countBits[bit(limit)], first[bit(limit)];
int allowed[limit][limit][limit][limit];
void init() {
    for (int m = 1; m < bit(limit); ++m) {
        countBits[m] = countBits[m/2]+m%2;
        first[m] = m%2 ? 0 : first[m/2]+1;
    }
    for (int i=0; i<limit; ++i)
    for (int j=0; j<limit; ++j)
    for (int r=0; r<limit; ++r)
    for (int w=0; w<limit; ++w)
    for (int t=0; t<4; ++t) {
        int a=i+2*j+4*r+6*w+lo[t], b=i+3*j+7*r+15*w+hi[t];
        bool ok=true;
        for (int p : {4,8,16,32}) if (a<=p && p<=b) ok=false;
        if (ok) allowed[i][j][r][w] |= bit(t);
    }
}

struct Search {
    int n,k;
    int adj[limit]{}, type[limit]{}, used[4]{}, order[limit]{};
    std::uint64_t rows=0, complete=0, survivors=0;
    std::vector<int> cycles, last[limit];
    Search(int nn,int kk) : n(nn),k(kk) {
        for (int i=1; i<=3; ++i) { adj[i]=1; adj[0]|=bit(i); }
        used[0]=bit(n)-bit(k);
    }

    bool quick=false, success=false;
    void walk(int s, int v, int path) {
        if ((adj[v]&bit(s)) && countBits[path]>=3) cycles.push_back(path);
        if (quick && countBits[path]>=6) return;
        int next=adj[v] & ~path & ~(bit(s)-1);
        for (; next; next&=next-1)
            walk(s,first[next],path|bit(first[next]));
    }

    void color(int i) {
        if (quick && success) return;
        if (i==k) {
            if (quick) { success=true; return; }
            ++survivors;
            std::cout<<"survivor "<<n<<" high "<<n-k<<" types ";
            for (int j=1; j<n; ++j) std::cout<<type[j];
            std::cout<<" rows";
            for (int j=1; j<n; ++j) std::cout<<" "<<adj[j];
            std::cout<<'\n';
            if (n!=7 && n!=9) throw std::logic_error("unexpected survivor");
            return;
        }
        int possible=15;
        for (int c : last[i]) {
            possible &= allowed[countBits[c&used[0]]][countBits[c&used[1]]]
                               [countBits[c&used[2]]][countBits[c&used[3]]];
            if (!possible) return;
        }
        int v=order[i];
        for (; possible; possible&=possible-1) {
            int t=first[possible];
            used[t]|=bit(v);
            type[v]=t;
            color(i+1);
            used[t]^=bit(v);
        }
    }

    void check(bool shortOnly) {
        quick=shortOnly;
        success=false;
        cycles.clear();
        for (int s=1; s<n; ++s) walk(s,s,bit(s));
        int todo=bit(k)-2;
        for (int i=1; i<k; ++i) {
            int best=first[todo], minSize=limit;
            last[i].clear();
            for (int c : cycles) {
                int rem=c&todo;
                if (rem && countBits[rem]<minSize) {
                    minSize=countBits[rem];
                    best=first[rem];
                    if (minSize==1) break;
                }
            }
            order[i]=best;
            for (int c : cycles) if ((c&todo)==bit(best)) last[i].push_back(c);
            todo ^= bit(best);
        }
        color(1);
    }

    void generate(int i=1) {
        ++rows;
        // In a lexicographically minimum numbering the three terminals
        // have nondecreasing rows. None is adjacent to another.
        if (i>=3 && i<=4 && adj[i-2]>adj[i-1]) return;
        int need=0;
        for (int j=k; j<n; ++j) {
            int missing=std::max(0,4-countBits[adj[j]]);
            if (missing>k-i) return;
            need+=missing;
        }
        int left=0;
        for (int j=i; j<k; ++j) left+=3-countBits[adj[j]];
        if (need>left) return;
        if (i==k) {
            ++complete;
            check(true);
            if (success) check(false);
            return;
        }
        int candidates=0;
        for (int j=std::max(i+1,4); j<n; ++j) {
            if (j<k && (countBits[adj[j]]==3 || (adj[i]&adj[j]))) continue;
            candidates |= bit(j);
        }
        choose(i,3-countBits[adj[i]],candidates);
    }

    void choose(int i,int remaining,int candidates) {
        if (remaining==0) { generate(i+1); return; }
        while (countBits[candidates]>=remaining) {
            int j=first[candidates];
            candidates ^= bit(j);
            adj[i]|=bit(j);
            adj[j]|=bit(i);
            choose(i,remaining-1,candidates);
            adj[i]^=bit(j);
            adj[j]^=bit(i);
            // In one class choose an initial segment among vertices
            // with identical already processed neighbors.
            for (int t=candidates; t; t&=t-1) {
                int a=first[t];
                if ((j<k)==(a<k) && adj[j]==adj[a]) candidates ^= bit(a);
            }
        }
    }
};
} // namespace

int main() {
    init();
    for (int n=5; n<=limit; ++n) {
        std::uint64_t rows=0,complete=0,survivors=0;
        for (int k=4; k<n; ++k) {
            Search s(n,k);
            s.generate();
            rows+=s.rows;
            complete+=s.complete;
            survivors+=s.survivors;
        }
        std::cout<<n<<" prefixes "<<rows<<" graphs "<<complete
                 <<" survivors "<<survivors<<std::endl;
    }
}
