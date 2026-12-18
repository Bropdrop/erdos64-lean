"""Finite cores for local spoke controls. Python 3.10+, no dependencies."""

from collections import Counter

# In SPOKES.md notation. The first tuple gives U. Remaining words add edges.
CORES = [
    (("xambyd54321cx",), ("ab", "m1", "cE4", "dF5", "2G3")),
    (("cxambyd", "c12345d", "c67890d"),
     ("ab", "13", "2E7", "47", "80", "mGHIJMG", "HIKH", "JMLJ")),
]


def graph(words):
    g = {}
    for w in words:
        for u, v in zip(w, w[1:]):
            assert u != v
            g.setdefault(u, set()).add(v)
            g.setdefault(v, set()).add(u)
    return g


def distances(g, source):
    queue = [source]
    dist = {source: 0}
    for u in queue:
        for v in g[u]:
            if v not in dist:
                queue.append(v)
                dist[v] = dist[u] + 1
    return dist


def paths(g, source, target):
    todo = [source]
    while todo:
        p = todo.pop()
        if p[-1] == target:
            yield p
        else:
            todo.extend(p + v for v in g[p[-1]] if v not in p)


def cycles(g):
    # Each simple cycle is seen when its last edge is added.
    partial = {u: set() for u in g}
    for u in sorted(g):
        for v in sorted(g[u]):
            if u < v:
                yield from paths(partial, u, v)
                partial[u].add(v)
                partial[v].add(u)


def power(n):
    return n >= 2 and n & (n - 1) == 0


def audit(index, words, extras):
    union = graph(words)
    g = graph(words + extras)
    n = len(g)
    assert g["x"] == set("ac") and g["y"] == set("bd")
    assert all(len(g[v]) == 3 for v in "ambcd")
    assert all(len(q) >= 2 for q in g.values())
    roots = {v for v in g if len(g[v]) == 2} - {"x", "y"}
    high = {v for v in g if len(g[v]) > 3}
    assert all(not g[v] & high for v in high)
    assert not high if index == 1 else not (high >= set("16") or high >= set("50"))
    dx, dy = (distances(g, v) for v in "xy")
    assert len(dx) == len(dy) == n
    assert all(min(dx[v], dy[v]) <= 6 for v in g)
    # After deleting any core vertex, every surviving component can reach
    # a root, so all of them remain connected via the new hub.
    for v in g:
        rest = {u: g[u] - {v} for u in g if u != v}
        remaining = set(rest)
        while remaining:
            component = set(distances(rest, min(remaining)))
            assert component & roots
            remaining -= component
    cs = list(cycles(g))
    assert not any(power(len(c)) for c in cs)
    odds = sorted(len(c) for c in cs if len(c) % 2)
    assert sum(odds[:2]) <= 16 and len(odds) >= 2
    terminal = list(paths(g, "x", "y"))
    selected = [p for p in terminal if power(len(p) - 1)]
    assert graph(selected) == union
    assert len(selected) == index + 1
    K = {u: g[u] - set("xy") for u in g if u not in "xy"}
    eligible = 0
    types = Counter()
    for u in sorted(K):
        offsets = {v: {len(p) - 1 for p in paths(K, v, u)} for v in "abcd"}
        h = 6 - max(dx[u], dy[u]) if u in roots else 0
        for depth in range(h + 1):
            if depth == 0 and (u in "abcd" or max(dx[u], dy[u]) > 6):
                continue
            choices = ""
            for v in "abcd":
                lengths = {t + depth for t in offsets[v]}
                assert not any(t > 6 and power(t + 2) for t in lengths)
                if lengths & {2, 6}:
                    choices += v
            assert "ab" in choices or "cd" in choices
            copies = 1 if depth == 0 else 2**(depth - 1)
            eligible += copies
            types[choices] += copies
    print("Core", index, "order", n, "roots", "".join(sorted(roots)))
    print("Cycle lengths", sorted({len(p) for p in cs}), "first odd lengths", odds[:2])
    print("Power paths", sorted(selected))
    print("Eligible vertices", eligible, "short links", dict(sorted(types.items())))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to check assertions.")
    for i, core in enumerate(CORES, 1):
        audit(i, *core)
