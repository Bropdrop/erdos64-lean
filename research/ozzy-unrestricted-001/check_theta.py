"""Finite checks for a theta of three six-edge paths. Stdlib only."""
from collections import Counter, defaultdict
from itertools import combinations

ARMS = ('ixabcyj','idefghj','iklmnqj')
PORTS = 'abcdefghklmnq'
CUBIC = 'abcij'


def graph(chords=()):
    adj = defaultdict(set)
    for arm in ARMS + tuple(chords):
        for a, b in zip(arm, arm[1:]):
            adj[a].add(b)
            adj[b].add(a)
    return adj


def paths(adj, a, b):
    todo = [a]
    while todo:
        path = todo.pop()
        if path[-1] == b:
            yield path
        else:
            todo.extend(path + v for v in adj[path[-1]] if v not in path)


def power(n):
    return n >= 2 and not n & (n-1)


def forbidden(adj, a, b, length):
    """Insert an a,b path of given length with fresh interior vertices.

    Test precisely the cycles and terminal paths using that insertion.
    """
    for p in paths(adj, a, b):
        n = length + len(p) - 1
        if n >= 4 and power(n):
            return True
    for i,j in ((a,b), (b,a)):
        suffixes = [(set(p), len(p)-1) for p in paths(adj, y, j)]
        for p in paths(adj, x, i):
            for used, n in suffixes:
                if power(len(p)-1 + length + n) and used.isdisjoint(p):
                    return True
    return False


x,y = 'xy'


def degree_ok(g, high):
    if high.intersection(CUBIC) or any(g[v] & high for v in high):
        return False
    return not (set('dk') <= high or set('hq') <= high)


def chord_sets(g, chords, options):
    yield chords, g
    for i, pair in enumerate(options):
        a, b = pair
        if forbidden(g, a, b, 1):
            continue
        h = {v: g[v].copy() for v in g}
        h[a].add(b)
        h[b].add(a)
        high = {v for v in h if len(h[v]) >= 4}
        if degree_ok(h, high):
            yield from chord_sets(h, chords + (pair,), options[i+1:])


def high_sets(g):
    forced = {v for v in g if len(g[v]) >= 4}
    free = sorted(set(PORTS) - set(CUBIC) - forced)
    for k in range(len(free)+1):
        for h in combinations(free, k):
            high = forced | set(h)
            if degree_ok(g, high):
                yield high


def covers(g):
    # U is already augmented by all chords in the chosen set.
    pairs = [{u, v} for u, v in combinations(PORTS, 2)
             if any(not forbidden(g, u, v, length) for length in [2, 4, 8])]
    must = {v for v in PORTS if len(g[v]) == 2}
    assert len(must) >= 5
    for high in high_sets(g):
        # Overestimate which sites have exits. Each site in must - high
        # has exactly one exit, and only those sites may be deleted here.
        hits = [p for p in pairs if p <= (must | high)]
        deletable = sorted(must - high)
        size = min(2, len(deletable))
        if not any(all(set(q) & p for p in hits)
                   for q in combinations(deletable, size)):
            return False
    return True


def star_tests():
    counts = Counter()
    for size in (3, 4, 5):
        stars = []
        for leaves in combinations(PORTS, size):
            g = graph()
            g['Z'] = set()
            for a in leaves:
                if forbidden(g, a, 'Z', 1):
                    break
                g[a].add('Z')
                g['Z'].add(a)
            else:
                counts[size] += 1
                stars.append(''.join(leaves))
        if size == 4:
            assert stars == ['dehl','dghn','eklq','gknq']
    assert counts == {3:26, 4:4}
    print("Exterior star counts", counts)


def main():
    g = graph()
    options = [a+b for a, b in combinations(PORTS, 2)
               if b not in g[a] and not forbidden(g, a, b, 1)]
    counts, flagged = Counter(), Counter()
    for chords, h in chord_sets(g, (), options):
        counts[len(chords)] += 1
        if len(chords) >= 3 and covers(h):
            flagged[len(chords)] += 1
            print("Long return forced", *chords)
    print("Chord sets", counts, "forced by covers", flagged)
    assert counts == {0:1, 1:36, 2:167, 3:150, 4:49}
    assert flagged == {3:17, 4:23}
    star_tests()


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    main()
