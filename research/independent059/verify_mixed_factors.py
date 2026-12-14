#!/usr/bin/env python3
"""Verify the exact direct-lift length criterion for C3/C5 rings.

Finite cross-checks only: the general proof is in ATTACK_MAP.md.
"""
from itertools import product
import random
import json

def spectrum(r,t,a,b):
    assert r==t+a+b and r>=4
    return {2*r+b+3*x+y for x in range(a+1) for y in range(t+b+1)}

def graph_spectrum(types):
    r=len(types)
    sizes=[3 if t=='T' else 5 for t in types]
    right=[2 if t=='B' else 1 for t in types]
    edges=set()
    def edge(u,v):edges.add(frozenset((u,v)))
    for i,m in enumerate(sizes):
        for j in range(m):edge((i,j),(i,(j+1)%m))
        edge((i,right[i]),((i+1)%r,0))
    result=set()
    for choices in product((0,1),repeat=r):
        visit=[]
        for i,bit in enumerate(choices):
            m=sizes[i];z=right[i]
            inds=list(range(z+1)) if bit==0 else [0]+[(-j)%m for j in range(1,m-z+1)]
            visit.extend((i,j) for j in inds)
        assert len(set(visit))==len(visit)
        assert all(frozenset((visit[j],visit[(j+1)%len(visit)])) in edges
                   for j in range(len(visit)))
        result.add(len(visit))
    return result

def all_cycle_lengths(types):
    r=len(types);sizes=[3 if x=='T' else 5 for x in types]
    right=[2 if x=='B' else 1 for x in types]
    adj={(i,j):set() for i in range(r) for j in range(sizes[i])}
    def edge(u,v):adj[u].add(v);adj[v].add(u)
    for i,m in enumerate(sizes):
        for j in range(m):edge((i,j),(i,(j+1)%m))
        edge((i,right[i]),((i+1)%r,0))
    seen=[]
    for root in sorted(adj):
        def dfs(route):
            cur=route[-1]
            if len(route)>=3 and root in adj[cur] and route[1]<cur:
                seen.append(len(route))
            for nxt in adj[cur]:
                if nxt>root and nxt not in route:dfs(route+[nxt])
        dfs([root])
    return sorted(set(seen))

def run():
    checked=0
    for r in (4,8,16,32,64):
        for t in range(r+1):
            for a in range(r-t+1):
                b=r-t-a
                hit=any(p in spectrum(r,t,a,b) for p in (2*r,4*r))
                assert hit == (b==0 or a>=t),(r,t,a,b)
                checked+=1
    graphs=0
    for types in product('TAB',repeat=4):
        assert graph_spectrum(types)==spectrum(4,types.count('T'),types.count('A'),types.count('B'))
        graphs+=1
    rng=random.Random(59059)
    for _ in range(128):
        types=tuple(rng.choice('TAB') for i in range(8))
        assert graph_spectrum(types)==spectrum(8,types.count('T'),types.count('A'),types.count('B'))
        graphs+=1
    bad=all_cycle_lengths(('T','B','T','B'))
    assert bad == [3,5,10,11,12,13,14]
    print(json.dumps({"checked_count_triples":checked,
        "explicit_simple_cycle_graphs_checked":graphs,
        "blocked_mixed_ring_fragment_all_cycle_lengths":bad,
        "status":"cross-check of independent general written argument"},indent=2))

if __name__=='__main__':run()
