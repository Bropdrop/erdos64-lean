from itertools import combinations, permutations, product
from functools import lru_cache
from collections import Counter

PAIRS = tuple(combinations(range(4), 2))
TYPES = ((2, 3), (3, 1), (2, 5), (3, 3), (4, 1))
# index 2 is C7 with adjacent contacts; others are exceptional
TYPE = {(5,1):0, (5,2):1, (7,1):2, (7,2):3, (7,3):4}
ARMS = tuple(x for x in product(range(3), repeat=4) if sum(x)<=2)

def profiles():
    result = set()
    for n in (5,7):
        for tail in permutations(range(1,n),3):
            sites=(0,)+tail
            turns=tuple(TYPE[n,min((sites[i]-sites[j])%n,(sites[j]-sites[i])%n)] for i,j in PAIRS)
            # enumerate actual disjoint endpoint routes, not just distances
            arcs={}
            for i,j in PAIRS:
                routes=[]
                for step in (-1,1):
                    path=[sites[i]]
                    while path[-1]!=sites[j]: path.append((path[-1]+step)%n)
                    routes.append((set(path),len(path)-1))
                arcs[i,j]=routes
            matchings=[]
            for a in (1,2,3):
                matching=((0,a),tuple(i for i in (1,2,3) if i!=a))
                for (s,l),(t,k) in product(*(arcs[p] for p in matching)):
                    if not s&t: matchings.append((matching,l+k))
            result.add((turns,tuple(sorted(matchings))))
    return sorted(result)

def arm_counts(a,m):
    p,q,t,h=a
    return p,q,m-1-p-q-t-h,t,h

def extend(bits,counts):
    for (short,inc),n in zip(TYPES,counts):
        for _ in range(n): bits=(bits<<short)|(bits<<(short+inc))
    return bits

@lru_cache(None)
def arm_spectrum(a,m): return extend(1,arm_counts(a,m))

@lru_cache(None)
def fail(a,b,e,f,m):
    if sum(a)+sum(b)+(e!=2)+(f!=2)>3: return False
    bits=extend(arm_spectrum(a,m),arm_counts(b,m))
    for k in (e,f):
        s,d=TYPES[k]; bits=(bits<<s)|(bits<<(s+d))
    return not ((bits>>(4*m))&1 or (bits>>(8*m))&1)

# Test all endpoint profiles and compressed arm profiles, using exact spectra.
# A pair quotient has 2m rings, so targets are 4m and 8m.
def check(m):
    P=profiles(); hist=Counter(); survivors=0
    assert len(P)==72 and len(ARMS)==15
    allowed={(e,f):{(a,b) for a in ARMS for b in ARMS if fail(a,b,e,f,m)} for e,f in product(range(5),repeat=2)}
    for e,MX in P:
        for f,MY in P:
            R=[allowed[x,y] for x,y in zip(e,f)]
            if not all(R): continue
            for a,b in R[0]:
                for c in ARMS:
                    if (a,c) not in R[1] or (b,c) not in R[3]: continue
                    for d in ARMS:
                        if (a,d) not in R[2] or (b,d) not in R[4] or (c,d) not in R[5]: continue
                        survivors+=1
                        bits=1
                        for x in (a,b,c,d): bits=extend(bits,arm_counts(x,m))
                        # Four links were not included in the internal-ring lengths.
                        targets=set()
                        for mx,x in MX:
                            for my,y in MY:
                                if mx==my: continue
                                B=bits<<(4+x+y)
                                targets.update(k for k in (8*m,16*m) if (B>>k)&1)
                        assert 16*m in targets,(m,e,f,a,b,c,d)
                        hist[tuple(sorted(targets))]+=1
    return survivors,dict(hist)

if __name__=='__main__':
    expected={8:0,16:72,32:12,64:0}
    for m,n in expected.items():
        count,hist=check(m)
        assert count==n
        print(m,count,hist)
    # Sharp three-arm negative control. Fourth contact is unused.
    e=(2,2,3,3,2,4); f=(4,4,2,2,3,4)
    P=profiles(); assert any(t==e for t,_ in P) and any(t==f for t,_ in P)
    a=(0,0,0,1); b=c=(0,0,0,0)
    assert all(fail(x,y,e[k],f[k],8) for x,y,k in ((a,b,0),(a,c,1),(b,c,3)))
    print('three-arm negative control passed')
