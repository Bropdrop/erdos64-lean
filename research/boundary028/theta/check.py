"""Necessary local constraints at a theta of three five-edge paths."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product


def require(ok, context):
    if not ok:
        raise ValueError(context)


def vertex(rail, i):
    return 0 if i == 0 else 13 if i == 5 else 4 * rail + i


BASE = [(vertex(r, i), vertex(r, i+1), 1) for r in range(3) for i in range(5)]
PORTS = range(1, 13)


def admissible(extra):
    """Add weighted edges one at a time and check every new simple cycle."""
    g = [[] for _ in range(16)]
    for a, b, k in BASE:
        g[a].append((b, k))
        g[b].append((a, k))
    for a, b, k in extra:
        require(a != b and k > 0, (a, b, k))

        def forbidden(v, length, seen):
            if v == b:
                return length < 10 or length in (16, 32)
            for w, d in g[v]:
                if not (seen >> w & 1) and length+d <= 32:
                    if forbidden(w, length+d, seen | (1 << w)):
                        return True
            return False

        if forbidden(a, k, 1 << a):
            return False
        g[a].append((b, k))
        g[b].append((a, k))
    return True


def shortest(x, y):
    """All shortest paths within the theta, as tuples of edge indices."""
    g = [[] for _ in range(14)]
    for j, (a, b, _) in enumerate(BASE):
        g[a].append((b, j))
        g[b].append((a, j))

    def paths(v, seen):
        if v == y:
            yield ()
            return
        for w, j in g[v]:
            if w not in seen:
                for suffix in paths(w, seen | {w}):
                    yield (j,) + suffix

    options = list(paths(x, {x}))
    d = min(map(len, options))
    return [path for path in options if len(path) == d]


def intersections(p, q):
    """All pair shapes for two exterior detours with different end pairs."""
    a, b, k = p
    c, d, length = q
    common = {a, b} & {c, d}
    if common:
        u, = common
        x, y = a+b-u, c+d-u
        # Common prefix from u to vertex 14.
        for h in range(1, min(6, k, length)):
            yield [(u, 14, h), (14, x, k-h), (14, y, length-h)]
        return
    yield [p, q]
    # Shared subpath 14--15 in either direction on the second detour.
    for h in range(1, 6):
        for r, s in product(range(1, k-h), range(1, length-h)):
            for x, y in ((c, d), (d, c)):
                yield [(a, 14, r), (14, 15, h), (15, b, k-h-r),
                       (x, 14, s), (15, y, length-h-s)]


def covers(choices, compatible):
    def extend(left, pool, selected):
        if not left:
            count = Counter(x for p in selected for x in p[:2])
            if all(min(count[x], count[y]) == 1 for x, y, _ in selected):
                yield selected
            return
        x = min(left)
        for p in sorted(pool):
            if x in p[:2]:
                pool.remove(p)
                yield from extend(left.difference(p[:2]), pool & compatible[p],
                                  selected + [p])

    yield from extend(set(PORTS), set(choices), [])


@lru_cache(None)
def matching_positions(x, y):
    # Optional common path between two nine-edge detours. Their endpoints
    # x,x+1 and y,y+1 are distinct. Record all shared vertex positions.
    p, q = (x, x+1, 9), (y, y+1, 9)
    options = []
    for shape in intersections(p, q):
        if not admissible(shape):
            continue
        if len(shape) == 2:
            options.append(())
            continue
        r, h = shape[0][2], shape[1][2]
        first, _, s = shape[3]
        options.append(tuple((r+i, s+i if first == y else 9-s-i)
                             for i in range(h+1)))
    return options


def blocked(g, x, y, k):
    # A unit step may reuse an edge. Otherwise the tested segment has
    # fresh interior vertices and requires a free incidence at both ends.
    if k == 1 and y in g[x]:
        return False
    if len(g[x]) == 3 or len(g[y]) == 3:
        return True

    def bad(v, length, seen):
        if v == y:
            return length < 10 or length in (16, 32)
        if length == 32:
            return False
        for w in g[v]:
            if not (seen >> w & 1) and bad(w, length+1, seen | (1 << w)):
                return True
        return False

    return bad(x, k, 1 << x)


def extend(paths, g):
    if len(paths) == 6:
        yield paths
        return
    start = 2 * len(paths) + 1
    fresh = 14 + 8 * len(paths)

    @lru_cache(None)
    def individually_blocked(x, y, k):
        return blocked(g, x, y, k)

    def merge(j, path, previous):
        if j < len(paths):
            q = paths[j]
            for option in matching_positions(q[0], start):
                adjusted = path.copy()
                for r, s in option:
                    if adjusted[s] != q[r]:
                        if adjusted[s] < fresh or q[r] in previous:
                            break
                        adjusted[s] = q[r]
                else:
                    if len(set(adjusted)) != 10:
                        continue
                    if len(set(adjusted).intersection(q)) != len(option):
                        continue
                    yield from merge(j+1, adjusted, previous.union(q))
            return

        # Split at all existing vertices, then test each segment alone
        # before testing it with the earlier segments already installed.
        parts = []
        last = 0
        for i in range(1, 10):
            if path[i] < fresh:
                if individually_blocked(path[last], path[i], i-last):
                    return
                parts.append((last, i))
                last = i
        h = [row.copy() for row in g]
        for a, b in parts:
            if blocked(h, path[a], path[b], b-a):
                return
            for i in range(a, b):
                x, y = path[i], path[i+1]
                h[x].add(y)
                h[y].add(x)
        yield from extend(paths + [path], h)

    yield from merge(0, [start, *range(fresh, fresh+8), start+1], set())


def six_contacts():
    g = [set() for _ in range(14+6*8)]
    for x, y, _ in BASE:
        g[x].add(y)
        g[y].add(x)
    counts = Counter()
    for paths in extend([], g):
        pairs = [(p, q) for p, q in combinations(paths, 2) if set(p).intersection(q)]
        require(len(pairs) <= 1, paths)
        for p, q in pairs:
            require((p[0]-1)//4 != (q[0]-1)//4, paths)
        counts[len(pairs)] += 1
    require(counts == {0: 1, 1: 78}, counts)
    print("Placements of six paired detours by intersecting pairs", sorted(counts.items()))


def main():
    paths = {}
    for x, y in combinations(PORTS, 2):
        routes = shortest(x, y)
        p = (x, y, 10 - len(routes[0]))
        if admissible([p]):
            paths[p] = routes
    singles = Counter(k for x, y, k in paths)
    require(singles == {9: 9, 7: 3, 6: 12, 5: 6}, singles)
    print("Detours by length", sorted(singles.items()))

    compatible = {p: set() for p in paths}
    for p, q in combinations(paths, 2):
        if any(admissible(shape) for shape in intersections(p, q)):
            compatible[p].add(q)
            compatible[q].add(p)
    counts, low = Counter(), {}
    for cover in covers(paths, compatible):
        # Count only exterior ten-cycles forced by the chosen paths.
        hits = Counter(e for p in cover for path in paths[p] for e in path)
        rails = [(x-1)//4 for x, y, k in cover if k == 9]
        a = len(rails)
        counts[a] += 1
        if a == 0:
            for p, q in combinations(cover, 2):
                require(not (set(p[:2]) & set(q[:2])), (p, q))
                require([t for t in intersections(p, q) if admissible(t)] == [[p, q]],
                        (p, q, "could overlap"))
            require(not admissible(cover), ("surviving disjoint cover", cover))
            require(all(k == 6 for _, _, k in cover) and len(cover) == 6, cover)
            continue
        n4 = sum(v >= 2 for v in hits.values())
        low[a] = min(low.get(a, 15), n4)
        require(len(set(rails)) >= min(a, 3) and a >= 2, cover)
        require(a + n4 >= 6, cover)
    require(counts == {0: 2, 2: 18, 3: 21, 4: 99, 5: 141, 6: 65}, counts)
    require(low == {2: 5, 3: 3, 4: 2, 5: 1, 6: 0}, low)
    print("Pairwise compatible covers by single-edge count", sorted(counts.items()))
    print("Both no-singleton cases excluded. Minimum forced count of edges")
    print("on at least four ten-cycles, by single-edge count", sorted(low.items()))


if __name__ == '__main__':
    main()
    six_contacts()
