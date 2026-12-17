"""Finite checks for TERMINAL.md. Standard Python, no graph libraries."""
from collections import Counter
from itertools import combinations, permutations, product


def graph(*walks):
    neighbors = {}
    for walk in walks:
        for a, b in zip(walk, walk[1:]):
            assert a != b
            neighbors.setdefault(a, set()).add(b)
            neighbors.setdefault(b, set()).add(a)
    return neighbors


def paths(g, start, end, banned=()):
    """Generate all simple paths with the specified ends."""
    stack = [(start,)]
    while stack:
        path = stack.pop()
        if path[-1] == end:
            yield path
        else:
            for v in g[path[-1]].difference(path, banned):
                stack.append(path + (v,))


def spectrum(g):
    """Enumerate cycles by their least vertex and the edge back to it."""
    return {len(path) for v in g for w in g[v] if v < w
            for path in paths(g, v, w, range(v)) if len(path) >= 3}


HEXAGON = (0, 1, 2, 3, 4, 5, 0)
A = graph(HEXAGON, (2, 6, 3, 4, 0))
B = graph(HEXAGON, (2, 4, 3, 8, 0))
C = graph(HEXAGON, (2, 6, 3, 8, 0))
B_PLUS = graph(HEXAGON, (2, 4, 3, 8, 0), (3, 9, 8))
C_PLUS = graph(HEXAGON, (2, 6, 3, 8, 0), (6, 9, 5))

# The new labels 10 through 13 denote fresh vertices.
R = graph((4, 5, 11, 10, 12, 4), (12, 6, 10), (11, 8))
S = graph((3, 4, 11, 10, 8, 13, 3), (3, 12, 13), (11, 9, 12))


def rooted_isomorphic(g, ref):
    """Fix terminal 1, allow its two incident edges to exchange places."""
    if len(g) != len(ref):
        return False
    others = sorted(set(g) - {0, 1, 2})
    for ends in [(0, 2), (2, 0)]:
        for images in permutations(set(ref) - {0, 1, 2}):
            relabel = dict(zip(others, images))
            relabel.update({1: 1, 0: ends[0], 2: ends[1]})
            if all({relabel[w] for w in g[v]} == ref[relabel[v]] for v in g):
                return True
    return False


def check_shapes():
    counts = Counter()
    survivors = {}
    tested = set()
    for a, b, c in permutations(range(3, 9), 3):
        if a == 3 or c == 5:
            continue
        # Give each fresh vertex a canonical label determined by position.
        new = tuple(v if v < 6 else 6 + i for i, v in enumerate((a, b, c)))
        if new in tested:
            continue
        tested.add(new)
        g = graph(HEXAGON, (2, *new, 0))
        if spectrum(g) & {4, 8}:
            continue
        matches = [kind for kind, ref in zip("ABC", (A, B, C)) if rooted_isomorphic(g, ref)]
        assert len(matches) == 1, (new, matches)
        counts[matches[0]] += 1
        survivors[new] = matches[0]
    assert survivors == {
        (6, 3, 4): "A", (4, 5, 8): "A",
        (4, 3, 8): "B", (6, 5, 4): "B",
        (6, 3, 8): "C", (4, 7, 8): "C", (6, 7, 4): "C", (6, 5, 8): "C",
    }
    assert len(tested) == 22 and counts == {"A": 2, "B": 2, "C": 4}
    print(f"{len(tested)} differing-end overlaps, surviving types {dict(counts)}")

    for g in (A, B, C, B_PLUS, C_PLUS):
        assert not spectrum(g) & {4, 8}
        # Extra edges at the terminal are impossible by its degree.
        for x, y in combinations(set(g) - {1}, 2):
            if y not in g[x]:
                assert any(len(p) in (4, 8) for p in paths(g, x, y)), (g, x, y)

    # A new four-edge complement can only introduce a fresh middle vertex.
    for g, expected in [(A, set()), (B, {(3, 8), (4, 5)}), (C, {(3, 8), (6, 5)})]:
        known = [p for p in paths(g, 2, 0, {1}) if len(p) == 5]
        assert len(known) == 2
        extra = {(a, b) for a, b in product(g[2] - {1}, g[0] - {1})
                 if not any(len(p) in (3, 7) for p in paths(g, a, b))}
        assert extra == expected, (extra, expected)


def lengths(g, a, b, through=None):
    return {len(p) - 1 for p in paths(g, a, b) if through is None or through in p}


def check_two_contacts():
    assert lengths(A, 5, 6) == {3, 4, 5, 6}
    assert 4 in lengths(A, 5, 6, through=1)
    assert lengths(B, 5, 8) == {2, 3, 4, 5, 6}
    assert lengths(B_PLUS, 5, 9) == {3, 4, 5, 6, 7}
    assert not spectrum(A) & {4, 8}
    print("Two-contact spectra verified for A, B and B+")


def visits(g, pairs, avoid):
    choices = [list(paths(g, a, b, avoid)) for a, b in pairs]
    for system in product(*choices):
        if len(system) == 2 and not set(system[0]).isdisjoint(system[1]):
            continue
        yield sum(len(p) - 1 for p in system), any(1 in p for p in system)


