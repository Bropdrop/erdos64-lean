"""The narrow faces at the two wide joins of the exceptional five-face circuit."""
from collections import Counter

WIDTH = (1, 3, 1, 1, 3)
SHORT = (1, 1, 1, 4, 1)


def require(ok, data):
    if not ok:
        raise ValueError(data)


def core(b, width=WIDTH, short=SHORT):
    paths = []
    n = 0
    for w in width:
        paths.append(list(range(n, n+w+1)))
        n += w+1
    for i, d in enumerate(short):
        h = (i-1) % 5
        for a, length in enumerate((d, 10-width[h]-width[i]-d)):
            left = paths[h][width[h]*(a ^ ((b >> h) & 1))]
            right = paths[i][width[i]*a]
            paths.append([left, *range(n, n+length-1), right])
            n += length-1
    require(n == 36, n)
    return paths


def graph(paths):
    g = {}
    for p in paths:
        for x, y in zip(p, p[1:]):
            if x == y or y in g.get(x, ()):
                return None
            g.setdefault(x, []).append(y)
            g.setdefault(y, []).append(x)
    return g if all(len(row) <= 3 for row in g.values()) else None


def valid(paths):
    g = graph(paths)
    if g is None:
        return False

    def search(root, v, seen, size):
        for w in g[v]:
            if w == root and size >= 3:
                if size < 10 or size in (16, 32):
                    return False
            elif w > root and not ((seen >> w) & 1) and size < 32:
                if not search(root, w, seen | (1 << w), size+1):
                    return False
        return True

    return all(search(v, v, 1 << v, 1) for v in g)


def sites(g):
    for x in g:
        if len(g[x]) != 2:
            continue
        for u in g[x]:
            if u > x and len(g[u]) == 2:
                yield [x, u]
            for v in g[u]:
                if v == x:
                    continue
                for y in g[v]:
                    if y > x and y != u and len(g[y]) == 2:
                        yield [x, u, v, y]


def possible(g, x, y, length):
    # Insert a path with fresh interior. Test all cycles through the path.
    if len(g[x]) == 3 or len(g[y]) == 3:
        return False

    def search(v, seen, size):
        if v == y:
            return size >= 10 and size not in (16, 32)
        if size == 32:
            return True
        for w in g[v]:
            if not (seen >> w) & 1 and not search(w, seen | (1 << w), size+1):
                return False
        return True

    return search(x, 1 << x, length)


def completions(base, first, limit):
    # The cycle starts along first. Use at most limit other sites of base.
    original = graph(base)
    others = list(sites(original))

    def visit(g, n, left, route, added, count):
        if possible(g, route[-1], route[0], left):
            gap = [route[-1], *range(n, n+left-1), route[0]]
            yield route + gap[1:-1], added + [gap]
        if count == limit or left < 3:
            return
        for site in others:
            if set(site).intersection(route):
                continue
            for q in (site, site[::-1]):
                for length in range(1, left-len(q)+1):
                    if not possible(g, route[-1], q[0], length):
                        continue
                    gap = [route[-1], *range(n, n+length-1), q[0]]
                    extended = added + [gap]
                    yield from visit(graph(base + extended), n+length-1,
                                     left-length-len(q)+1, route+gap[1:-1]+q,
                                     extended, count+1)

    yield from visit(original, max(original)+1, 11-len(first), first, [], 0)


def main():
    masks, stats = [], Counter()
    for b in range(32):
        if b.bit_count() % 2:
            continue
        base = core(b)
        if not valid(base):
            continue
        masks.append(b)
        for i in (1, 4):
            other = set(base[5-i][1:3])
            for face, new in completions(base, base[i][1:3], 1):
                stats["narrow"] += 1
                require(len(set(face)) == len(face) == 10, face)
                require(other.isdisjoint(face), ("both joins", b, face))
                seen = {j for j in range(2, 10) if face[j] < 36}
                # One exterior site if present. It can be the middle edge
                # of a wide run, or the entire run.
                if seen and seen not in ({3, 4}, {7, 8}, set(range(2, 6)), set(range(6, 10))):
                    continue
                stats["possible F2"] += 1
                for start in (2, 6):
                    wide = face[start:start+4]
                    if min(wide) < 36:
                        continue
                    stats["wide requests"] += 1
                    for partner, _ in completions(base+new, wide, 2):
                        raise ValueError((b, face, partner))
    require(len(masks) == 8 and stats["possible F2"] == 36, (masks, stats))
    print("core masks", masks)
    print("individual tests", sorted(stats.items()))
    print("wide partners at untouched runs", 0)


if __name__ == '__main__':
    main()
