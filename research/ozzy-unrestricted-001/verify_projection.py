"""Exhaustive two-step projection tests on the four packet 004 cubic bases."""
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path


BASES = Path(__file__).resolve().parents[1] / "boundary004" / "base_certificates.json"


def bitset(vertices):
    return sum(1 << i for i in vertices)


def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length() - 1
        mask ^= b


def supports(neighbors):
    """All nonempty x with at most two nonzero entries in Ax, over F2."""
    basis, kernel = {}, [0]
    for i, col in enumerate(neighbors):
        v, s = bitset(col), 1 << i
        while v:
            top = v.bit_length() - 1
            if top not in basis:
                basis[top] = v, s
                break
            a, b = basis[top]
            v, s = v ^ a, s ^ b
        if not v:
            kernel += [t ^ s for t in kernel]
    for weight in range(3):
        for odd in combinations(range(len(neighbors)), weight):
            v, s = bitset(odd), 0
            while v and v.bit_length() - 1 in basis:
                a, b = basis[v.bit_length() - 1]
                v, s = v ^ a, s ^ b
            if not v:
                for t in kernel:
                    if s ^ t:
                        yield s ^ t, odd


def projections(neighbors, support, odd):
    rows = {i: tuple(v for v in row if support >> v & 1)
            for i, row in enumerate(neighbors)}
    assert tuple(i for i, row in rows.items() if len(row) & 1) == odd
    fixed = [(a, b, i) for i, row in rows.items() if len(row) == 2 for a, b in [row]]
    choices = []
    for i in odd:
        row = rows[i]
        choices.append([()] if len(row) == 1 else [((a, b, i),) for a, b in combinations(row, 2)])
    for picks in product(*choices):
        yield fixed + [e for tup in picks for e in tup]
    if not odd:
        # The two unused incidences may instead be a whole omitted even pair.
        for i in range(len(fixed)):
            yield fixed[:i] + fixed[i + 1:]


def cycles(adj, root, path, seen, rows):
    """Root is the least branch vertex. Each unoriented cycle is visited once."""
    v = path[-1]
    for w, label in adj[v]:
        if w == root:
            m = len(path)
            if m >= 4 and m & (m - 1) == 0 and path[1] < v:
                yield tuple(x for pair in zip(path, rows + (label,)) for x in pair)
        elif w > root and not (seen >> w & 1):
            yield from cycles(adj, root, path + (w,), seen | 1 << w, rows + (label,))


def examine(neighbors, support, edges):
    adj = {i: [] for i in bits(support)}
    assert len({z for _, _, z in edges}) == len(edges)
    assert len({tuple(sorted((a, b))) for a, b, _ in edges}) == len(edges)
    for a, b, z in edges:
        assert a in neighbors[z] and b in neighbors[z]
        adj[a].append((b, z))
        adj[b].append((a, z))
    assert sum(max(0, 3 - len(row)) for row in adj.values()) <= 2
    clean, collisions = [], []
    for root in adj:
        for walk in cycles(adj, root, (root,), 1 << root, ()):
            assert all(x in neighbors[y] for x, y in zip(walk, walk[1:] + walk[:1]))
            assert len(set(walk[::2])) == len(set(walk[1::2])) == len(walk) // 2
            if len(set(walk)) == len(walk):
                assert len(walk) == 16
                clean.append(walk)
            else:
                collisions.append(walk)
    assert clean or collisions
    return clean, collisions


def sections(walk):
    """Each positively oriented section up to reversal, with distinct vertices."""
    for i, x in enumerate(walk):
        mask = 1 << x
        for h in range(1, min(16, len(walk))):
            y = walk[(i + h) % len(walk)]
            if mask >> y & 1:
                break
            yield min(x, y), max(x, y), h, mask ^ (1 << x), i
            mask |= 1 << y


def compatibility(walks):
    # The host has order 24 with neither C4 nor C8. Only C16 is possible.
    index = {}
    conflict = [0] * len(walks)
    for i, w in enumerate(walks):
        for x, y, h, inside, _ in sections(w):
            for other, j in index.get((x, y, 16 - h), ()):
                if not inside & other:
                    conflict[i] |= 1 << j
                    conflict[j] |= 1 << i
            index.setdefault((x, y, h), []).append((inside, i))
    return conflict


def find_splice(w, v):
    # Reconstruct and check a cycle directly from the two words.
    for x, y, h, _, i in sections(w):
        a = (w + w)[i:i+h+1]
        if a[0] != x:
            a = a[::-1]
        for p, q, k, _, j in sections(v):
            if (x, y, h) != (p, q, 16 - k):
                continue
            b = (v + v)[j:j+k+1]
            if b[0] != x:
                b = b[::-1]
            if set(a) & set(b) == {x, y}:
                return a + b[-2:0:-1]
    raise AssertionError("Missing simple sections")