def check_transfer(name, old, new, ports, wide):
    assert len(new) < len(old) and not spectrum(new) & {4, 8}
    assert set(old) & set(new) == set(ports)
    # The terminal disappears. At most one new unit of deficit can arise.
    # A drop from four internal edges to three costs zero even before
    # counting any retained external edges.
    loss = sum(max(0, min(3, len(old[v])) - len(new[v])) for v in ports)
    loss += sum(max(0, 3 - len(new[v])) for v in new.keys() - old.keys())
    assert loss <= 1
    assert all(v not in new[u] or v in old[u] for u, v in combinations(ports, 2))

    pairs = list(combinations(ports, 2))
    tests = [((p,), ()) for p in pairs]
    tests.extend(((p,), (wide,)) for p in pairs if wide not in p)
    tests.extend(((p, q), ()) for p, q in combinations(pairs, 2) if set(p).isdisjoint(q))
    checked = 0
    for system, avoid in tests:
        old_visits = set(visits(old, system, avoid))
        same = {n for n, _ in old_visits}
        shifted = {n - 2 for n, uses_terminal in old_visits if uses_terminal}
        new_visits = list(visits(new, system, avoid))
        checked += len(new_visits)
        used = {n for n, _ in new_visits}
        assert used <= same | shifted, (name, system, avoid, used, old_visits)
        # For a transferred length P+2, P=4 must be impossible.
        for n in used - same:
            outside = 4 - n
            if outside > 0:
                assert len(system) == 1
                a, b = system[0]
                assert (outside == 1 and b in old[a]) or (8 - outside in same)
        print(name, system, "avoid", avoid, "new", sorted(used), "shift", sorted(used - same))
    print(f"{name} verified {len(tests)} cases and {checked} path systems")


def close_exterior(core, links):
    """Subdivide exterior links explicitly, then trace cycles using each link."""
    adj = {v: set(ws) for v, ws in core.items()}
    fresh = 20
    starts = []
    for (a, b), length in links:
        chain = [a, *range(fresh, fresh + length - 1), b]
        fresh += length - 1
        starts.append(chain[:2])
        for u, v in zip(chain, chain[1:]):
            adj.setdefault(u, set()).add(v)
            adj.setdefault(v, set()).add(u)

    powers, terminal = set(), set()
    for start, step in starts:
        stack = [(start, step)]
        while stack:
            tour = stack.pop()
            for v in adj[tour[-1]]:
                if v == start and len(tour) >= 3:
                    n = len(tour)
                    if n & (n - 1) == 0:
                        powers.add(n)
                    if 1 in tour:
                        terminal.add(n)
                elif v not in tour:
                    stack.append(tour + (v,))
    return powers, terminal


def copy_with_links(g, relabel, *links):
    edges = ((relabel.get(u, u), relabel.get(v, v)) for u in g for v in g[u] if u < v)
    return graph(*edges, *links)


def two_contact_trials():
    for old, left, right in [(A, 5, 6), (B, 5, 8), (B_PLUS, 5, 9)]:
        for a, b in [(left, right), (right, left)]:
            if old is B_PLUS:
                yield old, copy_with_links(A, {5: a, 6: b, 1: 12}), (a, b), False
                continue
            # Put the high contact at a.
            yield old, graph((a, 10, 11, b, 10)), (a, b), old is A
            # For two cubic contacts retain both exterior neighbors. The
            # new copy of A identifies 5 with the first and joins 6 to 15.
            source = copy_with_links(old, {}, (14, a), (b, 15))
            new = copy_with_links(A, {5: 14, 1: 12}, (6, 15))
            yield source, new, (14, 15), old is A


def check_two_exteriors():
    """Test both orientations of each asymmetric two-contact replacement."""
    trials = forced = 0
    for old, new, pair, can_shift in two_contact_trials():
        assert not spectrum(new) & {4, 8}
        for n in range(1, 33):
            trials += 1
            powers, through = close_exterior(old, [(pair, n)])
            after, _ = close_exterior(new, [(pair, n)])
            if after and not powers:
                forced += 1
                assert can_shift and all(p >= 8 and p + 2 in through for p in after)
    assert (trials, forced) == (320, 12)
    print(f"Two-contact replacements checked {trials} exteriors, {forced} forced transfers")


def check_exteriors(name, old, new, ports, wide):
    pairs = list(combinations(ports, 2))
    trials = [[(p, i)] for p in pairs for i in range(1, 33)]
    for p, q in combinations(pairs, 2):
        if (set(p) & set(q)) <= {wide}:
            trials.extend([(p, i), (q, j)] for i, j in product(range(1, 17), repeat=2))
    checked = forced = 0
    for links in trials:
        if any(n == 1 and (b in old[a] or b in new[a]) for (a, b), n in links):
            continue
        checked += 1
        old_powers, through = close_exterior(old, links)
        new_powers, _ = close_exterior(new, links)
        if new_powers and not old_powers:
            forced += 1
            assert all(p >= 8 and p + 2 in through for p in new_powers), (name, links)
    assert forced > 0
    print(f"{name} checked {checked} exteriors, {forced} forced transfers")


if __name__ == "__main__":
    check_shapes()
    check_two_contacts()
    check_two_exteriors()
    check_transfer("R", C, R, (4, 5, 6, 8), 5)
    check_transfer("S", C_PLUS, S, (3, 4, 8, 9), 3)
    check_exteriors("R", C, R, (4, 5, 6, 8), 5)
    check_exteriors("S", C_PLUS, S, (3, 4, 8, 9), 3)
