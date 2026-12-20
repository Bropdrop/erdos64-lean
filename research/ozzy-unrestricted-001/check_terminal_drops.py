"""Finite checks for TERMINAL_DROPS.md. Python 3.10+, assertions on."""
from collections import Counter, defaultdict
from itertools import chain


def theta(j):
    return [(j+i, j+h) for a in range(1, 4)
            for i, h in ((0, a), (a, a+3), (a+3, 7))]


def bases():
    # Right theta sites A,a,c,q,b,d,f,B,u = 0,...,8.
    return [
        (13, [(i, (i+1)%12) for i in range(12)]+[(2,12)],
         [(-1, 1), (3, 5), (6, 8), (7, 12), (9, 11), (10, 12)],
         [-1, 1, 2, 3, 5, 6, 8, 7, 12, 10, 9, 11, 0], None),
        (9, theta(0)+[(8, 3)],
         [(-1, 0), (1, 8), (8, 5), (2, 6), (4, 3)],
         [-1, 0, 2, 6, 7, 5, 8, 1, 4, 3],
         ([-1, 0, 2, 6, 7, 5, 8, 3, 4, 1], 8))
    ]


def pair(i,j):
    return tuple(sorted((i,j)))


def pairs(p):
    return {pair(a,b) for a,b in zip(p, p[1:])}


def graph(edges):
    g = defaultdict(set)
    for i,j in edges:
        assert i != j and i not in g[j]
        g[i].add(j)
        g[j].add(i)
    return g


def check_bases(left, right):
    # Traverse the prescribed wire sets directly, including both possibilities
    # for the far end of a broken wire having been visited or omitted.
    for n,e,w,_,_ in (left, right):
        g = graph(e+w)
        full, escapes = Counter(), Counter()
        def visit(v, seen, remaining):
            miss = n+1-len(seen)
            if not remaining:
                full[miss] += 1
            if len(remaining) == 1 and v in next(iter(remaining)):
                escapes[miss] += 1
            for u in g[v]-seen:
                visit(u, seen|{u}, remaining-{pair(u,v)})
        visit(-1, {-1}, {pair(*edge) for edge in w})
        print('base', n, 'rooted paths', sorted(full.items()),
              'escapes', sorted(escapes.items()))
        assert min(full) == min(escapes) == int(n==13)
    ordinary = left[1]+[(i+13,j+13) for i,j in right[1]]+[(12, 21)]
    g = graph(ordinary)
    def lengths(start, end, banned=()):
        def walk(v,p):
            if v == end:
                yield len(p)-1
            else:
                for u in g[v]-p-set(banned):
                    yield from walk(u,p|{u})
        return sorted(walk(start,{start}))
    assert lengths(0,4) == [4,8]
    assert lengths(0,16,(4,)) == [5]
    assert lengths(4,16,(0,)) == [5]
    assert lengths(0,16) == [5,13] and lengths(4,16) == [5,13]


def amplify(data):
    n,e,w,p,escape = data
    edges, wires, prefix = e[:], [], [-1]
    incidence = {}
    for a,b in w:
        for v,u in ((a,b),(b,a)):
            if v == -1:
                continue
            edges.extend(theta(n))
            edges.append((v,n+3))
            wires.extend([(prefix[-1],n), (n+1,n+5), (n+2,n+6)])
            prefix.extend(n+i for i in (0,2,6,7,5,1,4))
            incidence[v,u] = n+3
            n += 8
    for a,b in w:
        wires.append((prefix[-1] if a == -1 else incidence[a,b], incidence[b,a]))
    def lift(path):
        out = prefix[:]
        for a,b in zip(path, path[1:]):
            if (b,a) in incidence:
                if a != -1:
                    out.append(incidence[a,b])
                out.append(incidence[b,a])
            out.append(b)
        return out
    if escape:
        old,far = escape
        near = old[-1]
        escape = (lift(old)+[incidence[near,far]], incidence[far,near])
    return n,edges,wires,lift(p),escape


def audit(t,left,right):
    for side,(n,e,w,p,escape) in enumerate((left,right)):
        g = graph(e+w)
        assert p[0] == -1 and p[-1] == (0,3)[side]
        assert len(set(p)) == len(p)
        assert set(range(-1,n))-set(p) == (set() if side else {4})
        wire_set = {pair(i,j) for i,j in w}
        unit_set = {pair(i,j) for i,j in e}
        assert wire_set <= pairs(p) <= wire_set | unit_set
        if escape:
            path,far = escape
            assert path[0] == -1 and len(set(path)) == len(path) == n+1-t
            traversed = pairs(path)
            assert traversed <= unit_set | wire_set
            assert wire_set-traversed == {pair(path[-1],far)}
        if t:
            assert len(set(chain.from_iterable(w))) == 2*len(w)
        if side==0:
            unit = graph(e)
            color = {0:1}
            todo = [0]
            while todo:
                i = todo.pop()
                for j in unit[i]:
                    if j not in color:
                        color[j] = -color[i]
                        todo.append(j)
                    assert color[j] == -color[i]
            assert len(color) == n and sum(color.values()) == -1
            assert sum(color[i] for pair0 in w for i in pair0 if i!=-1) == -5
        for i in range(n):
            d = len(g[i])+int(i==(12,8)[side])
            if side == 0 and i in (0,4):
                assert d == 2 and all(len(g[u]) == 3 for u in g[i])
            else:
                assert 3 <= d <= 4
                if side==0 and i<12:
                    assert d == 3
    N = left[0]+right[0]
    W = len(left[2])+len(right[2])-1
    E = len(left[1])+len(right[1])+1
    assert 3*(N-22) == 80*(7**t-1)
    assert W == 10*7**t and 3*(E-24) == 100*(7**t-1)
    if t:
        P = 1 << (2048*49**t-1).bit_length()
        M = 1 << (34*7**t-1).bit_length()
        C = P+2 - N - (W-1)*(M-1)
        assert C > P//2 and M > E and min(M,C)-1 > t
        length = N+(W-1)*(M-1)+(C-1)-2
        assert length == P-1 and length-t+(t+1) == P
        print('t', t, 'sites', N, 'wires', W, 'P', P, 'M', M, 'C', C)


if __name__ == '__main__':
    l,r = bases()
    check_bases(l,r)
    audit(0,l,r)
    for t in range(1,5):
        l,r = amplify(l),amplify(r)
        audit(t,l,r)
