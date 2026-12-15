"""Independent complete contact-edge budget check for Steiner arms (3,4,9).

All actual X graphs embed in this supergraph by adding unused contact leaves.
Such leaves create no terminal paths or cycles. The checker deliberately
allows some states whose full graph need not have minimum Steiner size16.
Thus this is a safe relaxation, not an existence claim for all survivors.
No imported repository checker. Python standard library only.
"""
from pathlib import Path
import itertools,json
arms=[3,4,9]
sites=[(a,i) for a,L in enumerate(arms) for i in range(1,L+1)]
idx={s:i+1 for i,s in enumerate(sites)}
base=[]
for a,L in enumerate(arms):
    prev=0
    for i in range(1,L+1):
        u=idx[a,i];base.append((prev,u));prev=u
candidates=[((0,1),(1,2)),((0,2),(1,1)),((1,1),(1,4)),((1,1),(2,3))]
candidates += [((2,i),(2,j)) for i in range(1,10) for j in range(i+1,10) if j-i in (2,3)]
n=33;adj=[[] for _ in range(n)]
def add(u,v,b):adj[u].append((v,b));adj[v].append((u,b))
for u,v in base:add(u,v,0)
for s in sites:add(idx[s],16+idx[s],0)
for k,(s,t) in enumerate(candidates):add(16+idx[s],16+idx[t],1<<k)
bad=set()
def dfs(v,target,seen,length,mask,cap,cyc=False,start=None):
    if v==target and length:
        if (cyc and length in (3,4,8)) or (not cyc and length not in (7,) and length<12):
            if mask:bad.add(mask)
        return
    if length==cap:return
    for w,b in adj[v]:
        if (cyc and w==target and length>=2) or w not in seen:
            if cyc and w<start:continue
            dfs(w,target,seen|{w},length+1,mask|b,cap,cyc,start)
for a,b in itertools.combinations([idx[(j,L)] for j,L in enumerate(arms)],2):
    dfs(a,b,{a},0,0,11)
for v in range(n):dfs(v,v,{v},0,0,8,True,v)
# X degree cap.
for s in sites:
    es=[1<<k for k,edge in enumerate(candidates) if s in edge]
    for triple in itertools.combinations(es,3):bad.add(sum(triple))
bad=sorted(bad,key=lambda x:(x.bit_count(),x))
minimal=[]
for b in bad:
    if not any(b&m==m for m in minimal):minimal.append(b)
stats={};valid=0
for mask in range(1<<len(candidates)):
    if any(mask&b==b for b in minimal):continue
    valid+=1
    used=set()
    for k,edge in enumerate(candidates):
        if mask>>k&1:used.update(edge)
    for x in range(len(used),17):
        if mask.bit_count()>stats.get(x,(-1,0))[0]:stats[x]=(mask.bit_count(),mask)

assert len(candidates)==17
assert valid==892
assert max(stats[x][0] for x in stats)==6
report={
    "status":"PASS",
    "scope":"Complete relaxed contact-edge set exhaustion on a fixed Steiner shape; no graph-order cap",
    "candidate_edges":candidates,
    "edge_sets_tested":1<<len(candidates),
    "forbidden_masks_before_minimization":len(bad),
    "minimal_forbidden_masks":minimal,
    "accepted_edge_sets":valid,
    "maximum_contact_edges":6,
    "maximum_edges_by_available_sites":{str(x):stats[x][0] for x in range(17)},
    "maximizing_edge_masks_by_available_sites":{str(x):stats[x][1] for x in range(17)},
}
Path(__file__).with_name("contact_budget_check.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({k:v for k,v in report.items() if k not in ("candidate_edges","minimal_forbidden_masks","maximizing_edge_masks_by_available_sites")},indent=2))
