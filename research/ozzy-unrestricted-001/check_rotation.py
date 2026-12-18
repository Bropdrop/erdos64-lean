"""A fixed-root rotation obstruction. Python 3.10+, standard library."""
from collections import Counter


def edges(g):
    return [(a,b) for a in g for b in g[a] if a<b]


def graph(*rows):
    g={}
    for row in rows:
        for a,b in zip(row,row[1:]):
            g.setdefault(a,set()).add(b)
            g.setdefault(b,set()).add(a)
    return g


def paths(g,a,b=None):
    todo=[(a,)]
    while todo:
        p=todo.pop()
        if b is None or p[-1]==b:
            yield p
        if p[-1]!=b:
            todo.extend(p+(v,) for v in g[p[-1]] if v not in p)


def cycles(g):
    return Counter(len(p) for a,b in edges(g) for p in paths(g,a,b)
                   if len(p)>2 and min(p)==a and p[1]<b)


def rotations(g,root):
    todo=[root]
    seen={root}
    while todo:
        p=todo.pop()
        for v in g[p[-1]]:
            k=p.index(v)
            if k+2<len(p):
                q=p[:k+1]+p[k+1:][::-1]
                if q not in seen:
                    seen.add(q)
                    todo.append(q)
    return seen


def dyadic(n):
    return n>=2 and not n&(n-1)


def check():
    core=graph(list(range(16)),(15,9),(15,2),(3,1),(4,10),(14,5))
    seen=rotations(core,tuple(range(16)))
    E={p[-1] for p in seen}
    assert E=={2,3,4,5,9,10,14,15}
    assert all(len(core[v])==3 for v in E)
    assert {v for v in core if len(core[v]&E)>=3}=={4,15}
    assert seen=={p for p in paths(core,0) if len(p)==16}
    assert len(seen)==12
    assert {len(p)-1 for p in paths(core,0,15)}=={3,4,6,7,9,10,11,12,14,15}
    assert set(cycles(core))=={3,6,7,9,10,11,12,14,15}
    print('Core',len(seen),'paths, endpoints',sorted(E),'cycles',sorted(cycles(core)))
    x,a,b,y,d,c=-1,-2,-3,-4,-5,-6
    rim=[x,a,0,b,y,d,-7,-8,-9,-10,-11,c,x]
    for P in (64,128,256):
        ear=[c,*range(16,P-3),a]
        assert len(ear)-1==P-18
        g=graph(*edges(core),rim,ear)
        Q=(x,*ear,*range(16))
        assert len(Q)==P and len(set(Q))==P and y not in Q
        induced={v:g[v]&set(Q) for v in Q}
        rots=rotations(induced,Q)
        assert {p[-1] for p in rots}==E
        assert rots=={p for p in paths(induced,x) if len(p)==P}
        assert all(g[v]<=set(Q) and len(g[v])==3 for v in E)
        xy={len(p)-1 for p in paths(g,x,y)}
        assert xy=={4,8,P-14,P-10}
        assert all(not dyadic(n) for n in cycles(g))
        xz={len(p)-1 for p in paths(g,x,15) if y not in p}
        assert min(xz)==5 and not ({3,7}&xz) and P-1 in xz
        assert min(len(p)-1 for p in paths(g,y,15))==5
        print('P',P,'orders',len(g),'terminal lengths',sorted(xy))


def sharp():
    # Replace every marked gap by 32 steps. The initial path is padded
    # at the front to exactly 256 vertices, including the root.
    for E, extra, spectrum, states in (
        ({1,4,7,10}, [(0,7),(0,10),(1,5),(3,10),(4,8)], {6}, None),
        ({1,2,5,8,11,14,17}, [(0,8),(0,17),(1,3),(2,6),(4,14),
                               (5,12),(7,11),(13,17)], {3,9,10}, 15)):
        end=max(E)
        unit=[(i,i+1) for i in range(end) if {i,i+1}&E]
        genuine=graph(*extra,*unit)
        assert set(cycles(genuine)) == spectrum and len(edges(genuine)) < 32
        Q=[0]
        for i in range(end):
            if (i,i+1) not in unit:
                Q.extend(range(100*i+30,100*i+61))
            Q.append(i+1)
        Q=tuple(range(len(Q)-256,0))+tuple(Q)
        assert len(set(Q))==len(Q)==256 and Q[0]<0
        g=graph(Q,*extra)
        family=rotations(g,Q)
        assert {p[-1] for p in family}==E
        assert states is None or len(family)==states
        assert all(len(g[t])==3 for t in E)
        print('Sharp',len(E),'endpoints',len(family),'rotations, unit cycles',sorted(spectrum))


def trapped_both():
    A=graph(range(13),(1,7),(2,11),(6,12),(3,13,14,15,16,9))
    B=graph(range(20,36),(22,35),(23,28),(24,34),(27,35))
    L={i:A[i]&set(range(13)) for i in range(13)}
    assert {p[-1] for p in paths(L,0) if len(p)==13}=={2,7,12}
    assert {p[-1] for p in paths(B,20) if len(p)==16}=={23,24,27,28,34,35}
    short=graph(*edges(A),*edges(B),(5,17,21))
    xy={(12,11,2,3,13),(12,6,7,8,9,16,15,14,13)}
    assert {p for p in paths(short,12,13) if dyadic(len(p)-1)}==xy
    assert not any(dyadic(k) for g in (A,B) for k in cycles(g))
    assert {len(p)-1 for p in paths(B,20,21)}=={1}
    # Cutting the bridge between 0 and 20 in a new terminal path
    # leaves disjoint sections from x and y to 0 and 20 in some order.
    detours=[len(p)+len(q)-2 for a,b in ((0,20),(20,0))
             for p in paths(short,12,a) for q in paths(short,13,b)
             if not set(p)&set(q)]
    span=[len(p)-1 for p in paths(short,0,20)]
    assert (min(detours),max(detours))==(9,17)
    assert (min(span),max(span))==(7,18)
    assert [min(len(p)-1 for p in paths(short,t,35)) for t in (12,13)]==[6,7]
    for P in (64,128,256):
        Q=tuple(reversed(range(13)))+tuple(range(50,50+P-29))+tuple(range(20,36))
        g=graph(*edges(short),Q)
        # Check all port degrees after the first tree edge is in place.
        for u in list(g):
            if u not in (12,13) and len(g[u])==2:
                g[u].add(u+1000)
                g[u+1000]={u}
        assert len(set(Q))==len(Q)==P and 13 not in Q
        assert {p for p in paths(g,12,13) if dyadic(len(p)-1)}==xy
        assert not any(dyadic(P-28+d) for d in span)
        assert {v for v in g if v not in Q and len(g[v]&set(Q))>=2}=={17}
        assert all(len(g[t])==3 for t in g[12]|g[13])
        assert all(len(g[t])==(2 if t==12 else 3) and g[t]<=set(Q)
                   for t in {2,7,12,23,24,27,28,34,35})
        print('Two ends',P,'terminal detour offsets',sorted({d-28 for d in detours}),
              'cycle offsets',sorted({d-28 for d in span}))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    check()
    sharp()
    trapped_both()
