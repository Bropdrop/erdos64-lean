"""Local models with the two surviving balanced incidence circuits."""

from collections import Counter
from itertools import combinations


def demand(ok, message):
    if not ok:
        raise ValueError(message)


def cycles(g):
    def walk(p):
        for v in g[p[-1]]:
            if v == p[0] and len(p) >= 3 and p[1] < p[-1]:
                yield p
            elif v > p[0] and v not in p:
                yield from walk(p + [v])

    for start in range(len(g)):
        yield from walk([start])


def inspect(core, overlaps):
    m = len(core)
    # Check balance by alternating color from position zero on each face.
    parity = 0
    for i, face in enumerate(core):
        nxt = core[(i + 1) % m]
        shared = set(face) & set(nxt)
        v = min(shared)
        parity += face.index(v) + nxt.index(v)
    demand(parity % 2 == 0, parity)
    fresh = max(max(face) for face in core) + 1
    faces = core.copy()
    for p in overlaps:
        faces.append(p + list(range(fresh, fresh + 10 - len(p))))
        fresh += 10 - len(p)

    g = [set() for _ in range(fresh)]
    mult = Counter()
    turns = [Counter() for _ in g]
    for face in faces:
        demand(len(face) == len(set(face)) == 10, face)
        for i, x in enumerate(face):
            y = face[(i + 1) % 10]
            g[x].add(y)
            g[y].add(x)
            mult[tuple(sorted((x, y)))] += 1
            turns[x][frozenset((face[i - 1], y))] += 1
    demand(set(mult.values()) <= {1, 2, 3}, mult)
    for x, adj in enumerate(g):
        demand(len(adj) in (2, 3), x)
        if len(adj) == 2:
            demand(list(turns[x].values()) == [1], x)
        else:
            values = sorted(turns[x][frozenset(pair)] for pair in combinations(adj, 2))
            demand(values in ([0, 1, 1], [0, 1, 2]), (x, values))

    frontier = {x for x, adj in enumerate(g) if len(adj) == 2}
    pairs = []
    while frontier:
        end = next((x for x in frontier if len(g[x] & frontier) == 1), None)
        demand(end is not None, frontier)
        (partner,) = g[end] & frontier
        pairs.append((end, partner))
        frontier.difference_update((end, partner))
    lengths = Counter(map(len, cycles(g)))
    demand(min(lengths) == 10 and lengths[10] == 6 == len(faces), lengths)
    demand(all(n % 8 != 0 for n in lengths), lengths)
    print(
        m,
        "faces on circuit,",
        len(g),
        "vertices,",
        len(pairs),
        "frontier pairs, lengths",
        sorted(lengths),
    )


inspect(
    [
        [0, 1, 6, 7, 8, 5, 4, 9, 10, 11],
        [0, 1, 12, 13, 14, 2, 3, 15, 16, 17],
        [2, 3, 18, 19, 20, 4, 5, 21, 22, 23],
    ],
    [[11, 0, 1, 6], [14, 2, 3, 15], [20, 4, 5, 21]],
)

inspect(
    [
        [0, 1, 7, 11, 10, 6, 12, 13, 14, 15],
        [1, 0, 2, 8, 9, 3, 16, 17, 18, 19],
        [2, 8, 9, 3, 4, 5, 20, 21, 22, 23],
        [4, 5, 6, 10, 11, 7, 24, 25, 26, 27],
    ],
    [[8, 9], [10, 11]],
)
