#!/usr/bin/env python3
"""Enumerate all compatible disjoint four-port path states of a C3-C5 gadget."""
from itertools import product
import json

E=set()
def add(u,v):E.add(tuple(sorted((u,v))))
for i in range(3):add(i,(i+1)%3)
for i in range(5):add(3+i,3+(i+1)%5)
add(0,3);add(1,5)
ports=(2,4,6,7)
adj={i:set() for i in range(8)}
for u,v in E:adj[u].add(v);adj[v].add(u)

def paths(a,b):
    out=[]
    def dfs(route):
        if route[-1]==b:
            out.append(tuple(route))
            return
        for nextv in adj[route[-1]]:
            if nextv not in route:dfs(route+[nextv])
    dfs([a])
    return out

def states(pairing):
    (a,b),(c,d)=pairing
    return [(tuple(p),tuple(q)) for p,q in product(paths(ports[a],ports[b]),paths(ports[c],ports[d]))
            if set(p).isdisjoint(q)]

def simple_cycle_lengths():
    lens=set()
    for root in range(8):
        def dfs(route):
            if len(route)>=3 and root in adj[route[-1]] and route[1]<route[-1]:
                lens.add(len(route))
            for j in adj[route[-1]]:
                if j>root and j not in route:dfs(route+[j])
        dfs([root])
    return sorted(lens)

def run():
    pairs=(((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)))
    expected=([4,5],[5,6],[5,6])
    data=[]
    for pairing,goal in zip(pairs,expected):
        entries=states(pairing)
        totals=sorted({len(p)+len(q)-2 for p,q in entries})
        assert totals==goal
        witnesses=[]
        for total in totals:
            p,q=next((p,q) for p,q in entries if len(p)+len(q)-2==total)
            witnesses.append({"total_edges":total,"paths":[list(p),list(q)]})
        data.append({"pairing":pairing,"path_systems":len(entries),"totals":totals,
                     "witnesses":witnesses})
    cycles=simple_cycle_lengths()
    assert cycles==[3,5,6,7],cycles
    print(json.dumps({"vertices":8,"edges":len(E),"ports":ports,
          "all_simple_cycle_lengths":cycles,"states":data},indent=2))

if __name__=="__main__":run()
