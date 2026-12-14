#!/usr/bin/env python3
"""Independent finite certificate for the degree-three chordless C7 factor-ring obstruction.
Only finite local simple graphs and *actual simple cycles* are considered.
No use of Codex, external solvers, Lean, internet or project-private code.
"""
from itertools import combinations, permutations, product
from collections import Counter
import json

TARGETS = (4, 8, 16)

def d(a,b,n):
    k=abs(a-b)
    return min(k,n-k)

def admissible(C,L,contacts):
    """Every labelled attachment matching that avoids C4/C8 inside two rings."""
    out=[]
    for ends in permutations(range(L),len(contacts)):
        if all(not any(2+u+v in TARGETS for u in (d(contacts[i],contacts[j],C), C-d(contacts[i],contacts[j],C))
                                  for v in (d(ends[i],ends[j],L), L-d(ends[i],ends[j],L)))
               for i,j in combinations(range(len(contacts)),2)):
            out.append(ends)
    return out

def reps_with_orbit_check(C,L,contacts):
    good=set(admissible(C,L,contacts))
    reps=[]
    while good:
        root=min(good)
        orbit={tuple((sgn*x+shift)%L for x in root) for sgn in (1,-1) for shift in range(L)}
        assert orbit <= good, (C,L,contacts,root,len(orbit-good))
        good -= orbit
        reps.append(tuple(zip(contacts,root)))
    assert len(reps)<=1, (C,L,contacts,reps)
    return reps

def build(types,bundles):
    n=7+sum(types)
    offs=[7]
    for m in types[:-1]:offs.append(offs[-1]+m)
    graph=[set() for _ in range(n)]
    def edge(x,y):
        assert x!=y
        graph[x].add(y);graph[y].add(x)
    for j in range(7):edge(j,(j+1)%7)
    for off,m,b in zip(offs,types,bundles):
        for j in range(m):edge(off+j,off+(j+1)%m)
        for a,x in b:edge(a,off+x)
    return graph,offs

def find_dyadic(graph):
    """Exact DFS over all simple cycles of lengths 4, 8 or 16."""
    n=len(graph)
    for root in range(n):
        def rec(route,mask,target):
            v=route[-1]
            if len(route)==target:
                return tuple(route) if root in graph[v] and route[1]<v else None
            for w in sorted(graph[v]):
                if w>root and not (mask>>w & 1):
                    ans=rec(route+[w],mask | (1<<w),target)
                    if ans:return ans
            return None
        for target in TARGETS:
            for j in sorted(graph[root]):
                if j>root:
                    ans=rec([root,j],(1<<root)|(1<<j),target)
                    if ans:return ans
    return None

def configurations():
    universe=set(range(7))
    for A in combinations(range(7),3):
        remain=universe-set(A)
        for B in combinations(sorted(remain),2):
            C=tuple(sorted(remain-set(B)))
            yield A,B,C

def run():
    counts={}; survivors=[]; tested=0
    for types in product((5,7),repeat=3):
        checked=0;found=Counter();alive=[]
        for central in configurations():
            choices=[reps_with_orbit_check(7,typ,sites)
                     for typ,sites in zip(types,central)]
            for bundles in product(*choices):
                graph,offs=build(types,bundles)
                witness=find_dyadic(graph)
                checked+=1
                if witness:
                    assert len(witness) == len(set(witness))
                    assert all(witness[(i+1)%len(witness)] in graph[witness[i]]
                               for i in range(len(witness)))
                    found[len(witness)] +=1
                else:alive.append((central,bundles,graph,offs))
        counts[str(types)]={"checked":checked,"C4_C8_C16_forced":sum(found.values()),
                            "survivors":len(alive)}
        survivors.extend((types,*z) for z in alive)
        tested+=checked
    assert tested==1008, (tested,counts)
    assert len(survivors)==14, (len(survivors),counts)
    assert all(ty in ((5,5,7),(5,7,5)) for ty,*_ in survivors)
    # All exceptional central distributions are one orbit of the following.
    base=((0,2,4),(1,3),(5,6))
    orbit=set()
    for sign in (1,-1):
        for shift in range(7):
            orbit.add(tuple(tuple(sorted((sign*x+shift)%7 for x in sites))
                            for sites in base))
    assert len(orbit)==7
    for types,sites,links,graph,offs in survivors:
        ordered=sites if types==(5,5,7) else (sites[0],sites[2],sites[1])
        assert ordered in orbit, (types,sites)
    closures=Counter();ref=None
    for types,sites,bundles,graph,offs in survivors:
        unused=[]
        for off,L,bundle in zip(offs,types,bundles):
            filled={x for _,x in bundle}
            unused.append([off+i for i in range(L) if i not in filled])
        for i,j in combinations(range(3),2):
            for u,v in product(unused[i],unused[j]):
                assert v not in graph[u]
                new=[set(row) for row in graph]
                new[u].add(v);new[v].add(u)
                cycle=find_dyadic(new)
                assert cycle is not None, (types,sites,bundles,i,j,u,v)
                closures[len(cycle)]+=1
        if ref is None:
            ref={"types":types,"central_contacts":sites,"links":bundles,
                 "ring_offsets":offs,"total_sites":len(graph)}
    assert sum(closures.values())==434,closures
    report={"local_stars_checked":tested,"counts":counts,"dyadic_free_3_2_2_stars":len(survivors),
            "exceptional_center_dihedral_orbits":1,"exceptional_central_patterns":len(orbit),
            "single_leaf_to_leaf_link_tests":sum(closures.values()),
            "single_leaf_to_leaf_dyadic_lengths":dict(closures),
            "canonical_negative_control":ref,
            "scope":"Chordless central C7, exactly three distinct factor neighbors, C5/C7 leaf rings. Local graph only; not a counterexample to Erdos #64."}
    print(json.dumps(report,indent=2))
    return report

if __name__=="__main__":run()