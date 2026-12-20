"""Construct and verify the cycles of CHERRIES.md using actual cherry vertices."""

from collections import Counter
from itertools import pairwise, permutations
from random import Random


def leaf(side, i):
    return 6 * (i // 2) + ((0, 2), (5, 3))[side][i % 2]


def inside(v, w):
    assert v // 6 == w // 6 and v != w
    step = 1 if (w - v) % 6 <= 3 else -1

    def route(d):
        path = []
        u = v
        while u != w:
            u = 6 * (u // 6) + (u + d) % 6
            path.append(u)
        return path

    return route(step), route(-step)


def lift(arcs):
    # A cycle is recorded without the repeated start vertex.
    choices = [inside(a[1], b[0]) for a, b in zip(arcs, arcs[1:] + arcs[:1])]
    selected = [0] * len(arcs)
    length = sum(1 + len(a) for a, b in choices)
    power = 1 << (length - 1).bit_length()
    gap = power - length
    for d in (4, 2):
        for i, (a, b) in enumerate(choices):
            if gap >= d and len(b) - len(a) == d:
                selected[i] = 1
                gap -= d
    assert gap == 0
    path = [arcs[0][0]]
    for (u, v), arms, j in zip(arcs, choices, selected):
        assert path[-1] == u
        path.append(v)
        path.extend(arms[j])
    assert path[-1] == path[0]
    return path[:-1]


def solve(g, start=0):
    n = len(g)
    inv = [None] * n
    for i, j in enumerate(g):
        inv[j] = i
        if j == i ^ 1:
            return "sibling", [leaf(0, i), leaf(1, j), leaf(0, j), 6 * (i // 2) + 1]
        if g[j] == i:
            return "two", [leaf(0, i), leaf(1, j), leaf(0, j), leaf(1, i)]
    for i in range(0, n, 2):
        if g[i] ^ g[i + 1] == 1:
            return "parallel", lift(
                [(leaf(0, i), leaf(1, g[i])), (leaf(1, g[i + 1]), leaf(0, i + 1))]
            )
    # i is the exit index and side is the exit side of the next arc.
    side = 0
    i = start
    turn = False
    seen = {i // 2: 0}
    arcs = []
    while True:
        h = (g, inv)[side]
        x = h[i]
        arcs.append((leaf(side, i), leaf(side ^ 1, x)))
        if x // 2 in seen:
            cycle = arcs[seen[x // 2] :]
            assert len(cycle) >= 3
            return "walk", lift(cycle)
        seen[x // 2] = len(arcs)
        turn = not turn and h[h[x]] != x ^ 1
        if turn:
            side ^= 1
        i = x ^ int(turn)


def verify(g, start=0):
    kind, c = solve(g, start)
    n = len(c)
    assert n >= 4 and n & (n - 1) == 0 and len(set(c)) == n
    actual = {frozenset((leaf(0, i), leaf(1, j))) for i, j in enumerate(g)}
    # The ordinary edges inside each hexagon are exactly the six cyclic steps.
    for a, b in pairwise(c + c[:1]):
        if a // 6 == b // 6 and (a - b) % 6 in (1, 5):
            continue
        assert frozenset((a, b)) in actual
    return kind, n


def audit():
    rng = Random(64)
    for n in (2, 4, 6, 8):
        counts = Counter()
        for g in permutations(range(n)):
            if any(i == j for i, j in enumerate(g)):
                continue
            counts[verify(g)] += 1
        print(n, sum(counts.values()), dict(sorted(counts.items())))
    for n in (10, 16, 32, 64, 128):
        counts = Counter()
        g = list(range(n))
        while sum(counts.values()) < 1000:
            rng.shuffle(g)
            if any(
                i == j or i ^ 1 == j or g[j] == i or g[i ^ 1] == j ^ 1
                for i, j in enumerate(g)
            ):
                continue
            kind, length = verify(g, rng.randrange(n))
            assert kind == "walk"
            counts[length] += 1
        print(n, "nontrivial", dict(sorted(counts.items())))


if __name__ == "__main__":
    audit()
