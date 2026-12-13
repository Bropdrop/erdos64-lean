"""Through-edge configurations, minimum-cover exchanges and two controls."""

from collections import Counter, defaultdict
from itertools import product, combinations
from pathlib import Path
import sys


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def orders(pairs, depth=4):
    """Orient the left tree in all ways ignoring switches of empty branches."""
    if depth == 0:
        yield [(0, y) for x, y in pairs]
        if len(pairs) == 2:
            yield [(0, y) for x, y in reversed(pairs)]
        return
    half = 1 << (depth-1)
    left = [(x, y) for x, y in pairs if not x & half]
    right = [(x, y) for x, y in pairs if x & half]
    if not left or not right:
        yield from orders(pairs, depth-1)
        return
    for a, b in product(orders(left, depth-1), orders(right, depth-1)):
        yield a + [(x + half, y) for x, y in b]
        yield b + [(x + half, y) for x, y in a]


def orient_right(seq):
    """For the given left order, send each first-visited right child to zero."""
    first = {}
    result = []
    for x, y in seq:
        z = 0
        for d in (3, 2, 1, 0):
            bit = y >> d & 1
            b = first.setdefault((d, y >> (d+1)), bit)
            z = 2*z + (b ^ bit)
        result.append((x, z))
    return tuple(result)


def canonical(pairs):
    return min(orient_right(seq)
               for p in (pairs, [(y, x) for x, y in pairs])
               for seq in orders(p))


def prefix(x, y):
    return 4 - (x ^ y).bit_length()


def free(leaves):
    """Allow leaves used once and one leaf per unused subtree."""
    result = {}
    for z in range(16):
        if leaves.count(z) < 2:
            result.setdefault(tuple(prefix(z, x) for x in leaves), z)
    return result.values()


def enlarge(pairs):
    for x, y in product(free([a for a, b in pairs]), free([b for a, b in pairs])):
        if all(prefix(a, x) + prefix(b, y) in (0, 2, 3, 4) for a, b in pairs):
            yield canonical(pairs + ((x, y),))


def edge(x, y):
    return (x, y) if x < y else (y, x)


