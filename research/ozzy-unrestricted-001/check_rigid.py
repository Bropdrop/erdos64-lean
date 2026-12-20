"""Finite checks for RIGID.md. Python 3.10+, assertions on."""
from collections import Counter, defaultdict
from itertools import chain


def theta(j):
    return [(j+i, j+h) for a in range(1, 4)
            for i, h in ((0, a), (a, a+3), (a+3, 7)) if (i,h) != (0,3)]


def bases():
    return [
        (12, [(i, (i+1)%12) for i in range(12)],
         [(-1,3), (1,5), (6,8), (7,10), (9,11)],
         [-1,3,2,1,5,6,8,7,10,9,11,0], None),
        (10, [(i, (i+1)%10) for i in range(10)],
         [(-1,3), (1,6), (2,7), (4,9), (5,8)],
         [-1,3,4,9,0,1,6,5,8,7,2],
         ([-1,3,2,7,6,1,0,9,8,5,4],9))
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
        full, escapes, endpoints = Counter(), Counter(), Counter()
        def visit(v, seen, remaining):
            miss = n+1-len(seen)
            if not remaining:
                full[miss] += 1
                endpoints[v] += 1
            if len(remaining) == 1 and v in next(iter(remaining)):
                escapes[miss] += 1
            for u in g[v]-seen:
                visit(u, seen|{u}, remaining-{pair(u,v)})
        visit(-1, {-1}, {pair(*edge) for edge in w})
        print('base', n, 'rooted paths', sorted(full.items()),
              'escapes', sorted(escapes.items()))
        print('endpoints', sorted(endpoints.items()))
        assert sorted(endpoints) == ([0,6,7,8,9,10,11] if n==12 else [2,4,6,7,8])
        assert escapes[min(escapes)] == (3 if n==12 else 2)
        assert min(full) == min(escapes) == int(n==12)
        # Independent check of all cycle-edge subsets with the prescribed degrees.
        words = []
        bridge = 2 if n==12 else 0
        for mask in range(1 << n):
            bits = format(mask, '0%db' % n)
            used = w+[edge for edge,b in zip(e,bits) if b == '1']
            h = graph(used)
            if any(len(h[v]) not in ((1,) if v==bridge else (0,2))
                   for v in range(n)):
                continue
            reached = {-1}
            todo = [-1]
            while todo:
                v = todo.pop()
                for j in h[v]-reached:
                    reached.add(j)
                    todo.append(j)
            extra = [v for v in range(n) if h[v] and v not in reached]
            assert extra
            words.append((bits,extra))
        assert len(words)==2
        print(words)
    ordinary = left[1]+[(i+12,j+12) for i,j in right[1]]+[(2, 12)]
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
    assert lengths(0,14,(4,)) == [5,11]
    assert lengths(4,14,(0,)) == [5,11]
    assert lengths(0,14) == [5,11,13,19] and lengths(4,14) == [5,11,13,19]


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
        assert p[0] == -1 and p[-1] == (0,2)[side]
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
            assert len(color) == n and sum(color.values()) == 0
            assert sum(color[i] for pair0 in w for i in pair0 if i!=-1) == -3
        for i in range(n):
            d = len(g[i])+int(i==(2,0)[side])
            if side == 0 and i in (0,4):
                assert d == 2 and all(len(g[u]) == 3 for u in g[i])
            else:
                assert d == 3

    N = left[0]+right[0]
    W = len(left[2])+len(right[2])-1
    E = len(left[1])+len(right[1])+1
    assert N==24*7**t-2
    assert W == 9*7**t and E == 27*7**t-4
    if t:
        P = 1 << (1024*49**t-1).bit_length()
        M = 1 << (27*7**t-1).bit_length()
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
