from itertools import combinations,combinations_with_replacement,permutations
from collections import Counter

def kernels():
    es=list(combinations_with_replacement(range(4),2)); out=set()
    for e in combinations_with_replacement(es,6):
        if Counter(x for uv in e for x in uv)!=dict.fromkeys(range(4),3):continue
        reach={0}
        while True:
            r=reach|{v for u,v in e if u in reach}|{u for u,v in e if v in reach}
            if r==reach:break
            reach=r
        if len(reach)!=4:continue
        out.add(min(tuple(sorted(tuple(sorted((p[u],p[v]))) for u,v in e)) for p in permutations(range(4))))
    return sorted(out)

def compositions(n,k):
    if k==1:
        yield (n,);return
    for i in range(n+1):
        for t in compositions(n-i,k-1):yield (i,)+t

def graph(e,ls):
    n=4;edges=[]
    for (u,v),l in zip(e,ls):
        a=u
        for _ in range(l-1):edges.append(tuple(sorted((a,n))));a=n;n+=1
        edges.append(tuple(sorted((a,v))))
    if any(u==v for u,v in edges) or len(set(edges))!=len(edges):return None
    return n,tuple(sorted(edges))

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
    if n==target:yield e;return
    deg=Counter(v for uv in e for v in uv)
    for v in range(n):
        if deg[v]<3:yield from attach(n+1,e+((v,n),),target)

def candidates():
    raw=set();cores=set()
    for e in kernels():
        for k in range(7):
            for ex in compositions(k,6):
                ls=tuple(x+1 for x in ex)
                if any(e[i]==e[i+1] and ls[i]>ls[i+1] for i in range(5)):continue
                t=graph(e,ls)
                if t is None:continue
                n,ed=t
                if not cyclefree(n,ed):continue
                cores.add(t)
                for a in attach(n,ed,10):raw.add(tuple(sorted(a)))
    return cores,raw

def cut_ok(e):
    for mask in range(1,1<<10):
        n=mask.bit_count()
        if n>=3 and 3*n-2*sum(bool(mask>>u&1 and mask>>v&1) for u,v in e)<5:return False
    return True

# Independently certify an isomorphism cover using degree-preserving bijections.
def iso(e,f):
    de=Counter(v for uv in e for v in uv);df=Counter(v for uv in f for v in uv)
    if Counter(de.values())!=Counter(df.values()):return False
    a=[set() for _ in range(10)];b=[set() for _ in range(10)]
    for u,v in e:a[u].add(v);a[v].add(u)
    for u,v in f:b[u].add(v);b[v].add(u)
    order=sorted(range(10),key=lambda u:(-len(a[u]),u))
    def go(m,used):
        if len(m)==10:return True
        u=order[len(m)]
        return any(go({**m,u:v},used|{v}) for v in range(10) if v not in used and len(a[u])==len(b[v]) and all((w in a[u])==(z in b[v]) for w,z in m.items()))
    return go({},set())

def shapes10():
    cores,raw=candidates();assert len(cores)==60 and len(raw)==108
    reps=[]
    for e in sorted(raw):
        if cut_ok(e) and not any(iso(e,f) for f in reps):reps.append(e)
    assert len(reps)==6 and all(cut_ok(e) for e in raw)
    assert all(any(iso(e,f) for f in reps) for e in raw)
    return reps

from itertools import combinations,permutations
from collections import Counter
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
def shapes(maxsize):
    yield 4,((0,3),(1,3),(2,3));yield 4,((0,1),(1,2),(2,3))
    yield 6,tuple((i,(i+1)%6) for i in range(6))
    yield 6,tuple((i,(i+1)%5) for i in range(5))+((0,5),)
    for ls in ((2,3,4),(3,3,3)):yield theta(ls)
    n,e=theta((2,3,3))
    for v in range(2,n):yield 8,e+((v,7),)
    if maxsize>=10:
        for e in shapes10():yield 10,e

def templates(maxsize):
    for b in range(3):
        i,j=[x for x in range(3) if x!=b]
        yield 2,b,0,8,((6,7,1),(i,6,0),(j,7,0),(b,3,0),(6,4,1),(7,5,1))
    for n,e in shapes(maxsize):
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
def search(maxsize):
    ts=compile_templates(maxsize);states={(-1,0,0,0):{()}}
    for d in range(1,10):
        nxt={};tried=passed=0
        for s,words in states.items():
            for k,sizes in ts.items():
                if k[0]>=0 and k[0]==s[0]:continue
                tried+=1;t=step(s,k)
                if t is None:continue
                passed+=1;c=canon(t);nxt.setdefault(c,set()).update(w+(n,) for w in words for n in sizes)
        allwords=set().union(*nxt.values());print(d,tried,passed,len(nxt),len(allwords),max(map(sum,allwords),default=0),flush=True)
        if allwords:print('max words',sorted(w for w in allwords if sum(w)==max(map(sum,allwords)))[:20],flush=True)
        states=nxt
        if not states:break
if __name__=='__main__':
    import sys
    search(int(sys.argv[1]))
