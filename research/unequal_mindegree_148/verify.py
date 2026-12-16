from itertools import combinations, product


def fragment():
    g=[]
    def edge(a,b): g[a].add(b); g[b].add(a)
    def ring(n):
        a=len(g); g.extend(set() for _ in range(n))
        for i in range(n): edge(a+i,a+(i+1)%n)
        return a
    x,y=ring(7),ring(7)
    for i,arm in enumerate([[(5,1)]]*3+[[(5,1),(5,1),(7,2)]]):
        prev=x+(0,1,3,5)[i]
        for n,d in arm:
            a=ring(n); edge(prev,a); prev=a+d
        edge(prev,y+(0,2,5,6)[i])
    return g


def dyadic(n): return n>=4 and n&(n-1)==0


def spectra(g):
    out={}
    for a in range(len(g)):
        st=[(a,1<<a,0)]
        while st:
            v,used,d=st.pop()
            if v>a: out.setdefault((a,v),set()).add(d)
            for w in g[v]:
                if not used>>w&1: st.append((w,used|1<<w,d+1))
    return out


def witness(g):
    for r in range(len(g)):
        st=[(r,1<<r,(r,))]
        while st:
            v,used,p=st.pop()
            for w in g[v]:
                if w==r and dyadic(len(p)): return p
                if w>r and not used>>w&1: st.append((w,used|1<<w,p+(w,)))


def add(g,p):
    a,b,l=p; g=[s.copy() for s in g]
    path=[a]+list(range(len(g),len(g)+l-1))+[b]
    g.extend(set() for _ in range(l-1))
    for u,v in zip(path,path[1:]): g[u].add(v); g[v].add(u)
    return g


def main():
    g=fragment(); P={i for i,s in enumerate(g) if len(s)==2}
    assert len(g)==46 and len(P)==26 and witness(g) is None
    S=spectra(g); assert len(S)==1035
    L={l:{p for p,s in S.items() if not any(dyadic(d+l) for d in s)} for l in range(1,7)}
    chords={p for p in L[1] if p[1] not in g[p[0]]}
    assert chords=={(5,13),(13,44),(35,43)}
    assert len(L[2])==10 and len(L[3])==25 and not L[2]&L[3]
    assert not any(all(e in L[2] for e in combinations(t,2)) for t in combinations(range(46),3))
    for l,expected in [(2,{(32,43)}),(3,{(42,45)}),(4,{(10,11)}),(5,set()),(6,set())]:
        assert {p for p in L[l] if set(p)<=P}==expected
    assert not any(set(p)&{10,11} for p in L[2]|L[3])
    j={p:int(any(p in e for e in L[2])) for p in P}
    h={p:sum(p in e for e in L[3]) for p in P}
    assert j=={p:int(p in {2,31,32,33,36,38,43,44,45}) for p in P}
    assert h=={p:(2 if p in {43,44} else int(p in {16,18,21,23,26,28,31,33,36,37,38,42,45})) for p in P}
    c44=(13,44,1); c43=(35,43,1); x=(32,43,2); y=(42,45,3)
    for a,b in [(c44,c43),(c44,x),(c44,y),(c43,x),(c43,y),(x,y)]:
        G=add(add(g,a),b); w=witness(G)
        assert w is not None and len(set(w))==len(w) and dyadic(len(w))
        assert all(v in G[u] for u,v in zip(w,w[1:]+w[:1]))
        print('incompatible',a,b,'cycle',len(w),w)
    # Compare the B+C bound for the special 10/11 group against 4 selected B slots.
    assert min(4+4,3+5)==8
    results={}
    for a,b,X,Y in product((0,1),repeat=4):
        if a+b>1 or ((a or b) and (X or Y)) or X and Y: continue
        Q=P-({44} if a else set())-({43} if b or X else set())
        m={p:2-int(j[p] and (p not in (32,43) or X))-int(Y and p in (42,45)) for p in Q}
        # C bound for ordinary groups with m>=1, monotone in m.
        assert all(0<=v<=2 for v in m.values())
        c={p:(max(0,2-h[p]) if m[p] else 0) for p in Q}
        assert m[10]==m[11]==2
        n=46+len(Q)+sum(m.values())+sum(c[p] for p in Q-{10,11})+4
        results[a,b,X,Y]=n
        print('case',a,b,X,Y,'A',len(Q),'B slots',sum(m.values()),'ordinary C',sum(c[p] for p in Q-{10,11}),'bound',n)
    assert results=={(0,0,0,0):152,(0,0,0,1):149,(0,0,1,0):148,(0,1,0,0):149,(1,0,0,0):150}
    print('minimum',min(results.values()))

if __name__=='__main__': main()
