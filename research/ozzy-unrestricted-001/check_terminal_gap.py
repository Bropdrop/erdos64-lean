"""Finite checks of the prescribed-edge conclusion and shortest control."""
from itertools import combinations
if not __debug__:
    raise RuntimeError("Run without -O")

def verify(g):
    for deleted in combinations(g, 2):
        seen = {next(v for v in g if v not in deleted)}
        queue = list(seen)
        while queue:
            for v in g[queue.pop()] - seen - set(deleted):
                seen.add(v)
                queue.append(v)
        assert len(seen) == len(g)-2
    result = {}
    for u in g:
        for v in g[u]:
            if u >= v:
                continue
            ls = set()
            def search(x, path):
                if x == v:
                    ls.add(len(path)-1)
                    return
                for y in g[x] - path:
                    if x != u or y != v:
                        search(y, path | {y})
            search(u, {u})
            assert 3 not in ls
            assert any(max(ls) < 2*p < 2*max(ls) for p in ls)
            result[u,v] = sorted(ls)
    print(len(g), "vertices,", len(result), "edges, all passed")
    return result

def edge(u,v):
    g.setdefault(u, set()).add(v)
    g.setdefault(v, set()).add(u)

g = {}
for i in range(5):
    edge(i,(i+1)%5)
    edge(i,i+5)
    edge(i+5,(i+2)%5+5)
verify(g)
for v,w in zip(sorted(g.pop(0)), [0,10,11]):
    g[v].remove(0)
    edge(v,w)
edge(0,10)
edge(10,11)
edge(11,0)
example = verify(g)[0,10]
assert min(example) == 2 and 3 not in example
print("Shortest-control lengths", example)
