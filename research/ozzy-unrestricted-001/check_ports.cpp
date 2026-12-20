// Local ear exhaustion for PORTS.md. Build with C++17.
// All graph-order or recursion guards fail loudly, never prune.
// No graph-order bound is assumed for the putative counterexample.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <tuple>
#include <utility>
#include <vector>
namespace {
using Mask = std::uint64_t;
using Ear = std::tuple<int,int,int>;
constexpr Mask bit(int i) { return Mask{1} << i; }
constexpr bool power(int n) { return n >= 4 && !(n & (n-1)); }
int pop(Mask &xs) {
    int i = __builtin_ctzll(xs);
    xs &= xs-1;
    return i;
}
// A set of path lengths, each in 0..63. Does augmenting by extra
// edges give any forbidden length? Any candidate with more than 64
// vertices aborts, so there is no need for higher powers.
bool closes(Mask lengths, int extra) {
    if (!extra) return false;
    for (int p=4; p<=64; p*=2)
        if (p>extra && (lengths & bit(p-extra))) return true;
    return false;
}

struct Graph {
    int order = 0;
    Mask adj[64]{};
    void link(int a, int b) {
        if (a == b || (adj[a] & bit(b))) throw std::runtime_error("invalid link");
        adj[a] |= bit(b);
        adj[b] |= bit(a);
    }
    void add(Ear ear) {
        auto [a,b,len] = ear;
        if (order+len-1 > 64) throw std::runtime_error("mask exhausted");
        for (int i=1; i<len; ++i) {
            link(a,order);
            a = order++;
        }
        link(a,b);
    }
    // Enumerate all simple paths starting at a fixed vertex. The
    // 'stop' parameter permits stopping at the target in a pair test.
    void paths(int a, int dist, Mask used, Mask *masks, int stop=-1) const {
        masks[a] |= bit(dist);
        if (a == stop) return;
        Mask next = adj[a] & ~used;
        while (next) {
            int v = pop(next);
            paths(v,dist+1,used | bit(v),masks,stop);
        }
    }
};
struct TripleSearch {
    int port = 0, third = 0;
    std::array<long long,65> by_depth{};
    int largest = 0;