def face(x, y):
    """Roots 2 and 3. Children of v are 2*v and 2*v+1."""
    a, b = 32+x, 48+y
    result = {(2, 3), (a, b)}
    for _ in range(4):
        result.update(((a//2, a), (b//2, b)))
        a //= 2
        b //= 2
    return result


def graph(pairs):
    g = defaultdict(set)
    for a, b in set.union(*(face(x, y) for x, y in pairs)):
        g[a].add(b)
        g[b].add(a)
    return g


def cycles(g):
    """All simple cycles, anchored at the least vertex, in one direction."""
    def extend(x, path, seen):
        for y in g[x]:
            if y == start and len(path) > 2 and path[1] < x:
                yield path
            elif y > start and y not in seen:
                yield from extend(y, path+[y], seen | {y})

    for start in sorted(g):
        yield from extend(start, [start], {start})


def valid(pairs):
    return all(len(c) >= 10 and len(c) not in (16, 32) for c in cycles(graph(pairs)))


def full(pairs):
    return any(x >= 8 for x, y in pairs) and any(y >= 8 for x, y in pairs)


def exchange(pairs):
    faces = [face(x, y) for x, y in pairs]
    usage = Counter(e for p in faces for e in p)
    return any(len(p & q) == 5 and all(usage[e] >= 3 for e in p & q)
               for p, q in combinations(faces, 2))


def table(pairs):
    return Counter((x//8, y//8) for x, y in pairs)


def arm(root, x, y):
    path = [root]
    for j in (3, 2, 1, 0):
        path.append(2*path[-1] + (x >> j & 1))
    return path + [16*(5-root)+y]


def gap_allowed(g, source, target, gap):
    """Check all simple returns closed by a new path of this length."""
    def dfs(u, seen):
        length = len(seen) - 1 + gap
        if u == target:
            return length >= 10 and length not in (16, 32)
        if length >= 32:
            return True
        return all(dfs(v, seen | {v}) for v in g[u] - seen)
    return dfs(source, {source})


def opposite(pairs, root):
    """Possible ten-cycles using the two non-root edges incident at root."""
    g = graph(pairs)
    groups = [set(), set()]
    for x, y in pairs:
        if root == 3:
            x, y = y, x
        p = arm(root, x, y)
        for d in (1, 3, 4, 5):
            if len(g[p[d]]) == 2:
                groups[x//8].add(tuple(p[:d+1]))
    candidates = []
    for p, q in product(*groups):
        gap = 12 - len(p) - len(q)
        if gap > 0 and gap_allowed(g, p[-1], q[-1], gap):
            candidates.append((p, q))
    return candidates


def forced(p, q):
    # Equal arms ending at the same vertex force a further common edge.
    return next((i-1 for i, (x, y) in enumerate(zip(p, q)) if x != y),
                min(len(p), len(q)) - 1 + int(p == q))


def opposite_test(pairs):
    possible = False
    for root in (2, 3):
        extra = opposite(pairs, root)
        if not extra:
            continue
        possible = True
        require(len(pairs) == 6 and sorted(table(pairs).values()) == [3, 3],
                (pairs, extra))
        for p, q in extra:
            require(12 - len(p) - len(q) <= 3, (pairs, p, q))
        for (p, q), (a, b) in combinations(extra, 2):
            require(forced(p, a) + forced(q, b) >= 6, (pairs, p, q, a, b))
    return possible


def control(pairs, lengths, components, private):
    g = graph(pairs)
    spectrum = Counter()
    ten = []
    for c in cycles(g):
        spectrum[len(c)] += 1
        if len(c) == 10:
            ten.append({edge(x, y) for x, y in zip(c, c[1:]+c[:1])})
    require(set(spectrum) == lengths, spectrum)
    require(all(len(g[v]) in (2, 3) for v in g), pairs)
    deg2 = {v for v in g if len(g[v]) == 2}
    sizes = []
    while deg2:
        start = next(v for v in deg2 if len(g[v] & deg2) == 1)
        x = start
        n = 0
        while True:
            n += 1
            deg2.remove(x)
            if not g[x] & deg2:
                break
            x, = g[x] & deg2
        sizes.append(n)
    require(Counter(sizes) == components, sizes)
    require(sum((2, 3) in face for face in ten) == len(pairs), spectrum)
    if private:
        use = Counter(e for f in ten for e in f)
        require(len(ten) == len(pairs), spectrum)
        for f in ten:
            require(any(use[u, v] == 1 and max(len(g[u]), len(g[v])) == 3
                        for u, v in f), f)
    print("control", len(pairs), "vertices", len(g), "cycles", sorted(spectrum.items()))


def controls():
    eight = [(0, 0), (2, 4), (4, 2), (6, 6), (8, 8), (10, 12), (12, 10), (14, 14)]
    ten = [(0, 0), (1, 4), (2, 2), (4, 3), (6, 6),
           (8, 8), (9, 12), (10, 10), (12, 11), (14, 14)]
    control(eight, {10, 12, 14, 18, 20, 28, 38}, {4: 8}, True)
    control(ten, {10, 12, 14, 18, 20, 26, 28, 34, 36, 38, 42, 44, 50},
            {3: 8, 4: 2}, False)


def census():
    current = [()]
    rows = []
    possible = []
    print("size candidates valid full no-exchange")
    for size in range(1, 12):
        new = {q for p in current for q in enlarge(p)}
        current = sorted(q for q in new if valid(q))
        eligible = [q for q in current if full(q)]
        surviving = [q for q in eligible if not exchange(q)]
        print(size, len(new), len(current), len(eligible), len(surviving), flush=True)
        if size == 11:
            require(not current, current)
        if size >= 9:
            require(not surviving, surviving)
        for pairs in current:
            if size >= 6:
                require(all(len(set(column)) == size for column in zip(*pairs)), pairs)
            if size >= 7:
                require(full(pairs) and len(table(pairs)) == 2, pairs)
            if size >= 6 and opposite_test(pairs):
                possible.append(pairs)
            rows.append(' '.join(map(str, (
                size, int(full(pairs)), int(exchange(pairs)),
                *(f"{x:x}{y:x}" for x, y in pairs)))))

    require(len(possible) == 3, possible)
    print("possible opposite turns", len(possible))
    for pairs in possible:
        print(" ".join(f"{x:x}{y:x}" for x, y in pairs))
    return rows


if __name__ == "__main__":
    rows = census()
    path = Path(__file__).with_name("cores.txt")
    if sys.argv[1:] == ["--write"]:
        path.write_text("\n".join(rows)+"\n")
    require(path.read_text().splitlines() == rows, path)
    controls()
