"""Packet 077: compatible exterior shortest-path pairs, standard library."""
from itertools import combinations
from collections import Counter
from functools import lru_cache

POWERS = (4,8,16,32,64,128)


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


def paths(g,a):
    P = [0]*len(g); stack = [(a,1<<a,0)]
    while stack:
        v,seen,d = stack.pop(); P[v] |= 1<<d
        for w in g[v]:
            if not seen>>w&1: stack.append((w,seen|1<<w,d+1))
    return P


def hit(g):
    # Independent graph-level check on expanded, unweighted graphs.
    for a in range(len(g)):
        stack = [(a,1<<a,(a,))]
        while stack:
            v,seen,p = stack.pop()
            for w in g[v]:
                if w == a and len(p) in POWERS:
                    assert len(p)==len(set(p)) and all(y in g[x] for x,y in zip(p,p[1:]+p[:1]))
                    return p
                if w>a and not seen>>w&1: stack.append((w,seen|1<<w,p+(w,)))
    return None


def arm(g,a,b,l):
    assert l>=1
    for _ in range(l-1):
        w=len(g); g.append(set()); edge(g,a,w); a=w
    edge(g,a,b)


def clone(g): return [r.copy() for r in g]


def main():
    g=build(); ports=tuple(i for i,r in enumerate(g) if len(r)==2)
    assert len(ports)==26 and not hit(g)
    P={a:paths(g,a) for a in ports}
    @lru_cache(None)
    def ok(a,b,l):
        return not P[a][b]&sum(1<<(p-l) for p in POWERS if p>=l)
    @lru_cache(None)
    def two_spectrum(a,b,c,d):
        # Count internal edges of simple cycles using both prescribed ears.
        # Start with first ear a->b, and traverse the second as one zero-cost jump.
        out=0; stack=[(b,(1<<a)|(1<<b),0,False)]
        while stack:
            v,seen,n,used=stack.pop()
            for w in g[v]:
                if w==a:
                    if used: out|=1<<(n+1)
                elif not seen>>w&1: stack.append((w,seen|1<<w,n+1,used))
            if not used and v in (c,d):
                w=d if v==c else c
                if not seen>>w&1: stack.append((w,seen|1<<w,n,True))
        return out
    def joint(a,b,c,d,l,m):
        (a,b),(c,d)=sorted((tuple(sorted((a,b))),tuple(sorted((c,d)))))
        return not two_spectrum(a,b,c,d)&sum(1<<(p-l-m) for p in POWERS if p>=l+m)
    A=[(a,b,l) for l in range(2,17) for a,b in combinations(ports,2) if ok(a,b,l)]
    assert len(A)==46
    assert not any(ok(a,b,1) for a,b in combinations(ports,2) if b not in g[a])
    counts=Counter(); profiles=Counter(); rescue=[]
    for e,f in combinations(A,2):
        a,b,l=e; c,d,m=f; shared=set((a,b))&set((c,d)); out=[]
        disjoint=False
        if len(shared)==1:
            x=next(iter(shared)); y=b if a==x else a; z=d if c==x else c
            for t in range(1,min(l,m)):
                if ok(y,z,l+m-2*t): out.append(('Y',t))
        elif not shared:
            disjoint=joint(a,b,c,d,l,m)
            if disjoint: out.append(('disjoint',))
            for u,v in ((c,d),(d,c)):
                for t in range(1,min(l,m)-1):
                    for i in range(1,l-t):
                        j=l-t-i
                        for k in range(1,m-t):
                            h=m-t-k
                            if not (ok(a,u,i+k) and ok(b,v,j+h) and ok(a,v,i+t+h) and ok(b,u,j+t+k)): continue
                            if joint(a,u,b,v,i+k,j+h): out.append(('overlap',u,v,i,k,j,h,t))
        counts[len(shared),bool(out)]+=1
        profiles.update(x[0] for x in out)
        # Expand every surviving overlap and independently check all simple cycles.
        for q in out:
            if q[0]!='overlap': continue
            _,u,v,i,k,j,h,t=q
            H=clone(g); x=len(H); y=x+1; H.extend((set(),set()))
            for p,z,n in ((a,x,i),(u,x,k),(b,y,j),(v,y,h),(x,y,t)): arm(H,p,z,n)
            assert max(map(len,H))<=3 and not hit(H)
        if not disjoint and any(q[0]=='overlap' for q in out):
            assert len(out)==1
            H=clone(g); arm(H,*e); arm(H,*f)
            witness=hit(H); assert witness
            rescue.append((e,f,out[0]))
    assert counts=={(0,True):662,(0,False):202,(1,True):151,(1,False):9,(2,False):11},counts
    assert profiles=={'disjoint':657,'Y':548,'overlap':19},profiles
    assert rescue==[
        ((42,44,15),(43,45,15),('overlap',43,45,1,13,13,1,1)),
        ((31,33,16),(32,36,16),('overlap',36,32,7,9,8,6,1)),
        ((33,37,16),(36,38,16),('overlap',38,36,9,7,6,8,1)),
        ((36,38,16),(37,43,16),('overlap',43,37,7,9,8,6,1)),
        ((38,44,16),(43,45,16),('overlap',45,43,9,7,6,8,1))],rescue
    print('46 distance candidates; 1035 pairs:',dict(counts))
    print('surviving topology profiles:',dict(profiles))
    for e,f,q in rescue: print('forced unique overlap:',e,f,q)

if __name__=='__main__': main()
