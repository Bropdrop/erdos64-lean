"""Check the matching of double links and simplicity after merging. See README.md."""

from collections import Counter
from functools import lru_cache
from itertools import combinations


def require(test, item):
    if not test:
        raise ValueError(item)


BALANCED = ((1, 1, -1), (6, 6, -1))
UNBALANCED = ((0, 2, -1), (2, 5, -1))


def join(left, right, links):
    """Identify the listed marks. All remaining vertices stay separate."""
    f, m = left
    h, n = right
    shift = max(max(face) for face in f) + 1
    image = {x: shift + x for face in h for x in face}
    used = set()
    for i, j, s in links:
        require((0, i) not in used and (1, j) not in used, links)
        used.update(((0, i), (1, j)))
        image.update(zip(n[j], m[i][::s]))
    faces = f + [[image[x] for x in face] for face in h]
    marks = [mark for i, mark in enumerate(m) if (0, i) not in used]
    marks += [
        (image[x], image[y]) for j, (x, y) in enumerate(n) if (1, j) not in used
    ]
    return faces, marks


@lru_cache(None)
def block(k):
    if k == "O":
        return [list(range(10))], [(i, i + 1) for i in range(0, 10, 2)]
    if k == "T":
        faces = [[0, 1, 2, 3] + list(range(i, i + 6)) for i in (4, 10)]
        marks = [(1, 2)] + [(i, i + 1) for i in range(4, 16, 2)]
        return faces, marks
    require(k in ("B", "U"), k)
    return join(block("T"), block("T"), BALANCED if k == "B" else UNBALANCED)


def graph(faces):
    g = [set() for _ in range(max(max(f) for f in faces) + 1)]
    for f in faces:
        for i, x in enumerate(f):
            y = f[i - 1]
            g[x].add(y)
            g[y].add(x)
    return g


@lru_cache(None)
def paths(k, i, j, avoid=None):
    """All simple paths between marks i and j avoiding their other endpoints."""
    faces, marks = block(k)
    g = graph(faces)
    first, last = marks[i], marks[j]
    result = set()

    def visit(v, d, used):
        if v in last:
            result.add((x, last.index(v), d))
            return
        for w in g[v]:
            if not (used >> w) & 1:
                visit(w, d + 1, used | (1 << w))

    removed = 0 if avoid is None else sum(1 << v for v in marks[avoid])
    for x, start in enumerate(first):
        visit(start, 0, removed | (1 << start) | (1 << first[1 - x]))
    return sorted(result)


def compatible(k, h, a, b):
    i, j, s = a
    u, v, t = b
    if i == u or j == v:
        return False
    for x, y, p in paths(k, i, u):
        for c, d, q in paths(h, j, v):
            n = p + q + (x ^ c ^ (s == -1)) + (y ^ d ^ (t == -1))
            if n < 10 or n == 16:
                return False
    return True


def cycle32(faces):
    """Return one simple 32-cycle on the exact union, if any."""
    g = graph(faces)

    def walk(path, seen):
        v = path[-1]
        if len(path) == 32:
            return path if root in g[v] else None
        for w in g[v]:
            if w > root and not (seen >> w) & 1:
                found = walk(path + [w], seen | (1 << w))
                if found:
                    return found

    for root in range(len(g)):
        found = walk([root], 1 << root)
        if found:
            return found


def verify(k, h, expected):
    a, b = block(k), block(h)
    links = [
        (i, j, s)
        for i in range(len(a[1]))
        for j in range(len(b[1]))
        for s in (-1, 1)
    ]
    neighbors = {x: set() for x in links}
    for x, y in combinations(links, 2):
        if compatible(k, h, x, y):
            neighbors[x].add(y)
            neighbors[y].add(x)

    def cliques(chosen, options):
        if len(chosen) >= 2:
            yield chosen
        for x in options:
            keep = [y for y in options if y > x and y in neighbors[x]]
            yield from cliques(chosen + [x], keep)

    counts = Counter()
    for c in cliques([], links):
        faces, _ = join(a, b, c)
        cycle = cycle32(faces)
        require(cycle is not None, ("survivor", k, h, c))
        edges = {frozenset((v, f[i - 1])) for f in faces for i, v in enumerate(f)}
        require(len(cycle) == len(set(cycle)) == 32, cycle)
        require(all(frozenset((v, cycle[i - 1])) in edges for i, v in enumerate(cycle)), cycle)
        counts[len(c)] += 1
    require(dict(counts) == expected, (k, h, counts))
    print(k + h, "links", len(links), "32-cycle witnesses by clique order", sorted(counts.items()))


if __name__ == "__main__":
    for types, expected in [
        ("OB", {}), ("OU", {}), ("TB", {2: 404}), ("TU", {2: 72}),
        ("BB", {2: 1708, 3: 96}), ("BU", {2: 32}), ("UU", {2: 96}),
    ]:
        verify(*types, expected)
