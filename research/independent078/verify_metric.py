from itertools import combinations
from collections import deque
P=(4,8,16,32,64,128)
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
    route=[a]
    for _ in range(n-1):
        w=len(g);g.append(set());edge(g,a,w);a=w;route.append(w)
    edge(g,a,b);return route+[b]
def paths(g,a):
    out=[0]*len(g); stack=[(a,1<<a,0)]
    while stack:
        v,seen,d=stack.pop();out[v]|=1<<d
        for w in g[v]:
            if not seen>>w&1:stack.append((w,seen|1<<w,d+1))
    return out
def distances(g,a):
    d={a:0};q=deque([a])
    while q:
        v=q.popleft()
        for w in g[v]:
            if w not in d:d[w]=d[v]+1;q.append(w)
    return d
CASES=[(42,43,44,45,1,13,13,1),(31,36,33,32,7,9,8,6),(33,38,37,36,9,7,6,8),(36,43,38,37,7,9,8,6),(38,45,44,43,9,7,6,8)]
def hit(g):
    for a in range(len(g)):
        stack=[(a,1<<a,0)]
        while stack:
            v,seen,d=stack.pop()
            for w in g[v]:
                if w==a and d+1 in P:return True
                if w>a and not seen>>w&1:stack.append((w,seen|1<<w,d+1))
    return False
EXPECTED=[(1300,76,[(14,),(15,),(3,),(14,17,18,19,20,21,22,24,25,27),(15,),(14,)]),
          (901,3,[(16,),(16,),(14,),(17,18),(16,),(14,)]),
          (901,3,[(16,),(16,),(17,18),(14,),(16,),(14,)]),
          (901,2,[(16,),(16,),(14,),(17,18),(16,),(14,)]),
          (901,2,[(16,),(16,),(17,18),(14,),(16,),(14,)])]
def main():
    for case,(a,u,b,v,i,k,j,h) in enumerate(CASES):
        g=build();g.extend((set(),set()));x,y=46,47
        ar=[arm(g,p,z,n) for p,z,n in ((a,x,i),(u,x,k),(b,y,j),(v,y,h))];edge(g,x,y)
        T=[set() for _ in g]
        for route in ar+[[x,y]]:
            for w,z in zip(route,route[1:]):edge(T,w,z)
        assert not hit(g) and max(map(len,g))==3
        terminal=[a,u,b,v];D={p:distances(T,p) for p in terminal};L= D[a][b];M=D[u][v]
        spectra={p:paths(g,p) for p in range(48,len(g))}
        trials=survive=0; examples=[]; possible={tuple(sorted((p,q))):{D[p][q]} for p,q in combinations(terminal,2)}
        for z,w in combinations(range(48,len(g)),2):
            # only exclusive arms on different selected geodesics
            group=lambda p:next(t for t,R in enumerate(ar) if p in R[1:-1])%2
            if group(z)==group(w):continue
            d=distances(T,z)[w]
            for l in range(1,d):
                def new(p,q):return min(D[p][q],D[p][z]+l+D[q][w],D[p][w]+l+D[q][z])
                if new(a,b)!=L or new(u,v)!=M:continue
                trials+=1
                if any(n>=l and spectra[z][w]>>(n-l)&1 for n in P):continue
                survive+=1;examples.append((z,w,l))
                H=[r.copy() for r in g];E=[r.copy() for r in T]
                arm(H,z,w,l);arm(E,z,w,l)
                assert max(map(len,H))<=3 and not hit(H)
                assert distances(E,a)[b]==L and distances(E,u)[v]==M
                for p in terminal:
                    actual=distances(E,p)
                    assert all(actual[q]==new(p,q) for q in terminal)
                for p,q in combinations(terminal,2):possible[tuple(sorted((p,q)))].add(new(p,q))
        assert (trials,survive,[tuple(sorted(q)) for q in possible.values()])==EXPECTED[case]
        print((a,u,b,v), 'trials',trials,'survive',survive,'distances', {p:sorted(q) for p,q in possible.items()},'examples',examples[:10],flush=True)
if __name__=='__main__':main()
