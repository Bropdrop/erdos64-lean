"""Incidence circuits of three or four ten-cycles. See README.md for coverage."""

from itertools import combinations, permutations, product
from collections import Counter
from functools import lru_cache


@lru_cache(None)
def layouts(h, e):
    k = len(h)
    left = (10 - k - sum(h) - 2 * sum(e)) // 2
    return [
        tuple(1 + e[i] + e[(i + 1) % k] + 2 * t[i] for i in range(k))
        for t in product(range(left + 1), repeat=k)
        if sum(t) == left and (k > 2 or t[0] <= t[1])
    ]


@lru_cache(None)
def shapes(m, d):
    return [(i, (i + 1) % m) for i in range(m)] + [(0, 2), (1, 3)][:d]


def require(ok, what):
    if not ok:
        raise ValueError(what)


def canonical(kind, edges):
    # Only used in the chorded census; preserve cycle and diagonal set.
    for sign, shift in product((1, -1), range(4)):
        perm = [(sign * i + shift) % 4 for i in range(4)]
        image = [""] * len(edges)
        for symbol, (a, b) in zip(kind, edges):
            e = (perm[a], perm[b])
            if e in edges:
                image[edges.index(e)] = symbol
            elif e[::-1] in edges:
                image[edges.index(e[::-1])] = {"X": "Y", "Y": "X"}.get(symbol, symbol)
            else:
                break
        else:
            if tuple(image) < kind:
                return False
    return True


def candidates(m, d):
    edges = shapes(m, d)
    I = [[j for j, e in enumerate(edges) if i in e] for i in range(m)]
    for kind in product("ULXY", repeat=len(edges)):
        if d and not canonical(kind, edges):
            continue
        h = tuple(3 if k == "L" else 1 for k in kind)
        options = []
        for i, index in enumerate(I):
            extra = tuple(
                int(kind[j] == ("X" if edges[j][0] == i else "Y")) for j in index
            )
            options.append(layouts(tuple(h[j] for j in index), extra))
        if not all(options):
            continue
        for t in product(range(2), repeat=len(edges)):
            pts = [
                [2 * j + (t[j] if edges[j][1] == i else 0) for j in P]
                for i, P in enumerate(I)
            ]
            for data in product(*options):
                if (sum(t[:m]) + sum(row[0] for row in data) + m) % 2:
                    continue
                yield "".join(kind), h, pts, data


