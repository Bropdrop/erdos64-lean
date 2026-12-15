"""Exact three-edge-frontier transfer for small cubic blocks. Python standard library."""
from itertools import combinations, permutations
from collections import Counter
import sys
PAIRS = ((0,1),(0,2),(1,2))
PERMS = tuple(permutations(range(3)))
PAIR_INDEX = {p:i for i,p in enumerate(PAIRS)}
CAP = 32
LIMIT = (1 << (CAP+1))-1
POWERS = sum(1 << k for k in (4,8,16,32) if k <= CAP)
def lengths(n, edges, start, end, virtual=None):
    """Bitset of simple path weights; when specified, require the virtual edge."""
    g=[[] for _ in range(n)]
    for a,b,w in edges:
        g[a].append((b,w,False));g[b].append((a,w,False))
    if virtual is not None:
        a,b=virtual;g[a].append((b,0,True));g[b].append((a,0,True))
    def dfs(v, used, total, via):
        if v==end:
            return (1<<total) if virtual is None or via else 0
        out=0
        for u,w,z in g[v]:
            if not (used>>u)&1 and total+w<=CAP:
                out |= dfs(u,used|(1<<u),total+w,via or z)
        return out
    return dfs(start,1<<start,0,False)
def block_templates(maxsize):
    """All port-coloured types, with redundant labels allowed. Input edges
    have weight zero, output edges weight one, bypass weight zero."""
    for b in range(3):
        others=[i for i in range(3) if i!=b]
        yield '2',b,0,8,((6,7,1),(others[0],6,0),(others[1],7,0),(b,3,0),(6,4,1),(7,5,1))
    types=[('S',4,((0,3),(1,3),(2,3)),(0,1,2),(0,1,2)),
           ('P',4,((0,1),(1,2),(2,3)),(0,1,3),(0,2,3))]
    if maxsize>=6:
        for ins in combinations(range(6),3):
            outs=tuple(v for v in range(6) if v not in ins)
            types.append(('H',6,tuple((i,(i+1)%6) for i in range(6)),ins,outs))
        for ins in combinations(range(1,5),2):
            outs=tuple(v for v in range(1,5) if v not in ins)+(5,)
            types.append(('F',6,tuple((i,(i+1)%5) for i in range(5))+((0,5),),ins+(5,),outs))
    for name,n,internal,ins,outs in types:
        for p in permutations(ins):
            e=tuple((a+6,b+6,1) for a,b in internal)+tuple((i,j+6,0) for i,j in enumerate(p))+tuple((j+6,i+3,1) for i,j in enumerate(outs))
            yield name,-1,-1,n+6,e
def compile_templates(maxsize):
    out={}
    for name,b,newflag,n,e in block_templates(maxsize):
        close=tuple(lengths(n,e,a,c) for a,c in PAIRS)
        bare=tuple(lengths(n,e,a+3,c+3) for a,c in PAIRS)
        coeff=tuple(tuple(lengths(n,e,a+3,c+3,virtual=p) for p in PAIRS) for a,c in PAIRS)
        key=(name,b,newflag,close,bare,coeff)
        out.setdefault(key,(n,e))
    return out
def product(a,b):
    """Minkowski sum of two length sets, capped; iterate smaller set."""
    if a.bit_count()>b.bit_count(): a,b=b,a
    out=0
    while a:
        l=a&-a; a^=l
        out |= b << (l.bit_length()-1)
    return out & LIMIT
def advance(state,key):
    flag,*old=state
    name,b,newflag,close,bare,coeff=key
    if b>=0 and flag==b: return None
    if any(product(a,c)&POWERS for a,c in zip(old,close)): return None
    return (newflag,*(bare[i]|product(old[0],coeff[i][0])|product(old[1],coeff[i][1])|product(old[2],coeff[i][2]) for i in range(3)))
def canon(state):
    flag,*a=state
    return min((p.index(flag) if flag>=0 else -1,*(a[PAIR_INDEX[tuple(sorted((p[i],p[j])))]] for i,j in PAIRS)) for p in PERMS)
def search(maxsize,depth):
    templates=compile_templates(maxsize)
    print('templates',maxsize,len(templates),Counter(k[0] for k in templates),flush=True)
    states={(-1,0,0,0):''}
    for d in range(1,depth+1):
        nxt={}; tries=0; passed=0
        for s,word in states.items():
            for k in templates:
                if k[1]>=0 and k[1]==s[0]: continue
                tries+=1
                t=advance(s,k)
                if t is None:continue
                passed+=1
                t=canon(t)
                nxt.setdefault(t,word+k[0])
        print(d,tries,passed,len(nxt),Counter(w[-1] for w in nxt.values()),'example',next(iter(nxt.values()),'-'),flush=True)
        states=nxt
        if not states:break
    return states
if __name__=='__main__':
    cap=int(sys.argv[3]) if len(sys.argv)>3 else 32
    CAP=cap;LIMIT=(1<<(CAP+1))-1;POWERS=sum(1<<k for k in (4,8,16,32,64,128) if k<=CAP)
    search(int(sys.argv[1]),int(sys.argv[2]))
