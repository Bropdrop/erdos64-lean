"""Cross-check exact transfer against explicit unweighted graphs.
Run: python3 -I check_expanded.py (imports sibling via explicit path).
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import verify_transfer as t

t.CAP=16;t.LIMIT=(1<<17)-1;t.POWERS=(1<<4)|(1<<8)|(1<<16)

def paths(g,a,b,cap):
    if a<0 or b<0:return 0
    out=0
    def dfs(v,seen,d):
        nonlocal out
        if v==b:
            out|=1<<d;return
        if d==cap:return
        for w in g[v]:
            if not seen>>w&1:dfs(w,seen|(1<<w),d+1)
    dfs(a,1<<a,0)
    return out

def has_cycle(g,fresh):
    # Direct closed-cycle DFS; any new forbidden cycle meets a new vertex.
    for start in fresh:
        def dfs(v,seen,d):
            for w in g[v]:
                if w==start:
                    if d+1 in (4,8,16):return True
                elif d<15 and not (seen>>w)&1:
                    if dfs(w,seen|(1<<w),d+1):return True
            return False
        if dfs(start,1<<start,0):return True
    return False

def expand(g,f,n,e):
    off=len(g);h=[list(x) for x in g]+[[] for _ in range(n-6)]
    new=[None]*3
    for a,b,w in e:
        if a>=6 and b>=6:
            u,v=off+a-6,off+b-6
        elif a<3 and b>=6:
            u,v=f[a],off+b-6
        elif a<3 and 3<=b<6:
            new[b-3]=f[a];continue
        elif a>=6 and 3<=b<6:
            new[b-3]=off+a-6;continue
        else:raise AssertionError((a,b,w))
        if u<0:continue
        assert v not in h[u] and u!=v
        h[u].append(v);h[v].append(u)
    assert all(x is not None for x in new) and len(set(new))==3
    assert max(map(len,h))<=3
    return h,new

def canon_perm(s):
    flag,*a=s
    def key(p):
        return (p.index(flag) if flag>=0 else -1,*(a[t.PAIR_INDEX[tuple(sorted((p[i],p[j])))]] for i,j in t.PAIRS))
    return min(t.PERMS,key=key)

def run():
    templates=t.compile_templates(6)
    states={(-1,0,0,0):([],[-1,-2,-3])};total=0
    for d in range(1,10):
        nxt={};tested=0;accepted=0
        for state,(g,f) in states.items():
            for k,(n,e) in templates.items():
                if k[1]>=0 and k[1]==state[0]:continue
                tested+=1
                s=t.advance(state,k)
                h,new=expand(g,f,n,e)
                forbidden=has_cycle(h,range(len(g),len(h)))
                assert forbidden==(s is None),(d,state,k,s,forbidden)
                if forbidden:continue
                accepted+=1
                actual=tuple(paths(h,new[a],new[b],14)<<2 for a,b in t.PAIRS)
                assert actual==s[1:],(d,s,actual)
                p=canon_perm(s);cs=t.canon(s)
                nxt.setdefault(cs,(h,[new[i] for i in p]))
        total+=tested
        print(d,tested,accepted,len(nxt),flush=True)
        states=nxt
    assert not states
    print('Total explicit transitions checked:',total)
if __name__=='__main__':run()
