"""Intervals of even lengths and two-link circuits in the A/B contact system."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import sys

# Reuse the prior core construction and the path insertion test.
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from research.boundary029.small.check import check_new, getcores, graph, issue, layouts, require, shapes


def pairs(a, b):
    for d in range(1, (10 - a - b) // 2 + 1):
        if a == b == 3 and d == 2:
            continue
        yield d, 10 - a - b - d


def prune(rows):
    # Comparing only pairs with the same two minimum lengths is sufficient.
    groups = defaultdict(list)
    for x, y in rows:
        groups[x & -x, y & -y].append((x, y))
    for bucket in groups.values():
        kept = []
        for x, y in sorted(bucket, key=lambda p: p[0].bit_count() + p[1].bit_count()):
            if not any(x & u == u and y & v == v for u, v in kept):
                kept.append((x, y))
                yield x, y


def block():
    # State key is (mean arc sum, next width), values are length masks
    # indexed by which of the two arcs has just been taken.
    states = {(0, a): {(1, 0)} for a in (1, 3)}
    counts = []
    for _ in range(10):
        new = defaultdict(set)
        for (mean, a), row in states.items():
            for b in (1, 3):
                out = new[mean + 5 - (a + b) // 2, b]
                for d, e in pairs(a, b):
                    for x, y in row:
                        p, q = x | y << a, y | x << a
                        out.add((p << d, q << e))
                        out.add((q << d, p << e))
        states = {key: list(prune(row)) for key, row in new.items()}
        counts.append(sum(map(len, states.values())))
    for (mean, a), row in states.items():
        for x, y in row:
            for z in (x | y << a, y | x << a):
                parity = (z.bit_length() - 1) % 2
                mask = sum(1 << i for i in range(min(40, mean + 4), 48) if i % 2 == parity)
                require(mask.bit_count() >= 4 and z & mask == mask, (mean, a, z))
    print("ten-position states", counts)


def words(m, k):
    if k == 0:
        yield (3,) * m
    if k == 1:
        yield (1,) + (3,) * (m - 1)
    if k == 2:
        for j in range(1, m // 2 + 1):
            yield (1,) + (3,) * (j - 1) + (1,) + (3,) * (m - j - 1)


def circuit(w, protected=False, wide=False):
    # Width w[i] precedes position i. Absorb the first m-1 internal
    # twists into the arc orders, then try both closures.
    states = {(1, 0, 0, 1)}
    for i, a in enumerate(w):
        choices = list(pairs(a, w[(i + 1) % len(w)]))
        if not i:
            if wide:
                choices = [(1, 5)]
            states = {(1 << d, 0, 0, (0 if protected else 1 << e)) for d, e in choices}
            continue
        new = set()
        for x, y, u, v in states:
            p, q = x | y << a, y | x << a
            r, s = u | v << a, v | u << a
            for d, e in choices:
                new.add((p << d, q << e, r << d, s << e))
                new.add((p << e, q << d, r << e, s << d))
        states = new
    targets = sum(1 << i for i in (2, 4, 6, 8, 10, 16, 32, 64, 128))
    misses = 0
    for x, y, u, v in states:
        for z in (x | v | (y | u) << w[0], y | u | (x | v) << w[0]):
            if z.bit_length() % 2 == 1 and not z & targets:
                misses += 1
    return len(states), misses


def short():
    bad = {}
    for m in range(3, 14):
        totals = []
        for k in range(3):
            rows = [circuit(w) for w in words(m, k)]
            misses = sum(r[1] for r in rows)
            if misses:
                bad[m, k] = misses
            totals.append(sum(r[0] for r in rows))
        print("order", m, "final states", totals)
    print("misses", bad)
    require(set(bad) == {(4, 2), (6, 2)}, bad)


def protect():
    misses = Counter()
    for m in range(3, 15):
        for j in range(m + 1):
            # If j = m all joins are wide.
            w = tuple(1 if i == j else 3 for i in range(m))
            _, failures = circuit(w, protected=True)
            if failures:
                misses[m, int(j != m)] += failures
        for j in range(2, m):
            # An unscheduled wide run lies on the five-edge gap of face zero.
            w = tuple(1 if i in (0, j) else 3 for i in range(m))
            _, failures = circuit(w, protected=True, wide=True)
            if failures:
                misses[m, 2] += failures
    print("protected misses", sorted(misses.items()))
    require(set(misses) == {(6, 1), (7, 1), (4, 2), (6, 2), (7, 2)}, misses)


def inspect_shortcut(w, options, twist, fixed, stats):
    # Number the joining paths first and then each pair of arcs.
    m = len(options)
    anchors = []
    n = 0
    for width in w:
        anchors.append(list(range(n, n + width + 1)))
        n += width + 1
    arcs = {}
    for i, pair in enumerate(options):
        for x, length in enumerate(pair):
            a = anchors[i][-1 if x ^ (twist if i == 0 else 0) else 0]
            b = anchors[(i + 1) % m][-1 if x else 0]
            arcs[i, x] = [a, *range(n, n + length - 1), b]
            n += length - 1

    def glue(source, targets):
        for target in targets:
            require(len(source) == len(target), (source, target))
            for path in (target, target[::-1]):
                stats["gluings"] += 1
                h = dict(zip(source, path))
                g = [set() for _ in range(n)]
                for line in anchors + list(arcs.values()):
                    for x, y in zip(line, line[1:]):
                        u, v = h.get(x, x), h.get(y, y)
                        g[u].add(v)
                        g[v].add(u)
                if max(map(len, g)) <= 3:
                    require(issue([[(v, 1) for v in row] for row in g], m),
                            (options, twist, source, path))

    if w.count(1) == 1:
        for i, p in fixed.items():
            require(len(arcs[i, p]) == 4, (options, i, p))
            targets = [anchors[j][1:3] for j in range(1, m) if 3 <= (j-i) % m <= m-2]
            targets.extend(arcs[j, q][1:3] for j, q in fixed.items() if 2 <= j-i <= m-2)
            glue(arcs[i, p][1:3], targets)
    else:
        targets = []
        for i in range(2, m-1):
            if i in fixed:
                q = fixed[i]
                for start in range(1, options[i][q]-3):
                    targets.append(arcs[i, q][start:start+4])
            if i >= 3 and w[i] == 1:
                if min(options[i-1]) >= 2:
                    targets.append([arcs[i-1, 0][-2], *anchors[i], arcs[i-1, 1][-2]])
                if min(options[i]) >= 2:
                    targets.append([arcs[i, 0][1], *anchors[i], arcs[i, 1][1]])
        glue(arcs[0, 1][1:5], targets)


def shortcuts():
    for m, k in product((6, 7), (1, 2)):
        stats = Counter()
        for j in ([m] if k == 1 else range(2, m)):
            w = tuple(1 if i in (0, j) else 3 for i in range(m))
            rows = [list(pairs(w[i], w[(i+1) % m])) for i in range(m)]
            if k == 2:
                rows[0] = [(1, 5)]
            for i in range(1, m):
                rows[i] += [(e, d) for d, e in rows[i] if d != e]
            for options in product(*rows):
                stats["words"] += 1
                twist = sum(pair[0] for pair in options) % 2
                hits = []
                for x in product(range(2), repeat=m):
                    length = sum(options[i][x[i]] for i in range(m))
                    length += x[-1] ^ x[0] ^ twist
                    length += sum(w[i] * (x[i-1] ^ x[i]) for i in range(1, m))
                    if length <= 10 or length in (16, 32, 64):
                        hits.append(x)
                if k == 1:
                    require(hits, options)
                    fixed = {i: hits[0][i] for i in range(m) if
                             all(x[i] == hits[0][i] and options[i][x[i]] == max(options[i])
                                 for x in hits)}
                    if not fixed:
                        continue
                else:
                    if any(not x[0] for x in hits):
                        continue
                    fixed = {i: x for i, pair in enumerate(options) for x in (0, 1)
                             if pair[x] >= 5 and all(y[i] == x for y in hits)}
                stats["fixed"] += 1
                inspect_shortcut(w, options, twist, fixed, stats)
        print("one extra meeting", m, k, sorted(stats.items()))


def possible(g, x, y, length):
    # Necessary condition on one gap, tested against paths in the core.
    def visit(u, n, seen):
        if u == y:
            return n >= 10 and n not in (16, 32)
        if n == 32:
            return True
        for v in g[u]:
            if not (seen >> v & 1) and not visit(v, n + 1, seen | (1 << v)):
                return False
        return True
    return visit(x, length, 1 << x)


def partner(g, records, owners, initial, first=0):
    # All further contacts of a face meeting the core at a specified edge.
    def visit(s, extra, used, remaining, gaps):
        if remaining >= extra + first + 1 and (remaining - extra - first) % 2:
            if check_new(g, gaps + [(s, initial[0], remaining)]):
                return True
        for other, path, run, _ in records:
            if not used.isdisjoint(other):
                continue
            e = (run + 1 - len(path)) // 2
            for length in range(1 + extra + e, remaining - len(path) + 1 - e, 2):
                for x, y in ((path[0], path[-1]), (path[-1], path[0])):
                    if possible(g, s, x, length) and visit(
                        y, e, used | other, remaining - length - len(path) + 1,
                        gaps + [(s, x, length)]
                    ):
                        return True
        return False
    return visit(initial[-1], first, owners, 9, [])


def six():
    m = 6
    stats = Counter()
    edges = shapes(m, 0)
    indices = [[j for j, pair in enumerate(edges) if i in pair] for i in range(m)]
    for gap in (1, 2, 3):
        for x, y in product("UXY", repeat=2):
            kind = x + "L" * (gap - 1) + y + "L" * (m - gap - 1)
            h = tuple(1 if k != "L" else 3 for k in kind)
            options = []
            for i, row in enumerate(indices):
                e = tuple(int(kind[j] == ("X" if edges[j][0] == i else "Y")) for j in row)
                options.append(layouts(tuple(h[j] for j in row), e))
            for t, p in orderings(m):
                for d in product(*options):
                    if (sum(t) + sum(v[0] for v in d) + m) % 2:
                        continue
                    stats["placements"] += 1
                    if issue(graph(h, p, d), m):
                        continue
                    stats["cores"] += 1
                    for g, records in getcores(kind, h, p, d):
                        stats["tilings"] += 1
                        for owners, path, run, _ in records:
                            if len(owners) == 2 and run == 1 and not partner(g, records, owners, path):
                                break
                        else:
                            raise ValueError(("surviving tiling", kind, t, d, records))
    print("six-face test", sorted(stats.items()))
    require(dict(stats) == dict(placements=5568, cores=44, tilings=60), stats)


def rings():
    # Minimum chord span. Use the clean circuit cut off by that chord.
    for m in (3, 4):
        gap = [(1, 3)] * (m - 2)
        for first in ((1, 5), (2, 4)):
            d = (first, (1, 5), *gap)
            for _, p in orderings(m):
                h = (1,) + (3,) * (m - 1)
                require(issue(graph(h, p, d), m), ("short link", m, p, d))
        print("short returns on ring", m, 2 << m, "rejected")
    m = 6
    h = (3,) * m
    d = ((1, 3),) * m
    tested = 0
    for _, p in orderings(m):
        if issue(graph(h, p, d), m):
            continue
        tested += 1
        for g, records in getcores("L" * m, h, p, d):
            for owners, path, run, _ in records:
                if len(owners) == 1 and run == 1 and not any(
                    partner(g, records, owners, path, e) for e in (0, 1)
                ):
                    break
            else:
                raise ValueError(("six-ring extension", p, d))
    require(tested == 26, tested)
    print("six-ring geometries", 1 << m, "cores", tested, "extensions", 0)


def orderings(m):
    edges = shapes(m, 0)
    indices = [[j for j, pair in enumerate(edges) if i in pair] for i in range(m)]
    for t in product(range(2), repeat=m):
        p = [[2*j + (t[j] if edges[j][1] == i else 0) for j in row]
             for i, row in enumerate(indices)]
        yield t, p


if __name__ == "__main__":
    block()
    short()
    protect()
    shortcuts()
    six()
    rings()
