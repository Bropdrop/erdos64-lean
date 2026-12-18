"""Chord and exterior-route tests for the twelve-cycle. DFS adapted from check_exits.py."""
from collections import Counter
from collections import defaultdict
from itertools import combinations

ARMS = ('xabcydefghijx',)
PORTS = CUBIC = 'abcdefghij'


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


def survives(chords):
    # Insert the chords one at a time. Every newly formed forbidden cycle
    # or dyadic terminal path first appears upon insertion of its last chord.
    adj = graph()
    for a,b in chords:
        if any(v in CUBIC and len(adj[v]) >= 3 for v in (a,b)):
            return False
        if forbidden(adj, a, b, 1):
            return False
        adj[a].add(b)
        adj[b].add(a)
    return True


def allowed(g, pairs):
    """The proposed routes have mutually disjoint fresh interiors."""
    if not pairs:
        return True
    (u, v, length), *rest = pairs
    if forbidden(g, u, v, length):
        return False
    fresh = ''.join(chr(200 + len(pairs)*30 + i) for i in range(length-1))
    path = u + fresh + v
    h = {a: g[a].copy() for a in g}
    for a, b in zip(path, path[1:]):
        h.setdefault(a, set()).add(b)
        h.setdefault(b, set()).add(a)
    return allowed(h, rest)


def test(g, sites, limit):
    # One inserted edge. The old route would have length 2 (loop),
    # 3 (duplicate) or a power plus one, up to the chosen limit.
    assert 3 <= limit <= 12
    opts = [(u, v) for u, v in combinations(sites, 2)
            if all(forbidden(g, u, v, length)
                   for length in [2, 3, 5, 9] if length <= limit)]
    for (u, v), (w, t) in combinations(opts, 2):
        if len({u, v, w, t}) < 4:
            continue
        # Two inserted edges. Power two also tests the parallel case.
        if any(allowed(g, [(u, a, i), (v, b, j)])
               for a, b in [(w, t), (t, w)]
               for i in range(2, limit+1) for j in range(2, limit+1)
               if power(i+j-2)):
            continue
        return u+v, w+t
    return None


def main():
    g0 = graph()
    options = [a+b for a,b in combinations(PORTS,2)
               if b not in g0[a] and survives([a+b])]
    groups = {k:[c for c in combinations(options,k) if survives(c)]
              for k in range(5)}
    counts = [len(groups[k]) for k in range(5)]
    print('Chord counts', counts)
    assert counts == [1, 21, 37, 13, 0]
    blocked = []
    for chords in groups[3]:
        g = graph(chords)
        sites = [v for v in PORTS if len(g[v]) == 2]
        assert len(sites) == 4
        def forced(short):
            return {u+v for u,v in combinations(sites,2)
                    if all(forbidden(g,u,v,l) for l in short)}
        odd = forced([2,3,5,9])
        even = forced([2,3,4,6,10])
        assert len(odd | even) >= 2
        print(chords, 'P+1', sorted(odd), 'P+2', sorted(even))
        common = set(sites)
        for u, v in combinations(sites, 2):
            if any(not forbidden(g, u, v, length) for length in [2, 4, 8]):
                common &= {u, v}
        if common:
            blocked.append(chords)
    print('One-site covers', blocked)
    assert blocked == [('ac','df','hj'), ('bg','df','hj'), ('bg','dh','fj')]
    counts = Counter()
    for chords in groups[2]:
        g = graph(chords)
        sites = [v for v in PORTS if len(g[v]) == 2]
        assert len(sites) == 6
        for limit in [12,8,6,5,4,3]:
            if test(g,sites,limit):
                counts[limit] += 1
                break
    print('Two-chord lower tests', counts)
    assert counts == {12:23, 8:6, 6:1, 5:1, 4:4, 3:2}


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Rerun without -O.')
    main()
