"""Check every edge repair in the fixed subcubic control by two methods."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path


def read(filename):
    adj = {}
    for line in filename.read_text().splitlines():
        a, b = map(int, line.split())
        if a >= b or b in adj.get(a, set()):
            raise ValueError(line)
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    if set(adj) != set(range(len(adj))) or not all(2 <= len(row) <= 3 for row in adj.values()):
        raise ValueError(filename)
    reached = {0}
    pending = [0]
    while pending:
        v = pending.pop()
        for w in adj[v] - reached:
            reached.add(w)
            pending.append(w)
    if reached != set(adj):
        raise ValueError("disconnected")
    return adj


def cycles(adj):
    # The least vertex and the orientation with smaller second vertex than
    # final one before returning specify a single listing of each cycle.
    def visit(path):
        for w in adj[path[-1]]:
            if w == path[0] and len(path) >= 3 and path[1] < path[-1]:
                yield path
            elif w > path[0] and w not in path:
                yield from visit(path + (w,))

    for v in adj:
        yield from visit((v,))


def dyadic(n):
    return n >= 4 and (n & (n-1)) == 0


def repairs(adj, u, v):
    a, b = sorted(adj[u] - {v})
    c, d = sorted(adj[v] - {u})
    if len({a, b, c, d}) != 4:
        raise ValueError("repeated endpoint")
    return [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]


def repaired(adj, u, v, pairs, costs):
    # Construct the repaired graph literally.
    survivors = set(adj) - {u, v}
    renaming = {x: x for x in survivors}
    for (a, b), cost in zip(pairs, costs):
        if cost == 0:
            renaming[b] = a
    graph = {x: set() for x in renaming.values()}

    def add(x, y):
        if x == y or y in graph[x]:
            raise ValueError("invalid repair")
        graph[x].add(y)
        graph[y].add(x)

    for x in survivors:
        for y in adj[x] & survivors:
            if x < y:
                add(renaming[x], renaming[y])
    for (x, y), cost in zip(pairs, costs):
        if cost == 1:
            add(x, y)
        elif cost == 2:
            w = len(adj)
            graph[w] = set()
            add(x, w)
            add(w, y)
    return graph


def actual(adj, u, v, pairs, costs):
    graph = repaired(adj, u, v, pairs, costs)
    return sum(dyadic(len(c)) for c in cycles(graph))


def paths(adj, start, end, u, v):
    # Each path between fixed endpoints has one orientation from start to end.
    def visit(path):
        if path[-1] == end:
            yield path
        else:
            for w in adj[path[-1]]:
                if w not in path and w != u and w != v:
                    yield from visit(path + (w,))
    return list(visit((start,)))


def inspect(adj, u, v, verify=True):
    pairings = repairs(adj, u, v)
    returns = {p: paths(adj, *p, u, v) for ps in pairings for p in ps}
    joined = []
    for p, q in pairings:
        joined.append(Counter(len(a) + len(b) - 2
                              for a in returns[p] for b in returns[q]
                              if set(a).isdisjoint(b)))
    # A ten-cycle using the edge opens to a seven-edge path.
    covered = {x for ps in pairings[1:] for p in ps
               if any(len(a) == 8 for a in returns[p]) for x in p}
    shifts = {p: {cost for cost in range(3)
                  if any(dyadic(len(a)-1+cost) for a in returns[p])} for p in returns}

    def single(p, q, s, t):
        # An unused identification must not cause a collision.
        return sum(dyadic(len(a)-1+s) and (t != 0 or not set(q).issubset(a))
                   for a in returns[p])

    records = {}
    for j, (p, q) in enumerate(pairings):
        for s, t in product(range(3), repeat=2):
            if s == t == 2:
                continue
            one = single(p, q, s, t) + single(q, p, t, s)
            both = sum(count for i, spectra in enumerate(joined) if i != j
                       for length, count in spectra.items() if dyadic(length+s+t))
            if verify and one + both != actual(adj, u, v, (p, q), (s, t)):
                raise ValueError((u, v, j, s, t))
            records[j, s, t] = (one, both)
    return 4-len(covered), shifts, records


def census(adj, verify=True):
    lengths = Counter(map(len, cycles(adj)))
    if min(lengths) != 10 or any(dyadic(n) for n in lengths):
        raise ValueError(lengths)
    for u in sorted(adj):
        for v in sorted(adj[u]):
            if u < v and len(adj[u]) == len(adj[v]) == 3:
                yield u, v, *inspect(adj, u, v, verify)


# Each extension is (start, end, length, power to test).
LINKS = [(28, 44, 49, 64), (20, 50, 116, 128)]


def verify_extension(graph, failed):
    # The order bounds reduce dyadic exclusion to two path tests in the
    # unmodified graph, explained in the accompanying proof.
    current_order = len(graph)
    new_turns = 0
    endpoints = set()
    for a, b, length, power in LINKS:
        if a in endpoints or b in endpoints or a == b:
            raise ValueError("link endpoints")
        endpoints.update((a, b))
        if not all(len(graph[v]) == 2 for v in {a, b} | graph[a] | graph[b]):
            raise ValueError("new cubic adjacency")
        current_order += length - 1
        new_turns += (length - 1) + 4
        gap = power - length
        if not (power // 2 < length < power and current_order < 2*power):
            raise ValueError("power range")
        if any(former_length <= gap for _, _, former_length, _ in LINKS
               if former_length < length):
            raise ValueError("earlier extension too short")
        routes = paths(graph, a, b, -1, -1)
        if any(len(p) == gap + 1 for p in routes):
            raise ValueError("dyadic return")
        for size in (gap+1, gap+2):
            witnesses = [p for p in routes if len(p) == size+1]
            if ({p[1] for p in witnesses} != graph[a] or
                    {p[-2] for p in witnesses} != graph[b]):
                raise ValueError((a, b, size))
        print("link", a, b, "length", length, "excluded return", gap,
              "witness lengths", gap+1, gap+2)

    if any(graph[v] & endpoints for v in endpoints):
        raise ValueError("adjacent new cubic vertices")

    # Check every old turn and keep the stronger equal-power property
    # separately for turns lying on no ten-cycle.
    spectra = defaultdict(set)
    for cycle in cycles(graph):
        for j, v in enumerate(cycle):
            pair = frozenset((cycle[j-1], cycle[(j+1) % len(cycle)]))
            spectra[v, pair].add(len(cycle))
    old_turns = old_missed = 0
    for v, row in graph.items():
        for pair in combinations(row, 2):
            old_turns += 1
            lengths = spectra[v, frozenset(pair)]
            if not (lengths & {17, 33} and lengths & {18, 34}):
                raise ValueError((v, pair, lengths))
            if 10 not in lengths:
                old_missed += 1
                if not {33, 34} <= lengths:
                    raise ValueError((v, pair, lengths))

    # Repairs at cubic-cubic edges never delete or identify any endpoint
    # of a new link. Thus paths in the repaired old graph can be closed
    # by the same links, with their fresh interiors.
    restored = Counter()
    for (u, v), keys in sorted(failed.items()):
        for j, s, t in keys:
            pairs = repairs(graph, u, v)[j]
            if endpoints & {u, v, *pairs[0], *pairs[1]}:
                raise ValueError("repair near a link endpoint")
            h = repaired(graph, u, v, pairs, (s, t))
            for a, b, length, power in LINKS:
                path = next((p for p in paths(h, a, b, -1, -1)
                             if len(p)-1 == power-length), None)
                if path:
                    print("restored", u, v, j, s, t, "length", power, "path", path)
                    restored[power] += 1
                    break
            else:
                raise ValueError((u, v, j, s, t))
    if restored != {64: 8, 128: 1}:
        raise ValueError(restored)
    if (current_order, new_turns, old_turns, old_missed) != (215, 171, 88, 11):
        raise ValueError("unexpected totals")
    print("order", current_order, "turns", old_turns + new_turns, "missing",
          old_missed + new_turns, "repairs passed", 384)


def main():
    root = Path(__file__).resolve().parent
    graph = read(root.parents[1] / 'boundary024/density/control.txt')
    rows = list(census(graph))
    failed = {}
    joint = {}
    for u, v, missed, shifts, records in rows:
        for key, (one, both) in records.items():
            if not one:
                (joint if both else failed).setdefault((u, v), []).append(key)
        labels = [''.join(map(str, sorted(s))) or '-' for s in shifts.values()]
        print('edge', u, v, 'missed', missed, 'shifts', *labels)
    special = {(4, 5), (8, 9), (33, 34)}
    for u, v, _, shifts, _ in rows:
        if (u, v) in special and list(shifts.values()) != [{1}]*4 + [{0, 2}]*2:
            raise ValueError((u, v, shifts))
    if failed != {e: [(1, 0, 0), (1, 0, 2), (1, 2, 0)] for e in special}:
        raise ValueError(failed)
    if joint != {e: [(0, 0, 0), (0, 0, 2), (0, 2, 0), (2, 1, 1)] for e in special}:
        raise ValueError(joint)
    missed_edges = {(u, v) for u, v, m, *_ in rows if m}
    if len(rows) != 16 or missed_edges != {
            (0, 9), (3, 4), (5, 6), (7, 8), (14, 18), (25, 26)}:
        raise ValueError("census")
    print('384 repairs, 363 with single use, 12 requiring both, 9 failures')
    verify_extension(graph, failed)


if __name__ == '__main__':
    main()
