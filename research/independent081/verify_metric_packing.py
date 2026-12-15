"""Packet 081: conditional port-distance closure and variable-radius packing."""
from itertools import combinations, product
from functools import lru_cache

CLUSTERS = ((32,43),(42,45),(10,11),(16,17,18),(26,27,28))
BAD = {(0,1),(0,2),(0,3),(0,4),(2,3),(2,4)}
# Search-generated radius certificates; no optimizer is required to replay.
RADII = {
'00000': (10,8,11,13,8,8,7,6,7,7,6,7,7,6,7,7,6,7,7,6,7,8,7,6,6,7),
'00001': (8,12,6,14,14,11,5,7,6,7,7,6,7,6,5,8,7,6,7,9,5,8,5,6),
'00010': (7,12,6,14,14,11,5,7,6,7,7,6,7,6,5,8,7,6,7,9,5,8,5,6),
'00011': (39,8,12,6,14,14,8,8,7,6,7,6,5,8,7,6,7,9,5,8,5,6),
'00100': (11,12,10,10,12,7,6,7,7,6,7,7,6,7,7,6,7,7,6,7,8,7,6,6,7),
'01000': (7,11,7,11,13,8,8,7,6,7,7,6,7,7,6,7,7,6,7,7,6,7,8,6,6),
'01001': (5,8,12,6,14,14,11,5,7,6,7,7,6,7,6,5,8,6,6,7,10,8,5),
'01010': (5,7,12,6,14,14,11,5,7,6,7,7,6,7,6,5,8,7,6,7,9,8,5),
'01011': (5,39,8,12,6,14,14,11,5,7,6,7,6,5,8,7,6,7,9,8,5),
'01100': (7,9,12,10,10,14,7,6,7,7,6,7,7,6,7,7,6,7,7,6,7,8,6,6),
'10000': (8,10,8,12,12,11,5,7,6,7,7,6,7,7,6,7,8,7,7,6,7,6,9,5,8),
}
EXPECTED = (543,537,536,564,528,521,517,516,544,507,532)


def edge(g,a,b):
    assert a != b and b not in g[a]
    g[a].add(b); g[b].add(a)


def build():
    g = [set() for _ in range(46)]
    for a,n in ((0,7),(7,7),(14,5),(19,5),(24,5),(29,5),(34,5),(39,7)):
        for i in range(n): edge(g,a+i,a+(i+1)%n)
    for i,a in enumerate((14,19,24,29)):
        edge(g,(0,1,3,5)[i],a)
        if i < 3: edge(g,a+1,7+(0,2,5,6)[i])
    edge(g,30,34); edge(g,35,39); edge(g,41,13)
    return g


def dyadic(n): return n >= 4 and n & (n-1) == 0


def spectra(g,a):
    out = [set() for _ in g]; stack = [(a,1<<a,0)]
    while stack:
        v,seen,n = stack.pop(); out[v].add(n)
        for w in g[v]:
            if not seen>>w&1: stack.append((w,seen|1<<w,n+1))
    return out


def cycle_hit(g):
    for a in range(len(g)):
        stack = [(a,1<<a,(a,))]
        while stack:
            v,seen,p = stack.pop()
            for w in g[v]:
                if w == a and dyadic(len(p)):
                    assert len(set(p)) == len(p)
                    assert all(y in g[x] for x,y in zip(p,p[1:]+p[:1]))
                    return len(p)
                if w > a and not seen>>w&1: stack.append((w,seen|1<<w,p+(w,)))
    return None


F = build(); ports = tuple(a for a in range(46) if len(F[a]) == 2)
S = {a:spectra(F,a) for a in ports}
L = {(a,b):tuple(l for l in range(2,129) if not any(dyadic(n+l) for n in S[a][b]))
     for a,b in combinations(ports,2)}
W = tuple(tuple((a,b,l) for a,b in combinations(C,2) for l in L[a,b] if l <= 13)
          for C in CLUSTERS)


@lru_cache(None)
def two(a,b,c,d):
    # Count F edges in a simple cycle with both exterior paths.
    # Start after a->b; permit precisely one zero-cost c<->d jump.
    assert len({a,b,c,d}) == 4
    out = set(); stack = [(b,(1<<a)|(1<<b),0,False)]
    while stack:
        v,seen,n,jumped = stack.pop()
        for w in F[v]:
            if w == a:
                if jumped: out.add(n+1)
            elif not seen>>w&1: stack.append((w,seen|1<<w,n+1,jumped))
        if not jumped and v in (c,d):
            w = d if v == c else c
            if not seen>>w&1: stack.append((w,seen|1<<w,n,True))
    assert all(0 < n <= 46 for n in out)
    return out


