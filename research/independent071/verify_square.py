"""Exact C5/C7 square classification, Python standard library only."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product

TYPES = ((2, 5), (3, 4), (2, 7), (3, 6), (4, 5))
TARGETS = {4, 8, 16}


def canonical(ns, ms):
    # ms[i] labels the edge from ring i to ring i+1.
    return min(tuple((ns[(i+d*j)%4], ms[(i+d*j-(d==-1))%4])
                     for j in range(4))
               for i in range(4) for d in (1, -1))


def patterns():
    seen = set()
    for ns in product((5, 7), repeat=4):
        for ms in product((1, 2, 3), repeat=4):
            if any(ns[i]==ns[(i+1)%4]==5 and ms[i]!=1 for i in range(4)):
                continue
            if any(not (2 if ns[i]==5 else 3)<=ms[i-1]+ms[i]<=ns[i]
                   for i in range(4)):
                continue
            seen.add(canonical(ns, ms))
    return [(tuple(n for n,m in key), tuple(m for n,m in key))
            for key in sorted(seen)]


def dist(n,a,b):
    return min((a-b)%n, (b-a)%n)


def typ(n,a,b):
    return (0 if n==5 else 2)+dist(n,a,b)-1


@lru_cache(None)
def profiles(n,a,b):
    # Contacts are ordered by the labels of incoming/outgoing matching links.
    # Rotate the first contact to zero, reflect the second to the nearer half.
    out = []
    for p in permutations(range(1,n), a+b-1):
        p = (0,)+p
        if p[1]>n-p[1]:
            continue
        A,B = p[:a],p[a:]
        da = tuple(dist(n,x,y) for x,y in combinations(A,2))
        db = tuple(dist(n,x,y) for x,y in combinations(B,2))
        mat = tuple(tuple(typ(n,x,y) for y in B) for x in A)
        out.append((A,B,da,db,mat))
    return out


@lru_cache(None)
def pair(n,m,d,e):
    return all(2+x+y not in (4,8) for x in (d,n-d) for y in (e,m-e))


def compatible(n,m,ds,es):
    assert len(ds)==len(es)
    return all(pair(n,m,d,e) for d,e in zip(ds,es))


@lru_cache(None)
def bad(ts):
    bits=1
    for t in ts:
        a,b=TYPES[t]
        bits=(bits<<a)|(bits<<b)
    return not (bits>>8&1 or bits>>16&1)


def make_graph(ns,ps):
    starts=[sum(ns[:i]) for i in range(len(ns))]
    g=[set() for _ in range(sum(ns))]
    def edge(a,b):
        assert a!=b and b not in g[a]
        g[a].add(b);g[b].add(a)
    for i,n in enumerate(ns):
        for j in range(n):
            edge(starts[i]+j, starts[i]+(j+1)%n)
        k=(i+1)%len(ns)
        for a,b in zip(ps[i][1],ps[k][0]):
            edge(starts[i]+a,starts[k]+b)
    assert all(len(row) in (2,3) for row in g)
    return g


def cycles(g):
    # Independent graph-level DFS; no arithmetic type or bundle assumptions.
    witnesses={}
    for root in range(len(g)):
        def dfs(v,used,path):
            for w in g[v]:
                if w==root and len(path)>=3:
                    witnesses.setdefault(len(path),path)
                elif w>root and not used>>w&1:
                    dfs(w,used|1<<w,path+(w,))
        dfs(root,1<<root,(root,))
    for length,path in witnesses.items():
        assert len(path)==length==len(set(path))
        assert all(b in g[a] for a,b in zip(path,path[1:]+path[:1]))
    return witnesses


def search(ns,ms):
    ps=[profiles(n,ms[i-1],ms[i]) for i,n in enumerate(ns)]
    choices=list(product(range(ms[3]),range(ms[0]),range(ms[1]),range(ms[2])))
    last_types=range(2) if ns[3]==5 else range(2,5)
    triples=kept=full=fail=0
    negative=[]
    for p in ps[0]:
        for q in ps[1]:
            if not compatible(ns[0],ns[1],p[3],q[2]):
                continue
            for r in ps[2]:
                if not compatible(ns[1],ns[2],q[3],r[2]):
                    continue
                triples+=1
                # A surviving triple must be extendible to a bad four-turn
                # selection for EACH assignment of the four link labels.
                # Allow any last type, even if no single ring realizes them all.
                rows=[(p[4][i][j],q[4][j][k],r[4][k][l])
                      for i,j,k,l in choices]
                if any(not any(bad(tuple(sorted(row+(t,)))) for t in last_types)
                       for row in rows):
                    continue
                kept+=1
                for s in ps[3]:
                    if not compatible(ns[2],ns[3],r[3],s[2]):
                        continue
                    if not compatible(ns[3],ns[0],s[3],p[2]):
                        continue
                    full+=1
                    if not all(bad(tuple(sorted(row+(s[4][l][i],))))
                               for row,(i,j,k,l) in zip(rows,choices)):
                        continue
                    fail+=1
                    g=make_graph(ns,(p,q,r,s))
                    ws=cycles(g)
                    if not TARGETS.intersection(ws):
                        negative.append((tuple((z[0],z[1]) for z in (p,q,r,s)),
                                         tuple(sorted(ws))))
    return (triples,kept,full,fail),negative


def main():
    assert all(not pair(5,5,d,e) for d,e in product((1,2),repeat=2))
    counts=Counter(); dense=Counter(); exceptions={}
    for ns,ms in patterns():
        stats,negative=search(ns,ms)
        row=(1,)+stats+(len(negative),)
        counts.update(dict(enumerate(row)))
        high=all(n!=7 or ms[i-1]+ms[i]>=4 for i,n in enumerate(ns))
        if high:
            dense.update(dict(enumerate(row)))
            assert not negative
        if negative:
            exceptions[(ns,ms)]=len(negative)
            print('negative',ns,ms,len(negative),'example',negative[0])
    want={
        ((5,5,7,7),(1,1,2,1)):24,
        ((5,5,7,7),(1,1,2,2)):8,
        ((5,5,7,7),(1,2,1,2)):8,
        ((5,7,5,7),(1,2,1,2)):8,
        ((5,7,7,7),(1,2,1,2)):8,
        ((7,7,7,7),(1,2,1,2)):28,
    }
    assert exceptions==want
    total=tuple(counts[i] for i in range(6))
    high=tuple(dense[i] for i in range(6))
    assert (total[0],total[4],total[5])==(79,116,84)
    assert (high[0],high[4],high[5])==(45,12,0)
    print('patterns, pair-compatible triples, extendible triples,')
    print('compatible completions of retained triples, direct failures, negatives')
    print('all:',total)
    print('dense:',high)


if __name__=='__main__':
    main()
