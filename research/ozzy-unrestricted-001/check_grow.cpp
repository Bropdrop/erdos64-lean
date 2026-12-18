// Rooted one-step extensions. Exhaustion of partial graphs.
// A size limit or an unresolved branch is a verification failure.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
using namespace std;
using Mask = uint64_t;
Mask bit(int i) { return Mask(1)<<i; }
int pop(Mask q) { return __builtin_popcountll(q); }
int take(Mask& q) {
    int u=__builtin_ctzll(q);
    q&=q-1;
    return u;
}

struct Test {
    // Labels 0..L form the original path. Optional y is reserved.
    static constexpr int y=62;
    const int L, budget;
    const bool terminals;
    int n=0, peak=0;
    Mask g[63]{};
    uint64_t nodes=0, cycles=0, extended=0;

    void flip(int a,int b) {
        g[a]^=bit(b);
        g[b]^=bit(a);
    }

    // Does inserting the proposed edge complete a forbidden cycle?
    // The initial k=2 counts that edge and the final step to v.
    bool bad(int u,int v,Mask used,int k) const {
        if ((k==4 || k==8 || k==16) && (g[u]&bit(v))) return true;
        if (k>=n+terminals || k>=16) return false;
        Mask q=g[u]&~used&~bit(v);
        while (q) {
            int w=take(q);
            if (bad(w,v,used|bit(w),k+1)) return true;
        }
        return false;
    }

    // Look for a finished extension or choose a deficient endpoint.
    // For the latter keep the intersection of the used sets for the
    // longest paths considered to this endpoint.
    bool walk(int u,Mask used,int k,int fresh,Mask& opts,int& low,int& best) const {
        if (fresh>budget) return false;
        if (k==L+1) return true;
        if (k>=best && fresh+(L+1-k)<=budget && k>=2 && pop(g[u])<3) {
            if (k>best || low<0 || u<low) {
                best=k;
                low=u;
                opts=used;
            } else if (u==low) opts&=used;
        }
        Mask q=g[u]&~used&~bit(y);
        while (q) {
            int v=take(q);
            if (walk(v,used|bit(v),k+1,fresh+(v>L),opts,low,best)) return true;
        }
        return false;
    }

    void visit() {
        ++nodes;
        peak=max(n,peak);
        if (n>=y) throw runtime_error("label exhaustion");
        int low=-1,best=1;
        Mask opts=0;
        if (walk(1,3,1,0,opts,low,best)) {
            ++extended;
            return;
        }
        if (low<0) throw runtime_error("open branch");
        // At length L any neighbor outside one qualifying path
        // would already give an extension, except for y.
        if (best<L) opts=bit(n+1)-1;
        if (terminals && pop(g[y])<2 && !(g[0]&bit(low))) opts|=bit(y);
        opts&=~g[low]&~bit(low);
        while (opts) {
            int v=take(opts);
            if (terminals && v==0 && (pop(g[0])>=2 || (g[y]&bit(low)))) continue;
            if (v!=n && bad(low,v,bit(low),2)) {
                ++cycles;
                continue;
            }
            bool added=(v==n);
            if (added) ++n;
            flip(low,v);
            visit();
            flip(low,v);
            if (added) --n;
        }
    }
    void run() {
        n=L+1;
        for (int i=0;i<L;++i) flip(i,i+1);
        visit();
        cout << terminals << " " << L << " " << budget << " " << nodes << " "
             << cycles << " " << extended << " " << peak+terminals << endl;
    }
};

int main() {
    cout << "terminals length budget nodes cycles extended max_order\n";
    for (int k : {0,1}) {
        uint64_t total=0;
        for (int L=2; L<=(k?15:24); ++L) {
            int budget=(k && L>=10 && L<=14) ? 10 : 4;
            Test t{L,budget,bool(k)};
            t.run();
            total+=t.nodes;
        }
        cout << "total " << k << " " << total << endl;
    }
}
