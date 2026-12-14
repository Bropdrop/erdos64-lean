"""Three-edge stems. Test exit pairs, then five consecutive faces."""

from collections import Counter, defaultdict
from itertools import product


def require(ok, case):
    if not ok:
        raise ValueError(case)


def build(paths):
    g = defaultdict(set)
    for path in paths:
        for a, b in zip(path, path[1:]):
            require(a != b, path)
            g[a].add(b)
            g[b].add(a)
    require(all(len(row) in (2, 3) for row in g.values()), paths)
    return dict(g)


def forbidden(k):
    return k < 10 or k in (16, 32)


def good(g):
    def dfs(x, seen):
        for y in g[x]:
            if y == start and len(seen) > 2:
                if forbidden(len(seen)):
                    return False
            elif y > start and y not in seen and len(seen) < 32:
                if not dfs(y, seen | {y}):
                    return False
        return True

    for start in g:
        if not dfs(start, {start}):
            return False
    return True


def pairs(left, right):
    """Insert two exterior paths. Each length is at most nine."""
    a, b, d = left
    c, e, f = right
    p = [a] + list(range(100, 100+d-1)) + [b]
    q = [c] + list(range(110, 110+f-1)) + [e]
    if a == c:
        require(b != e, (left, right))
        for t in range(1, min(d, f, 6)):
            yield p, p[:t+1]+q[t+1:], (t,)
        return
    require(not set(p) & set(q), (left, right))
    yield p, q, ()
    for t in (1, 3, 4, 5):
        for i, j, step in product(range(1, d-t), range(1, f-t), (1, -1)):
            yield p, q[:j]+p[i:i+t+1][::step]+q[j+t+1:], (i, j, t, step)


def links(g, x):
    """Possible individual fresh paths between vertices of degree two."""
    ports = {y for y in g if y != x and len(g[y]) == 2}
    choices = {y: set(range(1, 10)) for y in ports}

    def dfs(u, seen):
        d = len(seen)-1
        if u in ports:
            if d < 9:
                choices[u].difference_update(range(1, 10-d))
            choices[u].discard(16-d)
            choices[u].discard(32-d)
        if d < 31:
            for z in g[u] - seen:
                dfs(z, seen | {z})

    dfs(x, {x})
    return sorted((y, k) for y in ports for k in choices[y])


def extend(g, paths):
    """Test simultaneous validity of a list of fresh paths."""
    h = {x: set(row) for x, row in g.items()}

    def blocked(x, y, d, seen):
        if x == y:
            return forbidden(d)
        if d >= 32:
            return False
        return any(blocked(z, y, d+1, seen | {z}) for z in h[x] - seen)

    next_id = max(h)+1
    for i, (x, y, k) in enumerate(paths):
        if i > 0 and blocked(x, y, k, {x}):
            return None
        for _ in range(k-1):
            h[next_id] = {x}
            h[x].add(next_id)
            x = next_id
            next_id += 1
        h[x].add(y)
        h[y].add(x)
    return h


def covers(g, x, cache):
    """All ways to add a face covering the third incidence at x."""
    def use_gap(v, left, seen, paths):
        if v not in cache:
            cache[v] = links(g, v)
        for w, d in cache[v]:
            if w not in seen and d < left:
                yield from walk(w, left-d, seen | {w}, paths+[(v, w, d)], False)

    def walk(v, left, seen, paths, can_leave):
        for w in g[v]:
            if w == x:
                if left == 1:
                    h = extend(g, paths)
                    if h is not None:
                        yield h
            elif w not in seen and left > 1:
                yield from walk(w, left-1, seen | {w}, paths, True)
        if left > 1 and can_leave and len(g[v]) == 2:
            yield from use_gap(v, left, seen, paths)

    yield from use_gap(x, 10, {x}, [])


def exclude(g):
    # Every state must have an uncovered original vertex. A covered leaf
    # would raise an error, as the local exclusion would not be proved.
    nodes = Counter()

    def branch(h, depth):
        nodes[depth] += 1
        best, cache = None, {}
        for x in g:
            if len(h[x]) != 2:
                continue
            children = []
            for new in covers(h, x, cache):
                children.append(new)
                if best is not None and len(children) >= len(best):
                    break
            if not children:
                return
            if best is None or len(children) < len(best):
                best = children
        require(best is not None, ("full local cover", h))
        for child in best:
            branch(child, depth+1)

    branch(g, 0)
    return list(nodes.values())


def test_exits():
    a = [0, 4, 5, 6, 7, 8, 9, 3]
    b = [0, 10, 11, 12, 13, 14, 15, 3]
    root = [[0, 1, 2, 3], a, b]
    for name, right in [
        ("central", (1, 2, 9)),
        ("same3", (2, a[-3], 7)),
        ("same4", (2, a[-4], 6)),
        ("other3", (2, b[-3], 7)),
        ("other4", (2, b[-4], 6)),
    ]:
        total = 0
        left = (1, a[2], 7)
        direct = []
        for p, q, key in pairs(left, right):
            total += 1
            g = build(root+[p, q])
            if not good(g):
                continue
            direct.append(key)
            if name != "other3":
                print(name, key, "coverage", exclude(g))
        print(name, total, "direct survivors", direct)
        if name == "other3":
            require(direct == [()], name)


def five():
    root = [list(range(2, 12))]
    for i in range(1, 4):
        root.append([2*i] + list(range(20+4*i, 24+4*i)) + [2*i+5])
    counts = Counter()
    for p, q, key in pairs((2, 5, 7), (8, 11, 7)):
        g = build(root+[p, q])
        counts["tested"] += 1
        if good(g):
            counts["direct"] += 1
            print("five", key, "coverage", exclude(g))
    print("five", dict(counts))


if __name__ == "__main__":
    test_exits()
    five()
