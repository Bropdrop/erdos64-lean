#!/usr/bin/env python3
"""Complete finite certificate for C5/C7 link multiplicity and triple heptagon-star C16.
All links are a matching of distinct ring contacts. Uses only Python's stdlib.
The written proof in PACKET060.md supplies the structural argument.
"""
from itertools import combinations, permutations, product
from collections import Counter
import json


def dist(x, y, n):
    z=abs(x-y)
    return min(z,n-z)


def bad_pair(n, m, a, b, c, d):
    x,y=dist(a,c,n),dist(b,d,m)
    return any(2+v+w in (4,8) for v in (x,n-x) for w in (y,m-y))


def no_dyadic_bundles(n,m,k):
    good=set()
    for aa in combinations(range(n),k):
        for bb in combinations(range(m),k):
            for perm in permutations(bb):
                pairs=tuple(sorted(zip(aa,perm)))
                if all(not bad_pair(n,m,*pairs[i],*pairs[j]) for i,j in combinations(range(k),2)):
                    good.add(pairs)
    return good


def d7(x,sign,shift):return (shift+sign*x)%7


def dihedral():return [(s,t) for s in (1,-1) for t in range(7)]


def canonical_graph():
    adj={i:set() for i in range(21)}
    def edge(i,j):adj[i].add(j);adj[j].add(i)
    for rr in range(3):
        for i in range(7):edge(7*rr+i,7*rr+(i+1)%7)
    a=[(0,0),(1,3),(3,1)]
    b=[(2,1),(4,3),(5,0)]
    for i,j in a:edge(i,7+j)
    for i,j in b:edge(i,14+j)
    return adj,a,b


def witness_ok(adj,walk):
    assert len(walk)==16 and len(set(walk))==16
    assert all(walk[(i+1)%16] in adj[walk[i]] for i in range(16))


def all_cycle_lengths(adj,lengths):
    lengths=set(lengths)
    counts=Counter()
    for root in adj:
        def dfs(path,seen):
            u=path[-1]
            if len(path) in lengths and root in adj[u] and path[1]<u:
                counts[len(path)]+=1
            if len(path)>=max(lengths):return
            for v in adj[u]:
                if v>root and v not in seen:
                    dfs(path+[v],seen|{v})
        for nxt in adj[root]:
            if nxt>root:dfs([root,nxt],{root,nxt})
    return counts


def run():
    bundle_counts={}
    for n,m in ((5,5),(5,7),(7,7)):
        for k in range(2,min(n,m)+1):
            good=no_dyadic_bundles(n,m,k)
            bundle_counts[f'{n}-{m}-{k}']=len(good)
            if not good:break
    expected={'5-5-2':0,'5-7-2':210,'5-7-3':280,
              '5-7-4':70,'5-7-5':0,'7-7-2':294,
              '7-7-3':196,'7-7-4':0}
    assert bundle_counts==expected,(bundle_counts,expected)

    # All permissible three-link C7-C7 matchings are exactly one D7xD7 orbit.
    all3=no_dyadic_bundles(7,7,3)
    seed=((0,0),(1,3),(3,1))
    orbit={tuple(sorted((d7(x,*A),d7(y,*B)) for x,y in seed))
           for A,B in product(dihedral(),repeat=2)}
    assert orbit==all3 and len(orbit)==196

    # Every first triple has a unique disjoint compatible second triple.
    triple_sets={frozenset(x for x,y in matching) for matching in all3}
    pairs={(tuple(sorted(A)),tuple(sorted(B))) for A in triple_sets
           for B in triple_sets if A.isdisjoint(B)}
    assert len(triple_sets)==14 and len(pairs)==14
    baseA=frozenset((0,1,3));baseB=frozenset((2,4,5))
    orbit_pairs={(tuple(sorted(d7(x,*C) for x in baseA)),
                  tuple(sorted(d7(x,*C) for x in baseB))) for C in dihedral()}
    assert pairs==orbit_pairs and len(orbit_pairs)==14

    # A 16-cycle through the canonical 3-heptagon star.
    adj,a,b=canonical_graph()
    witness=(0,1,10,9,8,3,2,15,16,17,18,19,20,14,5,6)
    witness_ok(adj,witness)
    lengths=all_cycle_lengths(adj,{4,8,16})
    assert lengths[4]==0 and lengths[8]==0 and lengths[16]>0

    # 14^3=2744 labeled configurations exhaust the locally admissible
    # three-link stars. For each, the explicit dihedral image is a C16.
    for A,B,C in product(dihedral(),repeat=3):
        def mapper(x):
            rr,i=divmod(x,7)
            sign,shift=(A,B,C)[rr]
            return 7*rr+d7(i,sign,shift)
        new={mapper(u):{mapper(v) for v in neighbors}
             for u,neighbors in adj.items()}
        witness_ok(new,tuple(map(mapper,witness)))
    # Verify the actual orbit of ordered triple-bundle patterns is complete.
    seen_configs=set()
    for A,B,C in product(dihedral(),repeat=3):
        c1=tuple(sorted((d7(x,*A),d7(y,*B)) for x,y in a))
        c2=tuple(sorted((d7(x,*A),d7(y,*C)) for x,y in b))
        seen_configs.add((c1,c2))
    assert len(seen_configs)==2744
    assert all(c1 in all3 and c2 in all3 and
               not (set(x for x,y in c1)&set(x for x,y in c2))
               for c1,c2 in seen_configs)

    report={'bundle_matching_counts':bundle_counts,'three_link_c7_orbit':196,
            'disjoint_ordered_triples':14,
            'three_ring_stars_verified':len(seen_configs),
            'canonical_C16_witness':list(witness),
            'canonical_length_counts':{str(k):lengths[k] for k in (4,8,16)}}
    print(json.dumps(report,indent=2))

if __name__=='__main__':run()