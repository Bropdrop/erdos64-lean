from itertools import combinations_with_replacement, product

RAW = ((3,4,6,7),(2,5,6),(3,5,6),(4,5,7),(2,5),(3,4))
S = tuple(tuple(x-min(s) for x in s) for s in RAW)
N = (0,1,2,3,5)  # non-E types
MINH = (3,8,9,11,9)
TABLE = ((0,0,0,0,0,0),(0,1,0,0,1,0),(0,2,2,0,2,0),
         (1,3,2,1,3,1),(0,0,0,4,4,0))

def holes(k,h):
    return (set(),{2},{1},{1,2,5},{h-1})[k]

def shape(w):
    a,b,c,d,e,f = (w.count(i) for i in range(6))
    if b and a+c+d+f==0: return 3
    if b and a+d+f==1 and c==0: return 1
    if c and a+d+f==0: return 2
    if d and a+b+c+f==0: return 4
    return 0

def bits(w):
    mask=1
    for i in w:
        out=0
        for x in S[i]: out |= mask << x
        mask=out
    return mask, sum(max(S[i]) for i in w)

def check(w):
    mask,h=bits(w); k=shape(w)
    assert h>=MINH[k]
    assert {j for j in range(h+1) if not (mask>>j)&1}==holes(k,h),w
    return k,h

# Every pair of non-E types plus one E, or every triple of non-E types.
base=0
for w in combinations_with_replacement(N,2): check(w+(4,)); base+=1
for w in combinations_with_replacement(N,3): check(w); base+=1
# Shift membership at H>=15 reduces to H=15 (see proof).
trans=0
for k,i in product(range(5),range(6)):
    for h in range(MINH[k],16):
        hh=h+max(S[i]); src=set(range(h+1))-holes(k,h)
        assert set(range(hh+1))-{x+y for x in src for y in S[i]}==holes(TABLE[k][i],hh)
        assert hh>=MINH[TABLE[k][i]]
        trans+=1

# Independent actual-graph path enumeration for all local port pairs.
def paths(g,a,b):
    out=set()
    def dfs(v,seen,n):
        if v==b: out.add(n+1); return
        for u in g[v]:
            if u not in seen: dfs(u,seen|{u},n+1)
    dfs(a,{a},0); return tuple(sorted(out))
def graph(n,edges):
    g=[set() for _ in range(n)]
    for a,b in edges: g[a].add(b);g[b].add(a)
    return g
# theta: a,b,c,d,e = 0..4; u,v=5,6.
g=graph(7,[(5,0),(0,6),(5,1),(1,2),(2,6),(5,3),(3,4),(4,6)])
from itertools import combinations
for i,j in combinations(range(5),2):
    k=0 if i==0 else 1 if (i,j) in ((1,2),(3,4)) else 2 if (i,j) in ((1,3),(2,4)) else 3
    assert paths(g,i,j)==RAW[k]
g=graph(5,[(i,(i+1)%5) for i in range(5)])
for i,j in combinations(range(5),2): assert paths(g,i,j)==RAW[4 if (j-i)%5 in (1,4) else 5]

# All-order criterion regression; not the proof of unbounded order.
profiles=qualifying=exceptions=0
for m in range(2,23):
    for w in combinations_with_replacement(range(6),m):
        q=m-w.count(4)
        if q<2: continue
        if m>=3: check(w)
        mask,h=bits(w); L=sum(min(RAW[i]) for i in w); U=L+h
        profiles+=1
        if U<2*L: continue
        qualifying+=1
        p=4; hit=False
        while p<=U:
            if p>=L and mask>>(p-L)&1: hit=True
            p*=2
        bad=(w==(1,3)) or (all(i==2 for i in w) and ((3*m+1)&(3*m))==0)
        assert hit != bad,(w,L,U)
        exceptions+=bad
print('bases',base,'transition checks',trans,'local pairs',20)
print('profiles',profiles,'U>=2L',qualifying,'exceptions',exceptions)
