from itertools import combinations, product
from collections import Counter
from math import ceil


def graph(n, edges=()):
    g = [set() for _ in range(n)]
    for a,b in edges:
        g[a].add(b); g[b].add(a)
    return g


def fragment():
    g = []
    def edge(a,b):
        g[a].add(b); g[b].add(a)
    def ring(n):
        a = len(g); g.extend(set() for _ in range(n))
        for i in range(n): edge(a+i,a+(i+1)%n)
        return a
    x,y = ring(7),ring(7)
    for i,arm in enumerate([[(5,1)]]*3 + [[(5,1),(5,1),(7,2)]]):
        prev = x+(0,1,3,5)[i]
        for n,d in arm:
            a = ring(n); edge(prev,a); prev = a+d
        edge(prev,y+(0,2,5,6)[i])
    return g


def dyadic(n): return n>=4 and n&(n-1)==0


def witness(g):
    for r in range(len(g)):
        stack = [(r,1<<r,(r,))]
        while stack:
            v,used,p = stack.pop()
            for w in g[v]:
                if w==r and dyadic(len(p)): return p
                if w>r and not used>>w&1: stack.append((w,used|1<<w,p+(w,)))
    return None


def paths(g,a):
    out = [set() for _ in g]; stack = [(a,1<<a,0)]
    while stack:
        v,used,d = stack.pop(); out[v].add(d)
        for w in g[v]:
            if not used>>w&1: stack.append((w,used|1<<w,d+1))
    return out


def path(g,a,b,l):
    for _ in range(l-1):
        v=len(g); g.append({a}); g[a].add(v); a=v
    g[a].add(b); g[b].add(a)


def incidence(rem,cap):
    choices=[c for k in range(1,4) for c in combinations(range(len(rem)),k)]
    def go(rem,start,selected):
        if not any(rem): yield selected; return
        if len(selected)+ceil(sum(rem)/3)>cap: return
        for j in range(start,len(choices)):
            c=choices[j]
            if all(rem[i] for i in c):
                nxt=list(rem)
                for i in c: nxt[i]-=1
                yield from go(nxt,j,selected+[c])
    yield from go(rem,0,[])


def intra(g,layer):
    pairs=list(combinations(layer,2))
    def go(start):
        yield g
        for j in range(start,len(pairs)):
            a,b=pairs[j]
            if len(g[a])>=3 or len(g[b])>=3: continue
            g[a].add(b); g[b].add(a)
            if witness(g) is None: yield from go(j+1)
            g[a].remove(b); g[b].remove(a)
    yield from go(0)


def states(cap):
    # port 0, A 1, B 2,3, C 4..7, D >=8. No D-D edges needed.
    g=graph(8,[(0,1),(1,2),(1,3),(2,4),(2,5),(3,6),(3,7)])
    for h in intra(g,list(range(4,8))):
        rem=[3-len(h[v]) for v in range(4,8)]
        for inc in incidence(rem,cap-4):
            ext=[set(s) for s in h]+[set() for _ in inc]
            for j,ids in enumerate(inc):
                for i in ids: ext[i+4].add(j+8); ext[j+8].add(i+4)
            if witness(ext) is None: yield ext


def main():
    g=fragment(); ports=[v for v in range(len(g)) if len(g[v])==2]
    assert len(g)==46 and len(ports)==26 and witness(g) is None
    s={a:paths(g,a) for a in ports}
    def allowed(a,b,l): return not any(dyadic(d+l) for d in s[a][b])
    mid=[(16,17,9),(17,18,9),(26,27,9),(27,28,9),(16,18,10),(26,28,10)]
    assert {(a,b,l) for a,b in combinations(ports,2) for l in range(9,14) if allowed(a,b,l)}==set(mid)
    for a,b,l in mid:
        assert all(not allowed(a,b,l+d) for d in range(1,5))
        for short in [(32,43,2),(10,11,4)]:
            h=[set(row) for row in g]; path(h,*short); path(h,a,b,l)
            w=witness(h)
            assert w and len(w)==32 and len(w)==len(set(w))
            assert all(v in h[u] for u,v in zip(w,w[1:]+w[:1]))
            print('incompatible',short,(a,b,l),w)
    counts=Counter(); active=Counter()
    for h in states(10):
        n=len(h)-4; counts[n]+=1; p=paths(h,0)
        if any(len(h[v])<3 and not (p[v]&{5,6,7,8}) for v in range(8,len(h))): active[n]+=1
    assert counts=={6:8,7:12,8:23,9:24,10:10},counts
    assert active=={10:2},active
    print('local states',dict(sorted(counts.items())),'cross-capable',dict(active))
    bounds=[]
    for x,y,z in product((0,1),repeat=3):
        if x and (y or z): continue
        # PR54's 30 for the six groups is replaced by 72 or 60.
        total=394-18*x-6*y+3*z+(42 if x or z else 30)
        bounds.append(total+total%2)
    assert bounds==[424,440,418,434,418]
    print('compatible even bounds',bounds)


if __name__=='__main__': main()
