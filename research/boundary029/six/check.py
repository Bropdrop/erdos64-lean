"""Force both outside wide faces together for the exceptional six-face circuit."""
from itertools import product

WIDTH = (1, 3, 1, 1, 1, 3)
SHORT = (1, 1, 1, 4, 4, 1)


def require(ok, data):
    if not ok:
        raise ValueError(data)


def core(b, width=WIDTH, short=SHORT):
    paths = []
    n = 0
    for w in width:
        paths.append(list(range(n, n+w+1)))
        n += w+1
    for i, d in enumerate(short):
        h = (i-1) % 6
        for a, length in enumerate((d, 10-width[h]-width[i]-d)):
            left = paths[h][width[h]*(a ^ ((b >> h) & 1))]
            right = paths[i][width[i]*a]
            paths.append([left, *range(n, n+length-1), right])
            n += length-1
    require(n == 44, n)
    return paths


def graph(paths):
    g = {}
    for p in paths:
        for x, y in zip(p, p[1:]):
            if x == y or y in g.get(x, ()):
                return None
            g.setdefault(x, []).append(y)
            g.setdefault(y, []).append(x)
    return g if all(len(row) <= 3 for row in g.values()) else None


def valid(paths):
    g = graph(paths)
    if g is None:
        return False

    def search(root, v, seen, size):
        for w in g[v]:
            if w == root and size >= 3:
                if size < 10 or size in (16, 32):
                    return False
            elif w > root and not ((seen >> w) & 1) and size < 32:
                if not search(root, w, seen | (1 << w), size+1):
                    return False
        return True

    return all(search(v, v, 1 << v, 1) for v in g)


def sites(g):
    for x in g:
        if len(g[x]) != 2:
            continue
        for u in g[x]:
            if u > x and len(g[u]) == 2:
                yield [x, u]
            for v in g[u]:
                if v == x:
                    continue
                for y in g[v]:
                    if y > x and y != u and len(g[y]) == 2:
                        yield [x, u, v, y]


def options(base, x):
    # The specified wide run has vertices x, x+1, x+2, x+3.
    single = [[x, *range(44, 50), x+3]]
    if valid(base + single):
        yield (), single
    for y in sites(graph(base)):
        if set(y).intersection(range(x, x+4)):
            continue
        gap = 8-len(y)
        for c, d in ((y[0], y[-1]), (y[-1], y[0])):
            for first in range(1, gap):
                paths = [[x, *range(44, 43+first), c],
                         [x+3, *range(43+first, 42+gap), d]]
                if valid(base + paths):
                    yield y, paths


def unique(row, ends):
    require(len(row) == 1, row)
    y, paths = row[0]
    require(len(y) == 4 and (y[0], y[-1]) == ends, y)
    paths = sorted(paths, key=len)
    require(list(map(len, paths)) == [2, 4], paths)
    return paths


def main():
    placements = []
    for b in range(64):
        if b.bit_count() % 2:
            continue
        base = core(b)
        if not valid(base):
            continue
        rows = {x: list(options(base, x)) for x in (16, 40, 20, 24)}
        for x, y in product((16, 40), (20, 24)):
            if not rows[x] or not rows[y]:
                continue
            p = unique(rows[x], (28, 31))
            q = unique(rows[y], (36, 39))
            placements.append((b, x, y))
            s, a, c, t = q[1]
            require((a, c) == (44, 45), q)
            require(not valid(base+p+[q[0], [s, 46, 47, t]]), (b, p, q))
            for i, j in ((a, c), (c, a)):
                # Reuse the edge 44--45 already present in p.
                require(not valid(base+p+[q[0], [s, i], [j, t]]), (b, p, q, i))
    print("individually possible pairs", placements)
    require(len(placements) == 8, placements)
    print("simultaneous placements rejected", 3*len(placements))

    # The second exceptional width pattern has no viable extra wide run.
    second = []
    for b in range(64):
        if b.bit_count() % 2:
            continue
        base = core(b, (1, 1, 3, 1, 1, 3), (1, 4, 1, 1, 4, 1))
        if not valid(base):
            continue
        second.append(b)
        for x in (16, 40, 26, 30):
            require(not list(options(base, x)), (b, x))
    require(len(second) == 12, second)
    print("second pattern, all extra wide runs excluded", second)


if __name__ == '__main__':
    main()
