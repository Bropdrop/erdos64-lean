"""Structural checks only. The triangle search is a separate executable."""
from collections import Counter
from itertools import combinations, permutations, product

if not __debug__:
    raise RuntimeError("run with assertions enabled")


# Test the normalization on arbitrary ordered Berge triangles in cyclic
# linear systems. Ignore C8/C16 temporarily so a completion must be retained.
def roots(n):
    lines = {frozenset((i, (i+1) % n, (i+3) % n)) for i in range(n)}
    at = [{line for line in lines if x in line} for x in range(n)]
    assert len(lines) == n and all(len(row) == 3 for row in at)
    assert all(len(l & r) <= 1 for l, r in combinations(lines, 2))
    for a, b, c in permutations(range(n), 3):
        if not (at[a] & at[b] and at[b] & at[c] and at[c] & at[a]):
            continue
        if at[a] & at[b] & at[c]:
            continue
        tri = [(at[u] & at[v]).copy().pop() for u, v in ((a,b), (b,c), (c,a))]
        labels = [a,b,c] + [next(iter(line - {a,b,c})) for line in tri]
        assert len(set(labels)) == 6
        extra, = at[a] - set(tri)
        labels.extend(sorted(extra - set(labels)))
        used = {*tri, extra}
        def numbers(line):
            return tuple(sorted(labels.index(v) for v in line))
        root = numbers(extra)
        assert root in ((0,4,6), (0,6,7))
        assert list(map(numbers, tri)) == [(0,1,3), (1,2,4), (0,2,5)]
        while len(used) < n:
            p = next(i for i, x in enumerate(labels) if at[x] - used)
            m = len(labels)
            missing = at[labels[p]] - used
            # Choose a target line directly. Old partners have priority.
            def key(line):
                return min([labels.index(x) for x in line if x in labels and x != labels[p]] + [m])
            chosen = min(missing, key=key)
            labels.extend(sorted(chosen - set(labels)))
            first, q, r = numbers(chosen)
            assert first == p and p < q < r < n
            assert r < m or (q < m and r == m) or (q, r) == (m, m+1)
            assert all(y < q for x,y,z in map(numbers, used) if x == p)
            assert all(len(at[labels[x]] & used) < 3 for x in (p,q,r))
            used.add(chosen)
        assert len(labels) == len(used) == n and all(row <= used for row in at)
        yield root


for n in [7, 8, 9, 11, 13, 17, 33, 34, 35, 36, 37, 38, 39]:
    by_root = Counter(roots(n))
    assert by_root
    print("side", n, "ordered triangle completions 046 / 067", by_root[0,4,6], by_root[0,6,7])
    if n == 7:
        assert set(by_root) == {(0,4,6)}
    if n >= 11:
        assert (0,6,7) in by_root

