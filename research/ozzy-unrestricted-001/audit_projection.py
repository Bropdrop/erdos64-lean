"""Cross-check the projection verifier on the four 24-vertex controls.

Use a meet-in-the-middle search, the subdivided bipartite graphs, and cuts
of actual C16s in the input. No external packages required.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
MAIN = runpy.run_path(str(HERE / "verify_projection.py"))


def subsets(vertices, adj):
    result = defaultdict(list)
    for k in range(len(vertices) + 1):
        for group in combinations(vertices, k):
            odd = set()
            for x in group:
                odd.symmetric_difference_update(adj[x])
            result[sum(2 ** x for x in odd)].append(group)
    return result


def projected_edges(adj):
    left = subsets(range(12), adj)
    right = subsets(range(12, 24), adj)
    for size in range(3):
        for flips in combinations(range(24), size):
            change = sum(2 ** x for x in flips)
            for m, a in left.items():
                if m ^ change not in right:
                    continue
                for x, y in product(a, right[m ^ change]):
                    branch = set(x + y)
                    if not branch:
                        continue
                    pairs = []
                    for z, row in enumerate(adj):
                        options = [(u, v, z) for u, v in combinations(sorted(row & branch), 2)]
                        if options:
                            pairs.append(options)
                    # Using at most two units of shortfall permits at most
                    # one missing pair. Test the actual degree sum directly.
                    for skip in [None] + list(range(len(pairs))):
                        available = [row for i, row in enumerate(pairs) if i != skip]
                        if 3 * len(branch) - 2 * len(available) <= 2:
                            for choice in product(*available):
                                yield choice


def circuits(adj, lengths, root_count):
    for root in range(root_count):
        stack = [(root,)]
        while stack:
            p = stack.pop()
            for w in adj[p[-1]]:
                if w == root and len(p) in lengths and p[1] < p[-1]:
                    yield p
                elif w > root and w not in p and len(p) < max(lengths):
                    stack.append(p + (w,))


def words(edges):
    graph = [set() for _ in range(48)]
    for a, b, v in edges:
        graph[a].add(v + 24)
        graph[b].add(v + 24)
        graph[v + 24].update([a, b])
    bad = set()
    clean = False
    for p in circuits(graph, {8, 16, 32}, 24):
        w = tuple(i % 24 for i in p)
        if len(set(w)) == len(w):
            clean = True
        else:
            bad.add(w if w[2] < w[-2] else w[:1] + w[:0:-1])
    return clean, bad


def from_host(adj, ids):
    # For every genuine host cycle, try every cut. Both orientations of
    # a projected interval are indexed by their full vertex sequences.
    index = defaultdict(int)
    for w, i in ids.items():
        for start in range(len(w)):
            for length in range(1, min(16, len(w))):
                arc = (w + w)[start:start + length + 1]
                index[arc] |= 1 << i
                index[arc[::-1]] |= 1 << i
    conflicts = [0] * len(ids)
    count = 0
    for ring in circuits(adj, {4, 8, 16}, 24):
        assert len(ring) == 16
        count += 1
        for a, b in combinations(range(16), 2):
            left = index.get(ring[a:b+1], 0)
            right = index.get(ring[b:] + ring[:a+1], 0)
            for x, y in [(left, right), (right, left)]:
                while x:
                    i = x.bit_length() - 1
                    conflicts[i] |= y
                    x ^= 1 << i
    return count, conflicts


def ids_of(mask):
    while mask:
        yield mask.bit_length() - 1
        mask ^= 1 << (mask.bit_length() - 1)


def feasible(rows, quota, conflicts):
    """Independent search by choosing the entire outstanding subset at once."""
    def solve(state, forbidden):
        best, cost = None, None
        for mask, k in state:
            live = mask & ~forbidden
            slack = live.bit_count() - k
            if slack < 0:
                return False
            if best is None or slack < cost:
                best, cost = (live, k), slack
        if best is None:
            return True
        for choice in combinations(ids_of(best[0]), best[1]):
            chosen = sum(1 << i for i in choice)
            denied = forbidden
            for i in choice:
                denied |= conflicts[i]
            if denied & chosen:
                continue
            rest = [(mask, k - (chosen & mask).bit_count()) for mask, k in state
                    if (chosen & mask).bit_count() < k]
            if solve(rest, denied | chosen):
                return True
        return False

    return solve([(m, min(m.bit_count(), quota)) for m in rows], 0)


def check_differences(index, adj, deletion, retained, conflicts):
    # Recompute supports after each deletion from the cut-down adjacency
    # lists. Encode the two terminal membership bits as two extra rows.
    matrix = [set(row) for row in adj]
    if deletion:
        u, v = sorted(deletion)
        matrix[u].remove(v)
        matrix[v].remove(u)
        matrix[u].add(24)
        matrix[v].add(25)
    left, right = subsets(range(12), matrix), subsets(range(12, 24), matrix)
    coords = [0] + [1 << x for x in range(26 if deletion else 24)]
    syndromes = {a ^ b for a in coords for b in coords}
    by_value = defaultdict(set)
    for a, ls in left.items():
        for value in syndromes:
            for x, y in product(ls, right.get(a ^ value, ())):
                by_value[value].add(frozenset(x + y))
    clean = set()
    bad, hard = defaultdict(set), defaultdict(set)
    for lift, mask, support in retained:
        bad[support].update(ids_of(mask))
        if lift:
            clean.add(support)
        else:
            hard[support].update(ids_of(mask))
    assert set().union(*by_value.values()) == set(bad) | {frozenset()}

    def triple(pool, words):
        for a, b in combinations(pool, 2):
            if a ^ b in pool and any(i != j and conflicts[i] >> j & 1
                                      for i in words[a] for j in words[b]):
                return True
        return False

    assert triple(set(hard), hard)
    levels = {frozenset().union(*(by_value[a ^ b] for b in coords)) for a in coords}
    top = max(map(len, levels))
    largest = [level for level in levels if len(level) == top]
    for level in largest:
        delta = {x ^ y for x, y in combinations(level, 2)}
        assert clean & delta and triple(delta, bad)
    if index == 0 and deletion == {0, 9}:
        seven = [frozenset(ids_of(x)) for x in
                 (0, 499146, 525570, 1019912, 10213486, 10353740, 11001162)]
        assert top == 9 and any(set(seven) < level for level in largest)
        delta = {x ^ y for x, y in combinations(seven, 2)}
        assert len(delta) == 21 and not clean & delta
        assert sum(s in delta for _, _, s in retained) == 41
        all_words = set().union(*(bad[s] for s in delta))
        assert len(all_words) == 81
        assert not any(conflicts[i] >> j & 1 for i, j in product(all_words, repeat=2))
    return len(largest)


def audit(base):
    adj = [set() for _ in range(24)]
    for x, y in base["edges"]:
        adj[x].add(y)
        adj[y].add(x)
    independent = {edges: words(edges) for edges in projected_edges(adj)}
    direct = {}
    ids = {}
    for support, odd in MAIN["supports"](adj):
        for edges in MAIN["projections"](adj, support, odd):
            key = tuple(sorted((min(a, b), max(a, b), z) for a, b, z in edges))
            clean, collisions = MAIN["examine"](adj, support, edges)
            assert key not in direct
            direct[key] = bool(clean), set(collisions)
            for w in collisions:
                ids.setdefault(w, len(ids))
    assert direct == {tuple(sorted(t)): v for t, v in independent.items()}
    count, conflicts = from_host(adj, ids)
    assert conflicts == MAIN["compatibility"](list(ids))
    self_splices = sum(conflicts[i] >> i & 1 for i in range(len(ids)))
    records = [({frozenset((x, z)) for a, b, z in edges for x in (a, b)},
                clean, sum(1 << ids[w] for w in colliding),
                frozenset(x for a, b, _ in edges for x in (a, b)))
               for edges, (clean, colliding) in independent.items()]
    thresholds = Counter()
    within = 0
    families = 0
    for deletion in [None] + [frozenset(e) for e in base["edges"]]:
        data = [(c, m, s) for used, c, m, s in records if deletion not in used]
        families += check_differences(base["index"], adj, deletion, data, conflicts)
        retained = [(c, m) for c, m, _ in data]
        blocked = [m for clean, m in retained if not clean]
        within += any(conflicts[i] & m for m in blocked for i in ids_of(m))
        assert any(conflicts[i] & v for u in blocked for i in ids_of(u) for v in blocked if v != u)
        rows = sorted(set(m for _, m in retained))
        if not rows[0]:
            thresholds[0] += 1
        else:
            for k in range(1, 4):
                if not feasible(rows, k, conflicts):
                    thresholds[k] += 1
                    break
            else:
                raise AssertionError("Unresolved test")
    assert families == [409, 168, 280, 412][base["index"]]
    print("base", base["index"], "C16", count, "projections", len(direct), "fibres", families,
          "collision words", len(ids), "self", self_splices, "within", within,
          "quotas", dict(thresholds))
    return within, thresholds


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that all checks execute.")
    data = json.loads(MAIN["BASES"].read_text())
    out = [audit(b) for b in data["bases"]]
    assert sum(n for n, _ in out) == 140
    assert sum((hist for _, hist in out), Counter()) == {0: 95, 1: 28, 2: 21, 3: 4}
