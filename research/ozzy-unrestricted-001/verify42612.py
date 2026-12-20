"""Check the 42,612 lift from the explicit first cover and 25 cotree shifts."""

import sys
from hashlib import sha256
from itertools import permutations
from pathlib import Path
from time import process_time

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
base = [set() for _ in range(106)]
for i, line in enumerate(Path(sys.argv[1]).read_text().splitlines(), 3):
    v, a, b, c, mask = map(int, line.split())
    assert v == i and 0 <= mask < 8 and all(0 <= w < v for w in (a, b, c))
    for j, w in enumerate((a, b, c)):
        if (mask >> j) & 1:
            assert w not in base[v]
            base[v].add(w)
            base[w].add(v)
assert 24 not in base[0]
base[0].add(24)
base[24].add(0)
shift = {(22, 58): 3, (19, 78): 1, (20, 64): 5, (86, 3): 2, (93, 3): 4}
assert all(b in base[a] for a, b in shift)
shift.update({(b, a): -d for (a, b), d in shift.items()})
g = {
    106 * s + v: {106 * ((s + shift.get((v, w), 0)) % 6) + w for w in base[v]}
    for s in range(6)
    for v in range(106)
}
assert all(
    len(ns) == 3 and v not in ns and all(v in g[w] for w in ns) for v, ns in g.items()
)

