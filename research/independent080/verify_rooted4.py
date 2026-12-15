from itertools import combinations
from collections import Counter, deque
from functools import lru_cache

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

def dyadic(n):return n>=4 and n&(n-1)==0

def spectra(g,a):
    out=[set() for _ in g];stack=[(a,1<<a,0)]
    while stack:
        v,seen,d=stack.pop();out[v].add(d)
        for w in g[v]:
            if not seen>>w&1:stack.append((w,seen|1<<w,d+1))
    return out

def cycles(g):
    out=set()
    for a in range(len(g)):
        stack=[(a,1<<a,0)]
        while stack:
            v,seen,n=stack.pop()
            for w in g[v]:
                if w==a and n>=2:out.add(n+1)
                elif w>a and not seen>>w&1:stack.append((w,seen|1<<w,n+1))
    return out

F=build(); ports=[a for a in range(46) if len(F[a])==2]; S={a:spectra(F,a) for a in ports}
assert len(ports)==26 and not any(map(dyadic,cycles(F)))
assert all(any(dyadic(d+1) for d in S[a][b]) for a,b in combinations(ports,2) if b not in F[a])
@lru_cache(None)
def allowed(a,b,l):return not any(dyadic(d+l) for d in S[a][b])
SPEC={a:tuple((b,l) for b in ports if b!=a for l in range(2,17) if allowed(a,b,l)) for a in ports}
assert sum(map(len,SPEC.values()))==92

@lru_cache(None)
def two(a,b,c,d):
    # Exact spectrum of internal edge counts in cycles with both fixed exterior paths.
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

def joint(a,b,c,d,l,m):
    p,q=sorted((tuple(sorted((a,b))),tuple(sorted((c,d)))))
    return not any(dyadic(n+l+m) for n in two(*p,*q))

def route(T,a,b):
    stack=[(a,-1,(a,))]
    while stack:
        v,p,P=stack.pop()
        if v==b:return P
        stack.extend((w,v,P+(w,)) for w in T[v] if w!=p)
    raise AssertionError('not connected')

def attach(T,x,b,l):
    assert l>=1 and b not in T
    U={v:set(N) for v,N in T.items()};u=x
    for w in list(range(max(45,*U)+1,max(45,*U)+l))+[b]:
        assert w not in U;U[w]={u};U[u].add(w);u=w
    return U

def extend(T,a,b,l,degree):
    # New geodesic shares exactly the root-to-x path in the current tree.
    # Terminals must remain leaves. An existing branch may be used in higher degree.
    leaves=[v for v in T if v<46]
    for x,N in T.items():
        if x<46 or len(N)>=degree:continue
        depth=len(route(T,a,x))-1
        if depth>=l:continue
        paths={c:route(T,x,c) for c in leaves}
        L={c:l-depth+len(P)-1 for c,P in paths.items()}
        if not all(allowed(b,c,k) for c,k in L.items()):continue
        # Any newly created cycle with two excursions must include b.
        # For up to five leaves, no cycle has three disjoint excursions.
        if any(not joint(b,c,d,e,L[c],len(Q)-1)
            for c in leaves for d,e in combinations([v for v in leaves if v!=c],2)
            for Q in [route(T,d,e)] if not set(paths[c])&set(Q)):continue
        U=attach(T,x,b,l-depth)
        if len(leaves)>=5 and any(map(dyadic,cycles(expanded(U)))):continue
        yield U

@lru_cache(None)
def trees(a,choices,degree):
    b,l=choices[0]
    if len(choices)==1:return (attach({a:set()},a,b,l),)
    return tuple(U for T in trees(a,choices[:-1],degree) for U in extend(T,a,*choices[-1],degree))

def expanded(T):
    g=[set(N) for N in F]+[set() for _ in range(max(T)-45)]
    for v,N in T.items():
        for w in N:
            if v<w:edge(g,v,w)
    return g

def run(degree=3):
    counts=Counter();new=[];survivors=[]
    for a,choices in SPEC.items():
        for n in range(2,max(len({b for b,l in C}) for C in SPEC.values())+1):
            for C in combinations(choices,n):
                if len({b for b,l in C})!=n:continue
                counts[n,'specs']+=1
                if not all(trees(a,D,degree) for D in combinations(C,n-1)):
                    counts[n,'prior excluded']+=1;continue
                ts=trees(a,C,degree)
                counts[n,'profiles']+=len(ts)
                if ts:
                    counts[n,'survivors']+=1
                    if n>=4:survivors.append((a,C,ts[0]))
                else:
                    counts[n,'new exclusions']+=1
                    if n>=4:new.append((a,C))
    print('degree',degree,dict(sorted(counts.items())),flush=True)
    print('new exclusions with at least four targets',new,flush=True)
    for a,C,T in survivors:
        assert all(len(route(T,a,b))-1==l for b,l in C)
        g=expanded(T);assert max(map(len,g))<=degree and not any(map(dyadic,cycles(g)))
    print('expanded surviving witnesses with at least four targets',len(survivors),flush=True)
    return counts,new,survivors

if __name__=='__main__':
    print('SPEC',SPEC,flush=True)
    run(3);run(8)
