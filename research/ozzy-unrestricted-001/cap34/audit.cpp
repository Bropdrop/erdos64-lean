// Independent point/line search. In replay mode also verify every rejection
// witness in Yihan Zhuge's EG70TRI1 streams, Zenodo 10.5281/zenodo.21981786.
// No generator or verifier code is imported from the archive.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>

namespace {
using Mask = std::uint64_t;
constexpr int capacity = 39;
using Table = std::array<Mask,capacity>;
using Counts = std::array<Mask,6>; // visits, proposals, paired, C8, C16, completions
constexpr Mask bit(int i) { return Mask{1} << i; }
void require(bool ok, const char* message) {
    if (!ok) throw std::runtime_error(message);
}
int take(Mask &s) {
    const int i = __builtin_ctzll(s);
    s &= s-1;
    return i;
}

struct Stream {
    std::ifstream in;
    Counts header{};
    int byte() {
        int b = in.get();
        require(b >= 0 && b < 256, "truncated stream");
        return b;
    }
    void open(const char* name, int orbit) {
        in.open(name, std::ios::binary);
        for (int b : std::string("EG70TRI1")) require(byte()==b, "wrong format");
        require(byte()==34 && byte()==orbit && byte()==3 && byte()==0, "wrong parameters");
        for (auto &v : header)
            for (int j=0; j<8; ++j) v |= Mask(byte()) << (8*j);
    }
    void check(const Counts &actual) {
        require(actual==header,"wrong totals");
        require(in.get()==-1 && in.eof() && !in.bad(),"excess data or read error");
    }
    void record(int code, Mask candidate, int n, const Table &lines) {
        require(byte()==code,"decision differs from fresh DFS");
        if (code==32) return;
        // Consecutive intersections in the cyclic line list determine
        // physical point vertices, including at both ends of the new line.
        Mask endpoints = 0;
        if (code==16) {
            int pair = byte();
            require(pair<=2,"bad endpoint code");
            Mask copy=candidate;
            int a=take(copy), b=take(copy), c=take(copy);
            endpoints = candidate ^ bit(pair==0 ? c : pair==1 ? b : a);
        }
        Mask points=0, used=0, prev=candidate;
        for (int j=1; j<=code/2; ++j) {
            Mask next = candidate;
            if (j<code/2) {
                int i=byte();
                require(i<n && !(used & bit(i)), "invalid or repeated line");
                used |= bit(i);
                next = lines[i];
            }
            Mask v=prev & next;
            require(v && !(v & (v-1)) && !(points & v),"bad point in cycle");
            if (code==16 && (j==1 || j==code/2)) {
                require(v==(endpoints & -endpoints),"wrong endpoints");
                endpoints ^= v;
            }
            points |= v;
            prev = next;
        }
    }
};

class Search {
    int cap;
    bool positive;
    Stream *proof;
    Table incident{}, line{};
    Counts counts{};
    int maxPoints=0, maxLines=0;
    struct Reach { Mask shortPath=0, longPath=0; };

    // A step x -> line i -> y costs two graph edges. Maintain separate
    // visited masks for both sides. Endpoints can be recorded in bulk.
    void explore(int x, int depth, Mask pts, Mask blocks, Reach &dest) const {
        for (Mask options=incident[x] & ~blocks; options;) {
            int i=take(options);
            Mask ys=line[i] & ~pts;
            if (depth==2) dest.shortPath |= ys;
            if (depth==6) {
                dest.longPath |= ys;
                continue;
            }
            while (ys) {
                int y=take(ys);
                explore(y,depth+1,pts|bit(y),blocks|bit(i),dest);
            }
        }
    }

    void push(int n, Mask s) {
        line[n]=s;
        while (s) incident[take(s)] |= bit(n);
    }

    void visit(int m, int n) {
        ++counts[0];
        maxPoints=std::max(maxPoints,m);
        maxLines=std::max(maxLines,n);
        // Recompute the least unfinished point and its lexicographic
        // lower bound from scratch, including the fixed triangle lines.
        auto full=[&](int x) { return __builtin_popcountll(incident[x])==3; };
        int p=0;
        while (p<m && full(p)) ++p;
        if (p==m) {
            require(n==m,"inconsistent degrees");
            ++counts[5];
            require(positive,"complete configuration");
            return;
        }
        if (n==cap) return;
        int lower=p;
        for (Mask s=incident[p];s;) {
            Mask t=line[take(s)];
            if (take(t)==p) lower=std::max(lower,take(t));
        }
        // Two different lines through p cannot share their second
        // point. Thus q alone determines the order of allowed lines.
        auto allowed=[&](int x) { return !full(x) && !(incident[x] & incident[p]); };
        std::array<Reach,capacity> reach{};
        Mask ready=0;
        auto prepare=[&](int x) {
            if (!(ready & bit(x))) {
                explore(x,0,bit(x),0,reach[x]);
                ready |= bit(x);
            }
        };
        for (int q=lower+1; q<=m && q<cap; ++q) if (allowed(q)) {
            for (int r=q+1; r<=m+(q==m) && r<cap; ++r) if (allowed(r)) {
                ++counts[1];
                if (incident[q] & incident[r]) { ++counts[2]; continue; }
                Mask s=bit(p)|bit(q)|bit(r);
                int decision=32;
                if (!positive) {
                    prepare(p);
                    prepare(q);
                    if ((reach[p].shortPath & (s ^ bit(p))) || (reach[q].shortPath & bit(r)))
                        decision=8;
                    else if ((reach[p].longPath & (s ^ bit(p))) || (reach[q].longPath & bit(r)))
                        decision=16;
                }
                if (proof) proof->record(decision,s,n,line);
                if (decision!=32) {
                    ++counts[decision==8 ? 3 : 4];
                    continue;
                }
                push(n,s);
                visit(std::max(m,r+1),n+1);
                while (s) incident[take(s)] ^= bit(n);
            }
        }
    }
public:
    Search(int c, bool pos, Stream* cert) : cap(c), positive(pos), proof(cert) {}
    void run(int orbit) {
        push(0,bit(0)|bit(1)|bit(3));
        push(1,bit(1)|bit(2)|bit(4));
        push(2,bit(0)|bit(2)|bit(5));
        push(3,bit(0)|bit(6)|bit(orbit==1 ? 4 : 7));
        visit(6+orbit,4);
        if (proof) proof->check(counts);
        if (positive) require(counts[5]==1,"Fano control did not complete exactly once");
        require(counts[1]==counts[0]-1+counts[2]+counts[3]+counts[4],"accounting");
        std::cout << (positive ? "positive" : proof ? "replay" : "fresh")
                  << " cap " << cap << " orbit " << orbit << " counts";
        for (auto v:counts) std::cout << ' ' << v;
        std::cout << " maxima " << maxPoints << ' ' << maxLines << std::endl;
    }
};
} // namespace

int main(int argc,char** argv) try {
    require(argc==2 || argc==4,"usage: audit positive|33..39 [orbit1.bin orbit2.bin]");
    const std::string option=argv[1];
    bool positive=option=="positive";
    require(positive || (option.size()==2 && option>="33" &&
            option<=std::to_string(capacity)),"invalid option");
    require(argc==2 || option=="34","certificates must have cap 34");
    int cap=positive ? 7 : std::stoi(option);
    for (int root=1; root<=(positive ? 1 : 2); ++root) {
        Stream stream;
        if (argc==4) stream.open(argv[1+root],root);
        Search(cap,positive,argc==4 ? &stream : nullptr).run(root);
    }
    return 0;
} catch (const std::exception &e) {
    std::cerr << e.what() << '\n';
    return 1;
}
