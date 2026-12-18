"""Check the short odd cycle location and the 23-vertex control."""
from collections import Counter
from itertools import product


def graph(*walks):
    g = {}
    for walk in walks:
        for u, v in zip(walk, walk[1:]):
            assert u != v
            g.setdefault(u, set()).add(v)
            g.setdefault(v, set()).add(u)
    return g


def paths(g, a, b):
    todo = [(a,)]
    while todo:
        p = todo.pop()
        if p[-1] == b:
            yield p
        else:
            todo.extend(p + (v,) for v in g[p[-1]] - set(p))


def cycles(g):
    partial = {v: set() for v in g}
    for u in g:
        for v in g[u]:
            if u < v:
                yield from paths(partial, u, v)
                partial[u].add(v)
                partial[v].add(u)


def check_control():
    g = graph(range(9), (0,9,10,4,3,11,12,13,8),
              (0,1,14,15,16,17,18,13,8), (7,19,20,21,22,9))
    for v in g:
        old = {next(w for w in g if w != v)}
        for _ in g:
            old |= set.union(*(g[u] for u in old)) - {v}
        assert old == g.keys() - {v}
    assert Counter(map(len, g.values())) == {2: 17, 3: 6}
    assert len(g[0] | g[8]) == 4
    assert all(len(g[u]) == 3 for u in g[0] | g[8])
    cs = list(cycles(g))
    assert {len(c) for c in cs} == {7,9,10,11,13,14,15,18,20}
    ps = list(paths(g, 0, 8))
    assert {len(p)-1 for p in ps} == {7,8,12,13,14,15,19}
    used = [{frozenset(e) for e in zip(p,p[1:])} for p in ps if len(p) == 9]
    assert not set.intersection(*used)
    print("Control cycles", dict(sorted(Counter(map(len, cs)).items())))
    print("Control paths", dict(sorted(Counter(len(p)-1 for p in ps).items())))


def check_pairs():
    # First path 0 through 8. Each new position can be fresh or
    # a previously named vertex at displacement at most one.
    choices = [[i+8] + [j for j in range(1,8) if abs(i-j) <= 1]
               for i in range(1,8)]
    counts = Counter()
    for q in product(*choices):
        if len(set(q)) != 7 or q[0] == 1 or q[-1] == 7:
            continue
        overlaps = [(i,j) for i,j in enumerate(q, 1) if j < 8]
        if not any(i != j for i,j in overlaps):
            continue
        g = graph(range(9), (0,*q,8))
        if any(len(g[v]) > 3 for v in g[0] | g[8]):
            continue
        if min(len(p)-1 for p in paths(g, 0, 8)) != 7:
            continue
        cs = list(cycles(g))
        if any(len(c) in {4,8,16} for c in cs):
            continue
        sums = [i+j for i,j in overlaps]
        m, n = min(sums), 16-max(sums)
        assert any(0 in c and 8 not in c and len(c) == m for c in cs)
        assert any(8 in c and 0 not in c and len(c) == n for c in cs)
        assert {m,n} & {3,5,7}
        counts[tuple(sorted((m,n)))] += 1
    print("Opposite pairs", sum(counts.values()), dict(sorted(counts.items())))
    assert sum(counts.values()) == 84


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    check_control()
    check_pairs()
