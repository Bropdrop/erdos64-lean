// Local completion under the negation of the seven-step conclusion.
// No degree or order bound on the ambient graph is assumed.
// Space exhaustion or an open branch is a FAILURE of the verification.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using Bits = std::uint64_t;
using namespace std;

static Bits bit(int i) { return Bits{1} << i; }
static int pop(Bits mask) { return __builtin_popcountll(mask); }
static int take(Bits& mask) {
    int v = __builtin_ctzll(mask);
    mask &= mask-1;
    return v;
}
static bool power(int n) { return n >= 2 && !(n & (n-1)); }

struct Test {
    // Terminals 0,1. Contacts 2,4 at 0 and 3,5 at 1.
    static constexpr Bits terminals = 3, contacts = 60;
    int kind, n, peak = 0;
    bool direct;
    Bits adj[64]{}, merged[64]{}, cubic;
    uint64_t nodes = 0, hits = 0;
    vector<uint64_t> levels;

    void insert(int u, int v) {
        if (u==v || (adj[u]&bit(v))) throw logic_error("invalid insertion");
        adj[u] |= bit(v);
        adj[v] |= bit(u);
        if (u==1) u=0;
        if (v==1) v=0;
        merged[u] |= bit(v);
        merged[v] |= bit(u);
    }
    void erase(int u, int v) {
        if (u<2 || v<2 || !(adj[u]&bit(v))) throw logic_error("invalid removal");
        adj[u] ^= bit(v);
        adj[v] ^= bit(u);
        merged[u] ^= bit(v);
        merged[v] ^= bit(u);
    }
    Test(int k, bool d) : kind(k), direct(d) {
        const string labels = k==1 ? "xyabcdm12345" : "xyabcdm1234567890";
        n = int(labels.size());
        cubic = k==1 ? bit(n)-1 : bit(7)-1;
        vector<string> arms = {"cxambyd","c12345d"};
        if (k==2) arms.push_back("c67890d");
        for (const auto& p : arms)
            for (size_t i=1; i<p.size(); ++i)
                insert(labels.find(p[i-1]),labels.find(p[i]));
    }

    Bits ball(int u, int radius) const {
        Bits b = bit(u);
        for (int i=0; i<radius; ++i) {
            Bits q = b;
            while (q) b |= adj[take(q)];
        }
        return b;
    }

    // Length includes the proposed edge uv. Test every possible old
    // path to v. The live diagram has fewer than 64 vertices.
    bool closes(const Bits* g, int u, int v, Bits seen, int length) const {
        if (power(length) && (g[u]&bit(v))) return true;
        if (length>=32 || length>=n) return false;
        Bits opts = g[u] & ~seen & ~bit(v);
        while (opts) {
            int w = take(opts);
            if (closes(g,w,v,seen|bit(w),length+1)) return true;
        }
        return false;
    }

    // Alternative to merging: is there a new power path from x to y
    // using the proposed directed edge u->v? Allow either orientation.
    bool through(int a, int u, int v, Bits seen, int length, bool used) const {
        if (a==1) return used && power(length);
        if (length>=32 || length>=n-1) return false;
        if (!used && a==u)
            return !(seen&bit(v)) && through(v,u,v,seen|bit(v),length+1,true);
        Bits opts = adj[a] & ~seen;
        if (!used) opts &= ~bit(v);
        while (opts) {
            int b = take(opts);
            if (through(b,u,v,seen|bit(b),length+1,used)) return true;
        }
        return false;
    }

    bool room(int u) const {
        if (u<2) return false;
        if (pop(adj[u])<3) return true;
        if (cubic&bit(u)) return false;
        Bits q = adj[u];
        while (q) if (pop(adj[take(q)])>=4) return false;
        if (kind==2) {
            // At the ends of the two long arms use THETA6.md.
            if ((u==7 || u==11) && pop(adj[u+5])>=4) return false;
            if ((u==12 || u==16) && pop(adj[u-5])>=4) return false;
        }
        return true;
    }
    bool allowed(int u,int v) const {
        if (!room(u) || !room(v) || (pop(adj[u])>=3 && pop(adj[v])>=3)) return false;
        if (closes(adj,u,v,bit(u),2)) return false;
        if (direct) return !through(0,u,v,1,0,false) && !through(0,v,u,1,0,false);
        return !closes(merged,u,v,bit(u),2);
    }

