"""Packet 074: independent exact one-block lifting certificate (Python 3)."""
from itertools import combinations, product
from collections import Counter
from math import comb

N = tuple(tuple(j for j in range(4) if j != i) for i in range(4))
QC = tuple(combinations(range(4), 3)) + ((0,1,2,3),(0,1,3,2),(0,2,1,3))
TURNS = ((2,5),(3,4),(2,7),(3,6),(4,5))


def ls(bits):
    return tuple(i for i in range(bits.bit_length()) if bits >> i & 1)


def convolution(a,b):
    out = 0
    for i in ls(b): out |= a << i
    return out


def interval(a,b):
    return ((1 << (b+1))-1) ^ ((1 << a)-1)


def powers(n):
    return sum(1 << (1 << k) for k in range(2,n.bit_length()) if 1 << k <= n)


def profiles(n):
    return tuple((0,a,b) for a in range(1,n//2+1) for b in range(1,n) if a != b)


def direct(s,p,c):
    x = 1
    for i,v in enumerate(c):
        d = (p[v][N[v].index(c[i-1])] - p[v][N[v].index(c[(i+1)%len(c)])]) % s[v]
        assert d
        x = (x << (1+d)) | (x << (1+s[v]-d))
    return bool(x & powers(sum(s)))


def edge(g,a,b):
    assert a != b and b not in g[a]
    g[a].add(b); g[b].add(a)


def ring(g,n):
    a = len(g); g.extend(set() for _ in range(n))
    for i in range(n): edge(g,a+i,a+(i+1)%n)
    return a


def build(s,p):
    g = []; off = [ring(g,n) for n in s]
    for a,b in combinations(range(4),2):
        edge(g,off[a]+p[a][N[a].index(b)],off[b]+p[b][N[b].index(a)])
    return g


def paths(g,a):
    out = [0]*len(g); stack = [(a,1<<a,0)]
    while stack:
        v,mask,d = stack.pop(); out[v] |= 1<<d
        for w in g[v]:
            if not mask>>w&1: stack.append((w,mask|1<<w,d+1))
    return out


def cycles(g):
    out = 0
    for a in range(len(g)):
        stack = [(a,1<<a,0)]
        while stack:
            v,mask,d = stack.pop()
            for w in g[v]:
                if w == a and d >= 2: out |= 1<<(d+1)
                elif w > a and not mask>>w&1: stack.append((w,mask|1<<w,d+1))
    return out


def comps(n,k):
    if k == 1: yield (n,); return
    for i in range(n+1):
        for c in comps(n-i,k-1): yield (i,)+c


def ordinary(c):
    x = 1
    for n,(a,b) in zip(c,TURNS):
        for _ in range(n): x = (x<<a)|(x<<b)
    return x


def main():
    S = Counter(); total = 0; survivors = []
    for s in product((5,7),repeat=4):
        for p in product(*(profiles(n) for n in s)):
            total += 1
            if any(direct(s,p,c) for c in QC): continue
            assert s == (7,)*4
            g = build(s,p); assert not cycles(g)&powers(len(g)); survivors.append(p)
            ports = [v for v,row in enumerate(g) if len(row)==2]
            assert len(ports)==16
            for a in ports:
                P = paths(g,a)
                for b in ports:
                    if b>a: S[P[b]<<1] += 1
    assert (total,len(survivors),sum(S.values()),len(S)) == (194481,6,720,30)
    print('profiles, survivors, port pairs, spectra:',total,len(survivors),sum(S.values()),len(S))
    for sp in S:
        L = ls(sp)
        assert 2 <= min(L) <= 8 and 23 <= max(L) <= 28
        assert max(b-a for a,b in zip(L,L[1:])) <= 5
        for d,lo,hi in ((1,10,24),(3,17,23),(5,17,23)):
            assert (sp|(sp<<d)) & interval(lo,hi) == interval(lo,hi)
    print('90 seed interval checks and 30 maximum-gap checks passed')

    for r in (8,16):
        counts = Counter()
        for c in comps(r-1,5):
            A = sum(n*a for n,(a,b) in zip(c,TURNS))
            C = sum(n*b for n,(a,b) in zip(c,TURNS))
            D = 4*(r-1)-A
            O = ordinary(c)
            for sp in S:
                s,t = min(ls(sp)),sp.bit_length()-1
                bits = convolution(sp,O)
                hit4 = bool(bits>>(4*r)&1)
                hit = bool(bits & powers(t+C))
                assert hit4 == (s<=4+D),(r,c,ls(sp))
                assert hit == (s<=4+D or t+C>=8*r),(r,c,ls(sp))
                if not hit: assert D<=3
                if r>=16: assert hit==hit4
                counts['tests'] += 1; counts['4r'] += hit4
                counts['other dyadic only'] += hit and not hit4
                counts['failures'] += not hit
        assert counts['tests'] == len(S)*comb(r+3,4)
        assert tuple(counts[k] for k in ('tests','4r','other dyadic only','failures')) == ((9900,9799,14,87) if r==8 else (116280,116179,0,101))
        print(r,dict(counts))

    # Every chordless C7 with three nonempty bundles of size <=3 has
    # a turn of shorter distance at most two on the first two bundles.
    partitions=0
    for labels in product(range(3),repeat=7):
        A,B,C=([v for v,z in enumerate(labels) if z==i] for i in range(3))
        if not all(1<=len(X)<=3 for X in (A,B,C)): continue
        assert any(min((a-b)%7,(b-a)%7)<=2 for a,b in product(A,B))
        partitions+=1
    print('three-bundle heptagon partitions:',partitions)

    # Sharp all-scale family: three nonadjacent-turn C5s and r-4
    # maximal-distance C7s. Build the first example as an actual graph.
    p=((0,1,3),(0,3,1),(0,2,3),(0,2,6))
    assert p in survivors
    g=build((7,)*4,p); sp=paths(g,4)[11]<<1
    assert min(ls(sp))==8 and max(ls(sp))==28
    for r in (8,16,32,64,128):
        O=ordinary((0,3,0,0,r-4)); bits=convolution(sp,O)
        assert min(ls(bits))==4*r+1 and max(ls(bits))==5*r+20<8*r
        assert not bits&powers(5*r+20)
    prev=4
    for n,d in [(5,2)]*3+[(7,3)]*4:
        a=ring(g,n); edge(g,prev,a); prev=a+d
    edge(g,prev,11)
    assert len(g)==71 and min(map(len,g))==2 and max(map(len,g))==3
    assert not cycles(g)&powers(len(g))
    print('sharp deficit-three controls through r=128; actual 71-vertex control passed')


if __name__=='__main__': main()
