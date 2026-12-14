#!/usr/bin/env python3
from itertools import combinations, permutations, product
from collections import Counter

PAIRS = tuple(combinations(range(4), 2))
TYPES = ((2,3),(3,1),(2,5),(3,3),(4,1))
TYPE = {(5,1):0,(5,2):1,(7,1):2,(7,2):3,(7,3):4}
RINGDIST = ((5,1),(5,2),(7,1),(7,2),(7,3))

def profiles():
    # One actual representative for each exact endpoint routing profile.
    result = {}
    for n in (5,7):
        for tail in permutations(range(1,n),3):
            sites=(0,)+tail
            turns=tuple(TYPE[n,min((sites[i]-sites[j])%n,(sites[j]-sites[i])%n)] for i,j in PAIRS)
            arcs={}
            for i,j in PAIRS:
                routes=[]
                for step in (-1,1):
                    path=[sites[i]]
                    while path[-1]!=sites[j]: path.append((path[-1]+step)%n)
                    routes.append((set(path),len(path)-1))
                arcs[i,j]=routes
            matchings=set()
            for a in (1,2,3):
                matching=((0,a),tuple(i for i in (1,2,3) if i!=a))
                for (s,l),(t,k) in product(*(arcs[p] for p in matching)):
                    if not s&t: matchings.add((matching,l+k))
            result.setdefault((turns,tuple(sorted(matchings))), (n,sites))
    return result

def comps(n,k=5):
    if k==1:
        yield (n,)
    else:
        for a in range(n+1):
            for tail in comps(n-a,k-1): yield (a,)+tail

def extend(bits,counts):
    for (short,inc),n in zip(TYPES,counts):
        for _ in range(n): bits=(bits<<short)|(bits<<(short+inc))
    return bits

def dyadic(bits):
    k=4; hits=[]
    while k<bits.bit_length():
        if bits>>k&1: hits.append(k)
        k*=2
    return tuple(hits)

def check(m):
    P=profiles(); A=tuple(comps(m-1)); assert len(P)==72
    arm_bits=[extend(1,x) for x in A]
    pair_bits=[[extend(arm_bits[i],b) for b in A] for i in range(len(A))]
    allowed={}
    for e,f in product(range(5),repeat=2):
        s,d=TYPES[e]; t,c=TYPES[f]
        rows=[]
        for i in range(len(A)):
            row=0
            for j,B in enumerate(pair_bits[i]):
                B=(B<<s)|(B<<(s+d)); B=(B<<t)|(B<<(t+c))
                if not dyadic(B): row|=1<<j
            rows.append(row)
        allowed[e,f]=rows
    def indices(b):
        while b:
            lo=b&-b; yield lo.bit_length()-1; b-=lo
    hist=Counter(); survivors=0
    for (e,MX),xp in P.items():
        for (f,MY),yp in P.items():
            R=[allowed[x,y] for x,y in zip(e,f)]
            if any(not any(r) for r in R): continue
            shifts={4+x+y for mx,x in MX for my,y in MY if mx!=my}
            for a in range(len(A)):
                for b in indices(R[0][a]):
                    for c in indices(R[1][a]&R[3][b]):
                        for d in indices(R[2][a]&R[4][b]&R[5][c]):
                            survivors+=1
                            bits=extend(extend(pair_bits[a][b],A[c]),A[d]); B=0
                            for shift in shifts: B|=bits<<shift
                            hits=dyadic(B)
                            assert 16*m in hits,(m,xp,yp,a,b,c,d,hits)
                            hist[hits]+=1
    print('m',m,'arm profiles',len(A),'pair-fail cases',survivors,'histogram',dict(hist))
    return hist

def graph_model(xp, yp, arms):
    G = []
    def ring(n):
        r = list(range(len(G),len(G)+n)); G.extend(set() for _ in r)
        for i in range(n): edge(r[i],r[(i+1)%n])
        return r
    def edge(a,b):
        assert a!=b and b not in G[a]; G[a].add(b); G[b].add(a)
    X=ring(xp[0]); Y=ring(yp[0])
    for i,counts in enumerate(arms):
        prev=X[xp[1][i]]
        for (n,d),count in zip(RINGDIST,counts):
            for _ in range(count):
                r=ring(n); edge(prev,r[0]); prev=r[d]
        edge(prev,Y[yp[1][i]])
    return G

def all_cycle_lengths(G):
    # Independent graph-level search: minimum vertex is the cycle root.
    # The visited mask excludes repeated vertices.
    seen=set()
    def visit(root,v,mask,depth):
        for w in G[v]:
            if w==root and depth>=3: seen.add(depth)
            elif w>root and not mask>>w&1: visit(root,w,mask|(1<<w),depth+1)
    for v in range(len(G)): visit(v,v,1<<v,1)
    return sorted(seen)

def graph_checks():
    for m,xp,yp,arms,target in [
        (2,(5,(0,1,2,3)),(5,(0,2,4,1)),[(0,0,0,1,0)]*4,32),
        (4,(5,(0,1,2,3)),(5,(0,2,4,1)),[(1,0,0,2,0)]*4,64),
    ]:
        G=graph_model(xp,yp,arms); L=all_cycle_lengths(G)
        assert target in L
        print('graph positive',m,len(G),[k for k in L if k>=4 and not k&(k-1)])
        G=graph_model(xp,yp,arms[:3]); L=all_cycle_lengths(G)
        assert not any(k>=4 and not k&(k-1) for k in L)
        print('three-arm negative',m,len(G),L)
    G=graph_model((7,(0,1,3,5)),(7,(0,2,5,6)),[(1,0,0,0,0)]*3+[(2,0,0,1,0)])
    assert len(G)==46 and min(map(len,G))==2 and max(map(len,G))==3
    L=all_cycle_lengths(G)
    assert L==[5,7,9,11,12,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,33,34,36,39,42]
    assert not any(k>=4 and not k&(k-1) for k in L)
    print('unequal dyadic negative',len(G),L)

if __name__=='__main__':
    assert check(2)=={(32,):24,(16,32):12}
    assert check(4)=={(64,):312}
    graph_checks()
