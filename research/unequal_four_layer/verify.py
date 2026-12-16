from itertools import combinations, product

RANGES = [(0,7),(7,14),(14,19),(19,24),(24,29),(29,34),(34,39),(39,46)]
LINKS = [(0,14),(15,7),(1,19),(20,9),(3,24),(25,12),(5,29),(30,34),(35,39),(41,13)]
SHORT = [(32,43,2),(42,45,3),(10,11,4)]
POWERS = (4,8,16,32,64)

def add(g,a,b):
    assert a != b and b not in g[a]
    g[a].add(b); g[b].add(a)

def fragment():
    g = [set() for _ in range(46)]
    for a,b in RANGES:
        for v in range(a,b): add(g,v,a if v==b-1 else v+1)
    for a,b in LINKS: add(g,a,b)
    return g

def cycle(g):
    for a in range(len(g)):
        def visit(path,seen):
            u=path[-1]
            if len(path) in POWERS and a in g[u]: return path
            for v in sorted(g[u]):
                if v>a and not (seen>>v&1):
                    ans=visit(path+[v],seen|1<<v)
                    if ans: return ans
            return None
        ans=visit([a],1<<a)
        if ans:
            assert len(set(ans))==len(ans) and all(v in g[u] for u,v in zip(ans,ans[1:]+ans[:1]))
            return ans
    return None

def main():
    g=fragment(); assert cycle(g) is None
    ports=[v for v in range(46) if len(g[v])==2]
    assert len(ports)==26 and all(len(a) in (2,3) for a in g)
    spectra={}
    for a in ports:
        def visit(u,seen,d):
            if u>a and u in ports: spectra[a,u]=spectra.get((a,u),0)|(1<<d)
            for v in g[u]:
                if not (seen>>v&1): visit(v,seen|1<<v,d+1)
        visit(a,1<<a,0)
    permitted=[]; checked=0
    for l in range(1,9):
        for a,b in combinations(ports,2):
            if l==1 and b in g[a]: continue
            checked+=1
            if not any(k>=l and (spectra[a,b]>>(k-l)&1) for k in POWERS): permitted.append((a,b,l))
    assert sorted(permitted)==sorted(SHORT)
    print('port/path profiles:',checked,'allowed:',permitted)
    lower=[]
    for flags in product((0,1),repeat=3):
        h=[set(s) for s in g]
        for flag,(a,b,l) in zip(flags,SHORT):
            if flag:
                for _ in range(l-1):
                    v=len(h); h.append(set()); add(h,a,v); a=v
                add(h,a,b)
        witness=cycle(h)
        x,y,z=flags
        assert bool(witness)==bool(x and (y or z))
        bound=254-10*x-4*y-z
        if witness is None: lower.append(bound+(bound%2))
        print(flags,'cycle:',witness,'raw bound:',bound)
    assert min(lower)==244
    print('necessary cubic completion order >=',min(lower))

if __name__=='__main__': main()
