"""Cycle-space and orbit-type checks for EIGHT.md."""

import runpy
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")
lifts = runpy.run_path(str(Path(__file__).with_name("check_lifts.py")))
q, piece, port = lifts["split_control"]()
g = lifts["expand"](q, piece, port)
edge_id = {e: i for i, e in enumerate(lifts["edges"](g))}
assert len(g) == 106 and len(edge_id) == 159
basis = {}
witnesses = []


def insert(path):
    assert len(path) == 32
    lifts["cycle"](g, path)
    row = 0
    for i, v in enumerate(path):
        u = path[i - 1]
        row ^= 1 << edge_id[min(u, v), max(u, v)]
    assert row.bit_count() == 32
    while row:
        i = row.bit_length() - 1
        if i not in basis:
            basis[i] = row
            witnesses.append(path)
            break
        row ^= basis[i]


def routes(v, x, y):
    def extend(p):
        if p[-1] == y:
            yield [lifts["site"](v, i) for i in p]
            return
        for w in sorted(piece[p[-1]].difference(p)):
            yield from extend(p + [w])

    return list(extend([x]))


# Vary a single piece at a time, distributing unused length greedily
# among the others. The property needed is independence of the resulting
# edge vectors. Exhaustion of the simple cycles is unnecessary.
for word in ["043125", "04316", "0431675", "043216", "04325", "0432576", "0475"]:
    p = list(map(int, word))
    lifts["cycle"](q, p)
    opts = [
        routes(v, port[v, p[i - 1]], port[v, p[(i + 1) % len(p)]])
        for i, v in enumerate(p)
    ]
    for i, row in enumerate(opts):
        for fixed in row:
            choices = opts.copy()
            choices[i] = [fixed]
            low = sum(min(map(len, r)) for r in choices)
            high = sum(max(map(len, r)) for r in choices)
            if low <= 32 <= high:
                extra = 32 - low
                path = []
                for r in choices:
                    start = min(map(len, r))
                    inc = min(extra, max(map(len, r)) - start)
                    path.extend(next(a for a in r if len(a) == start + inc))
                    extra -= inc
                insert(path)
assert len(basis) == len(edge_id) - len(g) == 53
assert {u for path in witnesses for u in path} == set(range(106))


def partitions(n, minimum=1):
    if n == 0:
        yield ()
    for a in range(minimum, n + 1):
        if a & (a - 1):
            for rest in partitions(n - a, a):
                yield (a, *rest)


assert list(partitions(8)) == [(3, 5)]
print("rank", len(basis), "on", len(g), "vertices and", len(edge_id), "edges")
print("orbit types avoiding powers at degree 8", list(partitions(8)))
