"""Three-terminal spectra for strips with blocks of order <=8; stdlib."""
from itertools import combinations, permutations
from collections import Counter
import sys
P=tuple(combinations(range(3),2)); PERMS=tuple(permutations(range(3)))
CAP=16; MASK=(1<<(CAP+1))-1; TARGET=sum(1<<k for k in (4,8,16,32,64) if k<=CAP)

def paths(n,edges,a,b,extra=None):
    adj=[[] for _ in range(n)]
    for u,v,w in edges: adj[u].append((v,w,0));adj[v].append((u,w,0))
    if extra is not None:
        u,v=extra;adj[u].append((v,0,1));adj[v].append((u,0,1))
    def dfs(v,seen,dist,used):
        if v==b:return (1<<dist) if extra is None or used else 0
        out=0
        for u,w,k in adj[v]:
            if not seen>>u&1 and dist+w<=CAP:out|=dfs(u,seen|1<<u,dist+w,used|k)
        return out
    return dfs(a,1<<a,0,0)

def theta(ls):
    edges=[];n=2
    for l in ls:
        a=0
        for _ in range(l-1):edges.append((a,n));a=n;n+=1
        edges.append((a,1))
    return n,tuple(edges)

def shapes(maxsize):
    yield 'S',4,((0,3),(1,3),(2,3))
    yield 'P',4,((0,1),(1,2),(2,3))
    if maxsize>=6:
        yield 'H',6,tuple((i,(i+1)%6) for i in range(6))
        yield 'F',6,tuple((i,(i+1)%5) for i in range(5))+((0,5),)
    if maxsize>=8:
        for ls in ((2,3,4),(3,3,3)):
            n,e=theta(ls);assert n==8;yield 'T'+''.join(map(str,ls)),n,e
        n,e=theta((2,3,3));assert n==7
        # All degree-two attachment sites; redundant labels permitted.
        for v in range(2,n):yield 'L'+str(v),8,e+((v,7),)

def templates(maxsize):
    for b in range(3):
        i,j=[x for x in range(3) if x!=b]
        yield '2',b,0,8,((6,7,1),(i,6,0),(j,7,0),(b,3,0),(6,4,1),(7,5,1))
    for name,n,e in shapes(maxsize):
        deg=Counter(v for edge in e for v in edge)
        both=tuple(v for v in range(n) if deg[v]==1)
        single=tuple(v for v in range(n) if deg[v]==2)
        for left in combinations(single,3-len(both)):
            ins=both+left;outs=both+tuple(v for v in single if v not in left)
            assert len(ins)==len(outs)==3
            for p in permutations(ins):
                edges=tuple((u+6,v+6,1) for u,v in e)+tuple((i,v+6,0) for i,v in enumerate(p))+tuple((v+6,i+3,1) for i,v in enumerate(outs))
                yield name,-1,-1,n+6,edges

def compile_templates(maxsize):
    out={};raw=0
    for name,b,flag,n,e in templates(maxsize):
        raw+=1
        D=tuple(paths(n,e,a,b) for a,b in P)
        E=tuple(paths(n,e,a+3,b+3) for a,b in P)
        F=tuple(tuple(paths(n,e,a+3,b+3,p) for p in P) for a,b in P)
        key=(b,flag,D,E,F)
        out.setdefault(key,(name,n,e))
    print('templates',raw,len(out),Counter(v[0] for v in out.values()),flush=True)
    return out

def add(a,b):
    if a.bit_count()>b.bit_count():a,b=b,a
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

def search(maxsize,depth):
    ts=compile_templates(maxsize);states={(-1,0,0,0):()}
    rows=[]
    for d in range(1,depth+1):
        nxt={};tried=passed=0
        for s,word in states.items():
            for k,(name,n,e) in ts.items():
                if k[0]>=0 and k[0]==s[0]:continue
                tried+=1;t=step(s,k)
                if t is None:continue
                passed+=1;c=canon(t);nxt.setdefault(c,word+(name,))
        row=(d,tried,passed,len(nxt));rows.append(row)
        print(*row,'example',next(iter(nxt.values()),'-'),flush=True)
        states=nxt
        if not states:break
    return rows,states
if __name__=='__main__':
    CAP=int(sys.argv[3]) if len(sys.argv)>3 else 16;MASK=(1<<(CAP+1))-1;TARGET=sum(1<<k for k in (4,8,16,32,64) if k<=CAP)
    search(int(sys.argv[1]),int(sys.argv[2]))
