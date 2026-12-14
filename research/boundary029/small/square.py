"""The two required narrow faces on a balanced square have type F0."""

from itertools import product
from check import (
    candidates,
    check_new,
    getcores,
    graph,
    issue,
    passes,
    possibilities,
    require,
)
from triangle import insert


def bases():
    for K, H, P, D in candidates(4, 0):
        if K != "ULUL" or D != ((1, 5),) * 4 or issue(graph(H, P, D), 4):
            continue
        for g, R in getcores(K, H, P, D):
            if passes(g, R, 4) == 2:
                yield g, R


def overlap_options(g, x, arc):
    a, b, _ = arc
    for k, starts, other in [
        (3, (1, 3, 5), (1, 3, 5)),
        (1, (1, 3, 5, 7), (1, 3, 5, 7)),
        (1, (2, 4, 6), (1, 3, 5, 7)),
    ]:
        for i, j, sign in product(starts, other, (1, -1)):
            u, v = [x[i], x[i + k]][::sign]
            if check_new(g, [(a, u, j), (v, b, 9 - k - j)]):
                yield k, i, j, sign


def run():
    # Rotate so that the selected wide run, if any, belongs to the first
    # compulsory third face. Recheck uniqueness in the normalized ULUL list.
    ((g, records),) = bases()
    first, second = [
        (p[0], p[-1], 9) for owners, p, t, c in records if len(owners) == 2
    ]
    other = [r for r in records if len(r[0]) == 1]
    x = insert(g, *first)
    options = list(overlap_options(g, x, second))
    require(
        options
        == [
            (1, i, j, 1)
            for i in (2, 4, 6)
            for j in (1, 3, 5, 7)
            if i == 4 or j in (3, 5)
        ],
        options,
    )
    for k, i, j, sign in options:
        h = [row.copy() for row in g]
        insert(h, second[0], x[i], j)
        insert(h, x[i + 1], second[1], 8 - j)
        target = (frozenset({4, 5}), x[i - 1 : i + 3], 3, "must")
        # Two owners in the target, at most two additional core contacts.
        require(not any(possibilities(h, [target] + other, 4, 0)), (i, j))
    print("possible overlaps before the wide partner test", len(options), "after", 0)

    y = insert(g, *second)
    ids = frozenset({5})
    for i in (1, 3, 5, 7):
        for t in (1, 3):
            other.append((ids, y[i : i + 2], t, "or"))
    for i in (1, 3, 5):
        other.append((ids, y[i : i + 4], 3, "or"))
        other.append((ids, y[i + 1 : i + 3], 1, "or"))
    for start in (1, 3, 5):
        target = (frozenset({4}), x[start : start + 4], 3, "must")
        # At most three additional contacts on a wide face.
        require(not any(possibilities(g, [target] + other, 4, 0)), start)
        print("disjoint third faces, wide run starts at", start, "extensions", 0)


if __name__ == "__main__":
    run()
