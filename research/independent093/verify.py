from itertools import combinations, product
from collections import Counter

T={(1,1):8,(1,2):5,(1,3):4,(2,0):11,(2,1):9,(2,2):7,(2,3):6}

def bad(adj):
    for s in range(len(adj)):
        def dfs(v,seen,d):
            if d in (3,4,8) and s in adj[v]: return True
            if d==8:return False
            return any(dfs(w,seen|{w},d+1) for w in adj[v] if w>s and w not in seen)
        if dfs(s,{s},1):return True
    return False

def cut_ok(n,edges):
    return not any(3*m.bit_count()-2*sum(bool(m>>a&1 and m>>b&1) for a,b in edges)<5
                   for m in range(1<<n) if m.bit_count()>=3)

def pairings(stubs,parents):
    if not stubs:
        yield ();return
    a,*rest=stubs
    for p in pairings(rest,parents):yield ((a,),)+p
    seen=set()
    for i,b in enumerate(rest):
        if parents[a]==parents[b] or b in seen:continue
        seen.add(b)
        for p in pairings(rest[:i]+rest[i+1:],parents):yield ((a,b),)+p

def balls(r,o,maxn):
    for l1out in product((0,1),repeat=r):
        l2parents=tuple(i+1 for i,z in enumerate(l1out) for _ in range(2-z))
        l2=tuple(range(1+r,1+r+len(l2parents)))
        parents=dict(zip(l2,l2parents));n=1+r+len(l2)
        base=[(0,i+1) for i in range(r)]+list(zip(l2,l2parents))
        cand=[(a,b) for a,b in combinations(l2,2) if parents[a]!=parents[b]]
        for l2out in product((0,1),repeat=len(l2)):
            if 2-r+sum(l1out)+sum(l2out)!=o:continue
            for bits in product((0,1),repeat=len(cand)):
                es=base+[e for e,b in zip(cand,bits) if b];deg=Counter(v for e in es for v in e)
                if any(deg[v]>3-z for v,z in zip(l2,l2out)):continue
                stubs=[v for v,z in zip(l2,l2out) for _ in range(3-z-deg[v])]
                if len(stubs)<4-o:continue
                for p in pairings(stubs,parents):
                    N=n+len(p)
                    if N>maxn:continue
                    edges=es+[(v,n+i) for i,vs in enumerate(p) for v in vs]
                    adj=[set() for _ in range(N)]
                    for a,b in edges:adj[a].add(b);adj[b].add(a)
                    if bad(adj) or not cut_ok(N,edges):continue
                    yield N,tuple(range(n,N)),edges

def completes(r,o,budget):
    count=Counter();prefixes=Counter()
    for N,leaves,edges in balls(r,o,budget-1):
        for R in range(1,budget-N+1):
            prefixes[N,R]+=1
            adj=[set() for _ in range(N+R)]
            for a,b in edges:adj[a].add(b);adj[b].add(a)
            def go():
                v=next((v for v in leaves if len(adj[v])<3),None)
                if v is None:
                    if not any(len(adj[u])<3 for u in range(N,N+R)):return
                    if not any(adj[u] for u in range(N,N+R)):return
                    if bad(adj):return
                    ee=[(a,b) for a in range(N+R) for b in adj[a] if a<b]
                    if not cut_ok(N+R,ee):return
                    count[N,R]+=1;return
                candidates=[u for u in (*leaves,*range(N,N+R)) if u!=v and u not in adj[v] and len(adj[u])<3]
                for us in combinations(candidates,3-len(adj[v])):
                    for u in us:adj[v].add(u);adj[u].add(v)
                    if not bad(adj):go()
                    for u in us:adj[v].remove(u);adj[u].remove(v)
            go()
    return count,prefixes

def main():
    for t,v in T.items():
        counts=Counter(n for n,_,_ in balls(*t,15))
        assert min(counts)==v
        print('ball',t,'min',v,'patterns',sum(counts.values()))
    triples=[t for t in product(T,repeat=3) if sum(o for r,o in t)<=3]
    assert min(sum(T[x] for x in t) for t in triples)==24
    tight=[t for t in triples if sum(T[x] for x in t)<=25]
    assert all(sum(o for r,o in t)==3 for t in tight)
    types=sorted({t[0] for t in tight})
    assert types==[(1,1),(1,2),(2,0),(2,1)]
    for t in types:
        count,prefixes=completes(*t,T[t]+2)
        assert not count
        print('completion',t,'prefixes',sum(prefixes.values()),'survivors',sum(count.values()))
    print('distance (8,9,7): even block order >=28')

if __name__=='__main__':main()