# Contract each sheet into seven pieces and one singleton. Verify a
# partition and a three-edge boundary with distinct destination pieces.
blocks = [
    [3],
    [0, *range(92, 106)],
    [1, 5, *range(6, 19)],
    [2, *range(64, 78)],
    [4, *range(78, 92)],
    [19, 22, *range(37, 50)],
    [20, *range(50, 64)],
    [21, *range(23, 37)],
]
parts = [[106 * s + v for v in block] for s in range(6) for block in blocks]
assert sorted(v for block in parts for v in block) == list(range(636))
perm = [7, 6, 0, 4, 5, 2, 3, 1]
parts = [parts[8 * (i // 8) + perm.index(i % 8)] for i in range(48)]
owner = {v: i for i, block in enumerate(parts) for v in block}
exits = []
for i, block in enumerate(parts):
    links = [(owner[w], v) for v in block for w in g[v] if owner[w] != i]
    assert len(links) == len(dict(links)) == 3
    exits.append(dict(links))

# Every cycle either stays inside a piece or uses exactly two boundary
# edges at each visited piece. Record every attainable path order.
inside = set()


def internal(path):
    x, v = path[0], path[-1]
    if len(path) >= 3 and x in g[v]:
        inside.add(len(path))
    for w in g[v]:
        if w > x and w not in path and owner[w] == owner[x]:
            internal(path + [w])


def paths(v, y, path):
    if v == y:
        yield path
        return
    for w in g[v]:
        if owner[w] == owner[v] and w not in path:
            yield from paths(w, y, path + [w])


for v in g:
    internal([v])
assert inside == {3, 5, 6, 7, *range(9, 16)}
options = {}
for i, out in enumerate(exits):
    for a, b in permutations(out, 2):
        x, y = out[a], out[b]
        orders = {len(p): p for p in paths(x, y, [x])}
        assert min(orders) in (1, 4, 6)
        assert set(orders) == set(range(min(orders), max(orders) + 1))
        options[a, i, b] = orders
start = process_time()
V = [
    20,
    37,
    18,
    46,
    57,
    33,
    44,
    37,
    62,
    34,
    25,
    28,
    13,
    3,
    32,
    8,
    50,
    26,
    41,
    58,
    58,
    56,
    40,
    16,
    26,
]
E = [
    (0, 4),
    (0, 6),
    (0, 5),
    (1, 6),
    (1, 2),
    (1, 3),
    (2, 3),
    (2, 5),
    (3, 4),
    (4, 7),
    (5, 7),
    (6, 7),
]
seen = {0}
tree = set()
while len(seen) < 48:
    x, y = min((u, v) for u in seen for v in exits[u] if v not in seen)
    seen.add(y)
    tree.add(tuple(sorted((x, y))))
non_tree = []
for a in range(48):
    for b, c in E:
        if a % 8 not in (b, c):
            continue
        (w,) = [x for x in exits[a] if x % 8 == b + c - a % 8]
        if w > a and (a, w) not in tree:
            non_tree.append((a, w))
assert len(set(non_tree)) == len(non_tree) == 25
jump = dict(zip(non_tree, V))
print("shifts", jump)
jump.update({(v, u): -d for (u, v), d in jump.items()})


def move(i, j):
    return j + 48 * ((i // 48 + jump.get((i % 48, j), 0)) % 67)


Q = [[move(i, j) for j in exits[i % 48]] for i in range(3216)]
assert all(len(set(B)) == 3 and all(i in Q[t] for t in B) for i, B in enumerate(Q))


# Each state is an oriented edge, with positive turn weights. A cycle
# through a given oriented edge corresponds to state-to-itself motion.
def row(start):
    q = [[] for _ in range(72)]
    q[0].append((start, [start[0]]))
    scanned = set()
    for weight in range(len(q)):
        for edge, route in q[weight]:
            if edge == start and weight:
                return weight, route
            if edge in scanned:
                continue
            scanned.add(edge)
            a, b = edge
            for c in Q[b]:
                if c == a:
                    continue
                m = min(options[a % 48, b % 48, c % 48])
                if weight + m < len(q):
                    q[weight + m].append(((b, c), route + [b]))
    return (len(q), [])


best = min(row((i, j)) for i in range(48) for j in Q[i])
assert best[0] == 65
print("minimum", best, "cpu", process_time() - start)
# Expand every lifted edge on the full physical graph (vertex 636*t+v).
G = [set() for _ in range(42612)]
for i in range(42612):
    v = i % 636
    for w in g[v]:
        G[i].add(w + 636 * ((i // 636 + jump.get((owner[v], owner[w]), 0)) % 67))
assert all(
    len(ns) == 3 and i not in ns and all(i in G[w] for w in ns)
    for i, ns in enumerate(G)
)
print(
    "adjacency hash",
    sha256(
        "".join(
            f"{i} {w}\n" for i, ns in enumerate(G) for w in sorted(ns) if i < w
        ).encode()
    ).hexdigest(),
)
# Lift the Hamiltonian cycle of the 48-piece graph, in the numbering of check_lifts.py.
base_ham = [
    0,
    3,
    2,
    1,
    7,
    5,
    12,
    10,
    9,
    15,
    14,
    37,
    39,
    33,
    16,
    4,
    45,
    47,
    46,
    21,
    23,
    22,
    11,
    8,
    44,
    42,
    41,
    24,
    27,
    38,
    13,
    20,
    32,
    35,
    34,
    36,
    29,
    6,
    43,
    40,
    28,
    26,
    25,
    31,
    30,
    19,
    18,
    17,
]
base_ham = [8 * (v // 8) + perm[v % 8] for v in base_ham]
h = [base_ham[0]]
for t in range(1, 3216):
    h.append(move(h[-1], base_ham[t % 48]))
assert len(set(h)) == 3216 and all(h[i - 1] in Q[v] for i, v in enumerate(h))


def choices(p):
    assert len(set(p)) == len(p) and all(p[i - 1] in Q[v] for i, v in enumerate(p))
    return [
        options[p[i - 1] % 48, v % 48, p[(i + 1) % len(p)] % 48]
        for i, v in enumerate(p)
    ]


def interval(p):
    c = choices(p)
    return sum(min(o) for o in c), sum(max(o) for o in c)


def actual(p, m):
    turns = choices(p)
    r = m - sum(min(o) for o in turns)
    cycle = []
    for v, o in zip(p, turns):
        d = min(max(o) - min(o), r)
        cycle.extend(i + 636 * (v // 48) for i in o[min(o) + d])
        r -= d
    assert len(set(cycle)) == len(cycle) == m and all(
        cycle[i - 1] in G[v] for i, v in enumerate(cycle)
    )
    return cycle


bounds = []
pos = {v: i for i, v in enumerate(h)}
for i, v in enumerate(h):
    (w,) = [x for x in Q[v] if x != h[i - 1] and x != h[(i + 1) % len(h)]]
    j = pos[w]
    j += 3216 * (j < i)
    bounds.append((i, j))
# Fast sums of consecutive turns with both endpoint turns adjusted to the chord.
h2 = h + h
lo = [0]
hi = [0]
for i, v in enumerate(h2):
    o = options[h2[i - 1] % 48, v % 48, h2[(i + 1) % len(h2)] % 48]
    lo.append(lo[-1] + min(o))
    hi.append(hi[-1] + max(o))
span = []
for i, j in bounds:
    a = options[h2[j] % 48, h2[i] % 48, h2[i + 1] % 48]
    b = options[h2[j - 1] % 48, h2[j] % 48, h2[i] % 48]
    span.append(
        (lo[j] - lo[i + 1] + min(a) + min(b), hi[j] - hi[i + 1] + max(a) + max(b), i, j)
    )
routes = [best[1][:-1]]
while interval(routes[-1])[1] + 1 < interval(h)[0]:
    end = interval(routes[-1])[1]
    d, e, i, j = max((r for r in span if r[0] <= end + 1), key=lambda r: r[1])
    assert e > end
    p = h2[i : j + 1]
    assert interval(p) == (d, e)
    print("chord", i, j % 3216)
    routes.append(p)
routes.append(h)
covered = 64
for p in routes:
    d, e = interval(p)
    print("interval", d, e, len(p))
    assert d <= covered + 1
    for n in sorted({d, e} | {2**a for a in range(7, 16) if d <= 2**a <= e}):
        c = actual(p, n)
    covered = max(covered, e)
assert covered == 42612
print(
    "verified exact spectrum",
    sorted(inside),
    "and [65,42612], cpu",
    process_time() - start,
)
