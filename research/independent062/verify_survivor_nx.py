#!/usr/bin/env python3
"""Second check of the unique exceptional local graph with NetworkX 3.x.
Optional: install networkx. This deliberately uses a different cycle algorithm.
"""
import networkx as nx
from verify_heptagon_degree3 import build

TYPES = (5,5,7)
BUNDLES = (((0,0),(2,2),(4,4)),((1,0),(3,2)),((5,0),(6,3)))

adj,offs=build(TYPES,BUNDLES)
G=nx.Graph()
G.add_nodes_from(range(len(adj)))
for x,ns in enumerate(adj):
    for y in ns:
        G.add_edge(x,y)

lengths={len(c) for c in nx.simple_cycles(G)}
assert lengths=={5,6,7,9,10,11,12,13,14,15,17,18,19,20},lengths
assert G.number_of_nodes()==24 and G.number_of_edges()==31

for i,j in ((0,1),(0,2),(1,2)):
    contacts=[{u for _,u in b} for b in BUNDLES]
    candidates_i=(offs[i]+u for u in range(TYPES[i]) if u not in contacts[i])
    count=0
    for x in candidates_i:
        for u in range(TYPES[j]):
            if u in contacts[j]: continue
            y=offs[j]+u
            assert not G.has_edge(x,y)
            G.add_edge(x,y)
            added_lengths={len(c) for c in nx.simple_cycles(G)}
            assert added_lengths & {8,16}, (i,j,x,y)
            G.remove_edge(x,y)
            count+=1
    assert count=={(0,1):6,(0,2):10,(1,2):15}[(i,j)]

print('PASS: independent NetworkX canonical C7/C5/C5/C7 negative control, 31 leaf-link closures')