"""Check the Packet 042 theta literal and test actual lifts with repeated arms."""
from ast import literal_eval
from hashlib import sha256
from itertools import combinations, pairwise
from pathlib import Path
from random import Random

if not __debug__:
    raise RuntimeError("enable assertions")

here = Path(__file__).resolve().parent
raw = (here.parent / "boundary042/tree/control.txt").read_bytes()
assert sha256(raw).hexdigest() == "c88d24318ee4ddc7985201c38e13461fe0009839e74805fdcfb3794c05f3b206"
adj = [set() for _ in range(106)]


def add(x, y):
    assert 0 <= y < x < 106 and y not in adj[x]
    adj[x].add(y)
    adj[y].add(x)


for i, row in zip(range(3, 106), raw.splitlines(), strict=True):
    u, a, b, c, mask = map(int, row.split())
    assert u == i and 0 <= mask < 8
    for bit, v in zip((1, 2, 4), (a, b, c)):
        if mask & bit:
            add(i, v)
add(24, 0)
assert all(len(row) == 3 for row in adj)
source = (here / "ControlTheta16.lean").read_text()


def literal(name):
    return literal_eval(source.split("def "+name+" : ", 1)[1].split(":= ", 1)[1].split("\n\n", 1)[0])


assert literal("lower") == [sum(1 << y for y in row if y < x) for x, row in enumerate(adj)]
arms = literal("arms")
assert len(arms) == 3
for p in arms:
    assert (p[0], p[-1]) == (0, 2) and len(p) == len(set(p)) == 17
    assert all(v in adj[u] for u, v in pairwise(p))
assert all(set(p) & set(q) == {0, 2} for p, q in combinations(arms, 2))
print("106 vertices, 159 edges, 3 x 16 edges with 45 distinct interior vertices")

# Count all such triples from 0 to 2, grouped by the forced first neighbors.
groups = {i: [] for i in adj[0]}


def extend(p):
    if len(p) == 17:
        if p[-1] == 2:
            groups[p[1]].append(sum(1 << v for v in p[1:-1]))
    elif p[-1] != 2:
        for v in adj[p[-1]].difference(p):
            extend(p + [v])


extend([0])
a, b, c = (groups[i] for i in (24, 97, 99))
assert (len(a), len(b), len(c)) == (24, 90, 85)
count = sum(1 for x in a for y in b if not x & y for z in c if not (x | y) & z)
assert count == 10980
print("0 to 2:", sum(map(len, groups.values())), "simple arms,", count, "internally disjoint triples")


def exercise(d):
    # Choose arbitrary prefix permutations. Force the complete matchings
    # to be shifts 0, 1, 2 via the last edge. Unused edges can be identity.
    rng = Random(d)
    paths, edges = {}, set()
    for e, arm in enumerate(arms):
        labels = list(range(d))
        for s in range(d):
            paths[e, s] = [(0, s)]
        for u, v in pairwise(arm):
            before = labels.copy()
            if v == 2:
                labels = [(s+e) % d for s in range(d)]
            else:
                perm = rng.sample(range(d), d)
                labels = [perm[i] for i in before]
            assert sorted(labels) == list(range(d))
            for s in range(d):
                edges.add(frozenset(((u, before[s]), (v, labels[s]))))
                paths[e, s].append((v, labels[s]))
    interiors = [v for p in paths.values() for v in p[1:-1]]
    assert len(edges) == 48*d and len(set(interiors)) == len(interiors) == 45*d

    def simple(keys):
        walk = []
        for i, key in enumerate(keys):
            p = paths[key][::1 if i % 2 == 0 else -1]
            if walk:
                assert walk[-1] == p[0]
            walk.extend(p[1:] if walk else p)
        assert len(walk) == 16*len(keys)+1 and walk[-1] == walk[0]
        assert all(frozenset(uv) in edges for uv in pairwise(walk))
        return len(set(walk)) == len(walk)-1

    # Out and back over the same lifted edge closes but repeats interiors.
    assert not simple([(0, 0), (0, 0)])
    if d <= 2:
        assert simple([(0, 0), (d, 0)])
    else:
        # Repeat arm 1 on two different sheets in a contracted square.
        assert simple([(0, 0), (1, d-1), (2, d-1), (1, 0)])
    if d >= 2 and d & (d-1) == 0:
        # A 2d-cycle using every lift of arms 0 and 1.
        assert simple([key for s in range(d) for key in ((1, s), (0, (s+1) % d))])


for degree in range(1, 35):
    exercise(degree)
print("Physical controls on 1..34 sheets passed, including a 1024-cycle and 34 rejected backtracks")

# Check the six-point counting lemma in CONTROL_THETA16.md. The three
# pairs are {0,1}, {2,3}, {4,5}. Only edges across pairs are allowed.
possible = [(u, v) for u, v in combinations(range(6), 2) if u//2 != v//2]
assert len(possible) == 12
total = full = triangles = 0
for mask in range(1 << 12):
    h = [set() for _ in range(6)]
    for bit, (u, v) in enumerate(possible):
        if mask & (1 << bit):
            h[u].add(v)
            h[v].add(u)
    if max(map(len, h)) > 2:
        continue
    if any((v ^ 1) in h[u ^ 1] for u, v in possible if v in h[u]):
        continue
    if any(u//2 != v//2 and v not in h[u] for row in h for u, v in combinations(row, 2)):
        continue
    total += 1
    assert mask.bit_count() <= 4
    if mask.bit_count() == 4:
        full += 1
        assert sum(len(row) == 2 and len({u//2 for u in row}) == 1 for row in h) == 2
    if any(v in h[u] for row in h for u, v in combinations(row, 2)):
        triangles += 1
        assert mask.bit_count() == 3 and h.count(set()) == 3
assert (total, full, triangles) == (95, 6, 8)
print("4096 local masks,", total, "admissible,", full, "with four edges,", triangles, "with a triangle")
