from itertools import combinations, combinations_with_replacement, permutations
from collections import Counter

def comps(n,k):
    if k==1:
        yield (n,);return
    for i in range(n+1):
        for t in comps(n-i,k-1):yield (i,)+t

def kernels(n):
    # Assign loops and forward edges at the first unfinished vertex.
    def rec(i,ds,edges):
        if i==n:
            yield edges;return
        for l in range(ds[i]//2+1):
            for dest in combinations_with_replacement(range(i+1,n),ds[i]-2*l):
                c=Counter(dest)
                if any(c[j]>ds[j] for j in c):continue
                d=list(ds);d[i]=0
                for j in c:d[j]-=c[j]
                yield from rec(i+1,d,edges+((i,i),)*l+tuple((i,j) for j in dest))
    reps=set();covered=set();ps=list(permutations(range(n)))
    for e in rec(0,[3]*n,()):
        if e in covered:continue
        seen={0}
        while True:
            s=seen|{v for u,v in e if u in seen}|{u for u,v in e if v in seen}
            if s==seen:break
            seen=s
        if len(seen)!=n:continue
        orb={tuple(sorted(tuple(sorted((p[u],p[v]))) for u,v in e)) for p in ps}
        reps.add(min(orb));covered.update(orb)
    return sorted(reps)

def graph(n,e,ls):
    ed=[]
    for (u,v),l in zip(e,ls):
        a=u
        for _ in range(l-1):ed.append(tuple(sorted((a,n))));a=n;n+=1
        ed.append(tuple(sorted((a,v))))
    if any(u==v for u,v in ed) or len(set(ed))!=len(ed):return None
    return n,tuple(sorted(ed))

def cyclefree(n,e):
    adj=[[] for _ in range(n)]
    for u,v in e:adj[u].append(v);adj[v].append(u)
    def dfs(r,v,seen,d):
        for w in adj[v]:
            if w==r and d+1 in (3,4,8):return False
            if w>r and not seen>>w&1 and d<7 and not dfs(r,w,seen|1<<w,d+1):return False
        return True
    return all(dfs(r,r,1<<r,0) for r in range(n))

def attach(n,e,target):
    if n==target:yield tuple(sorted(e));return
    deg=Counter(v for uv in e for v in uv)
    for v in range(n):
        if deg[v]<3:yield from attach(n+1,e+((v,n),),target)

def cut_ok(n,e):
    for mask in range(1,1<<n):
        k=mask.bit_count()
        if k>=3 and 3*k-2*sum(bool(mask>>u&1 and mask>>v&1) for u,v in e)<5:return False
    return True

def iso(n,e,f):
    a=[set() for _ in range(n)];b=[set() for _ in range(n)]
    for u,v in e:a[u].add(v);a[v].add(u)
    for u,v in f:b[u].add(v);b[v].add(u)
    if sorted(map(len,a))!=sorted(map(len,b)):return False
    order=sorted(range(n),key=lambda u:(-len(a[u]),u))
    def go(m,used):
        if len(m)==n:return True
        u=order[len(m)]
        return any(go({**m,u:v},used|{v}) for v in range(n) if v not in used and len(a[u])==len(b[v]) and all((w in a[u])==(z in b[v]) for w,z in m.items()))
    return go({},set())

def shapes(n):
    q=n-6; ks=kernels(q);raw=set();cores=set()
    for e in ks:
        for k in range(7):
            for ex in comps(k,len(e)):
                ls=tuple(x+1 for x in ex)
                if any(e[i]==e[i+1] and ls[i]>ls[i+1] for i in range(len(e)-1)):continue
                t=graph(q,e,ls)
                if t is None or not cyclefree(*t):continue
                cores.add(t);raw.update(attach(*t,n))
    reps=[];valid=[]
    for e in sorted(raw):
        if not cut_ok(n,e):continue
        valid.append(e)
        if not any(iso(n,e,f) for f in reps):reps.append(e)
    print('classification',n,len(ks),Counter(v for v,e in cores),len(raw),len(valid),len(reps),flush=True)
    return reps

P=tuple(combinations(range(3),2));PERMS=tuple(permutations(range(3)))
CAP=16;MASK=(1<<(CAP+1))-1;TARGET=sum(1<<k for k in (4,8,16))
def paths(n,e,a,b,extra=None):
    adj=[[] for _ in range(n)]
    for u,v,w in e:adj[u].append((v,w,0));adj[v].append((u,w,0))
    if extra is not None:
        u,v=extra;adj[u].append((v,0,1));adj[v].append((u,0,1))
    def dfs(v,seen,d,used):
        if v==b:return (1<<d) if extra is None or used else 0
        out=0
        for u,w,k in adj[v]:
            if not seen>>u&1 and d+w<=CAP:out|=dfs(u,seen|1<<u,d+w,used|k)
        return out
    return dfs(a,1<<a,0,0)
def theta(ls):
    n=2;e=[]
    for l in ls:
        a=0
        for _ in range(l-1):e.append((a,n));a=n;n+=1
        e.append((a,1))
    return n,tuple(e)
def allshapes(maxsize):
    yield 4,((0,3),(1,3),(2,3));yield 4,((0,1),(1,2),(2,3))
    yield 6,tuple((i,(i+1)%6) for i in range(6))
    yield 6,tuple((i,(i+1)%5) for i in range(5))+((0,5),)
    for ls in ((2,3,4),(3,3,3)):yield theta(ls)
    n,e=theta((2,3,3))
    for v in range(2,n):yield 8,e+((v,7),)
    for n in (10,12):
        if n<=maxsize:
            for e in shapes(n):yield n,e

def templates(maxsize):
    for b in range(3):
        i,j=[x for x in range(3) if x!=b]
        yield 2,b,0,8,((6,7,1),(i,6,0),(j,7,0),(b,3,0),(6,4,1),(7,5,1))
    for n,e in allshapes(maxsize):
        deg=Counter(v for uv in e for v in uv)
        both=tuple(v for v in range(n) if deg[v]==1)
        single=tuple(v for v in range(n) if deg[v]==2)
        for left in combinations(single,3-len(both)):
            ins=both+left;outs=both+tuple(v for v in single if v not in left)
            assert len(ins)==len(outs)==3
            for p in permutations(ins):
                edges=tuple((u+6,v+6,1) for u,v in e)+tuple((i,v+6,0) for i,v in enumerate(p))+tuple((v+6,i+3,1) for i,v in enumerate(outs))
                yield n,-1,-1,n+6,edges

def compile_templates(maxsize):
    out={};raw=0
    for size,b,flag,n,e in templates(maxsize):
        raw+=1;D=tuple(paths(n,e,a,b) for a,b in P);E=tuple(paths(n,e,a+3,b+3) for a,b in P)
        F=tuple(tuple(paths(n,e,a+3,b+3,p) for p in P) for a,b in P)
        key=(b,flag,D,E,F);out.setdefault(key,set()).add(size)
    print('templates',raw,len(out),flush=True);return out

def add(a,b):
    out=0
    while a:
        low=a&-a;a^=low;out|=b<<(low.bit_length()-1)
    return out&MASK
def step(s,k):
    oldflag,*A=s;b,flag,D,E,F=k
    if b>=0 and oldflag==b:return None
    if any(add(a,d)&TARGET for a,d in zip(A,D)):return None
    return flag,*(E[i]|add(A[0],F[i][0])|add(A[1],F[i][1])|add(A[2],F[i][2]) for i in range(3))
def reorder(s,p):
    flag,*A=s
    return p.index(flag) if flag>=0 else -1,*(A[P.index(tuple(sorted((p[i],p[j]))))] for i,j in P)
def canon(s):return min(reorder(s,p) for p in PERMS)
def allowed(a):
    return [d for d in range(1,18) if not ((a<<d)&TARGET)]

def search(maxsize):
    ts=compile_templates(maxsize);states={(-1,0,0,0):{()}};rows=[]
    for d in range(1,10):
        nxt={};tried=passed=0
        for s,words in states.items():
            for k,sizes in ts.items():
                if k[0]>=0 and k[0]==s[0]:continue
                tried+=1;t=step(s,k)
                if t is None:continue
                passed+=1;c=canon(t);nxt.setdefault(c,set()).update(w+(n,) for w in words for n in sizes)
        allwords=set().union(*nxt.values());row=(tried,passed,len(nxt),len(allwords),max(map(sum,allwords),default=0));rows.append(row)
        print(d,*row,flush=True)
        if d>=5:assert all(12 not in w for w in allwords)
        if d==8:
            assert allwords=={(2,)*8} and len(nxt)==1
            s=next(iter(nxt));assert tuple(min(allowed(a)) for a in s[1:])==(8,9,7)
            print('eight-state',s,flush=True)
        states=nxt
        if not states:break
    if maxsize==12:
        assert [r[2] for r in rows]==[211,320,174,74,28,11,5,1,0]
        assert max(r[4] for r in rows)==18
    if maxsize==10:
        assert [r[2] for r in rows]==[90,207,154,73,28,11,5,1,0]
    print('total',sum(r[0] for r in rows),sum(r[1] for r in rows),flush=True)

def packing_check():
    from itertools import product
    # For a ball about an input, o outgoing stubs in radius two.
    # Rows: root degree 2 or 1, lower bound on size of radius 2,
    # and maximum number of neighbors of a new layer-3 vertex.
    lower=[]
    for o in range(4):
        values=[7-min(o,2)+(4-o+1)//2]
        if o>=1:values.append(8 if o==1 else 4-min(o-1,1)+(4-o))
        lower.append(min(values))
    assert lower==[9,8,5,4]
    assert min(sum(lower[o] for o in t) for t in product(range(4),repeat=3) if sum(t)<=3)==22
    print('radius-3 packing',lower,22,flush=True)

if __name__=='__main__':
    import sys
    packing_check()
    for n in map(int,sys.argv[1:]):search(n)