def expanded(*paths):
    g = [row.copy() for row in F]
    for a,b,l in paths:
        for _ in range(l-1):
            w = len(g); g.append(set()); edge(g,a,w); a = w
        edge(g,a,b)
    return g


def check_short():
    assert len(ports) == 26 and max(map(len,F)) == 3 and not cycle_hit(F)
    assert all(any(dyadic(n+1) for n in S[a][b]) for a,b in L if b not in F[a])
    assert set().union(*map(set,W)) == {(a,b,l) for (a,b),ls in L.items() for l in ls if l <= 13}
    assert tuple(map(len,W)) == (1,1,1,3,3)
    count = 0; bad_count = 0; bad = set()
    for i,j in combinations(range(5),2):
        hits = []
        for x,y in product(W[i],W[j]):
            a,b,l = x; c,d,m = y
            assert min(min(L[tuple(sorted((u,v)))]) for u in (a,b) for v in (c,d)) >= 14
            assert l+m < 28
            hit = any(dyadic(n+l+m) for n in two(a,b,c,d))
            assert bool(cycle_hit(expanded(x,y))) == hit
            hits.append(hit); count += 1; bad_count += hit
        if all(hits): bad.add((i,j))
    assert (count,bad_count,bad) == (30,14,BAD)
    print('short-path coexistence tests:',count,'excluded:',bad_count)


def closure(flags):
    active = [C for C,f in zip(CLUSTERS,flags) if f]
    parts = active+[(p,) for p in ports if not any(p in C for C in active)]
    D = {p:min(l for l in ls if l >= 14 or any(set(p)<=set(C) for C in active)) for p,ls in L.items()}
    base = D.copy(); rounds = []
    def d(a,b): return D[tuple(sorted((a,b)))]
    def invalid(a,b,l,c,e,m):
        shared = {a,b}&{c,e}
        if len(shared) == 2: return l != m
        if shared:
            x = next(iter({a,b}-shared)); y = next(iter({c,e}-shared))
            p = tuple(sorted((x,y)))
            # 128 belongs to every L; truncation cannot discard support
            # when the interval extends above 128, as l <= 128 and m <= 10.
            return not any(max(D[p],abs(l-m)) <= k <= l+m for k in L[p])
        disjoint = max(d(a,c)+d(b,e),d(a,e)+d(b,c)) > l+m
        return disjoint and any(dyadic(n+l+m) for n in two(a,b,c,e))
    while True:
        U = {}; count = 0
        for p,ls in L.items():
            a,b = p
            for l in ls:
                if l < D[p]: continue
                if not any(f and all(invalid(a,b,l,c,e,m) for c,e,m in W[i])
                           for i,f in enumerate(flags)):
                    U[p] = l; break
                count += 1
            assert p in U and U[p] >= D[p]
        rounds.append(count)
        if U == D: break
        D = U
    return parts,base,D,rounds


def lower(c,r):
    assert r >= 4
    if c == 1: return 11 if r == 4 else 14+2*(r-5)+(r-5)//3
    if c == 2: return 8+2*(r-4)+(r-4)//4
    assert c == 3
    return 33+(r-4)+(r-4)//3


def main():
    check_short(); assert all(128 in ls for ls in L.values())
    bounds = []; exclusions = 0; raised = 0; used = set()
    for flags in product((False,True),repeat=5):
        if any(flags[i] and flags[j] for i,j in BAD): continue
        key = ''.join(str(int(f)) for f in flags); used.add(key)
        parts,base,D,rounds = closure(flags); radii = RADII[key]
        assert len(parts) == len(radii)
        assert sorted(p for C in parts for p in C) == list(ports)
        for i,j in combinations(range(len(parts)),2):
            d = min(D[tuple(sorted((a,b)))] for a in parts[i] for b in parts[j])
            assert radii[i]+radii[j] < d
            assert radii[i]+1 < d and radii[j]+1 < d
        total = 46+sum(lower(len(C),r) for C,r in zip(parts,radii))
        bounds.append(total); exclusions += sum(rounds); raised += sum(D[p]>base[p] for p in D)
        print(key,'round exclusions',rounds,'raised pairs',sum(D[p]>base[p] for p in D),'order',total)
        if key == '01100': assert (base[8,44],D[8,44]) == (20,59)
    assert used == set(RADII) and tuple(bounds) == EXPECTED
    assert (exclusions,raised,min(bounds)) == (3752,1351,507)
    print('conditional exclusions:',exclusions,'raised pair bounds:',raised)
    print('minimum certified order:',min(bounds),'even cubic order bound:',2*((min(bounds)+1)//2))

if __name__ == '__main__': main()
