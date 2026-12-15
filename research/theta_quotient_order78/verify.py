"""Independent finite local checks for the quotient order-78 exclusion."""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter

THETA = {'a':2, 'b':3, 'c':4, 'd':5, 'e':6}
A = [(0,2),(2,1),(0,3),(3,4),(4,1),(0,5),(5,6),(6,1)]
RIM = [(i,(i+1)%5) for i in range(5)]
S = {'A':{3,4,6,7},'B':{2,5,6},'C':{3,5,6},'D':{4,5,7},'E':{2,5},'F':{3,4}}

def graph(n, edges):
    g = [set() for _ in range(n)]
    for u,v in edges:
        assert u != v and v not in g[u]
        g[u].add(v); g[v].add(u)
    return g

def paths(g, a, b):
    out = set()
    def dfs(v, used, d):
        if v == b:
            out.add(d+1)  # charge one outgoing link
            return
        for w in g[v]:
            if not (used >> w) & 1:
                dfs(w, used | (1 << w), d+1)
    dfs(a, 1 << a, 0)
    return out

def classify(s):
    return next(t for t, r in S.items() if r == s)

def dyads(ts):
    a = {0}
    for t in ts:
        a = {x+y for x in a for y in S[t]}
    return {x for x in a if x >= 4 and x & (x-1) == 0}

def actual_cycle(g, target):
    # Direct unweighted simple-cycle search; independent of turn spectra.
    for root in range(len(g)):
        def dfs(v, used, d):
            if d == target-1:
                return root in g[v]
            return any(dfs(w, used | (1 << w), d+1) for w in g[v]
                       if w > root and not (used >> w) & 1)
        if dfs(root, 1 << root, 0):
            return True
    return False

def host(p, q, r, i, j):
    # Theta cycle contacts p,q, extra contact r; pentagon i extra site j.
    # Each pentagon enters at site 0 and exits at site 1.
    edges = list(A)
    def at(k, site): return 7+5*(k-1)+site
    for k in range(1,8):
        edges += [(at(k,u),at(k,v)) for u,v in RIM]
    edges += [(THETA[p],at(1,0)),(THETA[q],at(7,1))]
    edges += [(at(k,1),at(k+1,0)) for k in range(1,7)]
    edges += [(THETA[r],at(i,j))]
    return graph(42,edges)

def main():
    tg, pg = graph(7,A),graph(5,RIM)
    tp = {frozenset((a,b)):classify(paths(tg,THETA[a],THETA[b]))
          for a,b in combinations(THETA,2)}
    pp = {frozenset((a,b)):classify(paths(pg,a,b))
          for a,b in combinations(range(5),2)}
    assert {k for k,v in tp.items() if v=='B'} == {frozenset('bc'),frozenset('de')}
    assert {k for k,v in tp.items() if v=='C'} == {frozenset('bd'),frozenset('ce')}
    assert {k for k,v in tp.items() if v=='D'} == {frozenset('be'),frozenset('cd')}
    assert all(tp[frozenset(('a',x))]=='A' for x in 'bcde')
    assert all(t==('E' if (max(k)-min(k)) in (1,4) else 'F') for k,t in pp.items())
    triples = [ts for ts in combinations_with_replacement(S,3)
               if sum(t in 'ABCD' for t in ts)>=2]
    assert len(triples)==40
    assert all(dyads(ts) for ts in triples)
    assert [p for p in combinations_with_replacement(S,2) if not dyads(p)]==[('B','D'),('D','E')]
    hist = Counter()
    for p,q in [('b','e'),('e','b'),('c','d'),('d','c')]:
        for r,i,j in product(set(THETA)-{p,q}, range(2,7), range(2,5)):
            left = dyads([tp[frozenset((p,r))],pp[frozenset((0,j))]]+['E']*(i-1))
            right = dyads([tp[frozenset((q,r))],pp[frozenset((1,j))]]+['E']*(7-i))
            hits = left | right
            assert hits, (p,q,r,i,j)
            g = host(p,q,r,i,j)
            assert all(2<=len(x)<=3 for x in g)
            target = min(hits)
            assert actual_cycle(g,target), (p,q,r,i,j,target)
            hist[target] += 1
    assert sum(hist.values())==180
    print('local port pairs:',len(tp)+len(pp),'triangle profiles:',len(triples))
    print('chord hosts:',sum(hist.values()),'actual witnesses:',dict(sorted(hist.items())))
    # Independently exhaust the small degree-count arithmetic used at b=12.
    # a,b,c count quotient degree 3,4,5 respectively (a+b+c=12).
    surviving = []
    for a in range(13):
        for b in range(13-a):
            c=12-a-b
            if (2*a+b)%2: continue
            D=(2*a+b)//2
            if 3*a+6*b+10*c>66: continue
            if D==7: assert (a,b,c)==(2,10,0)
            if D<=7: assert D==7
            surviving.append((a,b,c,D))
    print('order-12 C4-free degree-count profiles:',len(surviving))
    for d in (3,4,5):
        q = 2 if d==5 else 0
        lower = (6*d-3-q+1)//2
        assert lower in (8,11,13)
        print('theta degree',d,'quotient order at least',lower)

if __name__=='__main__':
    main()