    // The smallest spacing is between 0 and port. Swapping its
    // ends permits either order of the two remaining spacings.
    struct Profile { int a,b,c; Mask A,B,C; };
    std::vector<Profile> profiles;
    Mask allowed(int g,int total){
        Mask ret=0;
        for(int p=1; p+2<=g;++p)
            if(!power(p+2+g) && !power(p+2+total-g)) ret |= bit(p);
        return ret;
    }
    void fill(){
        for(int a=3; a<=14;++a)for(int b=a; b<=42-a-b;++b)
            for(int c=b; c<=42-a-b;++c) {
                const int n=a+b+c;
                if(power(n))continue;
                profiles.push_back({a,b,c,allowed(a,n),allowed(b,n),allowed(c,n)});
            }
        std::cout<<"profiles "<<profiles.size()<<std::endl;
    }
    // Return 1 if some profile works. Return -1 only if every
    // profile already fails a maximum-length test. A longer ear
    // cannot repair that failure. A 0 rejects only this ear.
    int legal(const Graph &g) {
        Mask p[64]{}, q[64]{};
        g.paths(0,0,bit(0),p);
        if(p[port]>>13)return -1;
        g.paths(port,0,bit(port),q,third);
        int ok=0;
        for(auto r:profiles){
            if(!(p[port]&~r.A)){
                if((!(p[third]&~r.B) && !(q[third]&~r.C)) ||
                   (!(p[third]&~r.C) && !(q[third]&~r.B))) return 1;
            }
            if(!(p[port]>>(r.a-1)) &&
              ((!(p[third]>>(r.b-1)) && !(q[third]>>(r.c-1))) ||
               (!(p[third]>>(r.c-1)) && !(q[third]>>(r.b-1)))))ok=1;
        }
        return ok?0:-1;
    }
    void visit(const Graph &g, int depth) {
        if (depth>=int(by_depth.size())) throw std::runtime_error("depth exhausted");
        ++by_depth[depth];
        largest = std::max(largest,g.order);
        Mask fixed=bit(0)|bit(port)|bit(third);
        // Only choose a vertex after computing its full option
        // list. Later lists may stop when already as long.
        int few=99999;
        std::vector<Ear> best;
        for(int a=1;a<g.order;++a) {
            if(fixed&bit(a) || __builtin_popcountll(g.adj[a])!=2)continue;
            Mask old[64]{};
            g.paths(a,0,bit(a),old);
            std::vector<Ear> options;
            for(int b=1;b<g.order && int(options.size())<few;++b){
                if(b==a || fixed&bit(b))continue;
                for(int len=1;len<=10;++len) {
                    if(len==1 && (g.adj[a]&bit(b)))continue;
                    if(closes(old[b],len))continue;
                    Graph h=g;
                    h.add({a,b,len});
                    int f=legal(h); if(f<0)break; if(!f)continue;
                    options.emplace_back(a,b,len);
                }
            }
            if(options.empty()) return;
            if(int(options.size())<few) {
                best=options;
                few=int(best.size());
            }
        }
        if(best.empty()) throw std::runtime_error("unresolved graph");
        for(auto ear:best) { Graph h=g; h.add(ear); visit(h,depth+1); }
    }
    void run(){
        fill();
        // A cycle through 0 and port, with third either on it or
        // internal to one fresh ear. Orient to make the first arc
        // no longer than the second, allowing the two other rim
        // gaps in either order.
        for(int i=1;i<=12;++i)for(int j=i;j<=12;++j){
            if(i+j<=3 || power(i+j))continue;
            Graph g;
            port=i;
            g.order=i+j;
            for(int a=0;a<g.order;++a)g.link(a,(a+1)%g.order);
            for(third=1;third<g.order;++third)
                if(third!=port && legal(g)>0)visit(g,0);
            for(int a=1;a<g.order;++a)for(int b=a+1;b<g.order;++b){
                if(a==port || b==port)continue;
                for(int len=2;len<=10;++len){
                    if(power(b-a+len)||power(g.order-(b-a)+len))continue;
                    Graph h=g;
                    h.add({a,b,len});
                    Mask old[64]{};
                    h.paths(0,0,bit(0),old,port);
                    if(old[port]>>13)break;
                    for(third=g.order;third<h.order;++third)
                        if(legal(h)>0)visit(h,0);
                }
            }
        }
        long long sum=0;
        std::cout<<"three-port search by depth";
        for(auto x:by_depth) if(x){std::cout<<" "<<x;sum+=x;}
        std::cout<<"  total "<<sum<<"  largest "<<largest<<std::endl;
    }
};

struct PairSearch {
    const int max_ports, lower_order, k, extra;
    int port = 0;
    std::array<long long,65> by_depth{}, small{};
    int largest = 0;
    void visit(const Graph &g, int depth, Mask fixed) {
        if (depth>=int(by_depth.size())) throw std::runtime_error("depth exhausted");
        ++by_depth[depth];
        largest = std::max(largest,g.order);
        std::vector<int> candidates;
        for (int a=0; a<g.order; ++a)
            if (__builtin_popcountll(g.adj[a])==2 && !(fixed & bit(a)))
                candidates.push_back(a);
        int budget = max_ports - __builtin_popcountll(fixed);
        bool extend_all = int(candidates.size()) <= budget;
        if (extend_all) {
            if (g.order >= lower_order) throw std::runtime_error("unresolved graph");
            ++small[g.order];
            // Emit every possible full small region, also those
            // appearing as subgraphs of another one.
            std::cout<<"case "<<extra-2<<" "<<port<<" "<<g.order;
            for(int i=0;i<g.order;++i) for(int j=i+1;j<g.order;++j)
                if(g.adj[i]&bit(j))std::cout<<" "<<i<<"-"<<j;
            std::cout<<"\n";
            // A current graph with few degree-two vertices could still
            // grow to the prohibited order. Try every additional ear.
            candidates.clear();
            for (int a=0; a<g.order; ++a)
                if (!(fixed & bit(a))) candidates.push_back(a);
        }
        std::vector<std::vector<Ear>> options(g.order);
        int empty = 0;
        for (int a : candidates) {
            Mask old[64]{};
            g.paths(a,0,bit(a),old);
            for (int b=0; b<g.order; ++b) {
                if (b==a || (fixed & bit(b)) || (extend_all && b<a)) continue;
                for (int len=1; len<=k-2; ++len) {
                    if (len==1 && (g.adj[a] & bit(b))) continue;
                    if (closes(old[b],len)) continue;
                    Graph h = g;
                    h.add({a,b,len});
                    Mask after[64]{};
                    h.paths(0,0,bit(0),after,port);
                    // A newly overlong port path uses the entire ear
                    // and stays overlong if the ear is made longer.
                    if (after[port] >> (k+1)) break;
                    if (!closes(after[port],extra))
                        options[a].emplace_back(a,b,len);
                }
            }
            if (!extend_all && options[a].empty() && ++empty>budget) return;
        }
        auto rank = [&](int a){ return std::make_pair(options[a].size(),a); };
        std::sort(candidates.begin(),candidates.end(),
                  [&](int i,int j){return rank(i)<rank(j);});
        for (int a : candidates) {
            // Branch on the first candidate that still gains an edge.
            // Earlier candidates are fixed in this branch and descendants.
            for (auto ear : options[a]) {
                if (fixed & bit(std::get<1>(ear))) continue;
                Graph h = g;
                h.add(ear);
                visit(h,depth+1,fixed);
            }
            if (!extend_all) {
                if (--budget < 0) break;
                fixed |= bit(a);
            }
        }
    }
    void run() {
        for (int i=1; i<=k; ++i) for (int j=i; j<=k; ++j) {
            if (i+j<=3 || power(i+j)) continue;
            if (extra && (power(i+extra) || power(j+extra))) continue;
            Graph g;
            port=i;
            g.order=i+j;
            for (int a=0; a<g.order; ++a) g.link(a,(a+1)%g.order);
            visit(g,0,bit(0)|bit(port));
        }
        long long sum=0;
        std::cout<<"ports "<<max_ports<<"  k "<<k<<"  extra "<<extra<<"  by depth";
        for (auto x : by_depth) if (x) {std::cout<<" "<<x; sum+=x;}
        std::cout<<"  total "<<sum<<"  largest "<<largest<<"  small by order";
        for (int i=0; i<65; ++i) if (small[i]) std::cout<<" "<<i<<"="<<small[i];
        std::cout<<std::endl;
    }
};
}
int main() {
    for (int g=4; g<=10; ++g) PairSearch{4,10,g-2,g+2}.run();
    TripleSearch{}.run();
}
