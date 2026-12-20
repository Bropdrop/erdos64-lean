"""Reproduce the local cover restrictions in DENSITY.md, Python 3.10+."""

import runpy
from collections import Counter
from itertools import combinations
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")
lifts = runpy.run_path(str(Path(__file__).with_name("check_lifts.py")))
q, piece, port = lifts["split_control"]()
paths = lifts["local_paths"](piece)
bead = [ns.intersection(range(7)) for ns in piece[:7]]


def path_sizes(g, p, dest):
    if p[-1] == dest:
        yield len(p)
    else:
        for v in g[p[-1]].difference(p):
            yield from path_sizes(g, p + [v], dest)


for v in (2, 5):
    assert set(path_sizes(bead, [6], v)) == set(range(3, 8))


def check_family(routes):
    turns = Counter()
    charges = Counter()
    counts = Counter()
    lengths = []
    for word in routes:
        p = list(map(int, word))
        lifts["cycle"](q, p)
        length = 0
        for i, v in enumerate(p):
            a, b = p[i - 1], p[(i + 1) % len(p)]
            turns[v, min(a, b), max(a, b)] += 1
            x, y = port[v, a], port[v, b]
            length += min(paths[x, y])
            if v == 7:
                continue
            counts[v] += 1
            for t in (x, y):
                if t != 14:
                    charges[v, t] += 1
        lengths.append(length)
    return turns, charges, counts, lengths


turns, _, _, _ = check_family(["04316", "0475", "0523476", "123", "12576"])
assert turns == Counter(
    (v, a, b) for v in range(8) for a, b in combinations(sorted(q[v]), 2)
)
_, _, counts, lengths = check_family(["04325", "05216", "13476"])
assert counts == Counter({v: 2 for v in range(7)}) and lengths == [20, 20, 17]
_, charges, _, lengths = check_family(["0475", "0476", "0576", "123", "123"])
assert charges == Counter({(v, t): 2 for v in range(7) for t in (6, 13)})
assert lengths == [17, 19, 17, 18, 18]


def capacity(length, limit):
    # Next power is inclusive. Count possible intact pieces on one
    # orbit, then maximize over ordered partitions of the lap count.
    upper = [0]
    for m in range(1, limit + 1):
        low = length * m
        power = 1 << (low - 1).bit_length()
        assert power <= 2 * low - (8 if length == 20 else 2)
        upper.append((power - low - 1) // 11)
    dp = [0]
    for n in range(1, limit + 1):
        dp.append(max(dp[n - m] + upper[m] for m in range(1, n + 1)))
    return dp


def minimum_losses(c, limit):
    # Each intact bead adds four to the width. Maximize the width
    # subject to missing the next power, then minimize losses over orbits.
    raw = [0]
    dp = [0]
    for n in range(1, limit + 1):
        low = c * n
        power = 1 << (low - 1).bit_length()
        raw.append(low - 4 * ((power - low - 1) // 4))
        dp.append(min(dp[n - m] + raw[m] for m in range(1, n + 1)))
    return dp


a, b = capacity(20, 402), capacity(17, 402)
loss17, loss18, loss19 = (minimum_losses(c, 402) for c in (17, 18, 19))
for n in range(1, 403):
    mixed = 7 * n - a[n] - b[n] // 2
    assert 22 * mixed >= 97 * n + 21
    loss = 2 * loss17[n] + 2 * loss18[n] + loss19[n]
    assert loss >= (42 if n >= 8 else 27)
    if n in (8, 67, 402):
        print(
            "sheets",
            n,
            "capacities",
            a[n],
            b[n],
            "mixed >=",
            mixed,
            "large nonabelian >=",
            (11 * n + 30) // 16,
            "mixed beads >=",
            (23 * n + loss + 7) // 8,
        )
# The two survivors before the last 64-cycle test, checked without
# the native search. Site 4 acts by a shift on the edge to site 6.
logs = Path(__file__).with_name("piece_replay.txt").read_text().splitlines()
cases = [i for i, line in enumerate(logs) if line.startswith("64-cycle ")]
assert len(cases) == 2
for shift, i in enumerate(cases):
    graph = [set() for _ in range(105)]
    matching = list(range(7)) + [7 + (j + shift) % 7 for j in range(7)]
    assert logs[i - 1].split() == [
        "final",
        "bead",
        "pair",
        "6",
        "0",
        "matchings",
        *map(str, matching),
    ]
    for x, y in lifts["edges"](piece):
        # The final matching goes left site 5 -> 14 -> right site 12.
        move = 1 if (x, y) == (4, 6) else -shift if (x, y) == (12, 14) else 0
        for j in range(7):
            lifts["link"](graph, 7 * x + j, 7 * y + (j + move) % 7)
    path = list(map(int, logs[i].split()[1:]))
    assert len(path) == 64
    lifts["cycle"](graph, path)
print("PASS")
