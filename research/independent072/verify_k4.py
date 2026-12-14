"""Packet 072: exhaustive K4 ring profiles and exact terminal routing."""
from collections import Counter
from itertools import combinations, permutations, product

EDGES = ((0,1),(1,2),(2,3),(0,3),(0,2),(1,3))
NEIGH = tuple(tuple(b if a == v else a for a,b in EDGES if v in (a,b)) for v in range(4))
CYCLES = tuple(combinations(range(4),3)) + ((0,1,2,3),(0,1,3,2),(0,2,1,3))
POWERS = (4,8,16,32)


def profiles(n):
    # Fix first labelled contact at 0; reflect second into 1..(n-1)/2.
    return tuple((0,a,b) for a,b in permutations(range(1,n),2) if a <= n//2)


def contact(p,v,w):
    return p[v][NEIGH[v].index(w)]


def direct(s,p,c):
    bits = 1
    for i,v in enumerate(c):
        d = (contact(p,v,c[i-1])-contact(p,v,c[(i+1)%len(c)])) % s[v]
        assert d
        bits = (bits << (1+d)) | (bits << (1+s[v]-d))
    return any(bits >> L & 1 for L in POWERS)


def add(g,a,b):
    assert a != b and b not in g[a]
    g[a].add(b); g[b].add(a)


def build(s,p):
    off = [sum(s[:i]) for i in range(4)]
    g = [set() for _ in range(sum(s))]
    for v,n in enumerate(s):
        for j in range(n): add(g,off[v]+j,off[v]+(j+1)%n)
    for v,w in EDGES: add(g,off[v]+contact(p,v,w),off[w]+contact(p,w,v))
    return g


def cycles(g):
    out = set()
    for root in range(len(g)):
        def dfs(v,used,d):
            for w in g[v]:
                if w == root and d >= 2: out.add(d+1)
                elif w > root and not used >> w & 1: dfs(w,used | (1<<w),d+1)
        dfs(root,1<<root,0)
    return out


def paths(g,a,targets):
    # One actual witness per endpoint and length, no length cutoff.
    out = {b:{} for b in targets}
    stack = [(a,1<<a,(a,))]
    while stack:
        v,used,p = stack.pop()
        if v in out: out[v].setdefault(len(p)-1,p)
        for w in g[v]:
            if not used >> w & 1: stack.append((w,used | (1<<w),p+(w,)))
    return out


def validate(g,p,closed=False):
    assert len(set(p)) == len(p)
    assert all(b in g[a] for a,b in zip(p,p[1:]))
    if closed: assert p[0] in g[p[-1]] and len(p) in POWERS


def main():
    survivors = []; counts = Counter(); total = 0
    for s in product((5,7),repeat=4):
        for p in product(*(profiles(n) for n in s)):
            total += 1
            if not any(direct(s,p,c) for c in CYCLES):
                assert s == (7,7,7,7)
                g = build(s,p)
                assert not (cycles(g) & set(POWERS))
                survivors.append(p)
    assert total == 194481 and len(survivors) == 6
    print('K4 normalized profiles',total,'survivors',len(survivors))
    all_common = set(range(28))
    for p in survivors:
        g = build((7,)*4,p)
        ports = tuple(i for i,row in enumerate(g) if len(row)==2)
        assert len(ports)==16
        for a,b in combinations(ports,2):
            P = paths(g,a,(b,))[b]
            for d,route in P.items():
                assert route[0]==a and route[-1]==b and len(route)==d+1
                validate(g,route)
            all_common &= set(P)
            assert {13,17} <= set(P)
            counts['port pairs'] += 1
            if b not in g[a]:
                assert any(d+1 in POWERS for d in P)
                counts['new internal edges'] += 1
            assert any(d+2 in POWERS for d in P)
            counts['shared exterior neighbor'] += 1
            for n in (5,7):
                for d in range(1,n//2+1):
                    assert any(L+x+2 in POWERS for L in P for x in (d,n-d))
                    counts['two links to an exterior ring'] += 1
            # Two independent copies joined at two ports: use 13 and 17,
            # two joining edges, giving a 32-cycle. Check an explicit copy.
        a,b = ports[:2]; P = paths(g,a,(b,))[b]
        h = [set(row) for row in g] + [{w+28 for w in row} for row in g]
        add(h,a,a+28);add(h,b,b+28)
        route = P[13] + tuple(w+28 for w in reversed(P[17]))
        assert len(route)==32;validate(h,route,True)
    assert all_common == {12,13,16,17,20}, all_common
    assert counts == {'port pairs':720,'new internal edges':672,
                      'shared exterior neighbor':720,'two links to an exterior ring':3600},counts
    print('terminal certificate',dict(counts),'common lengths',sorted(all_common))

    # Two K4s sharing exactly ring 0. All other rings are disjoint.
    # Enumerate the relative dihedral placement of the second shared rim.
    shared = 0; found = Counter()
    for p,q in product(survivors,repeat=2):
        for shift,sign in product(range(7),(-1,1)):
            qsites = tuple((shift+sign*x)%7 for x in q[0])
            if set(p[0]) & set(qsites): continue
            h = build((7,)*4,p) + [set() for _ in range(21)]
            g = build((7,)*4,q)
            def f(v): return (shift+sign*v)%7 if v<7 else v+21
            for a,row in enumerate(g):
                for b in row:
                    if a<b and not (a<7 and b<7): add(h,f(a),f(b))
            assert max(map(len,h))<=3
            # Enumerate all routes with an excursion into each of the two
            # disjoint sets of three nonshared rings. Store actual witnesses.
            def excursions(contacts,allowed):
                J = [set() for _ in h]
                for a,row in enumerate(h):
                    for b in row:
                        if a<b and a in allowed and b in allowed and not (a<7 and b<7):
                            add(J,a,b)
                D={}
                for a,b in combinations(contacts,2):
                    D[a,b] = paths(J,a,(b,))[b]
                return D
            left = excursions(p[0],set(p[0]) | set(range(7,28)))
            right = excursions(qsites,set(qsites) | set(range(28,49)))
            def arcs(a,b):
                for step in (-1,1):
                    r=[a]
                    while r[-1]!=b: r.append((r[-1]+step)%7)
                    yield tuple(r)
            witnesses={}
            for (a,b),D in left.items():
                for (c,d),E in right.items():
                    for u,v,reverse in ((c,d,False),(d,c,True)):
                        for R,S in product(arcs(b,u),arcs(v,a)):
                            if set(R)&set(S): continue
                            for i,j in product(D,E):
                                L=i+j+len(R)+len(S)-2
                                if L not in POWERS: continue
                                e=E[j][::-1] if reverse else E[j]
                                route=D[i]+R[1:]+e[1:]+S[1:-1]
                                assert len(route)==L
                                validate(h,route,True);witnesses.setdefault(L,route)
            assert {16,32} <= set(witnesses)
            shared += 1;found[tuple(sorted(witnesses))] += 1
    assert shared==36 and found=={(16,32):36},(shared,found)
    print('shared-ring configurations',shared,'all have C16 and C32')

if __name__ == '__main__': main()
