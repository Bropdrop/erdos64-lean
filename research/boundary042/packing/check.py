#!/usr/bin/env python3
"""Exhaust the series-parallel profiles and verify the three bounded runs.

Read PROFILES.md for the induction and the charging argument in README.md
for why these local tests suffice. Only the Python standard library is used.
"""
from functools import lru_cache
from itertools import product

if not __debug__:
    raise RuntimeError("run without -O, the checks use assertions")

CYCLES = {4, 8, 16}
BETWEEN = {2, 6, 14}
TO_POLE = {1, 3, 7, 15}
NONE = frozenset()
ONE = frozenset({1})
EDGE = (1, 1, ONE, NONE, NONE, NONE, NONE)
BLANK = (2, 2, NONE, NONE, NONE, NONE, NONE)
TYPES = list(product(range(3), repeat=2))
FREE = (2, 2)


@lru_cache(maxsize=None)
def add(p, q):
    return frozenset(i + j for i in p for j in q if i + j <= 16)


def conflict(p, q):
    return any(k - i in q for i in p for k in BETWEEN)


def allowed(s, i, j):
    # i and j describe the left and right poles. A path from a low
    # to a pole in Z_0 may use the other pole if it lies outside Z_1.
    a, b, lengths, p, q, u, v = s
    if i <= 1 and TO_POLE.intersection(p if (i, j) == (0, 2) else u):
        return False
    if j <= 1 and TO_POLE.intersection(q if (j, i) == (0, 2) else v):
        return False
    return True


def series(left, right, i, j):
    a, b, l, p, q, u, v = left
    c, d, m, r, s, w, z = right
    first = v if i == 0 else q
    second = w if j == 0 else r
    if conflict(first, second):
        return None
    if b + c == 2:
        if BETWEEN.intersection(first | second):
            return None
        p = p | l
        s = s | m
    result = (a, d, add(l, m), p | add(l, r), s | add(m, q),
              p | add(l, w), s | add(m, v))
    return result if allowed(result, i, j) else None


def parallel(left, right, i, j):
    a, b, l, p, q, u, v = left
    c, d, m, r, s, w, z = right
    if (1 in l and 1 in m) or CYCLES.intersection(add(l, m)):
        return None
    if i != 0 and (conflict(u, w if j == 0 else r) or conflict(u if j == 0 else p, w)):
        return None
    if j != 0 and (conflict(v, z if i == 0 else s) or conflict(v if i == 0 else q, z)):
        return None
    result = (2, 2, l | m,
              p | r | add(l, z) | add(m, v),
              q | s | add(l, w) | add(m, u),
              u | w, v | z)
    return result if allowed(result, i, j) else None


def combinations(i, j):
    yield series, (i, 2), (2, j), 1
    yield parallel, (i, j), (i, j), 0


def saturate():
    # Max-plus closure. The fixed point bounds *all* expression depths.
    table = {t: {EDGE: 0} for t in TYPES}
    for step in range(20):
        nxt = {t: dict(row) for t, row in table.items()}
        for i, j in TYPES:
            row = nxt[i, j]
            for join, a, b, extra in combinations(i, j):
                for (x, nx), (y, ny) in product(table[a].items(), table[b].items()):
                    result = join(x, y, i, j)
                    if result is not None:
                        row[result] = max(row.get(result, 0), nx + ny + extra)
        if table == nxt:
            return table
        table = nxt
    raise AssertionError("no fixed point")


def weaker(x, y):
    return (x[0] >= y[0] and x[1] >= y[1]
            and all(p <= q for p, q in zip(x[2:], y[2:])))


def prune(states):
    def score(x):
        return sum(len(s) for s in x[2:]) - x[0] - x[1]
    out = []
    for x in sorted(states, key=score):
        if not any(weaker(y, x) for y in out):
            out.append(x)
    return set(out)


def extend(sides, dirty):
    # One step above a specified subtree, with a clean sibling.
    nxt = {}
    for i, j in TYPES:
        candidates = set()
        for join, a, b, _ in combinations(i, j):
            for xs, ys in ((dirty[a], sides[b]), (sides[a], dirty[b])):
                for x, y in product(xs, ys):
                    result = join(x, y, i, j)
                    if result is not None:
                        candidates.add(result)
        nxt[i, j] = prune(candidates)
    return nxt


def check_strips(sides):
    dirty = {t: {BLANK} for t in TYPES}
    for _ in range(22):
        dirty = extend(sides, dirty)
    assert not any(dirty.values())
    print("strip profiles after 22 joins: 0")


