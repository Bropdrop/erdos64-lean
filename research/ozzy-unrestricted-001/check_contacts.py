"""Test the directed contact bound on fixed labelled rims and two-path controls."""
from collections import Counter
from itertools import combinations


def rim(n):
    return [(i, (i+1) % n) for i in range(n)]


def spectra(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        assert a != b and b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)
    # Enumerate cycles rooted at their least vertex, with both orientations.
    lengths = set()
    for root in range(n):
        stack = [(root, {root})]
        while stack:
            u, seen = stack.pop()
            if root in adj[u] and len(seen) >= 3:
                lengths.add(len(seen))
            stack.extend((v, seen | {v}) for v in adj[u] - seen if v > root)
    return adj, lengths


def labels(adj, c):
    outside = set(range(c, len(adj)))
    groups = []
    while outside:
        stack = [outside.pop()]
        contacts = set()
        while stack:
            nbrs = adj[stack.pop()]
            contacts.update(v for v in nbrs if v < c)
            stack.extend(nbrs & outside)
            outside -= nbrs
        if contacts:
            groups.append(contacts)
    chords = [{i, j} for i in range(c) for j in adj[i]
              if i < j < c and j-i not in (1, c-1)]
    return groups, chords


def check(groups, c, d):
    at = [{k for k, group in enumerate(groups) if i in group} for i in range(c)]
    pairs = set()
    for i in range(c):
        for r in range(1, d+1):
            for a in at[i]:
                for b in at[(i+r) % c]:
                    assert a != b and (a, b) not in pairs, (groups, c, d, i, r)
                    pairs.add((a, b))
    assert len(pairs) <= len(groups)*(len(groups)-1)
    if all(at):
        assert len(pairs) >= d*sum(map(len, groups))
    return pairs


def census():
    stats = Counter()
    for n in range(3, 8):
        for c in range(3, n+1):
            if c == 4:
                continue
            base = rim(c)
            optional = sorted(set(combinations(range(n), 2)) -
                              {tuple(sorted(e)) for e in base})
            for mask in range(1 << len(optional)):
                stats['graphs'] += 1
                edges = base + [e for i, e in enumerate(optional) if mask >> i & 1]
                adj, lengths = spectra(n, edges)
                if max(lengths) != c or 4 in lengths:
                    continue
                stats['eligible'] += 1
                exterior, chords = labels(adj, c)
                stats['radius one pairs'] += len(check(exterior + chords, c, 1))
                stats['radius two pairs'] += len(check(exterior, c, 2))
    return stats


def example(c, ends, p):
    e = rim(c)
    n = c
    for a, b in ends:
        path = [a, *range(n, n+p-1), b]
        n += p-1
        e.extend(zip(path, path[1:]))
    return spectra(n, e)[1]


def controls():
    # Same ordered pair twice. At cutoff 2 this either forces a longer
    # cycle, or, at equality, the forbidden 8-cycle.
    assert example(10, [(0, 5), (1, 6)], 2) == {6, 7, 10, 12}
    assert example(10, [(0, 5), (2, 7)], 2) == {7, 8, 10}
    # Equality at cutoff 3, and opposite orientations at cutoff 1.
    assert example(12, [(0, 6), (3, 9)], 3) == {9, 12}
    assert example(14, [(0, 7), (1, 6)], 2) == {6, 7, 9, 11, 14}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    controls()
    counts = dict(census())
    print(counts)
    assert counts == {'graphs': 382633, 'eligible': 3407,
                      'radius one pairs': 2579, 'radius two pairs': 5072}
