"""Self-contained standard-library verifier for the 140-site primitive cubic 128-cycle.
It checks all vertex cuts of size <=2 and all three-edge cuts, not just a sample.
"""
from itertools import combinations

LINKS = '''0-73 1-8 2-27 3-107 4-28 5-18 6-40 7-116 9-42 10-29 11-77 12-17 13-21 14-87 15-122 16-25 19-55 20-34 22-132 23-60 24-31 26-93 30-98 32-64 33-139 35-76 36-106 37-50 38-46 39-57 41-63 43-65 44-115 45-49 47-79 48-62 51-86 52-123 53-66 54-61 56-127 58-68 59-95 67-137 69-101 70-103 71-81 72-84 74-110 75-91 78-114 80-99 82-94 83-85 88-121 89-97 90-102 92-100 96-126 104-138 105-119 108-128 109-134 111-118 112-133 113-129 117-125 120-131 124-136 130-135'''
CYCLE = '''1,8,7,13,12,17,18,19,55,54,53,52,51,86,87,88,121,120,119,105,111,118,117,116,115,44,43,65,66,67,137,136,124,123,122,15,16,25,26,93,94,95,96,126,132,131,130,135,134,133,139,138,104,98,30,31,24,23,60,61,62,56,127,128,129,113,114,78,79,80,81,71,72,73,0,6,40,41,35,36,106,107,108,109,110,74,75,76,70,103,102,101,100,92,91,97,89,90,84,85,83,77,11,10,9,42,48,47,46,45,49,50,37,38,39,57,58,68,69,63,64,32,33,34,28,4,3,2'''

N=140
links=[tuple(map(int,t.split('-'))) for t in LINKS.split()]
assert len(links)==70 and len(set(map(frozenset,links)))==70
# Independently certify the quotient as the simple line graph of K_{4,5}.
base_edges=[(a,b) for a in range(4) for b in range(4,9)]
quotient_pairs={tuple(sorted((u//7,v//7))) for u,v in links}
assert len(quotient_pairs)==70
expected_pairs={tuple((i,j)) for i in range(20) for j in range(i+1,20)
                if set(base_edges[i]).intersection(base_edges[j])}
assert quotient_pairs==expected_pairs
assert all(sum(i in p for p in quotient_pairs)==7 for i in range(20))
print('PASS quotient is L(K_{4,5}) with one link per adjacent ring pair')
edges=[]
for r in range(20):
    for p in range(7):edges.append((7*r+p,7*r+(p+1)%7))
edges += links
assert len(edges)==210
adj=[[] for _ in range(N)]
for eid,(u,v) in enumerate(edges):
    assert u!=v and 0<=u<N and 0<=v<N
    adj[u].append((v,eid));adj[v].append((u,eid))
assert all(len(a)==3 for a in adj)
assert len(set(map(frozenset,edges)))==210
cycle=[int(x) for x in CYCLE.split(',')]
assert len(cycle)==128 and len(set(cycle))==128
assert {u//7 for u in cycle}==set(range(20))
assert all(any(w==cycle[(i+1)%128] for w,e in adj[cycle[i]]) for i in range(128))
print('PASS cubic graph and ordered, simple 128-cycle through all twenty rings')

def components(exclude_vertices=frozenset(),exclude_edges=frozenset()):
    seen=set(exclude_vertices);sizes=[]
    for v in range(N):
        if v in seen:continue
        size=0;stack=[v];seen.add(v)
        while stack:
            u=stack.pop();size+=1
            for w,i in adj[u]:
                if i not in exclude_edges and w not in seen:
                    seen.add(w);stack.append(w)
        sizes.append(size)
    return sizes

assert components()==[N]
for a in range(N):
    assert len(components({a}))==1
    for b in range(a+1,N):
        assert len(components({a,b}))==1
print('PASS all 9,870 vertex deletions of sizes one or two: graph is 3-connected')

cuts=set()
for ex1 in range(len(edges)):
    for ex2 in range(ex1+1,len(edges)):
        seen=[-1]*N;low=[-1]*N;timer=[0]
        def dfs(v,parent_edge=-1):
            seen[v]=low[v]=timer[0];timer[0]+=1
            for w,e in adj[v]:
                if e==parent_edge or e==ex1 or e==ex2:continue
                if seen[w]<0:
                    dfs(w,e);low[v]=min(low[v],low[w])
                    if low[w]>seen[v]:cuts.add(tuple(sorted((ex1,ex2,e))))
                else:low[v]=min(low[v],seen[w])
        dfs(0)
        assert min(seen)>=0, 'there is an edge cut of size <=2'
assert len(cuts)==N,len(cuts)
for cut in cuts:
    parts=components(exclude_edges=frozenset(cut))
    assert len(parts)==2 and min(parts)==1, (cut,parts)
print(f'PASS all {len(cuts)} three-edge cuts are trivial: primitive cubic')