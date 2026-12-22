// Independent Packet 005 reader. No traversal code, masks or packed
// point/block identifiers are shared with the generator.
#include <algorithm>
#include <array>
#include <charconv>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <stdexcept>
#include <string_view>

namespace {
constexpr int bound = 68;
using Count = std::uint64_t;

void check(bool b, const char *why) {
    if (!b) throw std::runtime_error(why);
}

int number(std::string_view s) {
    int a = 0;
    auto t = std::from_chars(s.data(), s.data()+s.size(), a);
    check(t.ec == std::errc{} && t.ptr == s.data()+s.size(), "number");
    return a;
}

struct Input {
    FILE *file;
    std::array<unsigned char,65536> data;
    size_t pos = 0, top = 0;
    Count offset = 0;
    explicit Input(const char *name) : file(std::fopen(name,"rb")) {
        check(file, "open");
    }
    ~Input() { std::fclose(file); }
    int byte() {
        if (pos == top) {
            pos = 0;
            top = std::fread(data.data(),1,data.size(),file);
            check(top && !std::ferror(file), "truncated");
        }
        ++offset;
        return data[pos++];
    }
    void end() {
        check(pos == top && std::getc(file) == EOF &&
              std::feof(file) && !std::ferror(file), "trailing data or read error");
    }
};

// Points and blocks have separate storage and disjoint visited tables.
struct Point {
    int degree = 0;
    std::array<int,3> incident{};
};
using Block = std::array<int,3>;
using Set = std::array<bool,bound>;

bool budget_exceeded(int required, int present, int cap) {
    return present + required > cap;
}

class Audit {
    int cap, root;
    Input &s;
    int m = 0, n = 0;
    std::array<Point,bound> P{};
    std::array<Block,bound> L{};
    std::array<Count,bound> seenP{}, seenL{};
    Count nodes = 0, cuts = 0, paths = 0, atCap = 0, unitCuts = 0;
    Count new64 = 0, piv64 = 0, pt64 = 0, inner64 = 0, ln64 = 0, risky = 0;
    Count first64 = 0, firstRisk = 0, firstPacking = 0, firstSharing = 0;
    int maxP = 0, maxL = 0;

    bool together(int a, int b) const {
        for (int i=0; i<P[a].degree; ++i) {
            auto &t = L[P[a].incident[i]];
            if (t[0]==b || t[1]==b || t[2]==b) return true;
        }
        return false;
    }

    void add(int x, int y, int z) {
        check(n < cap && x != y && y != z && x != z, "block");
        for (int a : {x,y,z})
            check(a >= 0 && a < cap && P[a].degree < 3, "point or degree");
        check(!together(x,y) && !together(y,z) && !together(z,x), "pair");
        int next = 1 + std::max({x,y,z});
        if (next > m && m <= 64 && next > 64) ++new64;
        m = std::max(m,next);
        L[n] = {x,y,z};
        for (int a : L[n]) {
            auto &v = P[a];
            v.incident[v.degree++] = n;
        }
        ++n;
    }

    void retract(int old) {
        --n;
        for (int a : L[n]) {
            auto &v = P[a];
            check(v.degree && v.incident[--v.degree]==n, "line stack");
        }
        m = old;
    }

    // Decode two steps at a time. Choose the ith incident block other
    // than the incoming one, then its jth other point, in insertion order.
    bool witness(int a, int b, bool shared = false) {
        const Count start = s.offset;
        int word = s.byte();
        word |= s.byte() << 8;
        if (!word) return false;
        const int length = 31 - __builtin_clz(static_cast<unsigned>(word));
        check(shared ? (length==4 || length==12) :
              (length==6 || length==14 || (length==4 && root==3)), "path length");
        if (shared && !firstSharing) firstSharing = start;
        const Count token = ++paths;
        int x = a, prev = -1;
        seenP[x] = token;
        bool contains64 = x==64, highLine = false, past128 = false;
        for (int shift=length-2; shift>=0; shift-=2) {
            const int turn = (word >> shift) & 3;
            int skip = turn >> 1;
            int line = -1;
            for (int i=0; i<P[x].degree; ++i) {
                int cand = P[x].incident[i];
                if (cand == prev) continue;
                if (!skip) { line=cand; break; }
                --skip;
            }
            check(line >= 0 && line < n && seenL[line] != token, "bad/repeated line");
            seenL[line] = token;
            const auto &t = L[line];
            const int y = (turn & 1) ? (t[2]==x ? t[1] : t[2]) : (t[0]==x ? t[1] : t[0]);
            check(y >= 0 && y < m && y != x && seenP[y] != token, "bad/repeated point");
            seenP[y] = token;
            contains64 |= y==64;
            highLine |= line==64;
            past128 |= cap+line >= 128;
            x = y;
            prev = line;
        }
        check(x == b, "endpoint");
        if (contains64) {
            ++pt64;
            if (a != 64 && b != 64) ++inner64;
            if (!first64) first64 = start;
        }
        if (highLine) ++ln64;
        if (past128) {
            ++risky;
            if (!firstRisk) firstRisk = start;
        }
        return true;
    }

