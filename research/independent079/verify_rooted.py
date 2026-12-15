"""Packet 079: exact rooted triple geodesics and forced overlap chain."""
from itertools import combinations, product
from functools import lru_cache
from collections import Counter


def edge(g,a,b):
    assert a!=b and b not in g[a];g[a].add(b);g[b].add(a)


def build():
    g=[set() for _ in range(46)]
    for a,n in ((0,7),(7,7),(14,5),(19,5),(24,5),(29,5),(34,5),(39,7)):
        for i in range(n):edge(g,a+i,a+(i+1)%n)
    for i,a in enumerate((14,19,24,29)):
        edge(g,(0,1,3,5)[i],a)
        if i<3:edge(g,a+1,7+(0,2,5,6)[i])
    edge(g,30,34);edge(g,35,39);edge(g,41,13);return g


def arm(g,a,b,n):
    assert n>=1
    route=[a]
    for _ in range(n-1):
        w=len(g);g.append(set());edge(g,a,w);a=w;route.append(w)
    edge(g,a,b);return route+[b]


def cycles(g):
    out={}
    for a in range(len(g)):
        stack=[(a,1<<a,(a,))]
        while stack:
            v,seen,p=stack.pop()
            for w in g[v]:
                if w==a and len(p)>=3:out.setdefault(len(p),p)
                elif w>a and not seen>>w&1:stack.append((w,seen|1<<w,p+(w,)))
    return out


def dyadic(n):return n>=4 and n&(n-1)==0


def spectra(g,a):
    out=[set() for _ in g];stack=[(a,1<<a,0)]
    while stack:
        v,seen,d=stack.pop();out[v].add(d)
        for w in g[v]:
            if not seen>>w&1:stack.append((w,seen|1<<w,d+1))
    return out


def verify():
    F=build();ports=[i for i,v in enumerate(F) if len(v)==2]
    assert len(ports)==26 and not any(map(dyadic,cycles(F)))
    S={a:spectra(F,a) for a in ports}
    @lru_cache(None)
    def permitted(a,b,l):
        return l>=2 and not any(dyadic(d+l) for d in S[a][b])
    assert all(any(dyadic(d+1) for d in S[a][b]) for a,b in combinations(ports,2) if b not in F[a])
    spec={a:[(b,l) for b in ports if a!=b for l in range(2,17) if permitted(a,b,l)] for a in ports}
    assert sum(map(len,spec.values()))==92
    @lru_cache(None)
    def two(a,b,c,d):
        # First exterior passage a->b, second c->d or d->c, both with zero counted edges.
        out=set();stack=[(b,(1<<a)|(1<<b),0,False)]
        while stack:
            v,seen,n,jumped=stack.pop()
            for w in F[v]:
                if w==a:
                    if jumped:out.add(n+1)
                elif not seen>>w&1:stack.append((w,seen|1<<w,n+1,jumped))
            if not jumped and v in (c,d):
                w=d if v==c else c
                if not seen>>w&1:stack.append((w,seen|1<<w,n,True))
        return out
    def joint(a,b,c,d,l,m):return not any(dyadic(n+l+m) for n in two(a,b,c,d))
    def pair(a,B,C):
        b,l=B;c,m=C
        return any(permitted(b,c,l+m-2*t) for t in range(1,min(l,m)))
    counts=Counter();excluded=[];extra=[];examples=[]
    for a,choices in spec.items():
        for triple in combinations(choices,3):
            if len({b for b,l in triple})!=3:continue
            counts['distinct triples']+=1
            if not all(pair(a,B,C) for B,C in combinations(triple,2)):
                counts['pair excluded']+=1;continue
            counts['pair compatible']+=1
            good=[];star=[]
            for p in range(3):
                b,l=triple[p];(c,m),(d,n)=[B for i,B in enumerate(triple) if i!=p]
                for t in range(1,min(l,m,n)):
                    # Root-to-first-branch t, first-to-second branch u-t.
                    if not (permitted(b,c,l+m-2*t) and permitted(b,d,l+n-2*t)):continue
                    if p==0 and permitted(c,d,m+n-2*t):star.append(t)
                    for u in range(t+1,min(m,n)):
                        counts['binary candidates after two tests']+=1
                        if not permitted(c,d,m+n-2*u):continue
                        counts['all six passages allowed']+=1
                        if not joint(a,b,c,d,l,m+n-2*u):
                            counts['joint excluded']+=1;continue
                        counts['binary survivors']+=1;good.append((p,t,u))
            if not good:
                excluded.append((a,triple))
                if star:extra.append((a,triple,star))
            else:
                counts['triple compatible']+=1
                examples.append((a,triple,good[0]))
    # Independently expand one surviving tree for every compatible triple.
    for a,triple,(p,t,u) in examples:
        b,l=triple[p];(c,m),(d,n)=[B for i,B in enumerate(triple) if i!=p]
        g=build();x,y=len(g),len(g)+1;g.extend((set(),set()))
        for A,B,L in ((a,x,t),(b,x,l-t),(x,y,u-t),(c,y,m-u),(d,y,n-u)):arm(g,A,B,L)
        assert max(map(len,g))==3 and not any(map(dyadic,cycles(g)))
    # For the extra high-degree configurations, expand every permitted star.
    for a,triple,ts in extra:
        for t in ts:
            g=build();x=len(g);g.append(set());arm(g,a,x,t)
            for b,l in triple:arm(g,b,x,l-t)
            # Degree-four branch permits two vertex-disjoint passages? no; all meet x.
            assert max(map(len,g))==4 and not any(map(dyadic,cycles(g)))
    assert counts=={"distinct triples":156,"pair compatible":129,"binary candidates after two tests":7316,"all six passages allowed":1294,"joint excluded":892,"binary survivors":402,"triple compatible":92,"pair excluded":27}
    assert len(excluded)==37 and len(extra)==18
    print(dict(counts),flush=True)
    print('new triple exclusions',len(excluded),excluded,flush=True)
    print('high-degree star exceptions',len(extra),extra,flush=True)
    # Packet 077 cases 3 and 4 glue along a shared geodesic D.
    g=build();D=arm(g,36,38,16)
    arm(g,43,D[7],9);arm(g,37,D[8],6);arm(g,33,D[9],9)
    C=cycles(g);assert len(g)==82 and max(map(len,g))==3 and {32,64}<=C.keys()
    for L in (32,64):
        p=C[L];assert len(set(p))==L and all(w in g[v] for v,w in zip(p,p[1:]+p[:1]))
        print('forced overlap witness',L,p,flush=True)

if __name__=='__main__':verify()
