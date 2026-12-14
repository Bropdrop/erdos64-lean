"""Packet 073: independent normalized block enumeration and mixed lifts."""
from itertools import combinations, product
from collections import Counter

NEIGH = tuple(tuple(j for j in range(4) if j != i) for i in range(4))
CYCLES = tuple(combinations(range(4), 3)) + ((0,1,2,3),(0,1,3,2),(0,2,1,3))
TURNS = ((2,5),(3,4),(2,7),(3,6),(4,5))
POWERS = sum(1 << (1 << k) for k in range(2,10))


def profiles(n):
    return tuple((0,a,b) for a in range(1,n//2+1)
                 for b in range(1,n) if b != a)


def lengths(bits):
    while bits:
        low = bits & -bits
        yield low.bit_length()-1
        bits ^= low


def interval(a,b):
    return ((1 << (b+1))-1) ^ ((1 << a)-1)


def convolve(a,b):
    out = 0
    for i in lengths(b):
        out |= a << i
    return out


def direct(s,p,c):
    bits = 1
    for i,v in enumerate(c):
        a = p[v][NEIGH[v].index(c[i-1])]
        b = p[v][NEIGH[v].index(c[(i+1)%len(c)])]
        d = (a-b)%s[v]
        bits = (bits << (1+d)) | (bits << (1+s[v]-d))
    return bool(bits & POWERS)


def edge(g,a,b):
    assert a != b and b not in g[a]
    g[a].add(b); g[b].add(a)


def ring(g,n):
    a = len(g)
    g.extend(set() for _ in range(n))
    for i in range(n): edge(g,a+i,a+(i+1)%n)
    return a


def build(s,p):
    g = []
    off = [ring(g,n) for n in s]
    for i,j in combinations(range(4),2):
        edge(g,off[i]+p[i][NEIGH[i].index(j)],off[j]+p[j][NEIGH[j].index(i)])
    return g


def path_spectra(g,a):
    P = [0]*len(g)
    stack = [(a,1<<a,0)]
    while stack:
        v,used,d = stack.pop()
        P[v] |= 1 << d
        for w in g[v]:
            if not used >> w & 1:
                stack.append((w,used | (1<<w),d+1))
    return P


def cycle_spectrum(g):
    bits = 0
    for a in range(len(g)):
        stack = [(a,1<<a,0)]
        while stack:
            v,used,d = stack.pop()
            for w in g[v]:
                if w == a and d >= 2: bits |= 1 << (d+1)
                elif w > a and not used >> w & 1:
                    stack.append((w,used | (1<<w),d+1))
    return bits


def comps(n,k):
    if k == 1:
        yield (n,); return
    for i in range(n+1):
        for rest in comps(n-i,k-1): yield (i,)+rest


def ordinary(counts):
    bits = 1
    for n,(a,b) in zip(counts,TURNS):
        for _ in range(n): bits = (bits<<a)|(bits<<b)
    return bits


def main():
    total = 0; survivors = []; spectra = Counter()
    for s in product((5,7),repeat=4):
        for p in product(*(profiles(n) for n in s)):
            total += 1
            if any(direct(s,p,c) for c in CYCLES): continue
            assert s == (7,)*4
            g = build(s,p)
            assert not cycle_spectrum(g) & POWERS
            survivors.append(p)
            ports = [v for v in range(len(g)) if len(g[v]) == 2]
            assert len(ports) == 16
            for a in ports:
                P = path_spectra(g,a)
                for b in ports:
                    if b > a: spectra[P[b]<<1] += 1
    assert (total,len(survivors),sum(spectra.values()),len(spectra)) == (194481,6,720,30)
    print('normalized profiles, survivors, port pairs, distinct spectra:',total,len(survivors),sum(spectra.values()),len(spectra))
    S = sorted(spectra)
    assert all(min(lengths(x)) <= 8 and max(lengths(x)) >= 23 and x.bit_length() <= 29 for x in S)
    S2 = sorted({convolve(x,y) for x,y in product(S,repeat=2)})
    # Check the entire ordered triple universe, not sampled block choices.
    target = interval(24,69)
    for x,y,z in product(S,repeat=3):
        assert convolve(convolve(x,y),z) & target == target
    print('two-block distinct spectra:',len(S2),'triple spectra tested:',len(S)**3,'all contain [24,69]')
    # For 3 or more blocks the interval proof is mathematical. Only
    # the 1- and 2-block cases of short mixed cycles require checking.
    checked = 0
    for r in range(3,8):
        for b,D in ((1,S),(2,S2)):
            n = 0
            for counts in comps(r-b,5):
                O = ordinary(counts)
                for x in D:
                    assert convolve(x,O)&POWERS,(r,b,counts,list(lengths(x)))
                    n += 1
            print('short cycle length, blocks, tests:',r,b,n)
            checked += n
    # The dyadic length eight is also closed for exactly two blocks.
    n = 0
    for counts in comps(6,5):
        O = ordinary(counts)
        for x in S2:
            assert convolve(x,O)&POWERS
            n += 1
    print('short tests total:',checked,'eight-cycle two-block tests:',n)
    # Sharp negative control: one block, seven distance-three heptagons.
    p = ((0,1,3),(0,3,1),(0,2,3),(0,2,6))
    assert p in survivors
    g = build((7,)*4,p)
    P = path_spectra(g,4)[11]
    assert min(lengths(P)) == 7 and max(lengths(P)) == 27
    crossing = convolve(P<<1,ordinary((0,0,0,0,7)))
    assert min(lengths(crossing)) == 36 and max(lengths(crossing)) == 63
    assert not crossing & POWERS
    prev = 4
    for _ in range(7):
        a = ring(g,7)
        edge(g,prev,a); prev = a+3
    edge(g,prev,11)
    assert len(g) == 77 and min(map(len,g)) == 2 and max(map(len,g)) == 3
    actual = cycle_spectrum(g)
    assert not actual & POWERS
    print('77-vertex negative control, exact cycle lengths:',list(lengths(actual)))


if __name__ == '__main__': main()