    int read_point() {
        int p = s.byte();
        check(p < m && P[p].degree > 0 && P[p].degree < 3, "not deficient");
        return p;
    }

    Set available(int a) {
        Set old{};
        for (int b=0; b<m; ++b)
            if (a != b && P[b].degree < 3 && !together(a,b))
                old[b] = !witness(a,b);
        return old;
    }

    void pack(int k) {
        check(k <= m, "packing size");
        if (!firstPacking) firstPacking = s.offset-1;
        ++cuts;
        int total = 0;
        std::array<int,bound> chosen;
        for (int j=0; j<k; ++j) {
            int a = read_point();
            auto full = available(a);
            for (int i=0; i<j; ++i) {
                int b = chosen[i];
                check(b != a && !full[b], "same block possible");
                check(witness(a,b,true), "sharing unproved");
            }
            chosen[j] = a;
            // Deliberately before any twin or pivot ordering restrictions.
            int slots = 6 - 2*P[a].degree;
            for (int b=0; b<m; ++b) if (full[b]) --slots;
            if (slots > 0) total += slots;
        }
        check(budget_exceeded(total,m,cap), "packing still fits");
        if (total + m == cap+1) ++unitCuts;
    }

    void visit(int active = -1, int lower = -1) {
        ++nodes;
        maxP = std::max(maxP,m);
        maxL = std::max(maxL,n);
        atCap += m==cap;
        // 3n = sum of point degrees. Equality n=m means all are full.
        check(n < m && m <= cap, "completion or invalid size");
        const int k = s.byte();
        if (k) { pack(k); return; }
        int p = read_point();
        check(active == -1 || active == p, "abandoned pivot");
        piv64 += p==64;
        auto candidates = available(p);
        // Same-block twins can be exchanged while fixing the pivot.
        for (int b=0; b<m; ++b) {
            if (b <= lower) candidates[b] = false;
            if (candidates[b] && P[b].degree==1) {
                for (int a : L[P[b].incident[0]]) {
                    if (a < b && candidates[a] && P[a].degree==1) {
                        candidates[b]=false;
                        break;
                    }
                }
            }
        }
        int old = m;
        // Explicit old/old, old/new, new/new cases in stream order.
        auto expand = [&](int q, int r) {
            add(p,q,r);
            if (P[p].degree == 3) visit();
            else visit(p,q);
            retract(old);
        };
        for (int q=0; q<old; ++q) if (candidates[q]) {
            for (int r=q+1; r<old; ++r)
                if (candidates[r] && !together(q,r) && !witness(q,r)) expand(q,r);
            if (old < cap) expand(q,old);
        }
        if (old+2 <= cap) expand(old,old+1);
    }

public:
    Audit(int c, int r, Input &stream) : cap(c), root(r), s(stream) {}
    void read() {
#ifdef PACKING_BOUNDARY
        // Test-only linear system with the final block missing. The
        // actual proof streams never need block 64, so cross it here.
        check(cap>=65, "test cap");
        for (int i=0; i<cap-1; ++i) add(i,(i+1)%cap,(i+3)%cap);
        check(m==cap && n==cap-1 && witness(cap-1,cap<=66 ? 2 : 0), "boundary path");
        check(risky==1 && (cap==65 || ln64==1), "boundary labels");
        s.end();
        std::cout << "boundary control cap " << cap << " passed\n";
        return;
#endif
        check(s.byte()==cap && s.byte()==root, "header");
        if (root==3) {
            for (int i=0; i<5; ++i) add(i,(i+1)%5,5+i);
        } else {
            add(0,1,3); add(1,2,4); add(0,2,5);
            if (root==1) add(0,4,6); else add(0,6,7);
        }
        visit();
        s.end();
        std::cout << "VERIFIED cap " << cap << " root " << root
                  << " states " << nodes << " cuts " << cuts << " paths " << paths
                  << " completions 0 bytes " << s.offset << " maxP " << maxP << " maxL " << maxL
                  << " atCap " << atCap << " unitCuts " << unitCuts
                  << " new64 " << new64 << " piv64 " << piv64 << " pt64 " << pt64
                  << " inner64 " << inner64 << " ln64 " << ln64 << " risky " << risky
                  << " first64 " << first64 << " firstRisk " << firstRisk
                  << " firstPacking " << firstPacking << " firstSharing " << firstSharing << '\n';
    }
};
}

int main(int argc,char **argv) try {
    static_assert(sizeof(unsigned)==4);
    check(argc==4,"use read CAP ROOT FILE");
    int cap=number(argv[1]), root=number(argv[2]);
    check(10<=cap && cap<=bound && 1<=root && root<=3,"parameters");
    for (int m=0; m<=cap; ++m) {
        check(!budget_exceeded(cap-m,m,cap), "equality");
        check(budget_exceeded(cap-m+1,m,cap), "one over");
    }
    Input input(argv[3]);
    try { Audit(cap,root,input).read(); }
    catch (...) { std::cerr << "offset " << input.offset << ' '; throw; }
    return 0;
} catch (const std::exception &e) {
    std::cerr << e.what() << '\n';
    return 1;
}
