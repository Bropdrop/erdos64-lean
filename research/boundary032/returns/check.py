"""Two separated links on a wide chain. See README.md for the coverage proof."""

from collections import Counter
from itertools import product

BITS = (0, 1)


def require(ok, item):
    if not ok:
        raise ValueError(item)


def lengths(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def contains(x, y):
    return (x & y) == y


def prune(rows):
    keep = []
    for x, y in sorted(set(rows), key=lambda pair: (sum(z.bit_count() for z in pair), pair)):
        if any((contains(x, p) and contains(y, q)) or (contains(x, q) and contains(y, p))
               for p, q in keep):
            continue
        keep.append((x, y))
    return keep


def step(rows, gaps=(1, 3)):
    out = []
    for x, y in rows:
        p, q = x | (y << 3), y | (x << 3)
        for d, e in (gaps, gaps[::-1]):
            out.append((p << d, q << e))
    return prune(out)


def initial(m):
    # First face contributes two, with the 3-join end labeled zero.
    rows = [(1 << 2, 0)]
    for _ in range(m - 2):
        rows = step(rows)
    return rows


def finish(rows):
    masks = set()
    for gaps in ((1, 5), (2, 4)):
        for x, y in step(rows, gaps):
            # Only one choice of the terminal twist gives even paths.
            z = (x | (y << 1)) if (x.bit_length() % 2) else (y | (x << 1))
            require(z and all(d % 2 == 0 for d in lengths(z)), (x, y))
            masks.add(z)
    return masks


def interval(rows, m):
    target = sum(1 << d for d in range(2*m + 4, 5*m - 3, 2))
    require(all(contains(z, target) for z in finish(rows)), m)


def induction(s):
    # Normalize m = s + 2k. The two ends of each mask move by 4k
    # and 10k respectively. Keep a dense overlap at the cut.
    cut = 2*s + 18
    window = (1 << (5*s - 5)) - (1 << (2*s - 2))
    low = (1 << cut) - 1

    def fold(z):
        return (((z >> 4) & low) | ((z >> 10) & ~low)) & window

    rows = prune((x & window, y & window) for x, y in initial(s))
    known = set()
    while tuple(rows) not in known:
        known.add(tuple(rows))
        require(len(known) < 20, s)
        for pair in rows:
            for z in pair:
                parity = (z.bit_length() - 1) % 2
                band = sum(1 << i for i in range(cut - 10, cut + 11) if i % 2 == parity)
                require(contains(z, band) and all(i % 2 == parity for i in lengths(z)), pair)
        interval(rows, s)
        rows = prune((fold(x), fold(y)) for x, y in step(step(rows)))
    print("base", s, "distinct families", len(known))


def add(g, path):
    for a, b in zip(path, path[1:]):
        g[a].add(b)
        g[b].add(a)


def hull(m, bits, mixed, direction):
    runs = [list(range(4*i, 4*i+4)) for i in range(m+1)]
    singles = [[4*(m+1)+2*i, 4*(m+1)+2*i+1] for i in range(m)]
    lines = runs.copy()
    for i, b in enumerate(bits):
        lines.append([runs[i][3*b], runs[i+1][0]])
        lines.append([runs[i][3-3*b], *singles[i], runs[i+1][3]])
    edge = runs[0][1:3] if mixed else singles[0]
    image = dict(zip(singles[-1], edge[::direction]))
    g = [set() for _ in range(6*m + 2)]
    for line in lines:
        add(g, [image.get(v, v) for v in line])
    return g, runs, singles


def cycle_counts(g):
    counts = Counter()

    def visit(v, n, used):
        for w in g[v]:
            if w == root and n > 2:
                counts[n] += 1
            elif w > root and not (used >> w) & 1:
                visit(w, n+1, used | (1 << w))

    for root in range(len(g)):
        visit(root, 1, 1 << root)
    return counts


def paths(g, start, limit, banned=()):
    out = [0] * len(g)

    def visit(v, n, used):
        out[v] |= 1 << n
        if n < limit:
            for w in g[v]:
                if not (used >> w) & 1:
                    visit(w, n+1, used | (1 << w))

    visit(start, 0, sum(1 << w for w in banned) | (1 << start))
    return out


def allowed(mask, d):
    return not (mask << d) & (((1 << 11) - 1) | (1 << 16) | (1 << 32))


def contacts(m, mixed, runs, singles):
    # A visible path and all old owners. At a free exterior run
    # either a wide partner or a narrow partner may appear.
    for i in range(1, m):
        yield runs[i][1:3], {i-1, i}
    for i in range(0 if mixed else 1, m-1):
        yield singles[i], {i}
    yield runs[0], ({0, m-1} if mixed else {0})
    yield runs[-1], {m-1}
    if not mixed:
        yield runs[0][1:3], {0}
    yield runs[-1][1:3], {m-1}


def exterior(g, sites):
    costs = {v: paths(g, v, 31) for line, _ in sites for v in (line[0], line[-1])}

    def extend(start, pos, used, left, extra):
        if extra and allowed(costs[pos][start], left):
            return True
        for line, owners in sites:
            if not used.isdisjoint(owners):
                continue
            for p in (line, line[::-1]):
                for d in range(1, left - len(p) + 1):
                    if allowed(costs[pos][p[0]], d) and extend(
                        start, p[-1], used | owners, left - d - len(p) + 1, True
                    ):
                        return True
        return False

    for line, owners in sites:
        require(not extend(line[0], line[-1], owners, 11 - len(line), False), line)


def small(m):
    counts = Counter()
    cases = []
    for tail in product(BITS, repeat=m-1):
        for mixed in (BITS if m == 6 else (0,)):
            for direction in (1, -1):
                g, runs, singles = hull(m, (0, *tail), mixed, direction)
                c = cycle_counts(g)
                if min(c) < 10 or c[10] != 2*m or c[16] or c[32]:
                    continue
                counts[mixed] += 1
                exterior(g, list(contacts(m, mixed, runs, singles)))
                if m == 6 and not mixed:
                    a = runs[0]
                    require((paths(g, a[0], 25)[a[3]] >> 25) & 1, a)
                    continue
                for end in (0, m):
                    p = runs[end]
                    banned = [] if mixed and end == 0 else p[1:3]
                    mask = paths(g, p[0], len(g)-1, banned)[p[-1]]
                    evens = sum(1 << d for d in lengths(mask) if d % 2 == 0)
                    cases.append((g, p, evens))
    require(counts == ({0: 5} if m == 5 else {0: 22, 1: 26}), counts)
    print("size", m, "clean hulls by mixed flag", dict(counts))
    return cases


def sums(a, b):
    out = 0
    for d in lengths(a):
        out |= b << d
    return out


def bridge(a, b, twists):
    g, x, _ = a
    h, y, _ = b
    i, j, k = twists
    v = len(g) + len(h)
    graph = [set(r) for r in g] + [{w + len(g) for w in r} for r in h]
    graph.extend(set() for _ in range(8))
    x = x[::(-1)**i]
    y = [u + len(g) for u in y[::(-1)**k]]
    p = list(range(v, v+4))
    add(graph, p)
    add(graph, [x[0], p[0]])
    add(graph, [x[3], v+4, v+5, p[3]])
    p = p[::(-1)**j]
    add(graph, [p[0], y[0]])
    add(graph, [p[3], v+6, v+7, y[3]])
    # Any other site on a new face would need a fresh gap from
    # v+4 to another degree-two vertex, of length at most seven.
    start = v + 4
    for u, mask in enumerate(paths(graph, start, 31)):
        if u != start and len(graph[u]) == 2:
            require(all(not allowed(mask, d) for d in range(1, 8)), (u, twists))



def exceptional(m):
    # Every still viable pair at h=4 includes these lengths on each side.
    return sum(1 << d for d in range(2*m + 2, 5*m - 1, 2))


def exceptional_words(m):
    """Recover all words at this side, without discarding supersets."""
    other = exceptional(23-m)
    bad = 0
    for t in lengths(other):
        for target in (48, 112):
            if t <= target:
                bad |= 1 << (target-t)

    def generate(gaps, x, y):
        a, b = x | (y << 3), y | (x << 3)
        if len(gaps) < m-2:
            for d, e in ((1, 3), (3, 1)):
                yield from generate(gaps + [(d, e)], a << d, b << e)
            return
        for d in (1, 2, 4, 5):
            u, v = a << d, b << (6-d)
            mask = u | (v << 1) if u.bit_length() % 2 else v | (u << 1)
            if mask & bad:
                continue
            for first in ((5, 1), (2, 4)):
                if first[0] == 2 and d in (2, 4):
                    continue
                yield [first, *gaps, (d, 6-d)]

    yield from generate([], 1 << 2, 0)


def restore(gaps):
    # End 0 of each join is incident with the first arc on both sides
    # except at the closing identification, which makes the lap odd.
    g = [set() for _ in range(6*len(gaps)+2)]
    fresh = iter(range(len(g)))

    def path(size, x=None, y=None):
        if x is None:
            x = next(fresh)
            y = next(fresh)
        line = [x, *(next(fresh) for _ in range(size-1)), y]
        add(g, line)
        return line

    joins = [path(1)] + [path(3)[::3] for _ in gaps[1:]]
    twist = 1 - sum(a for a, b in gaps) % 2
    joins.append(joins[0][::(-1)**twist])
    for i, (a, b) in enumerate(gaps):
        p = path(a, joins[i][0], joins[i+1][0])
        q = path(b, joins[i][1], joins[i+1][1])
        if i == 0:
            terminals = (p[1], q[1] if a == 2 else p[-2])
    require(next(fresh, None) is None, gaps)
    return g, terminals


def middle(bits):
    # Four faces, terminals 0,3 and 16,19. Only the three internal
    # wide runs are present here. The two end runs belong to the hulls.
    g = [set() for _ in range(28)]
    for v in (4, 8, 12):
        add(g, range(v, v+4))
    for i, bit in enumerate(bits):
        v = 4*i
        w = 20 + 2*i
        add(g, [v+3*bit, v+4])
        add(g, [v+3-3*bit, w, w+1, v+7])
    return g


def via_hulls(g, start, m, n):
    # Each side may be visited by traversing one of its return paths.
    # Size zero means stop at either terminal on that side.
    costs = [0] * len(g)
    extra = {}
    for a, b, size in ((0, 3, m), (16, 19, n)):
        if size:
            opts = exceptional(size) | sum(1 << d for d in range(3, 4*size, 4))
            extra[a] = b, opts
            extra[b] = a, opts

    def walk(x, used, mask):
        costs[x] |= mask
        for y in g[x]:
            if y not in used:
                walk(y, used | {y}, mask << 1)
        if x in extra:
            y, options = extra[x]
            if y not in used:
                walk(y, used | {y}, sums(options, mask))

    walk(start, {start}, 1)
    return costs


def four():
    target = ((1 << 11) - 1) | (1 << 16) | (1 << 32) | (1 << 64) | (1 << 128)
    words = []
    for m in range(6, 18):
        n = 23-m
        forbidden = set()
        for bits in product(BITS, repeat=4):
            g = middle(bits)
            # For a gap ending in the middle evaluate both hulls.
            for u, mask in enumerate(via_hulls(g, 23, m, n)):
                if u != 23 and len(g[u]) == 2:
                    require(all((mask << d) & target for d in range(1, 8)), (m, bits, u))
            # For a gap ending in the left hull use the other one.
            # Start 24 is the image of 23 upon reversing left and right.
            for start in (23, 24):
                costs = via_hulls(g, start, 0, n)
                for d in range(1, 8):
                    pair = tuple(sum(1 << t for t in range(23) if (costs[x] << (d+t)) & target)
                                 for x in (0, 3))
                    forbidden.add(pair)
                    forbidden.add(pair[::-1])
        tests = prune(forbidden)
        count = 0
        for gaps in exceptional_words(m):
            count += 1
            side, terminals = restore(gaps)
            x, y = [paths(side, v, 22) for v in terminals]
            for u, row in enumerate(side):
                if len(row) == 2:
                    require(all((a & x[u] or b & y[u]) and (b & x[u] or a & y[u])
                                for a, b in tests), (gaps, u))
        words.append(count)
    print("four-face bridge, tested hulls", words)


def pairs(five, six):
    returns = {5: {p for g, v, p in five}, 6: {p for g, v, p in six}}
    for m in range(7, 32):
        returns[m] = finish(initial(m))
    target = sum(1 << (2**k) for k in range(4, 9))
    missed = set()
    for n in range(10, 36):
        for m in range(5, n//2 + 1):
            for a, b in product(returns[m], returns[n-m]):
                z = sums(a, b)
                if m == 5:
                    need = sum(1 << d for d in range(2*n+8, 5*n-9, 2))
                    require(contains(z, need), (m, n, a, b))
                for h in range(5):
                    if not target & (z << (4*h)):
                        missed.add((n, h))
                        if h == 4:
                            require(n == 23 and m >= 6 and contains(a, exceptional(m))
                                    and contains(b, exceptional(n-m)), (m, n, a, b))
                            require(z & (1 << 104), (m, n))
    require(missed == {(11, 2), (23, 4)}, missed)
    count = 0
    for a, b in product(five, six):
        z = sums(a[-1], b[-1]) << 8
        if z & target:
            continue
        require(z & (1 << 56), z)
        for twists in product(BITS, repeat=3):
            bridge(a, b, twists)
            count += 1
    require(count == 16, count)
    print("missed pairs", sorted(missed), "bridge placements", count)


def main():
    for m in range(6, 14):
        interval(initial(m), m)
    induction(14)
    induction(15)
    five, six = small(5), small(6)
    require(all(contains(p, sum(1 << d for d in (14, 16, 18, 22, 26))) for g, v, p in five), five)
    pairs(five, six)
    four()


if __name__ == "__main__":
    main()
