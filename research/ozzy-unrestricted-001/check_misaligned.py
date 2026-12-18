"""All vertex identifications in two length-eight paths with fixed terminals.

Keep terminals of degree <= 2 with disjoint neighborhoods and neighbors of
degree <= 3. No restrictions on other degrees. No external dependencies.
"""
from collections import Counter
from itertools import combinations, permutations


def overlaps():
    # The first path is 0..8. On the second, each non-repeated
    # interior vertex at position i has the fresh name i + 8.
    for k in range(8):
        for indices in combinations(range(1, 8), k):
            for images in permutations(range(1, 8), k):
                path = [0, 9, 10, 11, 12, 13, 14, 15, 8]
                for i, a in zip(indices, images):
                    path[i] = a
                yield path


def cycles(g):
    # All simple cycles up to reversal and rotation, independent of
    # prefix/suffix parity. Abort on a dyadic cycle.
    result = []
    for root in g:
        stack = [(root,)]
        while stack:
            p = stack.pop()
            for w in g[p[-1]]:
                if w == root and len(p) > 2 and p[1] < p[-1]:
                    if len(p) in (4, 8, 16):
                        return None
                    result.append(p)
                elif w > root and w not in p:
                    stack.append(p + (w,))
    return result


def check():
    counts, by_distance = Counter(), Counter()
    for path in overlaps():
        counts["total"] += 1
        shifts = {abs(i - a) for i, a in enumerate(path) if a < 8 and i != a}
        if not shifts:
            counts["aligned"] += 1
            continue
        g = {v: set() for v in set(path).union(range(9))}
        for p in (range(9), path):
            for a, b in zip(p, p[1:]):
                g[a].add(b)
                g[b].add(a)
        if g[0] & g[8] or any(len(g[v]) > 3 for v in g[0] | g[8]):
            counts["contacts"] += 1
            continue
        if any(len(g[u] & g[v]) > 1 for u, v in combinations(g, 2)):
            counts["square"] += 1
            continue
        cs = cycles(g)
        if cs is None:
            counts["other dyadic"] += 1
            continue
        odds = sorted(len(c) for c in cs if len(c) % 2)
        six = any(len(c) == 6 for c in cs)
        found = {0}
        d = 0
        while 8 not in found:
            found |= set.union(*(g[u] for u in found))
            d += 1
        assert d <= 8 - max(shifts)
        if any(s % 2 for s in shifts):
            assert len(odds) >= 2 and sum(odds[:2]) <= 16, path
        if any(s % 2 == 0 for s in shifts):
            assert six or (len(odds) >= 2 and sum(odds[:2]) <= 8), path
        by_distance[d] += 1
        counts["survive"] += 1
    print(dict(sorted(counts.items())))
    print("surviving distances", dict(sorted(by_distance.items())))
    assert counts["total"] == 130922
    assert by_distance == {3: 183, 4: 492, 5: 459, 6: 326, 7: 356}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check()
