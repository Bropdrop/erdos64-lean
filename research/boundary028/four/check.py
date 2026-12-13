"""Two further edge requests on the length-four overlap configuration."""
from collections import Counter


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def edges(path):
    return list(zip(path, path[1:]))


def graph(paths):
    g = {}
    for path in paths:
        for u, v in edges(path):
            g.setdefault(u, set()).add(v)
            g.setdefault(v, set()).add(u)
    return g


def lengths(g, u, v, seen):
    if u == v:
        yield len(seen)
        return
    for w in g[u] - seen:
        yield from lengths(g, w, v, seen | {u})


def complete(paths, faces, request):
    """Add a ten-cycle using the missing edge at request."""
    base = graph(paths)
    require(len(base[request]) == 2, request)

    def walk(g, route, added):
        start, x = route[0], route[-1]
        if len(route) == 10:
            if start in g[x]:
                yield route, added
                return
        else:
            for y in sorted(g[x] - set(route)):
                yield from walk(g, route + [y], added)

        if len(g[x]) == 3:
            return
        # A new excursion has fresh interior and known endpoints.
        for y in sorted(g):
            if len(g[y]) == 3 or (y in route and y != start):
                continue
            old = list(lengths(g, x, y, set()))
            sizes = [11-len(route)] if y == start else range(1, 11-len(route))
            for k in sizes:
                if any(n+k < 10 or n+k in (16, 32) for n in old):
                    continue
                part = [x, *range(len(g), len(g)+k-1), y]
                if y == start:
                    yield route + part[1:-1], added + [part]
                else:
                    more = added + [part]
                    yield from walk(graph(paths + more), route + part[1:], more)

    for first in sorted(base[request]):
        for route, added in walk(base, [request, first], []):
            require(len(route) == len(set(route)) == 10, route)
            if len(graph(paths + added)[request]) < 3:
                continue
            if all(len(set(route) & set(f)) in (0, 2, 5, 6) for f in faces):
                yield route, added


def main():
    stem = [0, 1, 2, 3, 4]
    p = [0, 5, 6, 7, 8, 9, 4]
    q = [0, 10, 11, 12, 13, 14, 4]
    d = [1, *range(15, 23), 2]
    e = [3, *range(23, 30), 22, 2]
    paths = [stem, p, q, d, e]
    faces = [stem + p[-2:0:-1], stem + q[-2:0:-1], d, e]
    seen = Counter()
    for route, added in complete(paths, faces, 6):
        seen['first'] += 1
        print('first', route)
        if len(graph(paths + added)[8]) == 3:
            seen['both'] += 1
            continue
        for other, _ in complete(paths + added, faces + [route], 8):
            print('second', other)
            seen['both'] += 1
    require(seen == {'first': 2}, seen)
    print('simultaneous completions', seen['both'])


if __name__ == '__main__':
    main()
