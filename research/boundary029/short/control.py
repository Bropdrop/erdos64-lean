"""The unbalanced square starting the infinite all-dtd construction."""

from collections import Counter


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def build():
    g = [set() for _ in range(16)]

    def path(x, y, length):
        for i in range(length):
            if i+1 == length:
                z = y
            else:
                z = len(g)
                g.append(set())
            require(x != z and z not in g[x], (x, z))
            g[x].add(z)
            g[z].add(x)
            x = z

    for i in range(4):
        a, b, c, d = range(4*i, 4*i+4)
        path(a, b, 1)
        path(b, c, 1)
        path(c, d, 1)
        prev = 4*((i-1) % 4)
        if i < 3:
            path(prev, c, 1)
            path(prev+3, b, 5)
            path(a, d, 7)
        else:
            path(prev, d, 1)
            path(prev+3, a, 3)
            path(b, c, 9)
    return g


def cycles(g, route):
    for y in g[route[-1]]:
        if y == route[0] and len(route) >= 3 and route[1] < route[-1]:
            yield route
        if y > route[0] and y not in route:
            yield from cycles(g, route+[y])


def main():
    g = build()
    lengths = Counter()
    for start in range(len(g)):
        for cycle in cycles(g, [start]):
            lengths[len(cycle)] += 1
    require(set(map(len, g)) <= {2, 3}, "degree")
    require(min(lengths) == 10 and lengths[10] == 8, lengths)
    require(all(n % 4 for n in lengths), lengths)
    print("vertices", len(g), "cycles", sum(lengths.values()))
    print("lengths", sorted(lengths))
    print("ten-cycles", lengths[10])


if __name__ == "__main__":
    main()