def select(rows, conflict, quota):
    """Seek a set of collision words with no pair closing a C16.

    Need at least min(quota, list size) different words per list. A word
    shared by several lists serves all of them. Return its selection mask,
    or None after all legal choices have failed.
    """
    blocked = bitset(i for i, mask in enumerate(conflict) if mask >> i & 1)

    def solve(todo, banned, picked):
        if not todo:
            return picked
        # A tight list limits branching. Every solution needs some allowed
        # word in this list. Branch by its first chosen word in the order.
        row, need = min(todo, key=lambda p: (p[0] & ~banned).bit_count() - p[1])
        if (row & ~banned).bit_count() < need:
            return None
        for i in sorted(bits(row & ~banned), key=lambda x: conflict[x].bit_count()):
            reduced = [(r, n - (r >> i & 1)) for r, n in todo if n > (r >> i & 1)]
            ans = solve(reduced, banned | conflict[i] | (1 << i), picked | (1 << i))
            if ans is not None:
                return ans
            banned |= 1 << i
        return None

    goals = [(r, min(quota, r.bit_count())) for r in rows]
    result = solve(goals, blocked, 0)
    if result is not None:
        assert all((result & r).bit_count() >= k for r, k in goals)
        assert all(not (conflict[i] & result) for i in bits(result))
    return result


def check_pair(eligible, conflict, walks, neighbors, missing):
    """Require two different projections, each without any direct lift."""
    hard = [r for clean, r in eligible if not clean]
    union = 0
    for row in hard:
        union |= row
    direct = any(conflict[i] & row for row in hard for i in bits(row))
    for row in hard:
        for i in bits(row):
            for j in bits(conflict[i] & (union ^ row)):
                cycle = find_splice(walks[i], walks[j])
                assert len(cycle) == len(set(cycle)) == 16
                for a, b in zip(cycle, cycle[1:] + cycle[:1]):
                    assert b in neighbors[a] and tuple(sorted((a, b))) != missing
                return direct
    raise AssertionError("No cross-projection splice")


def representative_edge(w):
    arcs = {(w[i], w[j % len(w)]) for i in range(1, len(w), 2) for j in (i-1, i+1)}
    assert len(arcs) == len(w)
    doubled = {(x, y) for x, y in arcs if x < y and (y, x) in arcs}
    assert doubled
    return min(doubled)


def check_matching(fibre, words, edge):
    chosen = set()
    for x, y in combinations(fibre, 2):
        i = next(bits(words[x ^ y]))
        assert bitset(edge[i]) & (x ^ y) == bitset(edge[i])
        chosen.add(edge[i])
    endpoints = 0
    for pair in sorted(chosen):
        if not bitset(pair) & endpoints:
            endpoints |= bitset(pair)
    assert len({s & endpoints for s in fibre}) == len(fibre)
    assert len(fibre) <= 2 ** endpoints.bit_count()


def check_fibres(base, neighbors, records, conflict, missing, edge):
    """All fibres up to translation. A fibre containing zero has centre
    zero or a singleton. All its members are admissible or zero.
    """
    clean, words, blocked = set(), {}, {}
    for used, lift, mask, s in records:
        if missing in used:
            continue
        words[s] = words.get(s, 0) | mask
        if lift:
            clean.add(s)
        else:
            blocked[s] = blocked.get(s, 0) | mask

    # Three distinct supports of the form S,T,S xor T, each realized by
    # a projection with no direct lift. Two of them can still close a C16.
    def cross(masks, domain):
        for a in domain:
            for i in bits(masks[a]):
                for b in domain:
                    if a ^ b in domain and conflict[i] & masks[b] & ~(1 << i):
                        return True
        return False

    assert cross(blocked, blocked)
    cols = [bitset(row) for row in neighbors]
    if missing:
        u, v = missing
        cols[u] ^= (1 << v) | (1 << 24)
        cols[v] ^= (1 << u) | (1 << 25)
    syndrome = {0: 0}
    for s in words:
        y = 0
        for x in bits(s):
            y ^= cols[x]
        assert y.bit_count() <= 2
        syndrome[s] = y
    d = 2 if missing else 0
    centres = [0] + [1 << i for i in range(24 + d)]
    fibres = {frozenset(s for s, y in syndrome.items() if (y ^ c).bit_count() <= 1)
              for c in centres}
    size = max(map(len, fibres))
    assert (1 << d) * size >= 25 + d
    largest = [f for f in fibres if len(f) == size]
    for f in largest:
        differences = {x ^ y for x, y in combinations(f, 2)}
        assert differences <= words.keys()
        assert differences & clean
        assert cross(words, differences)
        if all(words[s] for s in differences):
            check_matching(f, words, edge)

    if base == 0 and missing == (0, 9):
        sample = {0, 499146, 525570, 1019912, 10213486, 10353740, 11001162}
        full = {s for s, y in syndrome.items() if (y ^ 4).bit_count() <= 1}
        assert sample < full and len(full) == size == 9
        differences = {x ^ y for x, y in combinations(sample, 2)}
        assert len(differences) == 21 and differences.isdisjoint(clean)
        assert sum(missing not in used and s in differences for used, _, _, s in records) == 41
        combined = 0
        for s in differences:
            combined |= words[s]
        assert combined.bit_count() == 81
        assert all(not (conflict[i] & combined) for i in bits(combined))
        check_matching(sample, words, edge)
    return len(largest)


