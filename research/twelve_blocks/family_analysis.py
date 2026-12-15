"""Independent unweighted paths, marked port classes, and family obstructions.
Does not import the transfer path enumerator or metric minimizer.
"""
from itertools import combinations, product
from collections import Counter
from pathlib import Path
import json
HERE = Path(__file__).resolve().parent
PAIRS = tuple(combinations(range(3), 2))

def adjacency(n, edges):
    g = [set() for _ in range(n)]
    for a,b in edges: g[a].add(b); g[b].add(a)
    return g

def paths(g,a,b):
    found={}; stack=[(a,(a,),frozenset([a]))]
    while stack:
        v,p,seen=stack.pop()
        if v==b: found.setdefault(len(p)-1,p); continue
        for w in sorted(g[v],reverse=True):
            if w not in seen: stack.append((w,p+(w,),seen|{w}))
    return dict(sorted(found.items()))

def automorphisms(g):
    n=len(g); sig=[(len(g[v]),tuple(sorted(len(g[w]) for w in g[v]))) for v in range(n)]
    candidates=[[w for w in range(n) if sig[w]==sig[v]] for v in range(n)]
    found=[]
    def visit(mapping,used):
        if len(mapping)==n: found.append(tuple(mapping[v] for v in range(n))); return
        v=min((v for v in range(n) if v not in mapping),
              key=lambda v:(-len(g[v]&mapping.keys()),len(candidates[v]),-len(g[v]),v))
        for w in candidates[v]:
            if w not in used and all((a in g[v])==(b in g[w]) for a,b in mapping.items()):
                mapping[v]=w; visit(mapping,used|{w}); del mapping[v]
    visit({},set()); return found

def forbidden(spectra):
    # Internal old-block paths plus TWO joining cut edges.
    return [{p-d-2 for p in (4,8,16) for d in s if p>d+2} for s in spectra]

def relax(ff):
    allowed=[[d for d in range(1,18) if d not in f] for f in ff]
    metrics=[m for m in product(*allowed) if 2*max(m)<=sum(m)]
    tree=min((m for m in metrics if sum(m)%2==0),key=lambda m:(sum(m),m))
    # Any omitted coordinate >=18 forces sum>=36, by the triangle inequality.
    assert sum(tree)<=34
    graph_sum=min(map(sum,metrics))
    even_allowed=[[d for d in range(2,19,2) if d not in f] for f in ff]
    same_color=min(sum(m) for m in product(*even_allowed) if 2*max(m)<=sum(m))
    homogeneous=all((set(range(1,7))|set(range(8,12)))<=f for f in ff)
    return {'minimum_graph_distance_sum':graph_sum,
            'minimum_terminal_diameter':min(map(max,metrics)),
            'minimum_tree_pair_sum':sum(tree),'minimizing_tree_metric':tree,
            'steiner_order_bound':sum(tree)-2,'cyclic_metric_order_bound':2*(graph_sum//2),
            'cyclic_successor_order_bound':max(sum(tree)-2,2*(graph_sum//2)),
            'intermediate_order_bound':max(sum(tree)-2,2*(graph_sum//2),26 if homogeneous else 0),
            'homogeneous_strong_profile':homogeneous,
            'bipartite_order_bound':sum(tree),'same_bipartition_order_bound':same_color,
            'first_allowed_distances':[min(a) for a in allowed]}

def run():
    reps=json.loads((HERE/'representatives.json').read_text())['representatives']
    transfer=json.loads((HERE/'transfer12.json').read_text())
    expected={tuple(r['state'][1:]):r for r in transfer['terminal_profiles']['profiles']}
    profiles={}; rows=[]; pair_records={}
    for rep in reps:
        label=rep['id']; g=adjacency(rep['n'],rep['edges'])
        ports=[v for v in range(rep['n']) if len(g[v])==2]; assert len(ports)==6
        pair_paths={(a,b):paths(g,a,b) for a,b in combinations(ports,2)}
        pair_records[label]=[{'pair':p,'paths':w} for p,w in pair_paths.items()]
        autos=automorphisms(g); orbits=set(); own=set(); interfaces=[]
        for terminals in combinations(ports,3):
            orbit=min(tuple(sorted(auto[v] for v in terminals)) for auto in autos); orbits.add(orbit)
            spectra=[tuple(pair_paths[terminals[a],terminals[b]]) for a,b in PAIRS]
            masks=tuple(sorted(sum(1<<(d+2) for d in s) for s in spectra)); own.add(masks)
            ff=forbidden(spectra); metric=relax(ff); e=expected[masks]
            assert metric['minimum_tree_pair_sum']==e['minimum_tree_pair_sum']
            for field in ('minimum_graph_distance_sum','cyclic_metric_order_bound',
                          'bipartite_order_bound','same_bipartition_order_bound',
                          'homogeneous_strong_profile'):
                assert metric[field]==e[field]
            assert metric['intermediate_order_bound']==e['successor_order_bound']
            assert sorted(tuple(sorted(f)) for f in ff)==sorted(tuple(f) for f in e['forbidden_lengths'])
            profiles.setdefault(masks,{'id':e['id'],**metric})
            interfaces.append({'terminals':terminals,'automorphism_orbit':orbit,'profile':e['id'],
                               'internal_path_spectra':spectra,'forbidden_lengths':[sorted(f) for f in ff],**metric})
        rows.append({'shape':label,'automorphism_order':len(autos),'oriented_port_subset_orbits':len(orbits),
                     'path_spectrum_profiles':len(own),'uniform_terminal_diameter_lower_bound':min(r['minimum_terminal_diameter'] for r in interfaces),
                     'uniform_steiner_order_bound':min(r['steiner_order_bound'] for r in interfaces),'interfaces':interfaces})
    assert set(profiles)==set(expected)
    strong={tuple(r['pair']) for r in pair_records['B12-10'] if set(r['paths'])=={3,4,5,6,8,9,10}}
    triples=((0,3,4),(1,2,5))
    assert strong=={p for group in triples for p in combinations(group,2)}
    assert all(any(p in strong for p in combinations(portset,2)) for portset in combinations(range(6),3))
    assert rows[-1]['uniform_terminal_diameter_lower_bound']==7
    return {'status':'PASS','shape_count':len(rows),'port_assignments':200,
            'marked_port_subset_classes':sum(r['oriented_port_subset_orbits'] for r in rows),
            'distinct_path_profiles':len(profiles),
            'profile_terminal_diameter_bounds':dict(sorted(Counter(r['minimum_terminal_diameter'] for r in profiles.values()).items())),
            'special_block':{'shape':'B12-10','strong_port_triangles':triples,'strong_internal_spectrum':[3,4,5,6,8,9,10],
                             'forbidden_incoming_lengths':[1,2,3,4,5,6,8,9,10,11],'uniform_terminal_diameter_bound':7},
            'shapes':rows,'pair_path_witnesses':pair_records,'profiles':sorted(profiles.values(),key=lambda r:r['id'])}

if __name__=='__main__':
    result=run(); (HERE/'family_analysis.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('shapes','pair_path_witnesses','profiles')},indent=2))
    for row in result['shapes']: print({k:v for k,v in row.items() if k!='interfaces'})
