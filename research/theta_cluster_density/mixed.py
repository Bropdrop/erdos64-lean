"""Finite base of the all-scale mixed lifting induction, and sharp controls."""
from itertools import combinations_with_replacement
from verify import COST, EDGES, paths, typ, dyadic

L = dict(COST, E=(2,5), F=(3,4))
NON = 'ABCDF'

def sumset(types):
    S={0}
    for t in types: S={x+y for x in S for y in L[t]}
    return S

def finite_base():
    assert 12 in sumset('EEE')
    for t in NON: assert 8 in sumset(t+t)
    pure=mixed=0
    for q in (3,4,5):
        for z in combinations_with_replacement(NON,q):
            assert 4*q in sumset(z),z
            pure+=1
    for e in (1,2,3):
        for q in (2,3,4,5):
            for z in combinations_with_replacement(NON,q):
                assert 4*(q+e) in sumset(z+('E',)*e),(z,e)
                mixed+=1
    # Every two-link cycle is good except B+D and E+D.
    bad=[]
    for p,q in combinations_with_replacement(L,2):
        if not any(map(dyadic,sumset(p+q))):bad.append(frozenset((p,q)))
    assert set(bad)=={frozenset('BD'),frozenset('ED')}
    return pure,mixed

def pair_checks():
    # Check the actual port spectra of a pentagon and alternative link
    # choices on a theta. A D-pair is the only doubled theta--pentagon
    # connection in a dyadic-free assembly.
    adj=[[(u-1)%5,(u+1)%5] for u in range(5)]
    for p in range(5):
        for q in range(p+1,5):
            t='E' if (p-q)%5 in (1,4) else 'F'
            assert {len(r) for r in paths(adj,p,q)}==set(L[t])
    checked=0
    for p,q in [(3,6),(4,5)]:
        for r in set(range(2,7))-{p,q}:
            assert {typ(p,r),typ(q,r)} in ({'A'},{'B','C'})
            checked+=1
    return checked

def ring_control(m,t):
    # One theta, m-1 pentagons. Adjacent ports 0,1 on every pentagon.
    blocks=[EDGES]+[[(i,(i+1)%5) for i in range(5)]]*(m-1)
    entry,exit=(3,5) if t=='C' else (3,6)
    sizes=[7]+[5]*(m-1)
    off=[sum(sizes[:i]) for i in range(m)]
    adj=[[] for _ in range(sum(sizes))]
    def add(u,v):adj[u].append(v);adj[v].append(u)
    for i,edges in enumerate(blocks):
        for u,v in edges:add(off[i]+u,off[i]+v)
    for i in range(m):
        j=(i+1)%m
        add(off[i]+(exit if i==0 else 1),off[j]+(entry if j==0 else 0))
    # Enumerate original-graph simple cycles independently of the sumset.
    S=set()
    def walk(s,u,seen,length):
        for v in adj[u]:
            if v==s and length>=3:S.add(length)
            elif v>s and v not in seen:walk(s,v,seen|{v},length+1)
    for s in range(len(adj)):walk(s,s,{s},1)
    assert S=={5,6}|sumset(t+'E'*(m-1))
    assert not any(map(dyadic,S))
    return len(adj),sorted(S)

if __name__=='__main__':
    print('Finite induction bases (pure, mixed):',finite_base())
    print('D-pair alternative port cases:',pair_checks())
    for m,t in [(4,'C'),(8,'D')]:print('Sharp mixed control:',m,t,ring_control(m,t))