def graph(h, pts, data):
    g = [[(i ^ 1, h[i // 2])] for i in range(2 * len(h))]
    for P, ds in zip(pts, data):
        for a, b, w in zip(P, P[1:] + P[:1], ds):
            g[a ^ 1].append((b, w))
            g[b].append((a ^ 1, w))
    return g


def issue(g, m):
    count = 0

    def go(u, n, used):
        nonlocal count
        for v, w in g[u]:
            if v == root and used.bit_count() >= 3:
                x = n + w
                if x < 10 or x in (16, 32):
                    return x
                if x == 10:
                    count += 1
                    if count > 2 * m:
                        return 10
            elif v > root and not (used >> v) & 1 and n + w <= 32:
                z = go(v, n + w, used | 1 << v)
                if z:
                    return z
        return None

    for root in range(len(g)):
        z = go(root, 0, 1 << root)
        if z:
            return z
    require(count == 2 * m, count)
    return None


@lru_cache(None)
def tiles(n):
    if n == 0:
        return ((),)
    return tuple((k,) + rest for k in (1, 3) if k + 1 <= n for rest in tiles(n - k - 1))


def getcores(K, H, P, D):
    # Expand each common path and each gap. A request records the old owners,
    # the visible interval, the full new run length, and whether compulsory.
    m = len(P)
    E = shapes(m, len(K) - m)
    paths = []
    fresh = 2 * len(H)

    def path(a, b, w):
        nonlocal fresh
        new = list(range(fresh, fresh + w - 1))
        fresh += w - 1
        return [a] + new + [b]

    shared = [path(2 * i, 2 * i + 1, h) for i, h in enumerate(H)]
    paths.extend([p[:] for p in shared])
    options = []
    for i, (idx, gaps) in enumerate(zip(P, D)):
        # Each gap leaves contact a at endpoint a^1 and arrives at b.
        for a, b, w in zip(idx, idx[1:] + idx[:1], gaps):
            p = path(a ^ 1, b, w)
            paths.append(p)
            left = K[a // 2] == ("X" if E[a // 2][0] == i else "Y")
            right = K[b // 2] == ("X" if E[b // 2][0] == i else "Y")
            if left:
                shared[a // 2].insert(0 if a % 2 else len(shared[a // 2]), p[1])
            if right:
                shared[b // 2].insert(0 if b % 2 == 0 else len(shared[b // 2]), p[-2])
            opts = []
            for tile in tiles(w - 1 - left - right):
                pos = left + 1
                reqs = []
                for length in tile:
                    q = p[pos : pos + length + 1]
                    if length == 3:
                        reqs.append((frozenset({i}), q, 3, "must"))
                        reqs.append((frozenset({i}), q[1:-1], 1, "must"))
                    else:
                        reqs.append((frozenset({i}), q, 1, "or"))
                        reqs.append((frozenset({i}), q, 3, "or"))
                    pos += length + 1
                opts.append(reqs)
            options.append(opts)
    fixed = []
    for i, k in enumerate(K):
        if k == "L":
            fixed.append((frozenset(E[i]), shared[i][1:-1], 1, "must"))
        elif k != "U":
            fixed.append((frozenset(E[i]), shared[i], 3, "must"))
    g = [set() for _ in range(fresh)]
    for p in paths:
        for a, b in zip(p, p[1:]):
            g[a].add(b)
            g[b].add(a)
    for variant in product(*options):
        require(all(2 <= len(row) <= 3 for row in g), g)
        yield g, fixed + sum(variant, [])


def check_new(g, gaps):
    # The order of adding these weighted paths has no effect on the test.
    key = tuple(sorted((min(a, b), max(a, b), w) for a, b, w in gaps))
    return valid_extension(tuple(tuple(sorted(row)) for row in g), key)


@lru_cache(20000)
def valid_extension(old, gaps):
    g = [[(b, 1) for b in row] for row in old]
    total = 0
    for a, b, w in gaps:

        def go(v, n, vis):
            nonlocal total
            if v == b:
                if n == 10:
                    total += 1
                return n < 10 or n in (16, 32) or total > 1
            for u, t in g[v]:
                if not (vis >> u) & 1 and n + t <= 32 and go(u, n + t, vis | 1 << u):
                    return True
            return False

        if go(a, w, 1 << a):
            return False
        g[a].append((b, w))
        g[b].append((a, w))
    require(total == 1, total)
    return True


def possibilities(g, R, m, i):
    a, p, t, c = R[i]
    others = [j for j, (b, q, u, _) in enumerate(R) if a.isdisjoint(b)]
    for r in range(min(m - len(a), 4) + 1):
        for js in permutations(others, r):
            toks = [R[j] for j in (i,) + js]
            if sum(len(b) for b, q, u, _ in toks) != len(
                frozenset().union(*(b for b, q, u, _ in toks))
            ):
                continue
            lengths = [len(q) - 1 for b, q, u, _ in toks]
            ex = [(u - l) // 2 for (_, q, u, _), l in zip(toks, lengths)]
            remaining = (10 - sum(lengths) - 2 * sum(ex) - len(toks)) // 2
            if remaining < 0:
                continue
            for cuts in product(range(remaining + 1), repeat=len(toks)):
                if sum(cuts) != remaining:
                    continue
                lens = [
                    1 + 2 * x + ex[k] + ex[k + 1 - len(ex)] for k, x in enumerate(cuts)
                ]
                for flips in product((1, -1), repeat=r):
                    s = [p] + [R[j][1][::f] for j, f in zip(js, flips)]
                    gaps = [(x[-1], y[0], w) for x, y, w in zip(s, s[1:] + s[:1], lens)]
                    if check_new(g, gaps):
                        yield js, gaps


def singleton_pair(g, x, y):
    # Both missing faces meet the core only in their disjoint prescribed runs.
    a, b, n = x
    c, d, m = y
    start = len(g)
    h = [row.copy() for row in g]
    for _ in range(n - 1):
        h[a].add(len(h))
        h.append({a})
        a = len(h) - 1
    h[a].add(b)
    h[b].add(a)
    if check_new(h, [y]):
        return True
    for k in (1, 3):
        for i, j in product(range(1, n - k), range(1, m - k)):
            for sign in (-1, 1):
                p, q = [start + i - 1, start + i + k - 1][::sign]
                if check_new(h, [(c, p, j), (q, d, m - k - j)]):
                    return True
    return False


def passes(g, R, m):
    compulsory = []
    for i, (a, p, t, c) in enumerate(R):
        if c == "or" and t == 3:
            continue
        if c == "must" and len(a) == 2:
            data = list(possibilities(g, R, m, i))
            if not data:
                return 0
            if len(data) == 1 and not data[0][0]:
                compulsory.append(data[0][1][0])
        elif not any(possibilities(g, R, m, i)):
            if c == "must" or not any(possibilities(g, R, m, i + 1)):
                return 0
    for x, y in combinations(compulsory, 2):
        if not singleton_pair(g, x, y):
            return 1
    return 2


def classify(g, R, K, D, m):
    # At each root, the two leftover runs have length one.
    for i in range(m):
        items = [(p, t, c) for owners, p, t, c in R if owners == {i}]
        require(len(items) == 4 and all(c == "or" for p, t, c in items), items)
    if m == 3:
        require(K in ("XXX", "YYY") and D == ((4, 4),) * 3, (K, D))
    else:
        require(K in ("ULUL", "LULU") and D == ((1, 5),) * 4, (K, D))
    for i, (a, p, t, c) in enumerate(R):
        for extra, gaps in possibilities(g, R, m, i):
            if not extra:
                continue
            require(m == 4 and len(extra) == 1 and len(a) == 1, (K, i, extra))
            b, q, u, _ = R[extra[0]]
            require(
                len(b) == 1 and t + u == 4 and all(w == 4 for x, y, w in gaps),
                (a, b, t, u, gaps),
            )
            require(
                any(
                    kind == "L" and set(edge) == a | b
                    for kind, edge in zip(K, shapes(4, 0))
                ),
                (a, b),
            )


def run(m, d):
    census = Counter()
    for K, H, P, D in candidates(m, d):
        census["placements"] += 1
        if issue(graph(H, P, D), m):
            continue
        census["initial"] += 1
        for g, r in getcores(K, H, P, D):
            census["tiled"] += 1
            stage = passes(g, r, m)
            if stage:
                census["single"] += 1
            if stage == 2:
                census["pair"] += 1
                classify(g, r, K, D, m)
    row = tuple(
        census[name] for name in ("placements", "initial", "tiled", "single", "pair")
    )
    print("order", m, "diagonals", d, "counts", row)
    return row


if __name__ == "__main__":
    expected = {
        (3, 0): (1372, 12, 28, 8, 8),
        (4, 0): (19208, 62, 288, 130, 2),
        (4, 1): (74512, 0, 0, 0, 0),
        (4, 2): (537312, 0, 0, 0, 0),
    }
    for (m, d), answer in expected.items():
        require(run(m, d) == answer, (m, d))
