"""Packet 075: exact mixed-cycle gap and sharp density certificate."""
from itertools import combinations, product

N = tuple(tuple(j for j in range(4) if j != i) for i in range(4))
Q = tuple(combinations(range(4), 3)) + ((0,1,2,3),(0,1,3,2),(0,2,1,3))
T = ((2,5),(3,4),(2,7),(3,6),(4,5))
PWR = sum(1 << (1 << k) for k in range(2,13))

def opts(n):
    return [(0,a,b) for a in range(1,n//2+1) for b in range(1,n) if a!=b]

def direct(s,p,q):
    B = 1
    for i,v in enumerate(q):
        d = (p[v][N[v].index(q[i-1])]-p[v][N[v].index(q[(i+1)%len(q)])]) % s[v]
        B = (B << (1+d)) | (B << (1+s[v]-d))
    return B & PWR

def edge(g,a,b):
    assert a != b and b not in g[a]
    g[a].add(b); g[b].add(a)

def ring(g,n):
    a = len(g); g.extend(set() for _ in range(n))
    for i in range(n): edge(g,a+i,a+(i+1)%n)
    return a

def build(p):
    g = []
    for _ in range(4): ring(g,7)
    for i,j in combinations(range(4),2):
        edge(g,7*i+p[i][N[i].index(j)],7*j+p[j][N[j].index(i)])
    return g

def paths(g,a):
    P = [0]*len(g); stack = [(a,1<<a,0)]
    while stack:
        v,used,d = stack.pop(); P[v] |= 1 << (d+1)
        for w in g[v]:
            if not (used >> w & 1): stack.append((w,used|1<<w,d+1))
    return P

def cycles(g):
    B = 0
    for a in range(len(g)):
        stack = [(a,1<<a,0)]
        while stack:
            v,used,d = stack.pop()
            for w in g[v]:
                if w == a and d >= 2: B |= 1 << (d+1)
                elif w > a and not (used >> w & 1): stack.append((w,used|1<<w,d+1))
    return B

def lens(B):
    while B:
        x = B & -B; yield x.bit_length()-1; B ^= x

def conv(A,B):
    C = 0
    for x in lens(B): C |= A << x
    return C

def bounds(B): return (B & -B).bit_length()-1, B.bit_length()-1

def interval(a,b): return (1 << (b+1))-(1 << a)

def includes(B,a,b):
    I = interval(a,b); return B & I == I

def spectra():
    S = {}; survivors = []; total = pairs = 0
    for s in product((5,7),repeat=4):
        for p in product(*(opts(n) for n in s)):
            total += 1
            if any(direct(s,p,q) for q in Q): continue
            assert s == (7,)*4
            survivors.append(p); g = build(p)
            assert not cycles(g) & PWR
            ports = [i for i in range(28) if len(g[i])==2]
            assert len(ports)==16
            for a in ports:
                P = paths(g,a)
                for b in ports:
                    if b > a:
                        pairs += 1; S.setdefault(P[b],(p,a,b))
    assert (total,len(survivors),pairs,len(S)) == (194481,6,720,30)
    return S

def comps(n,k):
    if k==1: yield (n,); return
    for i in range(n+1):
        for p in comps(n-i,k-1): yield (i,)+p

def ordinary(p):
    B=1
    for n,(a,c) in zip(p,T):
        for _ in range(n): B=(B<<a)|(B<<c)
    return B

def check(r,sets,bs):
    total=fail=0
    for b in bs:
        local=bad=0
        for p in comps(r-b,5):
            O=ordinary(p)
            for B in sets[b]:
                X=conv(B,O); L,M=bounds(X)
                ok=L<=4*r or M>=8*r
                assert bool(X & PWR)==ok, (r,b,p,L,M)
                local+=1; bad+=not ok
                if 17*b>=3*r-1: assert ok
        print('r,b,distinct-sum tests,failures:',r,b,local,bad)
        total+=local; fail+=bad
    return total,fail

def main():
    S=spectra(); print('profiles, survivors, port pairs, spectra:',194481,6,720,len(S))
    for B in S:
        s,t=bounds(B); v=list(lens(B))
        assert 2<=s<=8 and 23<=t<=28 and t-s>=18
        assert max(y-x for x,y in zip(v,v[1:]))<=5
        assert includes(B|(B<<1),10,24)
        assert all(includes(B|(B<<d),17,23) for d in (3,5))
    sets=[{1},set(S)]
    for b in range(2,9): sets.append({conv(B,C) for B in sets[-1] for C in S})
    assert len(sets[2])==185 and len(sets[3])==435
    assert all(includes(B,19,46) for B in sets[2])
    assert all(includes(B,24,69) for B in sets[3])
    print('two-block and three-block sum spectra:',len(sets[2]),len(sets[3]))
    print('short-scale totals:',check(4,sets,range(1,5)),check(8,sets,range(1,9)))
    print('r=16 one- and two-block regression totals:',check(16,sets,(1,2)))
    B=next(B for B in S if bounds(B)==(7,25)); p,a,b=S[B]
    print('sharp width-18 block:',p,'ports',a,b,'spectrum',list(lens(B)))
    # Negative examples at the largest non-guaranteed block count.
    for r in (8,16,32,64,128,256):
        k=(3*r-2)//17; d=3*k-1
        assert 1<=k and 0<=d<=r-k
        X=1
        for _ in range(k): X=conv(X,B)
        X=conv(X,ordinary((0,d,0,0,r-k-d)))
        assert bounds(X)==(4*r+1,5*r+17*k+1)
        assert not X & PWR
        print('sharp negative r,b,L,M:',r,k,*bounds(X))
    # Graph-level check of the first negative example (r=8, b=1).
    g=build(p); prev=a
    for n,distance in [(5,2)]*2+[(7,3)]*5:
        z=ring(g,n); edge(g,prev,z); prev=z+distance
    edge(g,prev,b)
    assert len(g)==73 and min(map(len,g))==2 and max(map(len,g))==3
    C=cycles(g); assert not C & PWR
    print('73-vertex exact cycle lengths:',list(lens(C)))

if __name__=='__main__': main()
