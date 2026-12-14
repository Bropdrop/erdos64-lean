#!/usr/bin/env python3
"""Local extension bound without upper degrees, for the same 59-vertex B."""
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("check.py")))
graph, ports = base["graph"], set(base["ports"])
bits, powers = base["bits"], base["powers"]
closing, add = base["closing_lengths"], base["add_lengths"]
vertices = range(len(graph))


def tabulate():
    # Record both endpoints in every support, including when they are
    # detour vertices. Also record lengths avoiding each single detour.
    table = {u: {v: {} for v in vertices} for u in vertices}
    avoiding = {}

    def visit(u, v, mask, d):
        row = table[u][v]
        support = (mask & ((1 << 53)-1)) | (1 << u) | (1 << v)
        row[support] = row.get(support, 0) | (1 << d)
        for z in range(53, 59):
            if not mask & (1 << z):
                key = u, v, z
                avoiding[key] = avoiding.get(key, 0) | (1 << d)
        for w in graph[v]:
            if not mask & (1 << w):
                visit(u, w, mask | (1 << w), d+1)

    for u in vertices:
        visit(u, u, 1 << u, 0)
    return ({u: {v: tuple(row.items()) for v, row in sub.items()}
             for u, sub in table.items()}, avoiding)


paths, avoiding = tabulate()


def compatible(edge, route):
    a, b = edge
    c, e, d = route
    if len({a, b, c, e}) < 4:
        # External stars in the test only use ports uncovered internally.
        if d == 2:
            return False
        h, = {a, b} & {c, e}
        u, v = {a, b} ^ {c, e}
        if h >= 53:
            return not ((avoiding.get((u, v, h), 0) << 2) & powers)
        return not any(not (mask & (1 << h)) and ((lengths << 2) & powers)
                       for mask, lengths in paths[u][v])
    for u, v in ((c, e), (e, c)):
        for left, lengths in paths[a][u]:
            bad = closing(lengths << (1+d))
            if any(not left & right and bad & other for right, other in paths[v][b]):
                return False
    return True


edges = [(a, b) for a, b in combinations(vertices, 2)
         if (a in ports or b in ports) and a not in graph[b]
         and not any((k << 1) & powers for _, k in paths[a][b])]
links = [0]*len(edges)
for i, j in combinations(range(len(edges)), 2):
    if compatible(edges[i], (*edges[j], 1)):
        links[i] |= 1 << j
        links[j] |= 1 << i


@cache
def forbidden(selected):
    # Allow zero-length connectors at shared endpoints 0..52. Ignore
    # cycles needing such a connector at 53..58 to keep compression sound.
    def extend(u, v, remaining, used, lengths):
        if not remaining:
            if u == v and u >= 53:
                return False
            bad = closing(lengths)
            return any(not (used & m) and (bad & k) for m, k in paths[u][v])
        for i, x in enumerate(remaining):
            rest = remaining[:i] + remaining[i+1:]
            a, b = edges[x]
            for c, e in ((a, b), (b, a)):
                if u == c and u >= 53:
                    continue
                for mask, here in paths[u][c]:
                    if mask & (used | (1 << v) | (1 << e)):
                        continue
                    if extend(e, v, rest, used | mask, add(here, lengths) << 1):
                        return True
        return False

    a, b = edges[selected[0]]
    return extend(a, b, selected[1:], 0, 1 << 1)


star_mask = sum(1 << i for i, group in enumerate(base["groups"])
                if base["routes"][group[0]][2] == 2)
ordinary = (1 << base["first_adjacent"])-1


@cache
def allowed_stars(edge):
    available = {i for i, r in enumerate(base["routes"])
                 if r[2] == 2 and compatible(edge, r)}
    return sum(1 << i for i, g in enumerate(base["groups"])
               if all(j in available for j in g))


target = 21


@cache
def can_save(score, candidates):
    if score >= target:
        return True
    if not base["reaches"](score, candidates & ordinary, target-7):
        return False
    if not base["reaches"](score, candidates, target):
        return False
    for i in bits(candidates):
        if i >= base["first_adjacent"] and score < target-7:
            break
        candidates ^= 1 << i
        if can_save(score + base["weights"][i], candidates & base["links"][i]):
            return True
    return False


counts = Counter()


def visit(chosen, candidates, covered, stars):
    score = len(covered)
    if score > 10 or can_save(score, stars):
        if any(forbidden(sub) for k in (3, 4) for sub in combinations(chosen, k)):
            return
        raise ValueError("unexcluded family", [edges[i] for i in chosen])
    counts[score] += 1
    for i in bits(candidates):
        candidates ^= 1 << i
        edge = edges[i]
        visit(chosen + (i,), candidates & links[i], covered | (set(edge) & ports),
              stars & allowed_stars(edge))


if __name__ == "__main__":
    visit((), (1 << len(edges))-1, set(), star_mask)
    print("eligible edges", len(edges), "retained internal sets by coverage", sorted(counts.items()))
    print("outgoing edges at least", len(ports)-10,
          "distinct outside neighbors at least", len(ports)-target+1)
