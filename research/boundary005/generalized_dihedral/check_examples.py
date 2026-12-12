#!/usr/bin/env python3
"""Two explicit normalized 13-sheet K4 covers. No third-party dependencies."""

from itertools import product

SHEETS = tuple(range(13))
P = tuple(-x % 13 for x in SHEETS)
Q = tuple((1 - x) % 13 for x in SHEETS)


def compose(g, h):
    return tuple(g[x] for x in h)


def power(g, n):
    result = SHEETS
    for _ in range(n):
        result = compose(g, result)
    return result


def cycles(*words):
    result = list(SHEETS)
    for word in words:
        for u, v in zip(word, word[1:] + word[:1]):
            result[u] = v
    return tuple(result)


def verify_generators(group, r):
    for g in (P, Q, r):
        assert tuple(sorted(g)) == SHEETS and power(g, 2) == SHEETS
    s = compose(Q, P)
    assert s == cycles(SHEETS)
    t = compose(r, s)
    if group == "A13":
        assert all(sum(g[x] > x for x in SHEETS) == 6 for g in (P, Q, r))
        assert t == cycles((0, 8, 12, 3, 4, 11, 9, 6, 2), (1, 7), (5, 10))
        d = power(t, 9)
        conjugate = compose(compose(power(s, 2), d), power(s, 11))
        assert power(compose(d, conjugate), 2) == cycles((1, 12, 7))
        assert {r[P[x]] for x in (1, 12, 7)} == {8, 9, 10}
    else:
        assert group == "S13"
        assert t == cycles((0, 8, 2), (1, 9, 10, 11, 12, 3, 7), (4, 6))
        assert power(t, 21) == cycles((4, 6))


def cover(r):
    neighbors = {v: set() for v in product(range(4), SHEETS)}
    for i, j, g in ((0, 1, SHEETS), (0, 2, SHEETS), (0, 3, SHEETS),
                    (1, 2, P), (1, 3, Q), (2, 3, r)):
        for x in SHEETS:
            u, v = (i, x), (j, g[x])
            neighbors[u].add(v)
            neighbors[v].add(u)
    assert len(neighbors) == 52
    assert all(len(adj) == 3 and v not in adj for v, adj in neighbors.items())
    return neighbors


def check_paths(neighbors, path):
    if len(path) in (4, 8):
        assert path[0] not in neighbors[path[-1]], path
    if len(path) < 8:
        for v in neighbors[path[-1]]:
            if v > path[0] and v not in path:
                check_paths(neighbors, path + [v])


def verify(group, r, sheets):
    verify_generators(group, r)
    neighbors = cover(r)
    for start in neighbors:
        check_paths(neighbors, [start])
    a, b, c, d, e, f = sheets
    assert (P[a], Q[b], r[c], P[d], Q[e], r[f]) == (b, c, d, e, f, a)
    assert a != d
    witness = [(0, a), (1, a), (2, b), (0, b), (1, b), (3, c), (0, c), (2, c),
               (3, d), (0, d), (1, d), (2, e), (0, e), (1, e), (3, f), (2, a)]
    assert len(witness) == len(set(witness)) == 16
    assert all(v in neighbors[u] for u, v in zip(witness, witness[1:] + witness[:1]))
    print(f"{group} passes generator checks, no C4 or C8, C16 verified {witness}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    verify("A13", (3, 8, 7, 0, 4, 11, 10, 2, 1, 12, 6, 5, 9), (1, 12, 2, 7, 6, 8))
    verify("S13", (3, 8, 9, 0, 7, 6, 5, 4, 1, 2, 10, 11, 12), (4, 9, 5, 6, 7, 7))
