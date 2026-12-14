"""Packet 069: complete finite certificates for boundary packing. Python 3 only."""
from itertools import combinations
from collections import Counter


def add(g, a, b):
    assert a != b and b not in g[a]
    g[a].add(b); g[b].add(a)


def remove(g, a, b):
    g[a].remove(b); g[b].remove(a)


def fragment():
    g = []
    def ring(n):
        a = len(g)
        g.extend(set() for _ in range(n))
        for i in range(n):
            add(g, a+i, a+(i+1)%n)
        return a
    x, y = ring(7), ring(7)
    for i, arm in enumerate([[(5,1)]]*3 + [[(5,1),(5,1),(7,2)]]):
        prev = x + (0,1,3,5)[i]
        for n, d in arm:
            a = ring(n)
            add(g, prev, a)
            prev = a+d
        add(g, prev, y+(0,2,5,6)[i])
    return g


def dyadic(n):
    return n >= 4 and n & (n-1) == 0


def cycles(g, cap):
    out = set()
    for root in range(len(g)):
        def dfs(v, seen, d):
            for w in g[v]:
                if w == root and d >= 2:
                    out.add(d+1)
                elif w > root and not (seen >> w) & 1 and d+1 < cap:
                    dfs(w, seen | (1<<w), d+1)
        dfs(root, 1<<root, 0)
    return out


def ports_certificate():
    g = fragment()
    assert len(g) == 46 and all(len(row) in (2,3) for row in g)
    assert not any(map(dyadic, cycles(g, len(g))))
    ports = [i for i,row in enumerate(g) if len(row) == 2]
    paths = {}
    for a in ports:
        stack = [(a, 1<<a, 0)]
        while stack:
            v, seen, d = stack.pop()
            if v > a and v in ports:
                paths.setdefault((a,v), set()).add(d)
            for w in g[v]:
                if not (seen>>w)&1:
                    stack.append((w, seen | 1<<w, d+1))
    assert len(ports) == 26 and set(paths) == set(combinations(ports, 2))
    want = {2:[(32,43)], 3:[(42,45)], 4:[(10,11)],
            9:[(16,17),(17,18),(26,27),(27,28)],
            10:[(16,18),(26,28)]}
    checks = 0
    for length in range(1,13):
        allowed = []
        for (a,b), ds in sorted(paths.items()):
            if length == 1 and b in g[a]:
                continue
            checks += 1
            if not any(dyadic(d+length) for d in ds):
                allowed.append((a,b))
        assert allowed == want.get(length, []), (length, allowed)
    pairs = [(32,43),(42,45),(10,11)]
    triples = [(16,17,18),(26,27,28)]
    isolated = sorted(set(ports)-{v for c in pairs+triples for v in c})
    assert isolated == [2,4,6,8,21,22,23,31,33,36,37,38,40,44]
    assert checks == 3886
    print('terminal tests:', checks, '; isolated ports:', isolated)


def can_add(g, a, b):
    if b in g[a] or len(g[a]) >= 3 or len(g[b]) >= 3:
        return False
    # A new edge creates C3/C4/C8 iff a simple 2/3/7-edge path joins its ends.
    def dfs(v, seen, d):
        if v == b:
            return d in (2,3,7)
        if d == 7:
            return False
        return any(dfs(w, seen | 1<<w, d+1) for w in g[v] if not (seen>>w)&1)
    return not dfs(a, 1<<a, 0)


def local_ball_certificate():
    # Root port 0; exterior depths 1:1, 2:2,3, 3:4,5,6,7.
    g = [set() for _ in range(8)]
    for a,b in [(0,1),(1,2),(1,3),(2,4),(2,5),(3,6),(3,7)]:
        add(g,a,b)
    cross = [(a,b) for a in (4,5) for b in (6,7)]
    attachment_count = 0
    induced_count = 0
    minima = {}
    per_size = Counter()
    for e in range(5):
        for matching in combinations(cross,e):
            if len({v for ab in matching for v in ab}) != 2*e:
                continue
            h = [set(row) for row in g]
            for a,b in matching:
                add(h,a,b)
            assert not (cycles(h,8) & {3,4,8})
            for k in range(5):
                for shared in combinations(cross,k):
                    q = [set(row) for row in h]
                    ok = True
                    for a,b in shared:
                        if len(q[a]) >= 3 or len(q[b]) >= 3:
                            ok = False; break
                        i = len(q); q.append(set()); add(q,a,i)
                        if not can_add(q,b,i):
                            ok = False; break
                        add(q,b,i)
                    if not ok:
                        continue
                    for a in range(4,8):
                        while len(q[a]) < 3:
                            i = len(q); q.append(set()); add(q,a,i)
                    n4 = len(q)-1
                    attachment_count += 1
                    pairs = list(combinations(range(8,len(q)),2))
                    def rec(j):
                        nonlocal induced_count
                        if j == len(pairs):
                            # Independent graph-level audit, not the edge-add test.
                            assert not (cycles(q,8) & {3,4,8})
                            assert len(q[0]) == 1 and all(len(q[v])==3 for v in range(1,8))
                            assert all(1 <= len(q[v]) <= 3 for v in range(8,len(q)))
                            t = sum(3-len(q[i]) for i in range(8,len(q)))
                            bound = n4 + (t+2)//3
                            minima[n4] = min(minima.get(n4,100),bound)
                            per_size[n4] += 1
                            induced_count += 1
                            return
                        a,b = pairs[j]
                        rec(j+1)
                        if can_add(q,a,b):
                            add(q,a,b); rec(j+1); remove(q,a,b)
                    rec(0)
    assert attachment_count == 35 and induced_count == 1459
    assert minima == {11:13,12:14,13:15,14:17,15:17}
    print('attachment configurations:', attachment_count, '; induced configurations:', induced_count)
    print('counts by exterior radius-4 size:', dict(sorted(per_size.items())))
    print('radius-5 lower bounds by radius-4 size:', dict(sorted(minima.items())))
    # This attainable radius-4 size is only a local subcubic control.
    h = [set(row) for row in g] + [set() for _ in range(4)]
    for a,b in [(4,6),(5,7),(4,8),(5,9),(6,10),(7,11)]:
        add(h,a,b)
    assert len(h)-1 == 11 and not (cycles(h,8)&{3,4,8})
    print('radius-4 equality control verified (not a cubic completion)')


if __name__ == '__main__':
    ports_certificate()
    local_ball_certificate()
    assert 46+14*13+6*11+3*8 == 318
    assert 46+14*14+2*35+3*10 == 342
    print('triangle-free cubic bound 318; primitive cubic bound 342')
