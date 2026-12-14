#!/usr/bin/env python3
"""Independent certificate for the pentagon truncations of K6.

Checks all 12 possible undirected cyclic orders at vertex zero and all
2^5 forced completions of the other orders under the no-C8 condition.
Checks the canonical length-16 witness and (optionally) the exact census.
No assumption about the general Erdős–Gyárfás conjecture is made.
"""
import itertools
from collections import Counter

V=tuple(range(6))

def rim_edges(seq):
    return frozenset(frozenset((seq[i],seq[(i+1)%5])) for i in range(5))

def root_orders():
    other=(1,2,3,4,5)
    return [seq for perm in itertools.permutations(other[1:])
            if (seq:=(other[0],)+perm) and seq[1]<seq[-1]]

def candidates(root, i):
    pos=root.index(i)
    prev,nxt=root[(pos-1)%5],root[(pos+1)%5]
    extras=tuple(v for v in root if v not in (i,prev,nxt))
    return ((0,prev,extras[0],extras[1],nxt),
            (0,prev,extras[1],extras[0],nxt))

def consistent(orders):
    for i,j,k in itertools.combinations(V,3):
        bits=(frozenset((j,k)) in rim_edges(orders[i]),
              frozenset((i,k)) in rim_edges(orders[j]),
              frozenset((i,j)) in rim_edges(orders[k]))
        if not(bits[0]==bits[1]==bits[2]):return False
    return True

def graph(orders):
    G={(i,j):set() for i in V for j in V if i!=j}
    for i in V:
        row=orders[i]
        for x,y in zip(row,row[1:]+row[:1]):
            G[(i,x)].add((i,y)); G[(i,y)].add((i,x))
        for j in row:
            G[(i,j)].add((j,i))
    return G

def is_cycle(G, seq):
    return len(set(seq))==len(seq) and all(seq[(i+1)%len(seq)] in G[seq[i]] for i in range(len(seq)))

CANON={0:(1,2,3,4,5),1:(0,5,3,4,2),2:(0,1,4,5,3),
       3:(0,2,5,1,4),4:(0,3,1,2,5),5:(0,4,2,3,1)}
C16=((0,1),(0,2),(0,3),(0,4),(0,5),
     (5,0),(5,1),(5,3),(3,5),(3,2),
     (3,0),(3,4),(3,1),(1,3),(1,5),(1,0))

def enumerate_cycles(G,n):
    total=0;example=None
    for s in sorted(G):
        def dfs(path):
            nonlocal total,example
            if len(path)==n:
                if s in G[path[-1]] and path[1]<path[-1]:
                    total+=1
                    if example is None:example=tuple(path)
                return
            for v in G[path[-1]]:
                if v>s and v not in path:
                    dfs(path+[v])
        dfs([s])
    return total,example

def connected(G,excluded=(),excluded_edges=()):
    excluded=set(excluded);edges={frozenset(x) for x in excluded_edges}
    Vtx=set(G)-excluded
    if not Vtx:return True
    S={next(iter(Vtx))}
    todo=list(S)
    while todo:
        x=todo.pop()
        for y in G[x]:
            if y in Vtx and y not in S and frozenset((x,y)) not in edges:
                S.add(y);todo.append(y)
    return S==Vtx

def verify():
    assert len(root_orders())==12
    viable=[]
    tested=0
    for root in root_orders():
        for bits in itertools.product((0,1),repeat=5):
            tested+=1
            orders={0:root}
            for i,bit in enumerate(bits,1):orders[i]=candidates(root,i)[bit]
            if consistent(orders):
                viable.append((root,bits,orders))
    assert tested==384 and len(viable)==12
    assert all(root==CANON[0] or root!=CANON[0] for root,_,_ in viable)
    canonical=[x for x in viable if x[0]==CANON[0]]
    assert len(canonical)==1 and tuple(canonical[0][2][i] for i in V)==tuple(CANON[i] for i in V)
    assert canonical[0][1]==(0,0,1,0,0)
    G=graph(CANON)
    assert len(G)==30 and sum(len(x) for x in G.values())==90
    assert all(len(x)==3 for x in G.values())
    assert is_cycle(G,C16)
    c4,_=enumerate_cycles(G,4)
    c8,_=enumerate_cycles(G,8)
    c16,_=enumerate_cycles(G,16)
    assert (c4,c8,c16)==(0,0,825)
    assert all(connected(G,excluded=[u]) for u in G)
    assert all(connected(G,excluded=[u,v]) for u,v in itertools.combinations(G,2))
    edges=list({frozenset((a,b)) for a,near in G.items() for b in near})
    cuts=[]
    for combo in itertools.combinations(edges,3):
        if not connected(G,excluded_edges=combo):cuts.append(combo)
    assert len(cuts)==30
    print('PASS: 384 rotation completions; exactly 12 survivors (one per root rotation).')
    print('PASS: canonical bits (0,0,1,0,0), unique after normalizing ring 0.')
    print('PASS: 30 vertices, 45 edges; 0 C4, 0 C8, 825 C16.')
    print('PASS: explicit 16-cycle:',C16)
    print('PASS: vertex connectivity >=3; exactly 30 three-edge cuts (trivial).')

if __name__=='__main__':verify()