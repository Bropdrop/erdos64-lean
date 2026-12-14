"""Contacts around three ten-cycles meeting at a cubic vertex."""
from collections import Counter
from itertools import permutations, product

RIM = tuple((i, (i+1) % 24) for i in range(24))
SPOKES = (0, 8, 16)


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def possible(segments, girth):
    # A segment (x,y,k) expands to a path with private internal vertices.
    # Vertex 24 is the hub. Vertex 25 is available for a common outside end.
    adj = [[] for _ in range(26)]

    def add(i, j, k):
        adj[i].append((j, k))
        adj[j].append((i, k))

    for i, j in RIM:
        add(i, j, 1)
    for i in SPOKES:
        add(24, i, 1)

    def forbidden(x, target, length, seen):
        if x == target:
            return length < girth or length in (16, 32)
        return any(forbidden(y, target, length+w, seen | (1 << y))
                   for y, w in adj[x] if length+w <= 32 and not (seen >> y & 1))

    for i, j, k in segments:
        require(i != j and k > 0, segments)
        if forbidden(i, j, k, 1 << i):
            return False
        add(i, j, k)
    return True


def candidates(girth):
    # At most one edge chosen on each eight-edge arc, and at least two total.
    choices = [(-1,) + tuple(range(i, i+8)) for i in SPOKES]
    for marks in product(*choices):
        edges = tuple(i for i in marks if i >= 0)
        if len(edges) < 2:
            continue
        if any(((i-1) % 24 in edges) != (i in edges) for i in SPOKES):
            continue
        runs = [(i, (i+1+int((i+1) % 24 in edges)) % 24)
                for i in edges if (i-1) % 24 not in edges]
        n = len(runs)
        # Fix the first run forward, then take EVERY order of the remaining runs.
        for rest in permutations(runs[1:]):
            for signs in product((0, 1), repeat=n-1):
                order = [runs[0]] + [edge[::-1] if rev else edge
                                     for edge, rev in zip(rest, signs)]
                for gaps in product(range(1, 11-len(edges)), repeat=n):
                    if sum(gaps) + len(edges) != 10:
                        continue
                    arcs = tuple((order[i][1], order[(i+1) % n][0], gaps[i])
                                 for i in range(n))
                    if possible(arcs, girth):
                        yield edges, arcs


def split(arcs, j):
    incident = [(a+b-j, d) for a, b, d in arcs if j in (a, b)]
    require(len(incident) == 1, (arcs, j))
    return [arc for arc in arcs if j not in arc[:2]], *incident[0]


def pair(first, second, j, girth):
    left, x, k = split(first, j)
    right, y, d = split(second, j)
    if k == 1 or d == 1:
        if not (k == d == 1 and x == y):
            return False
        extra = [(j, x, 1)]
        common = {j, x}
    else:
        extra = [(j, 25, 1), (25, x, k-1), (25, y, d-1)]
        common = {j}
    if ({v for arc in first for v in arc[:2]} &
            {v for arc in second for v in arc[:2]}) != common:
        return False
    return possible(left + right + extra, girth)


def compatible(a, b, girth):
    edges, first = a
    other, second = b
    if set(edges) & set(other):
        return False
    for x in edges:
        for y in other:
            if abs(x-y) == 1:
                # One forced common edge suffices to determine the gluing.
                return pair(first, second, max(x, y), girth)
    return True  # No test for nonconsecutive contacts.


def control():
    # Six assignments pass the weaker local test at girth nine.
    keys = [(0, 23), (6, 19), (9, 17), (4, 14), (2, 11), (12, 21)]
    all_options = [p for p in candidates(9) if p[0] in keys]
    require(all(j in SPOKES or any(j in e or j-1 in e for e in keys) for j in range(24)),
            "control coverage")
    for group in product(*([p for p in all_options if p[0] == e] for e in keys)):
        if all(compatible(group[i], group[j], 9) for i in range(len(keys)) for j in range(i)):
            print("girth-nine local control", group)
            return
    raise ValueError("missing control")


def weights():
    tested = 0
    for x in product((0, 1), repeat=10):
        hub = [x[i-1]*x[i] for i in range(10)]
        if any(hub[i] and hub[i-3] for i in range(10)):
            continue
        y = sum(hub)
        z = sum(not (x[i-1] or x[i]) for i in range(10))
        b = sum(x[i] and not x[i-1] and not x[(i+1) % 10] for i in range(10))
        if not y and not z:
            continue
        tested += 1
        if z:
            require(10*(1+b) + 39*y <= 147*z, (x, y, z, b))
        else:
            require(1+b <= 2*y, (x, y, b))
    print("tested nonalternating face words", tested)


def main():
    patterns = list(candidates(10))
    counts = Counter((len(e), len(a)) for e, a in patterns)
    print("rim edges, runs, patterns", sorted(counts.items()))
    require(counts == {(2, 1): 3, (2, 2): 168, (3, 3): 6}, counts)
    neighbors = [set() for _ in patterns]
    marks = [set() for _ in range(24)]
    for i, candidate in enumerate(patterns):
        for j in candidate[0]:
            marks[j].add(i)
        for j in range(i):
            if compatible(candidate, patterns[j], 10):
                neighbors[i].add(j)
                neighbors[j].add(i)
    # A second hub at distance three on one of the three faces would
    # require simultaneous contacts at edges 1 and 2.
    require(not marks[1] & marks[2], "duplicate on one sector")
    require(all(not neighbors[i] & marks[2] for i in marks[1]), "two hubs")
    print("compatible contacts at edges 1 and 2", 0)
    needed = [marks[j] | marks[j-1] for j in range(24) if j not in SPOKES]
    calls = Counter()

    def reject(remaining, allowed, chosen):
        calls[len(chosen)] += 1
        if not remaining:
            raise ValueError(("unexcluded cover", [patterns[i] for i in chosen]))
        options = min((s & allowed for s in remaining), key=len)
        for i in sorted(options):
            allowed.remove(i)
            reject([s for s in remaining if i not in s],
                   allowed & neighbors[i], chosen + [i])

    reject(needed, set(range(len(patterns))), [])
    print("depth and calls", sorted(calls.items()), "no cover")
    weights()
    control()


if __name__ == "__main__":
    main()
