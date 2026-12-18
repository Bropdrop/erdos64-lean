"""Independent path tests for the one-edge and long-ear claims, stdlib only."""
import json
from collections import Counter
from itertools import combinations
from pathlib import Path

BASES = Path(__file__).resolve().parents[1] / "boundary004" / "base_certificates.json"


def graph(*walks):
    g = {}
    for p in walks:
        for a,b in zip(p,p[1:]):
            assert a != b
            g.setdefault(a,set()).add(b)
            g.setdefault(b,set()).add(a)
    return g


def paths(g, x, y):
    stack = [(x,)]
    while stack:
        p = stack.pop()
        if p[-1] == y:
            yield p
        else:
            stack.extend(p + (z,) for z in g[p[-1]].difference(p))


def cycle_lengths(g):
    return {len(p) for x in g for y in g[x] if x < y for p in paths(g,x,y) if len(p) > 2}


def edges(path):
    return {frozenset(e) for e in zip(path,path[1:])}


def check_pairs():
    # Two paths x-a-m-b-y and x-c-n-d-y. Fix distinct x,y,a,b,c,d.
    # Enumerate all possible equalities involving the two middle vertices.
    x,y,a,b,c,d = range(6)
    stats = Counter()
    for m in (c,d,6):
        for n in (a,b,6) + ((7,) if m == 6 else ()):
            stats["unions"] += 1
            g = graph((x,a,m,b,y),(x,c,n,d,y))
            if cycle_lengths(g) & {4,8}:
                stats["cycle"] += 1
            elif max(len(g[z]) for z in (a,b,c,d)) > 3:
                stats["overfull"] += 1
            else:
                assert len(g) == 6 and sum(3-len(g[z]) for z in (a,b,c,d)) <= 2
                stats["cut"] += 1
    assert stats["unions"] == 10
    print("Four-edge path pairs", dict(stats))

    # Bead H7 has one more unit of deficit than the minimum permits.
    g = graph("vacv","wbdw","ab","cud")
    assert cycle_lengths(g) == {3,5,6,7}
    assert sum(max(0,3-len(q)) for q in g.values()) == 3
    for x,y in combinations("vwu",2):
        ps = [p for p in paths(g,x,y) if len(p) in (3,5)]
        assert not set.intersection(*(edges(p) for p in ps))
        print("H7",x,y,["".join(p) for p in ps])
    assert not g["v"] & g["w"]

    # Two internal deletions may block every return at a three-edge cut.
    h = graph((0,1,2,0),(0,3),(1,4),(2,5))
    assert all(len(h[z]) == 3 for z in range(3))
    assert cycle_lengths(h) == {3}
    for e in (0,2):
        h[e].remove(1)
        h[1].remove(e)
    assert [len(p)-1 for x,y in combinations(range(3,6),2) for p in paths(h,x,y)] == [3]


def region_tests(g, limit=9):
    # Connected sets from each root. Each layer is deduplicated.
    layer = {frozenset([i]) for i in g}
    stats = Counter()
    for size in range(1,limit+1):
        for k in layer:
            cut = {(i,j) for i in k for j in g[i]-k}
            internal = {frozenset((i,j)) for i in k for j in g[i]&k}
            # List every return until the common edge set is empty.
            # For these local tests the bases have no 4- or 8-cycle.
            common = internal | {frozenset(e) for e in cut}
            todo = [(j,i) for i,j in cut]
            while common and todo:
                p = todo.pop()
                for z in g[p[-1]].difference(p):
                    if z not in k:
                        if len(p) in (2,4,8):
                            common &= edges(p+(z,))
                    elif len(p) < 8:
                        todo.append(p+(z,))
            assert not common, (k,common)
            stats["regions"] += 1
            stats["interior"] += len(internal)
            stats["boundary"] += len(cut)
        if size < limit:
            layer = {k | {w} for k in layer for v in k for w in g[v]-k}
    return stats


def main():
    if not __debug__:
        raise ValueError("Run without -O")
    check_pairs()
    total = Counter()
    for base in json.loads(BASES.read_text())["bases"]:
        g = graph(*base["edges"])
        assert all(len(s) == 3 for s in g.values())
        for x in g:
            todo = [(x,)]
            while todo:
                p = todo.pop()
                assert len(p) not in (4,8) or x not in g[p[-1]]
                if len(p) < 8:
                    todo.extend(p+(y,) for y in g[p[-1]].difference(p))
        total.update(region_tests(g))
    print("All four bases",dict(total))
    assert total == {"regions": 37771, "boundary": 350347, "interior": 282514}


if __name__ == "__main__":
    main()
