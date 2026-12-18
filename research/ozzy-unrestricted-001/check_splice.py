"""Independent mixed path, block, and two-block control tests. Stdlib only."""

from collections import Counter
from itertools import combinations, permutations
from math import comb, perm


def graph(paths):
    g = {}
    for path in paths:
        for a, b in zip(path, path[1:]):
            g.setdefault(a, set()).add(b)
            g.setdefault(b, set()).add(a)
    return g


def routes(g, a, b):
    todo = [(a,)]
    while todo:
        p = todo.pop()
        if p[-1] == b:
            yield p
        else:
            todo.extend(p+(v,) for v in g[p[-1]] if v not in p)


def cycles(g):
    for s in g:
        todo = [(s,)]
        while todo:
            p = todo.pop()
            for v in g[p[-1]]:
                if v == s and len(p) > 2 and p[1] < p[-1]:
                    yield p
                elif v > s and v not in p:
                    todo.append(p+(v,))


def power(n):
    return n >= 2 and not n & (n-1)


def switches(p, q):
    # Each shared edge is assigned to the first path. The remaining
    # color changes uniquely specify a cycle, if one exists.
    common = sorted(set(p) & set(q))
    red = edges(p)
    for k in range(2,len(common)+1,2):
        for sites in combinations(common,k):
            internal, selected, links = set(), set(), []
            valid = True
            for color, path in enumerate((p,q)):
                order = sorted(path.index(v) for v in sites)
                for a,b in zip(order[::2],order[1::2]):
                    seg = path[a:b+1]
                    es = edges(seg)
                    if (color and es & red) or internal.intersection(seg[1:-1]):
                        valid = False
                    internal.update(seg[1:-1])
                    selected.update(es)
                    links.append((seg[0],seg[-1]))
            if not valid or len(selected) < 3:
                continue
            seen = {sites[0]}
            for _ in sites:
                for a,b in links:
                    if a in seen or b in seen:
                        seen.update((a,b))
            if len(seen) == k:
                yield frozenset(selected), sites


def mixed(m, n):
    # Partial injections between internal positions, with fresh names outside.
    p = tuple(range(m+1))
    stats = Counter()
    for k in range(m):
        for inds in combinations(range(1, n), k):
            for vals in permutations(range(1, m), k):
                q = [0, *range(m+1, m+n), m]
                for i, v in zip(inds, vals):
                    q[i] = v
                stats['pairs'] += 1
                g = graph([p,q])
                cs = list(cycles(g))
                detected = list(switches(p,q))
                expected = {frozenset(edges(c+(c[0],))) for c in cs}
                assert len(detected) == len(expected)
                assert {e for e,s in detected} == expected
                stats['cycles'] += len(expected)
                hits = [(i,j) for j,i in enumerate(q) if i <= m]
                sums = [a+b for a,b in hits if a]
                if p[1] != q[1]:
                    least = min(sums)
                    assert any(0 in c and len(c) == least for c in cs)
                    if power(least):
                        stats['least dyadic'] += 1
                # Consecutive or nonconsecutive corners, either orientation.
                dyadic = False
                shifted = False
                for (i,j),(u,v) in combinations(hits, 2):
                    if any(min(i,u) < a < max(i,u) and j < b < v for a,b in hits):
                        continue
                    d = abs(i-u)+v-j
                    if d <= 2:
                        continue
                    vertices = set(p[min(i,u):max(i,u)+1]) | set(q[j:v+1])
                    assert any(len(c) == d and vertices == set(c) for c in cs)
                    stats['boxes'] += 1
                    if power(d):
                        dyadic = True
                        if abs(i-u) != v-j:
                            shifted = True
                stats['dyadic box'] += int(dyadic)
                if not dyadic and any(power(len(e)) for e,s in detected):
                    assert all(len(s) == 4 for e,s in detected if power(len(e)))
                    if not stats['extra']:
                        print("additional example",p,q,[(s,len(e)) for e,s in detected if power(len(e))])
                    stats['extra'] += 1
                stats['unequal arms'] += int(shifted)
                stats['dyadic cycle'] += int(any(power(len(c)) for c in cs))
    assert stats['pairs'] == sum(comb(m-1,k)*perm(n-1,k) for k in range(m))
    print((m,n), dict(sorted(stats.items())))
    return stats


def blocks():
    checked = kept = 0
    for t in range(2, 10):
        g = graph((0,2*i+2,2*i+3,1) for i in range(t))
        for a in g:
            if len(g[a]) != 2:
                continue
            for b in g:
                if b == a:
                    continue
                checked += 1
                ps = list(routes(g,a,b))
                ok = all(len({p[-2] for p in ps if p[1] == v}) >= 2 for v in g[a])
                expect = t >= 3 and b >= 2 and a//2 != b//2
                assert ok == expect
                if ok:
                    kept += 1
                    d = 2 if a%2 == b%2 else 3
                    assert {len(p)-1 for p in ps} == {d,d+2,d+4}
                    cells = {(p[1],p[-2]) for p in ps}
                    assert len(cells) == 4
                    assert any({len(p)-1 for p in ps if (p[1],p[-2]) == pair}
                               == {d+4} for pair in cells)
    print("oriented endpoint choices", checked, "retained", kept)


def edges(p):
    return {frozenset(e) for e in zip(p,p[1:])}


def control():
    g = graph(('AxrB','AzsB','ApqB','CyRD','CzSD','CPQD'))
    assert len(g) == 15 and sum(max(0,3-len(g[v])) for v in g) == 10
    assert Counter(map(len,cycles(g))) == {6:6}
    ps = list(routes(g,'x','y'))
    counts = Counter(len(p)-1 for p in ps)
    used = [edges(p) for p in ps if power(len(p)-1)]
    assert counts == {4:1,6:2,8:5,10:4,12:4}
    assert set.union(*used) == {frozenset((v,w)) for v in g for w in g[v]}
    assert not set.intersection(*used)
    # One deletion at each of the two distinct images w={x,y} and z.
    tests = 0
    for end in 'xy':
        for a in g[end]:
            for b in g['z']:
                assert any(frozenset((end,a)) not in e and frozenset(('z',b)) not in e
                           for e in used)
                tests += 1
    print("two-block control", dict(sorted(counts.items())), "paired deletions", tests)


def long_controls():
    # The two possible shapes if the only even length at most 16 is 12.
    for n in (1,2):
        arms = ['xamby','xc','dy','c12345d','c67890d'][:3+n]
        g = graph(arms)
        assert Counter(map(len,cycles(g))) == {12: n*(n+1)//2}
        ps = list(routes(g,'x','y'))
        assert Counter(len(p)-1 for p in ps) == {4:1,8:n}
        assert not set.intersection(*(edges(p) for p in ps))
        print("12-cycle control", n, "long arms", len(g), "vertices")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    total = Counter()
    for m,n in ((2,4),(2,8),(2,16),(4,8),(4,16)):
        total.update(mixed(m,n))
    print("all mixed controls",dict(sorted(total.items())))
    assert (total['pairs'],total['cycles'],total['dyadic box'],total['dyadic cycle'],
            total['extra']) == (3792,24973,2642,2792,150)
    blocks()
    control()
    long_controls()