def check_leaves(table):
    # Enumerate every expression still possible after the necessary
    # tests on restoring the root edge. Duplicate expressions are fine.
    row = table[FREE]
    productions = {x: [] for x in row}
    for join, _, _, extra in combinations(*FREE):
        for a, b in product(row, repeat=2):
            result = join(a, b, *FREE)
            if result is not None:
                assert all((row[result],1 in result[2]) > (row[p],1 in p[2]) for p in (a,b))
                productions[result].append((a, b, extra))

    def expressions(x):
        if x == EDGE:
            yield None
        for a, b, extra in productions[x]:
            for left, right in product(expressions(a), expressions(b)):
                yield extra, left, right

    def fill(g, x, y, expr):
        if expr is None:
            assert x != y and y not in g[x]
            g[x].add(y)
            g[y].add(x)
        else:
            extra, left, right = expr
            if extra:
                new = len(g)
                g.append(set())
                fill(g, x, new, left)
                fill(g, new, y, right)
            else:
                fill(g, x, y, left)
                fill(g, x, y, right)

    def witness(g):
        def visit(v, seen):
            if v and len(g[v]) == 2 and len(seen) - 1 in BETWEEN:
                return True
            return any(visit(z, seen | {z}) for z in g[v] - seen)
        return any(visit(v, {v}) for v in range(1, len(g)) if len(g[v]) == 2)

    tested = 0
    for state in row:
        a, b, l, p, q, u, v = state
        if 1 in l or CYCLES.intersection(add(ONE, l)):
            continue
        if b == 1 and BETWEEN.intersection(q | add(ONE, u)):
            continue
        for expr in expressions(state):
            g = [{1}, {0}]
            fill(g, 0, 1, expr)
            assert witness(g)
            tested += 1
    print("rooted leaf expressions checked explicitly:", tested)


def close_block(state, continuation):
    # Restore the root edge. The second pole is the articulation
    # leading to the next block iff continuation is not None.
    a, b, l, p, q, u, v = state
    if 1 in l or CYCLES.intersection(add(ONE, l)):
        return None
    from_root = p | add(ONE, v)
    from_other = q | add(ONE, u)
    if continuation is not None:
        if conflict(continuation, from_other):
            return None
        from_root |= add(l | ONE, continuation)
    elif b == 1:
        if BETWEEN.intersection(from_other):
            return None
        from_root |= l | ONE
    return 2, from_root


def attach(x, y, continuation):
    # The articulation leading to the next block is the internal
    # vertex of this series join. It has an extra incident edge.
    a, b, l, p, q, u, v = x
    if conflict(q | y[3], continuation):
        return None
    augmented = a, 2, l, p | add(l, continuation), q | continuation, u, v
    return series(augmented, y, *FREE)


def grow_block(side, continuation):
    out = set()
    for x in side:
        result = close_block(x, continuation)
        if result is not None:
            out.add(result)
    current = prune({s for x, y in product(side, repeat=2)
                     if (s := attach(x, y, continuation)) is not None})
    for _ in range(22):
        nxt = set()
        for x in current:
            result = close_block(x, None)
            if result is not None:
                out.add(result)
            for y in side:
                for s in (series(x, y, *FREE), series(y, x, *FREE),
                          parallel(x, y, *FREE)):
                    if s is not None:
                        nxt.add(s)
        current = prune(nxt)
    assert not current
    return out


def check_chains(side):
    pending = {(2, NONE)}
    counts = []
    for _ in range(8):
        out = set()
        for degree, tail in pending:
            # Prepend a bridge.
            if degree == 2:
                out.add((1, add(ONE, tail)))
            elif not BETWEEN.intersection(tail):
                out.add((1, add(ONE, tail | {0})))
            # Prepend a nontrivial block.
            out.update(grow_block(side, tail))
        pending = {(d, p) for d, p in out
                   if not any((d, p) != (e, q) and e >= d and q <= p
                              for e, q in out)}
        counts.append(len(pending))
    assert not pending
    print("chain profile counts:", counts)


def main():
    table = saturate()
    assert max(max(row.values()) for row in table.values()) == 9
    assert table[0, 2] == {EDGE: 0} and table[2, 0] == {EDGE: 0}
    print("clean profiles by pole types:", [len(table[t]) for t in TYPES])
    print("maximum clean interior order: 9")
    sides = {t: prune(table[t]) for t in TYPES}
    check_strips(sides)
    check_leaves(table)
    check_chains(sides[FREE])


if __name__ == "__main__":
    main()
