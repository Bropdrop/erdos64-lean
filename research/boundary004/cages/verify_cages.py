#!/usr/bin/env python3
"""Independently replay three cage certificates without Sage or the generator.

Reconstructs LCF edges; checks degree, bipartition, distances, and witnesses.
It freshly enumerates all ten-cycles to prove the graphs are pairwise
nonisomorphic, which connects the three examples to Wong's three-cage theorem.
"""
import json
from collections import Counter,deque
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def verify():
    data=json.loads((ROOT/'cage_witnesses.json').read_text())
    assert data['format']=='three-cubic-70-cages-v1'
    results=[];signatures=[]
    for row in data['graphs']:
        n=row['n'];assert n==70
        offsets=row['lcf']*row['repetitions'];assert len(offsets)==n
        edges=set()
        for u in range(n):
            edges.add(frozenset((u,(u+1)%n)))
            edges.add(frozenset((u,(u+offsets[u])%n)))
        assert all(len(e)==2 for e in edges) and len(edges)==105
        assert edges=={frozenset(e) for e in row['edges']}
        neighbors=[[] for _ in range(n)]
        for edge in edges:
            a,b=tuple(edge)
            neighbors[a].append(b);neighbors[b].append(a)
            assert (a%2)!=(b%2)
        assert all(len(x)==3 for x in neighbors)
        # Every edge must have alternate endpoint distance at least 9.
        # This rules out cycles shorter than 10 without reusing the builder.
        for edge in edges:
            a,b=tuple(edge);dist={a:0};queue=deque([a])
            while queue:
                u=queue.popleft()
                for v in neighbors[u]:
                    if frozenset((u,v))==edge:continue
                    if v not in dist:
                        dist[v]=dist[u]+1;queue.append(v)
            assert b in dist and dist[b]>=9
            assert len(dist)==n
        cycle=row['cycle16']
        assert len(cycle)==len(set(cycle))==16
        assert all(type(x)is int and 0<=x<n for x in cycle)
        assert all(frozenset((u,v)) in edges for u,v in zip(cycle,cycle[1:]+cycle[:1]))
        cycles=set()
        for start in range(n):
            stack=[(start,(start,),1<<start)]
            while stack:
                u,path,mask=stack.pop()
                if len(path)==10:
                    if start in neighbors[u]:
                        reverse=(path[0],)+tuple(reversed(path[1:]))
                        cycles.add(min(path,reverse))
                    continue
                for v in neighbors[u]:
                    if v>start and not(mask&(1<<v)):
                        stack.append((v,path+(v,),mask|(1<<v)))
        assert cycles and cycles=={tuple(c) for c in row['cycles10']}
        incidence=Counter(v for c in cycles for v in c)
        signature=sorted(Counter(incidence[v] for v in range(n)).items())
        assert [list(x) for x in signature]==row['cycle10_vertex_count_histogram']
        joint=Counter()
        for cyc in cycles:
            for i,a in enumerate(cyc):
                for b in cyc[i+1:]:joint[tuple(sorted((a,b)))]+=1
        pairhist=sorted(Counter(joint[(u,v)] for u in range(n) for v in range(u+1,n)).items())
        assert [list(x) for x in pairhist]==row['cycle10_pair_count_histogram']
        signatures.append(tuple(pairhist))
        results.append(dict(name=row['name'],vertices=n,edges=len(edges),girth=10,
                            bipartite=True,connected=True,cycle16=cycle,
                            number_of_10cycles=len(cycles),cycle10_vertex_histogram=signature,
                            zero_common_10cycle_pairs=dict(pairhist)[0],cycle10_pair_histogram=pairhist))
    assert len(results)==len(set(signatures))==3
    report=dict(passed=True,pairwise_nonisomorphic=True,graphs=results,
                external_dependency='Wong1983: exactly three cubic girth-10 graphs on70vertices.')
    (ROOT/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':verify()