def check_base(base):
    n = base["n"]
    assert n == 24
    neighbors = [set() for _ in range(n)]
    for a, b in base["edges"]:
        neighbors[a].add(b)
        neighbors[b].add(a)
    assert all(len(row) == 3 for row in neighbors)
    # Check absence of shorter powers without using the projection search.
    for root in range(n):
        stack = [(root,)]
        while stack:
            p = stack.pop()
            assert len(p) not in (4, 8) or root not in neighbors[p[-1]]
            if len(p) < 8:
                stack.extend(p + (v,) for v in neighbors[p[-1]] if v > root and v not in p)

    word_ids, records = {}, []
    for s, odd in supports(neighbors):
        for edges in projections(neighbors, s, odd):
            clean, bad = examine(neighbors, s, edges)
            used = frozenset(tuple(sorted((x, z))) for a, b, z in edges for x in (a, b))
            row = bitset(word_ids.setdefault(w, len(word_ids)) for w in bad)
            assert row.bit_count() == len(bad)
            records.append((used, bool(clean), row, s))
    walks = list(word_ids)
    repeated = [representative_edge(w) for w in walks]
    conflict = compatibility(walks)
    stats = Counter()
    for missing in [None] + [tuple(sorted(e)) for e in base["edges"]]:
        # A labeled projection survives exactly when it uses no deleted
        # incidence. Every projection of the deletion is one of the base.
        stats["fibres"] += check_fibres(base["index"], neighbors, records, conflict, missing,
                                        repeated)
        eligible = [(clean, row) for used, clean, row, _ in records if missing not in used]
        if base["index"] == 3 and missing == (0, 7):
            w = (3, 18, 10, 3, 17, 9, 20, 10)
            v = (4, 19, 8, 1, 16, 7, 14, 22, 12, 5, 20, 10, 18, 3, 10, 18)
            assert all(any(not clean and row >> word_ids[word] & 1 for clean, row in eligible)
                       for word in (w, v))
            assert not any(conflict[i] & row for clean, row in eligible if not clean
                           for i in bits(row))
            assert find_splice(w, v) == (18, 10, 3, 17, 9, 20, 5, 12, 22, 14, 7, 16, 1, 8, 19, 4)
        assert {c for c, _ in eligible} == {True, False}
        stats["within"] += check_pair(eligible, conflict, walks, neighbors, missing)
        stats["cross"] += 1
        rows = sorted({row for _, row in eligible})
        if 0 in rows:
            stats[0] += 1
            continue
        for k in (1, 2, 3):
            if select(rows, conflict, k) is None:
                stats[k] += 1
                break
        else:
            raise AssertionError("Quota three still admits a selection")

    assert stats["fibres"] == [409, 168, 280, 412][base["index"]]
    print("largest fibres containing zero", stats["fibres"])
    counts = (len(records), sum(c for _, c, _, _ in records), sum(r == 0 for _, _, r, _ in records),
              stats["within"], stats["cross"], *(stats[k] for k in range(4)))
    print("base", base["index"], counts)
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that all checks execute.")
    print("Each row gives projections, some clean, only clean, within, cross, quotas 0 to 3")
    results = [check_base(base) for base in json.loads(BASES.read_text())["bases"]]
    assert results == [
        (606, 288, 0, 37, 37, 0, 28, 9, 0),
        (663, 543, 9, 37, 37, 25, 0, 12, 0),
        (615, 389, 13, 35, 37, 33, 0, 0, 4),
        (684, 279, 21, 31, 37, 37, 0, 0, 0),
    ]
