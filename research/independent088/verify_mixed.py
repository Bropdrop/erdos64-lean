"""Exact small-block chain certificate; Python 3 standard library only."""
from collections import Counter
from itertools import permutations

MAX_BLOCKS = 9
counts = [Counter() for _ in range(MAX_BLOCKS+1)]
survivors = [Counter() for _ in counts]
# Stubs are (vertex, already_skipped); negative vertices are external labels.

def cycle_hit(g, fresh):
    # A cycle newly created in this extension meets a fresh vertex.
    # Remove that vertex and find a simple path between two of its neighbors.
    def path(v, target, remaining, used):
        if not remaining:
            return v == target
        if v == target:
            return False
        return any(path(w,target,remaining-1,used|{w})
                   for w in g[v] if w not in used)
    for k in (4,8,16,32):
        if k > len(g):
            break
        for s in fresh:
            nbrs = sorted(g[s])
            for i,a in enumerate(nbrs):
                for b in nbrs[i+1:]:
                    if path(a,b,k-2,{s,a}):
                        return k
    return 0

def add(g,n,edges):
    h=[set(a) for a in g]+[set() for _ in range(n)]
    for a,b in edges:
        if a<0 or b<0:
            continue
        assert a!=b and b not in h[a]
        h[a].add(b); h[b].add(a)
    assert all(len(a)<=3 for a in h)
    return h

def visit(g, frontier, word):
    n=len(g); d=len(word)+1
    def emit(size, edges, f, c):
        h=add(g,size,edges)
        # Each cut stub represents one missing edge in this prefix.
        assert len({v for v,_ in f})==3
        for v,_ in f:
            if v>=0:
                assert len(h[v])<=2
        counts[d]['tested']+=1
        hit=cycle_hit(h,range(n,n+size))
        if hit:
            counts[d][hit]+=1
            return
        counts[d]['survived']+=1
        survivors[d][word+c]+=1
        if d<MAX_BLOCKS:
            visit(h,f,word+c)
    # Two vertices, one bypass, one left/right edge at each endpoint.
    for b,(v,old) in enumerate(frontier):
        if old: continue
        incoming=[x for i,(x,_) in enumerate(frontier) if i!=b]
        emit(2,[(n,n+1),*zip(incoming,(n,n+1))],
             [(v,True),(n,False),(n+1,False)],'2')
        if not word: break
    # Star and path. Reflection places the left middle port at index 1.
    for c,internal,ins,outs in (
        ('S',[(0,3),(1,3),(2,3)],(0,1,2),(0,1,2)),
        ('P',[(0,1),(1,2),(2,3)],(0,1,3),(0,2,3))):
        for p in permutations(ins):
            emit(4,[(n+a,n+b) for a,b in internal]+[(v,n+j) for (v,_),j in zip(frontier,p)],
                 [(n+j,False) for j in outs],c)
            if not word or c=='S': break

if __name__=='__main__':
    visit([], [(-1,False),(-2,False),(-3,False)], '')
    expected=[(3,3,0,0,0,0),(29,23,5,1,0,0),(223,51,53,119,0,0),
              (483,79,117,285,2,0),(747,97,194,411,45,0),(909,64,230,489,126,0),
              (591,19,143,320,109,0),(173,2,40,95,36,0),(18,0,4,10,4,0)]
    for d in range(1,MAX_BLOCKS+1):
        row=tuple(counts[d][k] for k in ('tested','survived',4,8,16,32))
        print(d,*row,sorted(survivors[d].items()))
        assert row==expected[d-1]
        assert row[0]==sum(row[1:])
    assert not survivors[9]