# Check the two old roots by enumerating all legal fourth blocks through 0.
fixed = [{0,1,3}, {1,2,4}, {0,2,5}]
for n in (34, 35, 36, 37, 38, 39):
    fourth = Counter()
    for i,j in combinations(range(1,n),2):
        if all(len({0,i,j} & line) <= 1 for line in fixed):
            new = [x for x in (i,j) if x >= 6]
            fourth[tuple(x if x < 6 else 6+new.index(x) for x in (i,j))] += 1
    assert fourth == {(4,6): n-6, (6,7): (n-6)*(n-7)//2}

# The earlier proof using only lines meeting all three branches breaks at
# equality. E.g. eight copies of one bit string do not force opposites.
assert 78-2*34 == 10 and 78-2*35 == 8
# Enumerate all possible 2-bit multiplicities with row/column capacities 8.
legal = []
for a,b,c,d in product(range(9), repeat=4):
    if max(a+b, c+d, a+c, b+d) <= 8 and not (a*d or b*c):
        legal.append((a,b,c,d))
assert max(map(sum,legal)) == 8 and (8,0,0,0) in legal
assert all(16+16-(v-15) > 8 for v in range(31,39))
assert 16+16-(39-15) == 8
print("two-branch test: maximum without opposites 8, required at side 35/36/38: 12/11/9")
assert (39*3*8) % 5 == 1
print("side 39 would require 936 point/ten-cycle incidences, not a multiple of 5")

# A depth-four vertex is its sequence of child choices from the root.
# Expand every ordered opposite pair into a simple physical cycle.
def path(branch, leaf):
    p = (branch, leaf//4, leaf//2 % 2, leaf % 2)
    return [p[:j] for j in range(4,0,-1)]


tested = 0
for i,j,k,l in product(range(8), repeat=4):
    if i//4 == j//4 or k//4 == l//4:
        continue
    a,b = path(0,i),path(0,j)
    c,d = path(1,k),path(1,l)
    cycle = ["X", *a, *b[-2::-1], "Y", *d, *c[-2::-1]]
    assert len(cycle) == len(set(cycle)) == 16
    for u,v in zip(cycle,cycle[1:]+cycle[:1]):
        if "X" in (u,v):
            assert a[0] in (u,v) or c[0] in (u,v)
        elif "Y" in (u,v):
            assert b[0] in (u,v) or d[0] in (u,v)
        else:
            assert u[:-1] == v or v[:-1] == u
    tested += 1
assert tested == 1024
print("physical C16 paths",tested)

# A real cubic bipartite graph at v=35, specified by a Hamilton cycle
# and these chord offsets (Harries graph). Test both parts as points.
offsets = [-29,-19,-13,13,21,-27,27,33,-13,13,19,-21,-33,29] * 5
graph = [{(i-1)%70,(i+1)%70,(i+k)%70} for i,k in enumerate(offsets)]
assert all(len(row) == 3 and all(u in graph[v] and (u+v)%2 for v in row)
           for u,row in enumerate(graph))

def short_cycles(p):
    for x in graph[p[-1]]:
        if x == p[0] and len(p) > 2 and p[1] < p[-1]:
            yield p
        elif len(p) < 10 and x > p[0] and x not in p:
            yield from short_cycles(p + [x])


def edges(p):
    assert len(p) == len(set(p))
    assert all(y in graph[x] for x,y in zip(p,p[1:]+p[:1]))
    return frozenset(tuple(sorted((x,y))) for x,y in zip(p,p[1:]+p[:1]))


short = [p for x in range(70) for p in short_cycles([x])]
assert Counter(map(len,short)) == {10:264}
ten = [set() for _ in graph]
for p in short:
    for x in p:
        ten[x].add(edges(p))
sizes = Counter()
built = set()
for x in range(70):
    tree = {x}
    layer = [[x]]
    for _ in range(4):
        layer = [p+[v] for p in layer for v in graph[p[-1]] if v not in p[-2:]]
        assert len({p[-1] for p in layer} - tree) == len(layer)
        tree.update(p[-1] for p in layer)
    branches = {b:{} for b in graph[x]}
    for p in layer:
        outside = graph[p[-1]] - tree
        assert len(outside) == 2
        for y in outside:
            assert y not in branches[p[1]]
            branches[p[1]][y] = p
    assert len(tree) == 46 and all(len(B) == 16 for B in branches.values())
    local = []
    for A,B in combinations(branches.values(),2):
        S = A.keys() & B.keys()
        sizes[len(S)] += 1
        assert len(S) >= 12
        for y in S:
            local.append(edges(A[y]+[y]+B[y][:0:-1]))
        opposites = [(y,z) for y,z in combinations(sorted(S),2)
                     if A[y][2] != A[z][2] and B[y][2] != B[z][2]]
        assert opposites
        for y,z in opposites:
            ring = [y]+A[y][:0:-1]+A[z][2:]+[z]+B[z][:0:-1]+B[y][2:]
            assert len(ring) == 16
            built.add(edges(ring))
    assert len(local) == len(set(local)) and set(local) == ten[x]
assert sum(n*t for n,t in sizes.items()) == 264*10
print("Harries graph: 70 roots, 264 ten-cycles, intersection sizes",dict(sizes),
      "distinct simple 16-cycles constructed",len(built))
