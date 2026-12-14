"""Independent finite checks for the degree-three quotient-cycle lifting lemma."""
from itertools import combinations, permutations, product
from math import comb

TYPES=((2,5),(3,4),(2,7),(3,6),(4,5))

def dist(n,a,b):
    d=(a-b)%n
    return min(d,n-d)

def graph(sizes,links):
    g=[set() for _ in range(sum(sizes))]
    def add(a,b):
        assert a!=b and b not in g[a]
        g[a].add(b);g[b].add(a)
    off=0
    for n in sizes:
        for i in range(n):add(off+i,off+(i+1)%n)
        off+=n
    for a,b in links:add(a,b)
    return g

def has_cycle(g,L):
    for root in range(len(g)):
        def dfs(v,mask,n):
            if n==L:return root in g[v]
            return any(dfs(w,mask|1<<w,n+1) for w in g[v] if w>root and not mask>>w&1)
        if dfs(root,1<<root,1):return True
    return False

def pair_ok(n,m,ab,cd):
    a,b=ab;c,d=cd
    x=dist(n,a,c);y=dist(m,b,d)
    return all(2+i+j not in (4,8) for i in (x,n-x) for j in (y,m-y))

def bundles():
    for n,m in ((5,5),(5,7),(7,7)):
        total=survivors=0
        for A in combinations(range(n),4):
            for B in permutations(range(m),4):
                total+=1
                links=list(zip(A,B))
                if all(pair_ok(n,m,a,b) for a,b in combinations(links,2)):
                    survivors+=1
                    g=graph((n,m),[(a,n+b) for a,b in links])
                    assert has_cycle(g,4) or has_cycle(g,8),(n,m,links)
        assert total==comb(n,4)*comb(m,4)*24
        print('four-link bundles',n,m,total,'pair survivors',survivors)
    assert [(d,e) for d in (1,2) for e in (1,2,3) if pair_ok(5,7,(0,0),(d,e))]==[(1,3),(2,1),(2,2)]

def compositions(n,k):
    if k==1:yield (n,);return
    for i in range(n+1):
        for t in compositions(n-i,k-1):yield (i,)+t

def spectrum(counts):
    bits=1
    for (a,b),n in zip(TYPES,counts):
        for _ in range(n):bits=(bits<<a)|(bits<<b)
    return bits

def arithmetic():
    for r in (8,16,32):
        total=failed=0
        regimes=[0,0]
        for counts in compositions(r,5):
            total+=1
            p,q,s,t,h=counts
            bits=spectrum(counts)
            if bits>> (2*r)&1 or bits>>(4*r)&1:continue
            failed+=1
            good3=p+t>=r-1;good5=s>=r-3
            assert good3!=good5,(r,counts)
            regimes[0 if good3 else 1]+=1
            if good3:
                D=2*p+q+2*s+t
                assert D%3!=0
                # Replace one pentagon's short contribution 2 by 9 or 10.
                # Use only other +3 turns, even if the exceptional turn is fixed short.
                if p:
                    a=7 if D%3==1 else 8
                    assert 0<=D-a<=3*(p+t-1) and (D-a)%3==0
        assert total==comb(r+4,4)
        print('arithmetic',r,total,failed,regimes)

def contacts():
    for n in (5,7):
        partitions=0;good={3:0,5:0};selected=0
        for labs in product(range(3),repeat=n):
            A,B,C=([i for i,l in enumerate(labs) if l==j] for j in range(3))
            if not all(1<=len(S)<=3 for S in (A,B,C)):continue
            partitions+=1
            for w in (3,5):
                if not all(n-2*dist(n,a,b)==w for a in A for b in B):continue
                good[w]+=1
                assert n==5 and w==3
                for a,b in product(A,B):
                    # Check the long path from a to b directly, not via the abstract distance rule.
                    step=1 if (b-a)%n!=1 else -1
                    long=[(a+i*step)%n for i in range(5)]
                    assert long[-1]==b
                    assert any(x in C and y in C for x,y in zip(long[1:-1],long[2:-1]))
                    selected+=1
        print('contact partitions',n,partitions,good,'selected turns',selected)

def explicit_controls():
    # Two rings with two adjacent matching contacts on the pentagon and
    # contacts at distance three on the heptagon. The two detours from 0 to 1
    # through the long pentagon arc 0,4,3,2,1 have lengths 8 and 9.
    g=graph((5,7),[(4,5),(3,8)])
    for path in ((0,4,5,6,7,8,3,2,1),(0,4,5,11,10,9,8,3,2,1)):
        assert len(path)==len(set(path))
        assert all(v in g[u] for u,v in zip(path,path[1:]))
    # Without the detour, 15 adjacent C5 turns and one distance-two C7 turn
    # on a 16-cycle give precisely 33+3j, j=0..16, no dyadic length.
    assert spectrum((15,0,0,1,0))==sum(1<<(33+3*j) for j in range(17))
    assert not any(spectrum((15,0,0,1,0))>>l&1 for l in (32,64))
    # Actual C64 from the previous negative control plus one exterior detour.
    sizes=(5,)*15+(7,7)
    starts=[sum(sizes[:i]) for i in range(len(sizes))]
    exits=[1]*15+[2]
    links=[(starts[i]+exits[i],starts[(i+1)%16]) for i in range(16)]
    links.extend([(4,starts[16]),(3,starts[16]+3)])
    g=graph(sizes,links)
    route=[0,4]+[starts[16]+j for j in (0,1,2,3)]+[3,2,1]
    for i in range(1,16):
        # Eight ordinary pentagons use the longer arc; all others short.
        sites=(0,4,3,2,1) if i<=8 else tuple(range(exits[i]+1))
        route.extend(starts[i]+j for j in sites)
    assert len(route)==len(set(route))==64
    assert all(b in g[a] for a,b in zip(route,route[1:]+route[:1]))
    print('explicit detours, subcubic negative control, and actual C64 passed')

if __name__=='__main__':
    bundles();arithmetic();contacts();explicit_controls()
