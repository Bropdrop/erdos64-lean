"""Check rooted masks and regenerate the reduced universe, independently of generate.py."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from pathlib import Path


def parse(field, k, n):
    if field == "-":
        return []
    assert len(field) % k == 0
    data = [tuple(map(int, field[j:j+k])) for j in range(0, len(field), k)]
    assert all(sorted(set(e)) == list(e) and 0 <= e[0] and e[-1] < n for e in data)
    assert data == sorted(data)
    return data


def check_table_row(line, n):
    d, pairs, triples, words = line.split()
    d = int(d)
    t = n - 1
    assert d in (4, 5)
    edges = parse(pairs, 2, n)
    stars = parse(triples, 3, n)
    hyperedges = edges + stars
    assert len(set(edges)) == len(edges)
    assert d == 4 or any(t in e for e in edges)
    for i in range(n):
        assert sum(i in e for e in hyperedges) == (d if i == t else 4)
    for i, j in combinations(range(t), 2):
        assert len({e for e in hyperedges if i in e and j in e}) <= 1
    for k in range(2, n // 2 + 1):
        for side in combinations(range(n), k):
            assert sum(0 < len(set(side).intersection(e)) < len(e) for e in hyperedges) >= 6

    for i, star in enumerate(stars):
        edges.extend((u, n + i) for u in star)
    root = [i for i, e in enumerate(edges) if t in e]
    choices = [(p, ()) for p in combinations(root, 2)]
    for a, b, c, e in combinations(root, 4):
        choices.extend([((a, b), (c, e)), ((a, c), (b, e)), ((a, e), (b, c))])
    words = words.split(".")
    assert len(words) == len(choices) == (9 if d == 4 else 25)
    clone = n + len(stars)
    for word, (first, second) in zip(words, choices):
        mask = int(word, 16)
        assert 0 < mask < (1 << len(edges))
        assert {i for i in root if mask >> i & 1} == set(first + second)
        adj = [[] for _ in range(clone + 1)]
        for i, (u, v) in enumerate(edges):
            if mask >> i & 1:
                if i in second:
                    u, v = clone, v if u == t else u
                adj[u].append(v)
                adj[v].append(u)
        assert all(adj[:n])
        assert len(adj[clone]) == len(second) and len(adj[t]) == 2
        assert all(len(row) % 2 == 0 for row in adj)
        reached = {t}
        todo = [t]
        while todo:
            for u in adj[todo.pop()]:
                if u not in reached:
                    reached.add(u)
                    todo.append(u)
        assert reached == {u for u, around in enumerate(adj) if around}
    return d, tuple(sum(1 << i for i in e) for e in hyperedges)


def patterns(t, d, maps, transport):
    """One representative and exact orbit per possible root neighborhood."""
    seen = set()
    r = 1 << t
    incident = [r | a for a in range(1, r) if a.bit_count() in (1, 2)]
    for pat in combinations_with_replacement(incident, d):
        if pat in seen:
            continue
        if d == 5 and all(x.bit_count() == 3 for x in pat):
            continue
        if any(x.bit_count() == 2 and pat.count(x) > 1 for x in pat):
            continue
        if any(sum(4 - x.bit_count() for x in pat if x >> v & 1) > d - 2
               for v in range(t)):
            continue
        if max(Counter(pat).values()) > 2:  # a nonroot pair is in at most two triples
            continue
        orbit = set()
        for f, inverse in maps:
            dest = tuple(sorted(f[x] for x in pat))
            orbit.add(dest)
            transport.setdefault(dest, []).append(inverse)
        assert min(orbit) == pat
        seen.update(orbit)
        yield pat, len(orbit)


def completions(t, pat):
    """Every labeled multiset on nonroot marks completing a fixed pattern."""
    rem = [4 - sum(x >> v & 1 for x in pat) for v in range(t)]
    assert min(rem) >= 0
    offers = [[] for _ in range(t)]
    for x in range(1 << t):
        if x.bit_count() not in (2, 3):
            continue
        group = [v for v in range(t) if x >> v & 1]
        offers[group[0]].append((x, group))
    # A nonroot pair used already cannot recur except in an identical triple.
    pair_list = [sum(1 << v for v in e) for e in combinations(range(t), 2)]
    used = {p: [x for x in pat if x & p == p] for p in pair_list}
    against = {x: [p for p in pair_list if x & p == p] for x in range(1 << t)}
    sides = [s for s in range(1 << (t + 1)) if 3 <= s.bit_count() <= (t + 1) // 2]
    # Pack each remaining cut count into a separate byte of one integer.
    # At most 16 hyperedges occur for n <= 8, so there is no carry
    # between bytes even with the offset 128 - 6.
    w = [int.from_bytes(bytes(0 < (x & s) < x for s in sides), "little")
         for x in range(2 << t)]
    flags = int.from_bytes(bytes([128] * len(sides)), "little")
    init = int.from_bytes(bytes([122] * len(sides)), "little") + sum(w[x] for x in pat)
    chosen = []

    def fill(i=0, lower=0, count=init):
        while i < t and not rem[i]:
            i += 1
            lower = 0
        if i == t:
            if count & flags == flags:
                yield tuple(sorted(chosen))
            return
        # Remaining incidences at any vertex cost at least one distinct
        # other label apiece, even for a repeated triple (two for two).
        if max(rem) >= t - rem.count(0):
            return
        for x, group in offers[i]:
            if x < lower or any(not rem[v] for v in group):
                continue
            if any(used[p] and (x == p or used[p] != [x]) for p in against[x]):
                continue
            for v in group:
                rem[v] -= 1
            for p in against[x]:
                used[p].append(x)
            chosen.append(x)
            yield from fill(i, x, count + w[x])
            chosen.pop()
            for p in against[x]:
                used[p].pop()
            for v in group:
                rem[v] += 1

    yield from fill()


def verify(n):
    t = n - 1
    r = 1 << t
    maps = []
    for a in permutations(range(t)):
        p = a + (t,)
        f = [sum(1 << p[v] for v in range(n) if x >> v & 1) for x in range(2 * r)]
        inverse = [0] * len(f)
        for x, y in enumerate(f):
            inverse[y] = x
        maps.append((f, inverse))
    file = Path(__file__).with_name(f"rooted-{n}.txt")
    rows = file.read_text(encoding="ascii").splitlines() if n > 4 else []
    checked = [check_table_row(line, n) for line in rows]
    for d in (4, 5):
        transport = {}
        sizes = dict(patterns(t, d, maps, transport))
        wanted = {pat: set() for pat in sizes}
        reps = 0
        for degree, edges in checked:
            if degree != d:
                continue
            inc = [x for x in edges if x & r]
            rest = [x for x in edges if not x & r]
            orbit = set()
            for f in transport[tuple(sorted(inc))]:
                pat = tuple(sorted(f[x] for x in inc))
                if pat in wanted:
                    orbit.add((pat, tuple(sorted(f[x] for x in rest))))
            assert orbit
            for pat, image in orbit:
                assert image not in wanted[pat]
                wanted[pat].add(image)
            reps += 1

        total = 0
        for pat, size in sizes.items():
            for done in completions(t, pat):
                assert done in wanted[pat], (n, pat, done)
                wanted[pat].remove(done)
                total += size
            assert not wanted[pat]
        masks = (9 if d == 4 else 25) * reps
        print(f"{n} marks, root {d}, {total} labeled, {reps} representatives, {masks} masks")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python optimization")
    for n in range(4, 9):
        verify(n)
