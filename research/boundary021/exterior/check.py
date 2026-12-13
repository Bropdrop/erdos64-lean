"""Finite two-step contact bound for the 17-link control. Standard library only."""

import sys
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path
from runpy import run_path
from typing import NamedTuple

CONTROL = Path(__file__).resolve().parents[2] / "boundary020/four/seventeen.py"
ALTERNATE = "--adjacent" in sys.argv
if ALTERNATE:
    CONTROL = Path(__file__).resolve().parents[1] / "reduce/adjacent.py"
graph = run_path(str(CONTROL))["build"]()
vertices = range(len(graph))
ports = [v for v in vertices if len(graph[v]) == 2]
P = frozenset(ports)
powers = sum(1 << d for d in (4, 8, 16, 32, 64))


def require(test, subject):
    if not test:
        raise ValueError(subject)


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def path_table():
    """For each pair of endpoints give length sets with enclosing supports."""
    require(len(vertices) == 92 and len(ports) == 58, "wrong control")
    arcs = []
    for i in range(15):
        if i in (0, 1 if ALTERNATE else 2):
            continue
        a = 5 * i
        interior = sum(1 << v for v in range(a + 2, a + 5))
        require(a + 1 in graph[a] and all(
            graph[v] == {v - 1, v + 1 if v != a + 4 else a}
            for v in range(a + 2, a + 5)), "unexpected detour")
        arcs.append((a, a + 1, interior))

    table = [[[] for _ in vertices] for _ in vertices]
    for x in vertices:
        table[x][x] = [(1 << x, 1)]
    for x, y in combinations(vertices, 2):
        omitted = 0
        detour = {}
        ends = (1 << x) | (1 << y)
        for a, b, middle in arcs:
            if not ends & middle:
                omitted |= middle
                detour[a, b] = detour[b, a] = middle

        def visit(u, used, length, options):
            if u == y:
                lengths = 1 << length
                for _ in range(options.bit_count() // 3):
                    lengths |= lengths << 3
                table[x][y].append((used | options, lengths))
                return
            for v in graph[u]:
                if not (used | omitted) & (1 << v):
                    visit(v, used | (1 << v), length + 1,
                          options | detour.get((u, v), 0))

        visit(x, 1 << x, 0, 0)
        table[y][x] = table[x][y]
    return table


paths = path_table()


@cache
def possible(x, y, d):
    """A route of length d outside B between these endpoints passes alone."""
    return (x != y and (d != 1 or y not in graph[x])
            and all(not (lengths << d) & powers for _, lengths in paths[x][y]))


@cache
def closing(lengths):
    mask = 0
    for d in bits(lengths):
        mask |= powers >> d
    return mask


@cache
def pair_test(a, b, d, c, e, h):
    """Both routes have disjoint interiors and all endpoints lie in B."""
    for i, j in ((c, e), (e, c)):
        for used, lengths in paths[a][i]:
            bad = closing(lengths << (d + h))
            if any(not used & other and bad & trials for other, trials in paths[b][j]):
                return False
    return True


class Item(NamedTuple):
    kind: str
    x: int
    y: int
    length: int
    saving: int
    removed: frozenset = frozenset()
    active: frozenset = frozenset()


def universe():
    # Any exterior vertex can have at most two neighbors in the control.
    pairs = [(x, y) for x, y in combinations(vertices, 2) if possible(x, y, 2)]
    require(not any(possible(x, z, 2) and possible(y, z, 2)
                    for x, y in pairs for z in vertices), "three contacts")
    links = {d: [(x, y) for x, y in combinations(ports, 2) if possible(x, y, d)]
             for d in (2, 3, 4)}
    require(not any(possible(a, b, 4) and
                    all(possible(x, t, 4) for x in (a, b) for t in (c, e))
                    for a, b in links[4] for c, e in links[4]), "four shared spokes")
    exceptional = []
    items = []
    internal = 0
    for x, y in combinations(vertices, 2):
        covered = P.intersection((x, y))
        if covered and possible(x, y, 1):
            internal += 1
            items.append(Item("E", x, y, 1, 3 * len(covered), covered))
            if len(covered) == 2:
                for a in (x, y):
                    items.append(Item("E", x, y, 1, 3, frozenset([a])))
    for x, y in links[2]:
        neighbors = [z for z in ports if possible(x, z, 3) and possible(y, z, 3)]
        require(len(neighbors) <= 1, "paired hub touching two single hubs")
        if neighbors:
            exceptional.append((x, y, neighbors[0]))
        require(not any(possible(x, z, 4) and possible(y, z, 4) for z in ports),
                "paired hub sharing a second neighbor")
        items.append(Item("P", x, y, 2, 6 if neighbors else 4, frozenset([x, y])))
    for kind, length, value in (("A", 3, 2), ("S", 4, 1)):
        for x, y in links[length]:
            items.append(Item(kind, x, y, length, value, active=frozenset([x, y])))
    for x in ports:
        for y in vertices:
            if possible(x, y, 2):
                items.append(Item("B", x, y, 2, 1, active=frozenset([x])))
    print("internal edges touching ports", internal, "admissible hub pairs", len(pairs))
    print("port pairs by route length", [(d, len(row)) for d, row in links.items()])
    print("paired hubs with possible third port at length three", exceptional)
    print("items", sorted(Counter(o.kind for o in items).items()))
    return items


def compatible(u, v):
    if u.removed & v.removed or u.removed & v.active or v.removed & u.active:
        return False
    if u.kind == v.kind == "E" and (u.x, u.y) == (v.x, v.y):
        return False
    if (u.kind == "B" and u.y in v.active) or (v.kind == "B" and v.y in u.active):
        return False
    common = u.active & v.active
    if not common:
        return pair_test(u.x, u.y, u.length, v.x, v.y, v.length)
    if u.kind == v.kind == "B":
        return False
    if len(common) == 2:
        # A and S on the same two ports can coexist in this relaxation.
        return u.kind != v.kind
    x, = common
    a = u.y if u.x == x else u.x
    b = v.y if v.x == x else v.x
    return (possible(a, b, u.length + v.length - 2)
            or u.kind == v.kind == "S" and possible(a, b, 4))


def maximum(graph_bits, weights):
    """Exact maximum weight clique of the necessary-condition graph."""
    original = [i for i, wt in enumerate(weights) if wt]
    original.sort(key=lambda i: (-weights[i], -sum(weights[j] for j in bits(graph_bits[i]))))
    neighbors = [sum(1 << j for j, k in enumerate(original) if graph_bits[i] & (1 << k))
                 for i in original]
    weight = [weights[i] for i in original]
    best = nodes = 0

    def improve(rest, score):
        # Greedy partition into independent sets, charging the heaviest first.
        while rest:
            candidates = rest
            score += weight[(candidates & -candidates).bit_length() - 1]
            if score > best:
                return True
            while candidates:
                bit = candidates & -candidates
                candidates -= bit
                rest -= bit
                candidates &= ~neighbors[bit.bit_length() - 1]
        return False

    def search(rem, score):
        nonlocal best, nodes
        nodes += 1
        best = max(best, score)
        while rem and improve(rem, score):
            bit = rem & -rem
            rem -= bit
            i = bit.bit_length() - 1
            search(neighbors[i] & rem, score + weight[i])

    search((1 << len(original)) - 1, 0)
    return best, nodes


def check():
    items = universe()
    adj = [0] * len(items)
    for i, j in combinations(range(len(items)), 2):
        if compatible(items[i], items[j]):
            adj[i] |= 1 << j
            adj[j] |= 1 << i
    print("compatible pairs", sum(k.bit_count() for k in adj) // 2)
    targets = ((6, 7, 37), (4, 5, 28)) if ALTERNATE else ((7, 8, 37), (6, 7, 32))
    for cubic, expected in zip((False, True), targets):
        def weight(o, stage):
            if cubic and (o.kind == "B" or o.kind == "E" and len(o.removed) != 2):
                return 0
            if stage == 2:
                return o.saving
            if o.kind == "E":
                return len(o.removed)
            return int(stage == 1 and o.kind == "P")

        bounds = []
        for stage in range(3):
            best, nodes = maximum(adj, [weight(o, stage) for o in items])
            print("cubic" if cubic else "general", "stage", stage, "bound", best, "nodes", nodes)
            bounds.append(best)
        require(tuple(bounds) == expected, bounds)
        print("ports leaving", 58-bounds[0], "neighbors", 58-bounds[1],
              "order", 92+3*58-bounds[2])


if __name__ == "__main__":
    check()
