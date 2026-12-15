import json
from collections import Counter
from pathlib import Path

def cycles(n, edges):
    adj=[[] for _ in range(n)]
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    out=[]
    for root in range(n):
        path=[root]
        def dfs(v,mask):
            for w in adj[v]:
                if w==root:
                    if len(path)>=3 and path[1]<path[-1]: out.append(tuple(path))
                elif w>root and not ((mask>>w)&1):
                    path.append(w);dfs(w, mask|(1<<w));path.pop()
        dfs(root,1<<root)
    return out

def edge_set(c):
    return {tuple(sorted((c[i-1],c[i]))) for i in range(len(c))}

results=[]
for base in json.loads((Path(__file__).resolve().parents[1]/'boundary004/base_certificates.json').read_text())['bases']:
    cs=cycles(base['n'],base['edges'])
    powers=[c for c in cs if len(c)>=4 and len(c)&(len(c)-1)==0]
    pe=[edge_set(c) for c in powers]
    common=set.intersection(*pe) if pe else set()
    covers=Counter(e for es in pe for e in es)
    results.append({'base':base['index'],'cycle_spectrum':dict(sorted(Counter(map(len,cs)).items())),
       'dyadic_cycles':len(powers),'common_dyadic_edges':sorted(common),
       'max_dyadic_edge_coverage':max(covers.values()),
       'minimum_dyadic_cycles_remaining_after_one_edge_deletion':len(powers)-max(covers.values())})
print(json.dumps(results,indent=2))
