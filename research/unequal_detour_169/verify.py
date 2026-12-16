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


def data():
    g=fragment(); P={i for i,s in enumerate(g) if len(s)==2}
    S=spectra(g)
    L={l:{p for p,s in S.items() if not any(dyadic(d+l) for d in s)} for l in range(1,7)}
    return g,P,L

# Candidate = (kind, root, endpoint, length).  Chords and Y are fixed by case.
def attach_graph(g, edges, extra):
    G=[s.copy() for s in g]+[set() for _ in range(extra)]
    for a,b in edges: G[a].add(b); G[b].add(a)
    return G


def same_root(g,a,b):
    k,p,q,_=a; t,_,v,_=b
    A=len(g); B=A+1; C=B+1
    if k==t==2: return True # triangle-free L2
    if k==2:
        return bool(witness(attach_graph(g,[(p,A),(A,q),(A,B),(B,v)],2)))
    assert k==t==3
    return all(witness(G) for G in (
        attach_graph(g,[(p,A),(A,B),(B,q),(B,v)],2),
        attach_graph(g,[(p,A),(A,B),(B,q),(A,C),(C,v)],3)))


def with_y(g,c):
    k,p,q,_=c; A=len(g); D=A+1; B=A+2
    edges=[(42,A),(A,D),(D,45)]
    root=A if p==42 else D
    if k==2: edges.append((root,q)); extra=2
    else: edges.extend([(root,B),(B,q)]); extra=3
    return witness(attach_graph(g,edges,extra))


def run():
    g,P,L=data()
    assert len(g)==46 and len(P)==26 and witness(g) is None
    assert {p for p in L[1] if p[1] not in g[p[0]]}=={(5,13),(13,44),(35,43)}
    assert not L[2]&L[3] and not any(all(e in L[2] for e in combinations(t,2)) for t in combinations(range(46),3))
    assert {l:{p for p in L[l] if set(p)<=P} for l in range(2,7)}=={2:{(32,43)},3:{(42,45)},4:{(10,11)},5:set(),6:set()}
    assert not any(set(p)&{10,11} for p in L[2]|L[3])
    assert not any(set(p)&P for p in L[3]&L[4])
    flags=[(13,44,1),(35,43,1),(32,43,2),(42,45,3)]
    assert all(witness(add(add(g,a),b)) for a,b in combinations(flags,2))
    candidates=[(k,p,q,k) for k in (2,3) for p in sorted(P) for q in range(46) if tuple(sorted((p,q))) in L[k] and (k!=3 or {p,q}!={42,45}) and (k!=2 or p!=43 or q!=32)]
    # Duplicate X orientation removed because 43 is omitted whenever X occurs.
    print('candidates',len(candidates))
    bad=set(); checks=0
    for i,j in combinations(range(len(candidates)),2):
        a,b=candidates[i],candidates[j]
        if a[1]==b[1]:
            if same_root(g,a,b): bad.add((i,j))
            continue
        checks+=1
        w=witness(add(add(g,a[1:]),b[1:]))
        if w:
            assert dyadic(len(w)) and len(set(w))==len(w)
            bad.add((i,j))
    print('cross checks',checks,'total incompatibilities',len(bad))
    results={}
    for a,b,X,Y in [(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]:
        Q=P-({44} if a else set())-({43} if b or X else set())
        fixed=[p for flag,p in [(a,(13,44,1)),(b,(35,43,1)),(Y,(42,45,3))] if flag]
        active=[]
        for i,(k,p,q,l) in enumerate(candidates):
            if p not in Q or (k==2 and {p,q}=={32,43} and not X): continue
            # Y's interior is exactly A42,A45; do not assume disjoint at those roots.
            if any(witness(add(add(g,f),(p,q,l))) for f in fixed if f[2]==1 or p not in (42,45)): continue
            if Y and p in (42,45) and with_y(g,candidates[i]): continue
            active.append(i)
        must=next(i for i,c in enumerate(candidates) if c==(2,32,43,2))
        if X: assert must in active
        best=-1; arg=None; leaves=0
        def rec(remaining, chosen):
            nonlocal best,arg,leaves
            if not remaining:
                if X and must not in chosen: return
                leaves+=1
                e={p:0 for p in Q}; h=e.copy()
                for i in chosen:
                    k,p,q,l=candidates[i]; (e if k==2 else h)[p]+=1
                saving=0
                for p in Q-{10,11}:
                    r=2-e[p]-int(Y and p in (42,45))
                    if r==0 and h[p]: return
                    c = max(0,2-h[p]) if r else 0
                    if r==2 and h[p]>0: c=max(0,4-h[p])
                    saving+=4-r-c
                if saving>best: best=saving; arg=chosen[:]
                return
            i,*rest=remaining
            rec(rest,chosen)
            rec([j for j in rest if (min(i,j),max(i,j)) not in bad],chosen+[i])
        rec(active,[])
        n=46+5*len(Q)-best
        results[a,b,X,Y]=n
        print('case',(a,b,X,Y),'active',len(active),'leaves',leaves,'max saving',best,'bound',n,'arg',[candidates[i] for i in arg])
    assert len(candidates)==24 and checks==266 and len(bad)==83
    assert results=={(0,0,0,0):174,(1,0,0,0):169,(0,1,0,0):169,(0,0,1,0):170,(0,0,0,1):172}
    print('results',results,'minimum',min(results.values()))

if __name__=='__main__': run()
