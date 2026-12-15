"""Exact primitive K4 control for variable per-cycle dyadic scaling.

Four square edges have weight r, diagonals have weights4r and10r.
The host is a subdivision and contains dyadic cycles; no counterexample is
asserted. This exhibits behavior beyond fixed-component series balancing.
"""

from collections import Counter
from itertools import combinations, product
from pathlib import Path
import hashlib
import json


HERE = Path(__file__).resolve().parent
EDGES = [(0,1),(0,3),(0,2),(1,2),(1,3),(2,3)]
WEIGHTS = [1,1,4,1,10,1]


def cycles(n, edges):
    adj = [[] for _ in range(n)]
    for eid,(u,v) in enumerate(edges):
        adj[u].append((v,eid)); adj[v].append((u,eid))
    found = []
    def visit(start, vertex, path, used_edges):
        for nxt,eid in adj[vertex]:
            if nxt == start and len(path) >= 3:
                if path[1] < path[-1]:
                    found.append((tuple(path),tuple(used_edges+[eid])))
            elif nxt > start and nxt not in path:
                visit(start,nxt,path+[nxt],used_edges+[eid])
    for start in range(n):visit(start,start,[start],[])
    return found


def power2(value):
    return value > 0 and value & (value-1) == 0


def expand(weights):
    n,edges = 4,[]
    for (u,v),length in zip(EDGES,weights):
        last=u
        for _ in range(length-1):
            edges.append((last,n));last=n;n+=1
        edges.append((last,v))
    return n,edges


def connected_after_deletion(removed):
    adj = [set() for _ in range(4)]
    for eid,(u,v) in enumerate(EDGES):
        if eid not in removed:adj[u].add(v);adj[v].add(u)
    seen={0};front=[0]
    while front:
        v=front.pop()
        for w in adj[v]-seen:seen.add(w);front.append(w)
    return len(seen)==4


def main():
    quotient_cycles=cycles(4,EDGES)
    assert len(quotient_cycles)==7
    signatures=[tuple(int(e in cyc) for _,cyc in quotient_cycles) for e in range(6)]
    assert len(set(signatures))==6 and all(any(s) for s in signatures)
    for size in range(3):
        assert all(connected_after_deletion(set(r)) for r in combinations(range(6),size))
    rows=[]
    for exponent in range(4):
        r=2**exponent;weights=[r*w for w in WEIGHTS]
        weighted=[]
        for vertices,eids in quotient_cycles:
            length=sum(weights[e] for e in eids)
            assert length%len(eids)==0 and power2(length//len(eids))
            weighted.append({'vertices':vertices,'quotient_length':len(eids),
                             'expanded_length':length,'scale':length//len(eids)})
        n,edges=expand(weights)
        actual=Counter(len(c) for _,c in cycles(n,edges))
        expected=Counter(row['expanded_length'] for row in weighted)
        assert actual==expected and n==18*r-2
        rows.append({'r':r,'host_order':n,'host_size':len(edges),
                     'weighted_cycles':weighted,'host_cycle_histogram':dict(sorted(actual.items()))})
    # Complete bounded check is supporting evidence only, not a classification
    # beyond the explicitly written infinite family.
    acceptable=[]
    cycle_edges=[eids for _,eids in quotient_cycles]
    allowed={3:{3,6,12,24},4:{4,8,16,32}}
    for weights in product(range(1,11),repeat=6):
        if all(sum(weights[e] for e in c) in allowed[len(c)] for c in cycle_edges):
            acceptable.append(weights)
    assert len(acceptable)==10
    result={'status':'PASS','scope':'Primitive cubic quotient control. The hosts contain dyadic cycles; no forcing theorem or exhaustive unbounded classification.',
            'quotient_edges':EDGES,'weight_vector_at_r1':WEIGHTS,
            'series_classes_are_singletons':True,'deleting_any_at_most_two_edges_keeps_connected':True,
            'expanded_controls':rows,
            'bounded_weight_check':{'range':'1..10','assignments':10**6,'solutions':acceptable,
                                    'nonuniform_count':sum(len(set(w))>1 for w in acceptable)},
            'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE/'variable_k4.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'PASS','exact_controls':len(rows),'quotient_cycles':7,
                      'bounded_assignments':10**6,'bounded_solutions':len(acceptable),
                      'nonuniform_solutions':result['bounded_weight_check']['nonuniform_count']}))


if __name__=='__main__':main()
