"""Two ear checks for a three-edge region in a two-deficit minimum."""
from itertools import combinations

def lengths(g, a, b):
    def rec(x, visited):
        if x == b:
            yield len(visited) - 1
        else:
            for y in g[x] - visited:
                yield from rec(y, visited | {y})
    return set(rec(a, {a}))

def extend(g, ear):
    a, b, count = ear
    h = [s.copy() for s in g] + [set() for _ in range(count - 1)]
    p = [a, *range(len(g), len(h)), b]
    for x, y in zip(p, p[1:]):
        h[x].add(y)
        h[y].add(x)
    return h

def ears(g):
    for a, b in combinations([x for x in range(len(g)) if x not in {0,2}], 2):
        for count in range(1, 4):
            if count == 1 and b in g[a]:
                continue
            if any(count + k in {4, 8} for k in lengths(g, a, b)):
                continue
            e = (a, b, count)
            if max(lengths(extend(g,e), 0, 2)) <= 5:
                yield e

def main():
    g = [{(i-1) % 6, (i+1) % 6} for i in range(6)]
    blocked = (3, 5, 3)
    assert blocked in set(ears(g))
    for e in ears(g):
        h = extend(g, e)
        assert sum(len(neighbors) == 2 for neighbors in h) >= 4
        nxt = set(ears(h))
        print(e, 'allows', sorted(nxt))
        if e == blocked:
            assert all(a < 6 and b < 6 for a, b, _ in nxt)
        else:
            assert nxt <= {blocked}


def check_four_ports():
    # Insert the edges one at a time. Every simple cycle is counted
    # when its last edge is added, by enumerating all paths then present.
    g = [set() for _ in range(34)]
    cycles = set()

    def insert(x, y):
        assert x != y and y not in g[x]
        cycles.update(k + 1 for k in lengths(g, x, y))
        g[x].add(y)
        g[y].add(x)

    for i in range(28):
        insert(i, (i+1) % 28)
    a, b = 32, 33
    for path in [[a,b], [a,28,b], [a,29,30,31,b]]:
        for x,y in zip(path, path[1:]):
            insert(x,y)
    for i in range(4):
        insert(28+i, 7*i)
    assert all(len(g[v]) == 3 for v in range(28,34))
    assert cycles == {3,5,6,10,11,12,13,14,18,19,20,21,22,24,25,26,27,28}
    print("Four-port cycle lengths", sorted(cycles))


def sharp_twelve():
    # A 46-cycle with the three contacts of H7 at positions 0,12,29.
    g = [set() for _ in range(53)]
    cycles = set()

    def insert(x, y):
        assert x != y and y not in g[x]
        cycles.update(k + 1 for k in lengths(g, x, y))
        g[x].add(y)
        g[y].add(x)

    for i in range(46):
        insert(i,(i+1)%46)
    labels = {z:46+i for i,z in enumerate("vabcduw")}
    for path in ("vacv","wbdw","ab","cud"):
        for a,b in zip(path,path[1:]):
            insert(labels[a],labels[b])
    for x,y in zip("vwu",(0,12,29)):
        insert(labels[x],y)
    assert all(len(g[v]) == 3 for v in range(46,53))
    assert cycles == {3,5,6,7,17,18,19,20,21,22,23,24,25,33,34,35,36,37,39,40,41,42,46}
    print("Sharp gap 12, cycle lengths", sorted(cycles))


if __name__ == '__main__':
    if not __debug__:
        raise ValueError("Run without -O")
    main()
    check_four_ports()
    sharp_twelve()
