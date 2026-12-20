"""Local certificate for the 15-vertex piece in an abelian cover. Python >=3.10."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, pairwise

G = [set() for _ in range(15)]


def edge(x, y):
    G[x].add(y)
    G[y].add(x)


for base in (0, 7):
    for u, v in [
        (0, 1),
        (1, 2),
        (2, 0),
        (3, 4),
        (4, 5),
        (5, 3),
        (0, 3),
        (1, 6),
        (4, 6),
    ]:
        edge(u + base, v + base)
for u, v in [(2, 9), (5, 14), (12, 14)]:
    edge(u, v)

# Gauge the displayed tree to zero. Chords are oriented from smaller to larger.
chords = [(1, 2), (4, 5), (4, 6), (7, 8), (10, 12), (11, 12), (11, 13)]
edges = {(a, b) for a in range(15) for b in G[a] if a < b}
tree = edges - set(chords)
assert len(tree) == 14 and len(edges) == 21
connected = {0}
for _ in range(14):
    for a, b in tree:
        if a in connected or b in connected:
            connected.update([a, b])
assert len(connected) == 15


def vector(p):
    arcs = Counter(pairwise(p))
    return tuple(arcs[x, y] - arcs[y, x] for x, y in chords)


def extend(p):
    """All nonempty simple paths with this prefix."""
    yield p
    for v in sorted(G[p[-1]] - set(p)):
        yield from extend(p + (v,))


cycles = []
paths = defaultdict(list)
ports = [6, 13, 14]
for s in range(15):
    for p in extend((s,)):
        if len(p) >= 3 and p[-1] in G[s] and p[1] < p[-1] and min(p) == s:
            cycles.append(p + (s,))
        if s in ports and p[-1] in ports and s < p[-1]:
            paths[s, p[-1]].append(
                tuple((v, vector(p[: j + 1])) for j, v in enumerate(p))
            )
coeffs = [vector(c) for c in cycles]
supports = [frozenset(tuple(sorted(e)) for e in pairwise(c)) for c in cycles]
ids = {s: i for i, s in enumerate(supports)}
assert len(cycles) == len(ids) == 76


def bridge(A, B):
    """Two vertex-disjoint cycles, simple connecting path with interior off both."""

    def visit(p):
        d = len(p) - 1
        if p[-1] in B:
            return len(A) + len(B) + 2 * d in (8, 16)
        if len(A) + len(B) + 2 * d >= 16:
            return False
        return any(visit(p + (x,)) for x in G[p[-1]] - A - set(p))

    return any(visit((s,)) for s in A)


clauses = set()
for i, j in combinations(range(len(cycles)), 2):
    A, B = set(cycles[i]), set(cycles[j])
    if not A & B and bridge(A, B):
        clauses.add((i, j))
    X, Y = supports[i], supports[j]
    k = ids.get(X ^ Y)
    if k is not None and k > j and len(X | Y) in (8, 16):
        # The union is connected and cubic at exactly two sites.
        # Each edge lies on a cycle, so it is a theta, not a dumbbell.
        degrees = Counter(x for e in X | Y for x in e)
        if (
            A & B
            and set(degrees.values()) == {2, 3}
            and list(degrees.values()).count(3) == 2
        ):
            clauses.add((i, j, k))
clauses = sorted(clauses)


def pivot(row):
    return max(i for i, u in enumerate(row) if u)


def subtract(v, q, w):
    return tuple(x - q * y for x, y in zip(v, w))


def reduce(v, basis):
    """Only subtract integer multiples of imposed zero relations."""
    for row in reversed(basis):
        j = pivot(row)
        v = subtract(v, v[j] // row[j], row)
    return v


def basis(rows):
    """Integer row operations. No dividing a relation by a nonunit."""
    rows = [r for r in rows if any(r)]
    if not rows:
        return ()
    j = max(map(pivot, rows))
    while True:
        r = min((s for s in rows if s[j]), key=lambda s: abs(s[j]))
        if r[j] < 0:
            r = tuple(-x for x in r)
        rows = [subtract(s, s[j] // r[j], r) for s in rows]
        if not any(s[j] for s in rows):
            small = basis(rows)
            return small + (reduce(r, small),)
        rows.append(r)


weak = ({5, 8, 9, 10, 11, 12}, {4, 5, 9, 10, 11, 12})


def coherent(candidates, X):
    """One route per length. Its offset at every shared site must agree."""
    sizes = sorted(X, key=lambda n: len(candidates[n]))

    def extend_assignment(i, values):
        if i == len(sizes):
            return True
        for route in candidates[sizes[i]]:
            if all(
                v not in values or values[v] == offset for v, offset in route.items()
            ) and extend_assignment(i + 1, values | route):
                return True
        return False

    return extend_assignment(0, {})


def test_ports(B):
    exceptions = 0
    slack = []
    reduced = {}
    for pair in combinations(ports, 2):
        candidates = defaultdict(list)
        for path in paths[pair]:
            route = {}
            for v, w in path:
                if w not in reduced:
                    reduced[w] = reduce(w, B)
                route[v] = reduced[w]
            candidates[len(path)].append(route)
        # Vertex counts include an outgoing join. For the weighted test
        # the three port pairs may use different families of paths.
        slack.append(
            max(
                b - 2 * a
                for a in range(4, 16)
                for b in range(a, 16)
                if coherent(candidates, range(a, b + 1))
            )
        )
        if any(coherent(candidates, range(a, 2 * a + 1)) for a in range(4, 8)):
            continue
        assert any(coherent(candidates, X) for X in weak), (B, pair)
        exceptions += 1
    assert sum(slack) >= 2
    sums[sum(slack)] += 1
    return exceptions


@lru_cache(None)
def visit(B):
    forced = {i for i, v in enumerate(coeffs) if not any(reduce(v, B))}
    remaining = [c for c in clauses if forced.isdisjoint(c)]
    if not remaining:
        terminals[test_ports(B)] += 1
        return
    freq = Counter(i for c in remaining for i in c)
    clause = max(remaining, key=lambda c: (-len(c), sum(freq[i] for i in c)))
    for i in clause:
        visit(basis(B + (coeffs[i],)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    terminals = Counter()
    sums = Counter()
    visit(())
    print("clauses by size", dict(Counter(map(len, clauses))))
    print(
        "states",
        visit.cache_info().currsize,
        "terminal states",
        sum(terminals.values()),
    )
    print("terminal counts by number of weak port pairs", dict(terminals))
    for X in weak:
        for Y in weak:
            assert 16 in {x + y for x in X for y in Y}
            for Z in weak:
                assert set(range(18, 37)) <= {
                    x + y + z for x in X for y in Y for z in Z
                }
        for a in range(4, 8):
            assert set(range(a + 5, 2 * a + 11)) <= {
                i + j for i in X for j in range(a, 2 * a + 1)
            }
    print("terminal counts by sum of slacks", dict(sorted(sums.items())))
    print("PASS")