    // All paths hereafter avoid both terminals.
    bool hits14(int u, Bits seen, int left, Bits sites) const {
        if (!left) return sites & bit(u);
        Bits q = adj[u] & ~seen;
        while (q) {
            int v = take(q);
            if (hits14(v,seen|bit(v),left-1,sites)) return true;
        }
        return false;
    }
    Bits reach(int u, Bits seen, unsigned lengths) const {
        Bits r = (lengths&1U) ? bit(u) : 0;
        if (lengths>>1) {
            Bits q = adj[u] & ~seen;
            while (q) {
                int v = take(q);
                r |= reach(v,seen|bit(v),lengths>>1);
            }
        }
        return r;
    }
    Bits links(int u) const {
        return reach(u,terminals|bit(u),(1U<<2)|(1U<<6));
    }
    int fresh() {
        if (n>=62) throw runtime_error("out of labels");
        if (adj[n] || merged[n]) throw logic_error("label still used");
        return n++;
    }

    // Pending is the other contact of a requested pair, or -1.
    void path(int u, int end, int left, Bits seen, int start, int pending, int level) {
        if (u==end || left==0) {
            if (u!=end || left!=0) return;
            if (pending<0) visit(level+1);
            else requireLink(start,pending,-1,level);
            return;
        }
        Bits q = adj[u] & ~seen;
        while (q) {
            int v=take(q);
            path(v,end,left-1,seen|bit(v),start,pending,level);
        }
        if (!room(u)) return;
        q = (bit(n)-1) & ~seen & ~adj[u];
        while (q) {
            int v=take(q);
            if ((v==end)!=(left==1) || !allowed(u,v)) continue;
            insert(u,v);
            path(v,end,left-1,seen|bit(v),start,pending,level);
            erase(u,v);
        }
        if (left>1) {
            int v=fresh();
            insert(u,v);
            path(v,end,left-1,seen|bit(v),start,pending,level);
            erase(u,v);
            --n;
        }
    }
    void requireLink(int v, int end, int pending, int level) {
        if (links(end)&bit(v)) {
            if (pending<0) visit(level+1);
            else requireLink(v,pending,-1,level);
        } else {
            for (int len : {2,6}) path(v,end,len,terminals|bit(v),v,pending,level);
        }
    }
    void visit(int level) {
        if (level>100) throw runtime_error("depth exhausted");
        if (levels.size()<=size_t(level)) levels.resize(level+1);
        ++levels[level];
        ++nodes;
        peak = max(peak,n);
        Bits sites = ball(0,7) & ball(1,7) & ~(terminals|contacts);
        if (n>=17) {
            for (int k=2; k<=5; ++k) {
                if (hits14(k,terminals|bit(k),14,sites)) {
                    ++hits;
                    return;
                }
            }
        }
        Bits need = sites & ~((links(2)&links(3)) | (links(4)&links(5)));
        if (need) {
            int v=take(need);
            requireLink(v,2,3,level);
            requireLink(v,4,5,level);
            return;
        }
        for (int u=2; u<=5; ++u) {
            Bits pairs = contacts & ~bit(u) &
                ~reach(u,terminals|bit(u),(1U<<1)|(1U<<3)|(1U<<7));
            if (!pairs) continue;
            int v=take(pairs);
            for (int len : {1,3,7}) path(v,u,len,terminals|bit(v),v,-1,level);
            return;
        }
        Bits low = ball(0,6) & ball(1,6) & ~terminals;
        while (low) {
            int u=take(low);
            if (pop(adj[u])>=3) continue;
            Bits q=(bit(n)-1) & ~adj[u] & ~bit(u) & ~terminals;
            while (q) {
                int v=take(q);
                if (!allowed(u,v)) continue;
                insert(u,v);
                visit(level+1);
                erase(u,v);
            }
            int w=fresh();
            insert(u,w);
            visit(level+1);
            erase(u,w);
            --n;
            return;
        }
        throw runtime_error("unresolved branch");
    }
};

int main(int argc, char** argv) {
    bool direct = argc==2 && string(argv[1])=="--direct";
    if (argc!=1 && !direct) return 2;
    for (int k : {2,1}) {
        Test t(k,direct);
        t.visit(0);
        cout << "shape " << k << " nodes " << t.nodes << " hits " << t.hits
             << " max order at node " << t.peak << "\nlevels";
        for (auto count : t.levels) cout << " " << count;
        cout << endl;
    }
}
