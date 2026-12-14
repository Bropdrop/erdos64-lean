"""Exact finite boundary certificate for the packet 067 unequal-arm control."""
from itertools import combinations


def fragment():
    g = []
    def edge(a, b):
        assert a != b and b not in g[a]
        g[a].add(b)
        g[b].add(a)
    def ring(n):
        a = len(g)
        g.extend(set() for _ in range(n))
        for i in range(n):
            edge(a+i, a+(i+1)%n)
        return a
    x, y = ring(7), ring(7)
    for i, arm in enumerate([[(5,1)]]*3 + [[(5,1),(5,1),(7,2)]]):
        prev = x + (0,1,3,5)[i]
        for n,d in arm:
            a = ring(n)
            edge(prev, a)
            prev = a+d
        edge(prev, y+(0,2,5,6)[i])
    return g


def dyadic(n):
    return n >= 4 and n & (n-1) == 0


def cycles(g):
    lengths = set()
    for root in range(len(g)):
        def dfs(v, used, d):
            for w in g[v]:
                if w == root and d >= 2:
                    lengths.add(d+1)
                elif w > root and not (used >> w) & 1:
                    dfs(w, used | (1 << w), d+1)
        dfs(root, 1 << root, 0)
    return lengths


def terminal_paths(g, ports):
    # Every simple path starting at a port, without a length cutoff.
    paths = {}
    pset = set(ports)
    for a in ports:
        stack = [(a, 1 << a, (a,))]
        while stack:
            v, used, route = stack.pop()
            if v in pset and v > a:
                paths.setdefault((a,v), {}).setdefault(len(route)-1, route)
            for w in g[v]:
                if not (used >> w) & 1:
                    stack.append((w, used | (1 << w), route+(w,)))
    assert set(paths) == set(combinations(ports, 2))
    return paths


def main():
    g = fragment()
    assert len(g) == 46
    assert all(len(row) in (2,3) for row in g)
    ports = [i for i,row in enumerate(g) if len(row)==2]
    assert len(ports) == 26
    old = cycles(g)
    assert old == {5,7,9,11,12,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,33,34,36,39,42}
    assert not any(map(dyadic,old))
    paths = terminal_paths(g,ports)
    expect = {1:[],2:[(32,43)],3:[(42,45)],4:[(10,11)],5:[],6:[],7:[],8:[],9:[(16,17),(17,18),(26,27),(27,28)],10:[(16,18),(26,28)],11:[],12:[]}
    ncert = 0
    for ell, wanted in expect.items():
        allowed = []
        for (a,b), by_length in sorted(paths.items()):
            if ell == 1 and b in g[a]:
                continue  # an existing edge cannot be added in a simple graph
            witness = next((p for d,p in sorted(by_length.items()) if dyadic(d+ell)),None)
            if witness is None:
                allowed.append((a,b))
                # A single exterior path is an exact negative control.
                h = [set(row) for row in g] + [set() for _ in range(ell-1)]
                route = (a,) + tuple(range(len(g),len(h))) + (b,)
                for u,v in zip(route,route[1:]):
                    h[u].add(v); h[v].add(u)
                assert not any(map(dyadic, cycles(h)))
            else:
                assert witness[0]==a and witness[-1]==b
                assert len(set(witness))==len(witness)
                assert all(v in g[u] for u,v in zip(witness,witness[1:]))
                assert dyadic(len(witness)-1+ell)
                ncert += 1
        assert allowed == wanted, (ell,allowed)
        print(ell, len(allowed), allowed)
    assert ncert == 3877, ncert
    print('ports',len(ports),'terminal pairs',len(paths),'positive witnesses',ncert)

if __name__ == '__main__':
    main()
