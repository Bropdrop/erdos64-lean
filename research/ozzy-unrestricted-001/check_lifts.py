"""Exact spectra of two cubic graphs from Packet 042. Python >=3.10."""

import argparse
from heapq import heappop, heappush
from pathlib import Path

CONTROL = Path(__file__).resolve().parents[1] / "boundary042/tree/control.txt"
# Local indexing agrees with check_abelian.py. Vertex 3 stands alone.
BLOCKS = [
    [9, 10, 6, 8, 12, 11, 7, 13, 14, 15, 18, 17, 16, 1, 5],
    [27, 28, 25, 26, 30, 29, 21, 31, 32, 33, 36, 35, 34, 23, 24],
    [42, 43, 37, 39, 41, 40, 38, 44, 45, 46, 49, 47, 48, 22, 19],
    [53, 54, 50, 52, 56, 55, 51, 59, 60, 61, 63, 62, 57, 58, 20],
    [70, 71, 69, 66, 68, 67, 2, 75, 74, 65, 73, 76, 77, 72, 64],
    [85, 84, 83, 80, 81, 82, 4, 91, 90, 79, 87, 88, 89, 86, 78],
    [95, 96, 92, 94, 98, 97, 93, 101, 102, 103, 105, 104, 99, 100, 0],
    [3],
]
SHIFT6 = {(2, 3): 3, (2, 5): 1, (3, 4): 5, (5, 7): 2, (6, 7): 4}
SHIFT67 = {
    (8, 14): 20,
    (16, 22): 37,
    (17, 22): 18,
    (19, 42): 46,
    (20, 27): 57,
    (20, 23): 33,
    (21, 39): 44,
    (24, 30): 37,
    (25, 30): 62,
    (25, 27): 34,
    (26, 37): 25,
    (28, 35): 28,
    (28, 31): 13,
    (29, 47): 3,
    (32, 38): 32,
    (33, 38): 8,
    (33, 35): 50,
    (34, 45): 26,
    (36, 43): 41,
    (36, 39): 58,
    (40, 46): 58,
    (40, 45): 56,
    (41, 46): 40,
    (41, 43): 16,
    (44, 47): 26,
}
ROUTES = [
    [7, 4, 0, 5, 42, 19, 17, 22],
    [7, 4, 0, 6, 1, 2, 13, 8, 14, 9, 10, 21, 16, 22],
    [
        7,
        4,
        0,
        6,
        1,
        2,
        13,
        8,
        14,
        9,
        10,
        21,
        16,
        22,
        17,
        18,
        29,
        24,
        30,
        15,
        12,
        19,
        42,
        5,
        23,
        20,
        27,
        25,
        26,
        3,
        44,
        40,
        46,
        31,
        28,
        35,
        33,
        38,
        32,
        37,
    ],
    [
        7,
        4,
        0,
        6,
        1,
        2,
        13,
        8,
        14,
        9,
        11,
        34,
        33,
        38,
        23,
        5,
        42,
        41,
        43,
        18,
        17,
        19,
        12,
        15,
        45,
        40,
        46,
        31,
        28,
        35,
        10,
        21,
        39,
        36,
        32,
        37,
        26,
        3,
        44,
        47,
        29,
        24,
        30,
        25,
        27,
        20,
        16,
        22,
    ],
]
SHORT = [4, 7, 22, 2369, 2371, 2364, 2367, 2397, 1138, 1115, 1113, 1114, 1125, 39, 6, 0]


def link(g, u, v):
    assert 0 <= u < len(g) and 0 <= v < len(g) and u != v and v not in g[u]
    g[u].add(v)
    g[v].add(u)


def edges(g):
    return ((u, v) for u, ns in enumerate(g) for v in sorted(ns) if u < v)


def cubic(g):
    seen = {0}
    queue = [0]
    for u in queue:
        assert len(g[u]) == 3 and u not in g[u]
        for v in g[u]:
            assert u in g[v]
            if v not in seen:
                seen.add(v)
                queue.append(v)
    assert len(seen) == len(g)


def cycle(g, p):
    assert len(p) == len(set(p)) >= 3
    assert all(u in g[p[i - 1]] for i, u in enumerate(p))


def split_control():
    g = [set() for _ in range(106)]
    rows = CONTROL.read_text().splitlines()
    for i, row in zip(range(3, 106), rows, strict=True):
        v, a, b, c, m = map(int, row.split())
        assert v == i and 0 <= m < 8
        for j, w in enumerate((a, b, c)):
            if (m >> j) & 1:
                link(g, v, w)
    link(g, 0, 24)
    cubic(g)
    assert sorted(v for b in BLOCKS for v in b) == list(range(106))
    bead = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 6), (4, 6)]
    piece = [set() for _ in range(15)]
    for u, v in bead:
        link(piece, u, v)
        link(piece, u + 7, v + 7)
    for u, v in [(2, 9), (5, 14), (12, 14)]:
        link(piece, u, v)
    for b in BLOCKS[:-1]:
        assert all(
            {b[j] for j in piece[i]} == g[v].intersection(b) for i, v in enumerate(b)
        )
    owner = {v: i for i, b in enumerate(BLOCKS) for v in b}
    quotient = [set() for _ in BLOCKS]
    port = {}
    for u, v in edges(g):
        i, j = owner[u], owner[v]
        if i != j:
            link(quotient, i, j)
            port[i, j] = BLOCKS[i].index(u)
            port[j, i] = BLOCKS[j].index(v)
    cubic(quotient)
    for i, ns in enumerate(quotient):
        assert sorted(port[i, j] for j in ns) == ([0] * 3 if i == 7 else [6, 13, 14])
    assert {(1, 2), (1, 3), (2, 3)} <= set(edges(quotient))
    assert all(port[i, j] != 14 for i in (1, 2, 3) for j in (1, 2, 3) if i != j)
    return quotient, piece, port


