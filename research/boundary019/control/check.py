#!/usr/bin/env python3
"""Local cubic extensions of the strengthened boundary018 control."""
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path
from runpy import run_path

previous = run_path(str(Path(__file__).resolve().parents[2] / "boundary018/control.py"))


def control():
    g = previous["graph"]((8, 16, 32))
    for x in (0, 6, 20):
        for a in (x+1, x+3):
            g[a].add(len(g))
            g[a+1].add(len(g))
            g.append({a, a+1})
    return g


graph = control()
ports = [i for i, row in enumerate(graph) if len(row) == 2]
if len(graph) != 59 or len(ports) != 41:
    raise ValueError("wrong control")
powers = sum(1 << i for i in (4, 8, 16, 32, 64))


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length()-1
        mask ^= low


def tabulate():
    # Merge paths with equal support on vertices 0..52. See README for
    # why disjointness is preserved when connector endpoints are distinct.
    table = {u: {v: {} for v in ports} for u in ports}

    def visit(u, v, mask, d):
        if v in table:
            row = table[u][v]
            support = mask & ((1 << 53)-1)
            row[support] = row.get(support, 0) | (1 << d)
        for w in graph[v]:
            if not mask & (1 << w):
                visit(u, w, mask | (1 << w), d+1)

    for u in ports:
        visit(u, u, 1 << u, 0)
    return {u: {v: tuple(row.items()) for v, row in sub.items()}
            for u, sub in table.items()}


paths = tabulate()


@cache
def closing_lengths(lengths):
    result = 0
    for d in bits(lengths):
        result |= powers >> d
    return result


@cache
def add_lengths(left, right):
    result = 0
    for d in bits(left):
        result |= right << d
    return result


def possible(a, b, d):
    return (d != 1 or a not in graph[b]) and not any(
        (lengths << d) & powers for _, lengths in paths[a][b])


def compatible(first, second):
    a, b, d = first
    c, e, f = second
    if len({a, b, c, e}) != 4:
        return False
    for u, v in ((c, e), (e, c)):
        for m, lengths in paths[a][u]:
            bad = closing_lengths(lengths << (d+f))
            for n, other in paths[v][b]:
                if m & n == 0 and bad & other:
                    return False
    return True


routes = [(a, b, d) for d in (1, 2) for a, b in combinations(ports, 2)
          if possible(a, b, d)]
by_route = {r: i for i, r in enumerate(routes)}
neighbors = [0]*len(routes)
for i, j in combinations(range(len(routes)), 2):
    if compatible(routes[i], routes[j]):
        neighbors[i] |= 1 << j
        neighbors[j] |= 1 << i

# An attachment is specified by a tuple of route indices. A star gives one
# alternative route for each pair of its ports.
edges = [(i,) for i, (_, _, d) in enumerate(routes) if d == 1]
stars = []


def add_stars(chosen, available):
    # A star may have any number of contacts, provided every pair gives
    # an individually possible two-edge route. Enumerate all such cliques.
    if len(chosen) >= 3:
        ids = tuple(by_route[(a, b, 2)] for a, b in combinations(chosen, 2))
        stars.append((len(chosen)-1, ids))
    for i, a in enumerate(available):
        rest = [b for b in available[i+1:] if (a, b, 2) in by_route]
        add_stars(chosen + (a,), rest)


add_stars((), ports)
stars.sort(key=lambda x: -x[0])
other, adjacent = [], []
for i, (a, b, d) in enumerate(routes):
    if d == 2:
        (adjacent if b < 50 and b == a+1 else other).append((i,))
groups = [ids for _, ids in stars] + edges + other + adjacent
weights = [w for w, _ in stars] + [2]*len(edges) + [1]*(len(other)+len(adjacent))
first_adjacent = len(groups)-len(adjacent)
links = [sum(1 << j for j, h in enumerate(groups)
             if all(neighbors[p] & (1 << q) for p in g for q in h))
         for g in groups]


@cache
def forbidden(selected):
    """Seek a simple dyadic cycle using exactly these attachments."""
    def extend(u, v, remaining, used, lengths):
        if not remaining:
            bad = closing_lengths(lengths)
            return any(not (used & m) and (bad & k) for m, k in paths[u][v])
        for i, x in enumerate(remaining):
            rest = remaining[:i] + remaining[i+1:]
            for j in groups[x]:
                a, b, d = routes[j]
                for c, e in ((a, b), (b, a)):
                    for mask, here in paths[u][c]:
                        if mask & (used | (1 << v) | (1 << e)):
                            continue
                        if extend(e, v, rest, used | mask, add_lengths(here, lengths) << d):
                            return True
        return False

    for j in groups[selected[0]]:
        a, b, d = routes[j]
        if extend(a, b, selected[1:], 0, 1 << d):
            return True
    return False


def internal():
    """All feasible submatchings of added edges, up to the first obstruction."""
    counts = Counter()

    def visit(chosen, available):
        if chosen and any(forbidden(sub + chosen[-1:])
                          for k in range(2, len(chosen))
                          for sub in combinations(chosen[:-1], k)):
            return
        counts[len(chosen)] += 1
        for i in bits(available):
            available ^= 1 << i
            visit(chosen + (i,), available & links[i])

    visit((), ((1 << len(edges))-1) << len(stars))
    print("internal matchings", sorted(counts.items()))
    if counts != {0: 1, 1: 82, 2: 908, 3: 813, 4: 130}:
        raise ValueError(counts)

    # Direct check of attainment using the older cycle traversal.
    g = control()
    for a, b in ((34, 53), (35, 49), (38, 44), (42, 48)):
        if len(g[a]) != 2 or len(g[b]) != 2 or b in g[a]:
            raise ValueError("invalid added edge")
        g[a].add(b)
        g[b].add(a)
    if any(len(c) & (len(c)-1) == 0 for c in previous["cycles"](g)):
        raise ValueError("dyadic cycle in four-edge example")


def reaches(score, candidates, target):
    # Greedily partition the candidates into independent sets. The first
    # vertex in each set has maximum weight by the ordering of groups.
    while candidates and score < target:
        rest = candidates
        score += weights[(rest & -rest).bit_length()-1]
        while rest:
            vertex = rest & -rest
            candidates ^= vertex
            rest ^= vertex
            rest &= ~links[vertex.bit_length()-1]
    return score >= target


def exterior():
    target = 16
    cutoff = target-7
    ordinary = (1 << first_adjacent)-1
    nodes = 0

    def visit(chosen, available, score):
        nonlocal nodes
        nodes += 1
        if score < cutoff:
            if not reaches(score, available & ordinary, cutoff):
                return
        else:
            if any(forbidden(sub) for k in (3, 4) for sub in combinations(chosen, k)):
                return
            if score >= target:
                raise ValueError("unexcluded attachment family", chosen)
        if not reaches(score, available, target):
            return
        for i in bits(available):
            if i >= first_adjacent and score < cutoff:
                break
            available ^= 1 << i
            visit(chosen + (i,), available & links[i], score+weights[i])

    visit((), (1 << len(groups))-1, 0)
    print("exterior nodes", nodes, "maximum savings at most", target-1,
          "outside neighbors at least", len(ports)-target+1)


if __name__ == "__main__":
    print("edges, other pairs, adjacent pairs", len(edges), len(other), len(adjacent))
    print("stars by contact count", sorted(Counter(w+1 for w, _ in stars).items()))
    internal()
    exterior()
