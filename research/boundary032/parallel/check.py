"""Two one-edge joins with a further identification between the two arms."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from research.boundary030.chains.check import issue, pairs, prune, require


def masks():
    # At position zero we choose just one of the arcs. Protecting the
    # shorter arc's interior can force the longer one only if d >= 3.
    states = defaultdict(set)
    for first, b in product((1, 3), repeat=2):
        for d, e in pairs(first, b):
            for u in ([d, e] if d >= 3 else [d]):
                states[first, b, int(first == 1)].add((1 << u, 0))
    targets = sum(1 << i for i in (2, 4, 6, 8, 10, 16, 32, 64, 128, 256, 512))
    failures = set()
    for m in range(2, 50):
        nxt = defaultdict(set)
        for (w, a, k), row in states.items():
            k += int(a == 1)
            if k > 2:
                continue
            for b in (1, 3):
                for d, e in pairs(a, b):
                    for x, y in row:
                        for i, j in [(x, y), (y, x)]:
                            nxt[w, b, k].add(((i | j << a) << d, (j | i << a) << e))
        states = {key: list(prune(row)) for key, row in nxt.items()}
        for w in (1, 3):
            if any(z.bit_length() % 2 == 1 and not z & targets
                   for x, y in states.get((w, w, 2), []) for z in [x | y << w, y | x << w]):
                failures.add(m)
    print("protected exceptions through 49", sorted(failures))
    require(failures == set(range(3, 8)), failures)


def test(m, w, op, split, stats):
    twist = sum(d for d, e in op) % 2
    hits = []
    for x in product(range(2), repeat=m):
        paid = [x[i-1] ^ x[i] ^ int(i == 0 and twist) for i in range(m)]
        size = sum(w[i]*paid[i] + op[i][x[i]] for i in range(m))
        if size <= 10 or size in (16, 32, 64):
            if size < 20:
                return
            hits.append((x, paid))
    stats["words"] += 1
    n = 0
    anchors = []
    for width in w:
        anchors.append(list(range(n, n+width+1)))
        n += width+1
    sites = [[], []]
    lines = anchors.copy()
    for i, pair in enumerate(op):
        group = int(i >= split)
        for x, d in enumerate(pair):
            a = anchors[i][-1 if x ^ (twist if i == 0 else 0) else 0]
            b = anchors[(i+1) % m][-1 if x else 0]
            line = [a, *range(n, n+d-1), b]
            lines.append(line)
            n += d-1
            if all(h[i] == x for h, y in hits):
                for pos in range(1, d-1):
                    sites[group].append(([i], line[pos:pos+2]))
        if w[i] == 3 and all(y[i] for h, y in hits):
            sites[group].append(([i-1, i], anchors[i][1:3]))
    for (ix, a), (iy, b) in product(*sites):
        if len(ix) == len(iy) == 2 or any((i-j) % m in [1, m-1] for i in ix for j in iy):
            continue
        for path in (b, b[::-1]):
            h = dict(zip(a, path))
            g = [set() for _ in range(n)]
            for line in lines:
                for u, v in zip(line, line[1:]):
                    u, v = h.get(u, u), h.get(v, v)
                    g[u].add(v)
                    g[v].add(u)
            stats["glues"] += 1
            require(issue([[(v, 1) for v in row] for row in g], m),
                    (m, w, op, ix, a, iy, path))


def small():
    counts = []
    for m in [5, 6, 7]:
        for j in range(1, m//2+1):
            w = tuple(1 if i in (0, j) else 3 for i in range(m))
            rows = [list(pairs(w[i], w[(i+1) % m])) for i in range(m)]
            for i in range(1, m):
                rows[i] += [(v, u) for u, v in rows[i] if v != u]
            stats = Counter()
            for op in product(*rows):
                stats["tried"] += 1
                test(m, w, op, j, stats)
            counts.append((stats["tried"], stats["words"], stats["glues"]))
            print(m, j, *counts[-1])
    require(counts == [(400, 0, 0), (750, 0, 0), (800, 8, 320), (1500, 20, 800),
                       (1500, 18, 852), (1600, 203, 0), (3000, 430, 2), (3000, 411, 4)],
            counts)


if __name__ == "__main__":
    masks()
    small()
