"""Every third face at a balanced triangle contact also has type F1."""

from itertools import combinations, product

from check import check_new, getcores, passes, possibilities, require


def insert(g, a, b, length):
    p = [a] + list(range(len(g), len(g) + length - 1)) + [b]
    g.extend(set() for _ in range(length - 1))
    for u, v in zip(p, p[1:]):
        g[u].add(v)
        g[v].add(u)
    return p


def pairings(g, first, second):
    h = [row.copy() for row in g]
    path = insert(h, *first)
    a, b, n = second
    for k in (1, 3):
        for i, j in product(range(1, 7 - k), repeat=2):
            for sign in (-1, 1):
                u, v = [path[i], path[i + k]][::sign]
                if check_new(h, [(a, u, j), (v, b, n - k - j)]):
                    yield k, i, j, sign


def further_contacts(owner, path, joined):
    # Positions start at zero at the end of the original three-edge run.
    ids = frozenset({owner})
    for i in ((1, 5) if joined else (1, 3, 5)):
        for length in (1, 3):
            yield ids, path[i : i + 2], length, "or"
    if not joined:
        for i in (1, 3):
            yield ids, path[i : i + 4], 3, "or"
            yield ids, path[i + 1 : i + 3], 1, "or"


def run():
    # Up to relabeling, a balanced XXX triangle with equal gaps is unique.
    g, records = next(
        getcores("XXX", (1, 1, 1), [[0, 5], [0, 2], [2, 4]], ((4, 4),) * 3)
    )
    require(passes(g, records, 3) == 2, "base")
    arcs = [(p[0], p[-1], 7) for a, p, t, c in records if len(a) == 2]
    require(len(arcs) == 3, arcs)
    for i, j in combinations(range(3), 2):
        opts = list(pairings(g, arcs[i], arcs[j]))
        require(opts == [(1, 3, 3, 1 if j - i == 1 else -1)], opts)

    for joined in (False, True):
        h = [row.copy() for row in g]
        x = insert(h, *arcs[0])
        y = insert(h, *arcs[1])
        if joined:
            a, b, _ = arcs[2]
            z = insert(h, a, y[3], 3) + insert(h, y[4], b, 3)
        else:
            z = insert(h, *arcs[2])

        # Only one contact is possible on the three original faces combined.
        other = [(frozenset({0}), p, t, c) for a, p, t, c in records if len(a) == 1]
        other.extend(further_contacts(2, y, joined))
        other.extend(further_contacts(3, z, joined))
        for start in (1, 3):
            target = (frozenset({1}), x[start : start + 4], 3, "must")
            ways = list(possibilities(h, [target] + other, 4, 0))
            require(not ways, ways)
            print(
                "third faces joined",
                joined,
                "wide run starts at",
                start,
                "extensions",
                len(ways),
            )


if __name__ == "__main__":
    run()
