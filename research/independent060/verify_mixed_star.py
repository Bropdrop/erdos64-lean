#!/usr/bin/env python3
"""Complete small-orbit certificate: any C7 with two 3-link neighbours
of type C5/C7 already contains a C8 or C16. All links are a matching.
Independent of the general Erdős–Gyárfás conjecture.
"""
from itertools import combinations, permutations, product
from collections import defaultdict,Counter
import json


def dist(x,y,n):
    d=abs(x-y)
    return min(d,n-d)

def pair_is_dyadic(n,m,a,b,c,d):
    x=dist(a,c,n);y=dist(b,d,m)
    return any(2+v+w in (4,8) for v in (x,n-x) for w in (y,m-y))

def allowable(m):
    # Central ring has size 7. Leaf has size m (5 or 7).
    out=defaultdict(set)
    for A in combinations(range(7),3):
        for B0 in combinations(range(m),3):
            for B in permutations(B0):
                e=tuple(zip(A,B))
                if all(not pair_is_dyadic(7,m,*e[i],*e[j])
                       for i,j in combinations(range(3),2)):
                    out[frozenset(A)].add(e)
    return {A:sorted(E) for A,E in out.items()}

def dihedral(n): return [(sign,t) for sign in (1,-1) for t in range(n)]
def turn(x, n, sign, t):return (sign*x+t)%n

def image_bundle(bundle,n,gC,gL):
    return tuple(sorted((turn(x,7,*gC),turn(y,n,*gL)) for x,y in bundle))

def build(M,N,a,b):
    # C7 center vertices [0,7), first leaf [7,7+M), second leaf [7+M,7+M+N).
    off=(0,7,7+M);lens=(7,M,N)
    graph={i:set() for i in range(7+M+N)}
    def edge(i,j):graph[i].add(j);graph[j].add(i)
    for o,n in zip(off,lens):
        for i in range(n):edge(o+i,o+(i+1)%n)
    for x,y in a:edge(x,7+y)
    for x,y in b:edge(x,7+M+y)
    return graph

def find_dyadic(graph):
    # Smallest allowed length in {4,8,16}; use canonical least vertex/root orientation.
    def search(root, path, mask, target):
        end=path[-1]
        if len(path)==target:
            return tuple(path) if root in graph[end] and path[1]<end else None
        for v in sorted(graph[end]):
            if v>root and not (mask>>v&1):
                got=search(root,path+[v],mask|(1<<v),target)
                if got is not None:return got
        return None
    for target in (4,8,16):
        for root in graph:
            for v in sorted(graph[root]):
                if v>root:
                    got=search(root,[root,v],(1<<root)|(1<<v),target)
                    if got is not None:return got
    return None

def check_cycle(graph,cycle):
    assert len(cycle) in (4,8,16) and len(set(cycle))==len(cycle)
    assert all(cycle[(i+1)%len(cycle)] in graph[cycle[i]] for i in range(len(cycle)))

def apply_orbit(cycle, gC,gA,gB, M,N):
    def tr(v):
        if v<7:return turn(v,7,*gC)
        if v<7+M:return 7+turn(v-7,M,*gA)
        return 7+M+turn(v-7-M,N,*gB)
    return tuple(map(tr,cycle))

def run():
    allow={m:allowable(m) for m in (5,7)}
    assert len(allow[5])==28 and sum(map(len,allow[5].values()))==280
    assert len(allow[7])==14 and sum(map(len,allow[7].values()))==196
    # For a fixed central 3-set, all admissible leaf matches are dihedral images.
    for m,table in allow.items():
        for A,images in table.items():
            seed=images[0]
            expected={image_bundle(seed,m,(1,0),g) for g in dihedral(m)}
            assert expected==set(images)

    orbit_table=[]
    raw_count=0
    for M,N in ((5,5),(5,7),(7,7)):
        tableA,tableB=allow[M],allow[N]
        ordered_pairs=[(A,B) for A in tableA for B in tableB if A.isdisjoint(B)]
        expected_pairs={(5,5):98,(5,7):42,(7,7):14}[(M,N)]
        assert len(ordered_pairs)==expected_pairs
        raw_count+=sum(len(tableA[A])*len(tableB[B]) for A,B in ordered_pairs)
        # A full central dihedral orbit is one witness class.
        groups={}
        for A,B in ordered_pairs:
            key=min((tuple(sorted(turn(x,7,*g) for x in A)),
                     tuple(sorted(turn(x,7,*g) for x in B))) for g in dihedral(7))
            groups.setdefault(key,[]).append((A,B))
        assert len(groups)=={(5,5):7,(5,7):3,(7,7):1}[(M,N)]
        for key,members in groups.items():
            As,Bs=map(frozenset,key)
            a,b=tableA[As][0],tableB[Bs][0]
            graph=build(M,N,a,b)
            w=find_dyadic(graph)
            assert w is not None,(M,N,key)
            check_cycle(graph,w)
            orbit_table.append({'leaf_lengths':[M,N],
                  'central_contact_sets':[list(key[0]),list(key[1])],
                  'first_bundle':list(map(list,a)),
                  'second_bundle':list(map(list,b)),
                  'cycle_length':len(w),'cycle':list(w)})
            # All ordered labelled configs in the orbit have explicit relabelled witnesses.
            for A,B in members:
                gC=next(g for g in dihedral(7)
                         if {turn(x,7,*g) for x in As}==A and
                            {turn(x,7,*g) for x in Bs}==B)
                transA={image_bundle(a,M,gC,g) for g in dihedral(M)}
                transB={image_bundle(b,N,gC,g) for g in dihedral(N)}
                assert transA==set(tableA[A]) and transB==set(tableB[B])
                for gA,gB in product(dihedral(M),dihedral(N)):
                    aa=image_bundle(a,M,gC,gA);bb=image_bundle(b,N,gC,gB)
                    gg=build(M,N,aa,bb)
                    ww=apply_orbit(w,gC,gA,gB,M,N)
                    check_cycle(gg,ww)
    assert len(orbit_table)==11 and raw_count==98*100+42*140+14*196==18424
    report={'canonical_star_orbits':len(orbit_table),
        'all_admissible_labelled_stars':raw_count,
        'by_leaf_types':{'C5+C5':98*100,'C5+C7':42*140,'C7+C7':14*196},
        'orbit_witnesses':orbit_table}
    print(json.dumps(report,indent=2))

if __name__=='__main__':run()