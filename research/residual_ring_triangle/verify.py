"""Exact triangle/digon lift exclusions for pentagon/theta blocks."""
from itertools import combinations, permutations
from collections import Counter

P = [(i,(i+1)%5) for i in range(5)]
T = [(5,0),(0,6),(5,1),(1,2),(2,6),(5,3),(3,4),(4,6)]
S = {}
for typ, edges in enumerate((P,T)):
    g = [set() for _ in range(5+2*typ)]
    for a,b in edges:
        g[a].add(b); g[b].add(a)
    for a,b in combinations(range(5),2):
        z = set()
        def dfs(v, seen, d):
            if v == b:
                z.add(d+1); return
            for w in g[v]-seen:
                dfs(w,seen|{w},d+1)
        dfs(a,{a},0)
        S[typ,a,b] = S[typ,b,a] = z

def hit(*ss):
    z = {0}
    for s in ss:
        z = {x+y for x in z for y in s}
    return any(x>=4 and x&(x-1)==0 for x in z)

# Each digon uses two distinct matching links.
assert [q for q in combinations(range(5),2) if not hit(S[0,0,1],S[1,*q])] == [(1,4),(2,3)]
assert not [q for q in combinations(range(5),2) if not hit(S[0,0,2],S[1,*q])]

# P r and P p joined by a singleton; theta t joins them by d1,d2 links.
# r[0],p[0] are the singleton contacts; remaining contacts match t in order.
for d1,d2 in [(1,1),(1,2),(2,2)]:
    count = Counter(); total = 0
    for r in permutations(range(5),1+d1):
        for p in permutations(range(5),1+d2):
            for t in permutations(range(5),d1+d2):
                total += 1
                if d1==2 and hit(S[0,r[1],r[2]],S[1,t[0],t[1]]): continue
                if d2==2 and hit(S[0,p[1],p[2]],S[1,t[d1],t[d1+1]]): continue
                if any(hit(S[0,r[0],r[1+i]],S[0,p[0],p[1+j]],S[1,t[i],t[d1+j]]) for i in range(d1) for j in range(d2)): continue
                count[tuple(sorted(S[0,r[0],r[1]]))] += 1
    print((d1,d2), total, dict(count))
    if d1==d2==2: assert not count and total==432000
    if (d1,d2)==(1,2): assert count=={(3,4):400} and total==72000
    if d1==d2==1: assert sum(count.values())==1600 and total==8000
print('PASS')