def local_paths(piece):
    paths = {(0, 0): {1: [0]}}  # singleton
    lengths = set()
    triangles = set()
    ports = {6, 13, 14}

    def extend(p):
        if len(p) >= 3 and p[0] in piece[p[-1]]:
            lengths.add(len(p))
            if len(p) == 3:
                triangles.add(tuple(sorted(p)))
        if p[0] in ports and p[-1] in ports and len(p) > 1:
            paths.setdefault((p[0], p[-1]), {}).setdefault(len(p), p)
        for v in sorted(piece[p[-1]].difference(p)):
            extend(p + [v])

    for v in range(15):
        extend([v])
    assert lengths == {3, 5, 6, 7, *range(9, 16)} and len(triangles) == 4
    for a in ports:
        for b in ports - {a}:
            assert set(paths[a, b]) == set(range(4 if 14 in (a, b) else 6, 16))
    print("Internal spectrum", sorted(lengths), "triangles per piece", len(triangles))
    return paths


def lift(g, n, shifts):
    h = [set() for _ in range(n * len(g))]
    assert shifts.keys() <= set(edges(g))
    for u, v in edges(g):
        for k in range(n):
            j = (k + shifts.get((u, v), 0)) % n
            link(h, u + k * len(g), v + j * len(g))
    cubic(h)
    return h


def follow(g, p):
    q = [p[0]]
    for i in range(1, 67 * len(p) + 1):
        (v,) = [u for u in g[q[-1]] if u % 48 == p[i % len(p)]]
        if i == 67 * len(p):
            assert v == q[0]
        else:
            q.append(v)
    cycle(g, q)
    return q


def site(u, i):
    return 106 * (u // 8) + BLOCKS[u % 8][i]


def expand(q, piece, port):
    g = [set() for _ in range(len(q) // 8 * 106)]
    for u in range(len(q)):
        if u % 8 != 7:
            for i, j in edges(piece):
                link(g, site(u, i), site(u, j))
    for u, v in edges(q):
        link(g, site(u, port[u % 8, v % 8]), site(v, port[v % 8, u % 8]))
    cubic(g)
    return g


def lower_bound(q, port, minimum):
    # Edge weights are doubled to avoid fractions. Delete each edge and
    # rule out any alternate path that would give a strictly smaller cycle.
    half = {0: 1, 6: 6, 13: 6, 14: 2}
    weight = {
        (u, v): half[port[u % 8, v % 8]] + half[port[v % 8, u % 8]]
        for u in range(len(q))
        for v in q[u]
    }
    for a, b in edges(q):
        cutoff = 2 * minimum - weight[a, b]
        d = {a: 0}
        todo = [(0, a)]
        while todo:
            du, u = heappop(todo)
            if du != d[u]:
                continue
            assert u != b, (a, b, du)
            for v in q[u]:
                if (u, v) == (a, b) or (u, v) == (b, a):
                    continue
                dv = du + weight[u, v]
                if dv < d.get(v, cutoff):
                    d[v] = dv
                    heappush(todo, (dv, v))


def verify(q, routes, minimum, piece, port, paths, export):
    g = expand(q, piece, port)
    n = len(g)
    lower_bound(q, port, minimum)
    intervals = []
    for p in routes:
        cycle(q, p)
        choices = [
            paths[port[u % 8, p[i - 1] % 8], port[u % 8, p[(i + 1) % len(p)] % 8]]
            for i, u in enumerate(p)
        ]
        lo = sum(min(row) for row in choices)
        hi = sum(max(row) for row in choices)
        intervals.append((lo, hi, p, choices))
    last = minimum - 1
    assert min(row[0] for row in intervals) == minimum
    for lo, hi, _, _ in sorted(intervals, key=lambda row: row[0]):
        assert lo <= last + 1
        last = max(last, hi)
    assert last == n
    print(
        "Connected cubic order",
        n,
        "external intervals",
        [(a, b) for a, b, *_ in intervals],
    )
    targets = [1 << k for k in range(2, n.bit_length()) if 1 << k >= minimum] + [n]
    witnesses = []
    for target in targets:
        lo, hi, p, choices = next(
            row for row in intervals if row[0] <= target <= row[1]
        )
        remaining = target - lo
        path = []
        for u, row in zip(p, choices, strict=True):
            extra = min(remaining, max(row) - min(row))
            path.extend(site(u, i) for i in row[min(row) + extra])
            remaining -= extra
        assert len(path) == target
        cycle(g, path)
        witnesses.append(" ".join(map(str, [target, *path])))
    print("Checked full cycles", targets)
    print("First forbidden cycle", witnesses[0])
    if export:
        export.mkdir(exist_ok=True, parents=True)
        (export / f"{n}.edges").write_text("".join(f"{u} {v}\n" for u, v in edges(g)))
        (export / f"{n}.cycles").write_text("\n".join(witnesses) + "\n")


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--export", type=Path, help="write edge lists and cycle witnesses"
    )
    args = parser.parse_args()
    base, piece, port = split_control()
    paths = local_paths(piece)
    small = lift(base, 6, SHIFT6)
    large = lift(small, 67, SHIFT67)
    verify(small, ROUTES, 33, piece, port, paths, args.export)
    big = [follow(large, p) for p in ROUTES]
    h = big[-1]
    bridges = [h[a : b + 1] for a, b in [(38, 73), (40, 115), (45, 206), (46, 319)]]
    verify(large, [SHORT, *bridges, *big], 65, piece, port, paths, args.export)


if __name__ == "__main__":
    main()
