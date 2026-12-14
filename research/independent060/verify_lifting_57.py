#!/usr/bin/env python3
"""Independent finite check of the C5/C7 unit-switch theorem on quotient C4 and C8.
The general mathematical proof uses the coin-coverage lemma in PACKET060.md.
"""
from itertools import product
from collections import Counter
import json, random

TYPES={'P1':(5,1),'P2':(5,2),'H1':(7,1),'H2':(7,2),'H3':(7,3)}

def direct_spectrum(types):
    S={0};r=len(types)
    for typ in types:
        L,d=TYPES[typ]
        S={x+v for x in S for v in (d,L-d)}
    return {r+x for x in S}

def summary(types):
    adj=[TYPES[t][0]-2*TYPES[t][1] for t in types]
    unit=adj.count(1); triple=adj.count(3); quint=adj.count(5)
    return unit,triple,quint

def explicit_graph(types):
    r=len(types)
    sizes=[TYPES[t][0] for t in types]
    ds=[TYPES[t][1] for t in types]
    vertices=[(i,j) for i,n in enumerate(sizes) for j in range(n)]
    edges=set()
    def edge(u,v): edges.add(frozenset((u,v)))
    for i,L in enumerate(sizes):
        for j in range(L):edge((i,j),(i,(j+1)%L))
        edge((i,ds[i]),((i+1)%r,0))
    actual=set()
    for choices in product((0,1),repeat=r):
        seq=[]
        for i,(L,d) in enumerate(zip(sizes,ds)):
            if choices[i]==0:
                seq.extend((i,j) for j in range(d+1))
            else:
                seq.extend([(i,0)]+[(i,-j%L) for j in range(1,L-d+1)])
        assert len(seq)==len(set(seq))
        assert all(frozenset((seq[j],seq[(j+1)%len(seq)])) in edges
                   for j in range(len(seq)))
        actual.add(len(seq))
    assert actual==direct_spectrum(types)


def run():
    total=0;suff=0;dyadic=0;fail=0;by_r={}
    for r in (4,8):
        stats=Counter()
        for types in product(TYPES,repeat=r):
            total+=1
            unit,triple,quint=summary(types)
            good=unit>=4 or (unit>=2 and triple>=1)
            attainable=direct_spectrum(types)
            hit=4*r in attainable or 2*r in attainable
            assert (not good) or hit,(r,types)
            stats['total']+=1
            stats['guaranteed' if good else 'nonguaranteed']+=1
            stats['dyadic' if hit else 'non_dyadic']+=1
            suff+=good;dyadic+=hit;fail+=not hit
        by_r[str(r)]=dict(stats)
    rng=random.Random(60060)
    for types in product(TYPES,repeat=4):explicit_graph(types)
    for _ in range(128):explicit_graph(tuple(rng.choice(tuple(TYPES)) for _ in range(8)))
    assert total==391250 and suff==348784
    report={'patterns_checked':total,'sufficient_patterns':suff,
            'patterns_direct_dyadic':dyadic,'patterns_direct_nondyadic':fail,
            'explicit_graphs':625+128,'by_r':by_r,
            'negative_example':{'ring_types':['P1','P1','P1','H2'],
                                'spectrum':sorted(direct_spectrum(['P1','P1','P1','H2']))}}
    print(json.dumps(report,indent=2))

if __name__=='__main__':run()