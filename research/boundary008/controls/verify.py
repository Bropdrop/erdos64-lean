#!/usr/bin/env python3
"""Check all terminal paths, matching witnesses, residual supports and partitions on H15."""

from collections import Counter
from itertools import combinations, product
from math import gcd


def require(condition, message):
    if not condition:
        raise ValueError(message)


def edge(x, y):
    return min(x, y), max(x, y)


G = {part + name: set() for part in "AB" for name in "vabcduw"}
G["Z"] = set()
for b in "AB":
    for x, y in "va ac cv wb bd dw ab cu ud".split():
        G[b+x].add(b+y)
        G[b+y].add(b+x)
for x, y in [("Av", "Bv"), ("Aw", "Z"), ("Bw", "Z")]:
    G[x].add(y)
    G[y].add(x)
EDGES = {edge(x, y) for x in G for y in G[x]}
TERMINALS = {x for x in G if len(G[x]) == 2}
POWERS = {4, 8, 16}


def paths(p):
    yield p
    for x in sorted(G[p[-1]] - set(p)):
        yield from paths(p + (x,))


def check_terminals():
    require(TERMINALS == {"Au", "Bu", "Z"}, "terminals")
    require(all(len(G[x]) == 3 for x in G.keys() - TERMINALS), "degree")
    require({p[-1] for p in paths(("Z",))} == set(G), "connectivity")
    example = ["Au", "Ac", "Aa", "Av", "Bv", "Bc", "Bu"]
    require(len(example) == len(set(example)) == 7 and all(
        b in G[a] for a, b in zip(example, example[1:])), "example 6-path")
    for a, b in combinations(sorted(TERMINALS), 2):
        require(b not in G[a] and not G[a] & G[b], "terminal separation")
        c, = TERMINALS - {a, b}
        routes = [p for p in paths((a,)) if p[-1] == b]
        lengths = {len(p)-1 for p in routes}
        for k in (0, 1, 2):
            require(any(len(p)-1+k in POWERS and c not in p for p in routes),
                    "clean terminal path")
        require(lengths == set(range(3 if b == "Z" else 5, 15)), "terminal interval")
        for step, neighbors in [(1, G[a]), (-2, G[b])]:
            for v in neighbors:
                for k in (0, 1, 2):
                    require(any(p[step] == v and len(p)-1+k in POWERS and
                                (k == 2 or c not in p) for p in routes), "prescribed turn")
        for x, y in product(sorted(G[a]), sorted(G[b])):
            spec = sorted({len(p)-1 for p in routes if p[1] == x and p[-2] == y})
            if b == "Z":
                expected = {
                    ("c", True): range(5, 8), ("c", False): range(7, 12),
                    ("d", True): range(3, 5), ("d", False): range(9, 15),
                }[x[-1], y[0] == a[0]]
            elif (x[-1], y[-1]) == ("c", "c"):
                expected = [5, 6, 7, 10, 11, 12, 13, 14]
            elif x[-1] == y[-1]:
                expected = range(6, 14)
            else:
                expected = range(7, 12)
            require(spec == list(expected), "double prescriptions")
            print(a, b, x, y, spec)


def cycles():
    for x in G:
        for p in paths((x,)):
            if (len(p) >= 3 and x == min(p) and p[1] < p[-1] and p[-1] in G[x]):
                require(len(p) not in POWERS, "dyadic cycle")
                on = {edge(p[i-1], p[i]) for i in range(len(p))}
                inside = {e for e in EDGES if set(e) <= set(p)}
                require(len(on) == len(p) and on <= inside, "invalid cycle")
                yield len(p) - (1 << (len(p).bit_length()-1)), on, inside - on


def subsets(seq):
    seq = sorted(seq)
    for k in range(len(seq)+1):
        for c in combinations(seq, k):
            yield frozenset(c)


def is_cut(rows, chosen):
    # A cut has even intersection with every simple cycle. Conversely
    # label vertices by parity along paths from a root.
    return all(len(on & chosen) % 2 == 0 for _, on, _ in rows)


def partitions(seq):
    if not seq:
        yield ()
        return
    x = min(seq)
    for p in partitions(seq - {x}):
        yield (frozenset({x}),) + p
        for i in range(len(p)):
            yield p[:i] + (p[i] | {x},) + p[i+1:]


def norm(g, weights):
    d = gcd(g, *weights)
    return (g//d,) + tuple(x//d for x in weights)


def check_matchings():
    rows = list(cycles())
    eligible = {e for e in EDGES if not (G[e[0]] & G[e[1]])}
    matchings = [m for m in subsets(eligible)
                 if len(set().union(*m)) == 2 * len(m) and m]
    hits = {m: [j for j, (g, on, off) in enumerate(rows)
                if len(on) >= 4 and len(m & on) == g and not m & off] for m in matchings}
    require(all(hits.values()), "unblocked matching")
    qualifying = [m for m in matchings if sum(bool(set(e) & TERMINALS) for e in m) >= 2]
    print("cycles", Counter(len(on) for _, on, _ in rows))
    print("matchings", len(matchings), "qualifying", len(qualifying))
    cuts = {m for m in matchings if is_cut(rows, m)}
    print("matching cuts", len(cuts), "qualifying", len(cuts.intersection(qualifying)))
    require((len(matchings), len(qualifying), len(cuts), len(cuts.intersection(qualifying))) ==
            (215, 160, 26, 20), "matching totals")
    example = frozenset({edge("Ac", "Au"), edge("Bc", "Bu")})
    aux = [edge("Aa", "Ab"), edge("Ba", "Bb"), edge("Av", "Bv"), edge("Aw", "Z")]
    top = example | set(aux)
    require(len(hits[example]) == 2 and all(
        len(rows[j][1]) == 5 and len(set(aux) & (rows[j][1] | rows[j][2])) == 1
        for j in hits[example]), "example preselection")
    actual = set()
    for j in hits[top]:
        gap, on, _ = rows[j]
        actual.add(norm(gap - len(on & example), tuple(int(a in on) for a in aux)))
    expected = {(1, 1, 0, 0, 0), (1, 0, 1, 0, 0)} | {
        (2+i+j, i, j, 1, 1) for i, j in product((0, 1), repeat=2)}
    require(actual == expected, "example top layer")
    counts = Counter()
    support = Counter()
    for base in qualifying:
        for total in matchings:
            if not base < total:
                continue
            for blocks in partitions(total - base):
                h = min(sum(bool(b & (rows[j][1] | rows[j][2])) for b in blocks)
                        for j in hits[base])
                all_cuts = base in cuts and all(b in cuts for b in blocks)
                counts[h, len(blocks), all_cuts] += 1
                require(h <= 1, "larger h")
                if h:
                    vectors = set()
                    for j in hits[total]:
                        g, on, _ = rows[j]
                        residual = g - len(on & base)
                        require(residual > 0, "zero residual")
                        vectors.add(norm(residual, tuple(len(on & b) for b in blocks)))
                    require(len(vectors) >= h, "residual shortage")
                    support[len(blocks), len(vectors)] += 1
    print("preselections by (h,q,all cuts)", sorted(counts.items()))
    print("positive h by (q,distinct top vectors)", sorted(support.items()))
    require(sum(v for (h,q,c),v in counts.items() if c) == 24, "cut totals")
    for h, table in enumerate(((884, 580, 64, 0), (144, 488, 244, 24))):
        for q, correct in enumerate(table, 1):
            require(counts[h, q, False] + counts[h, q, True] == correct, "layer table")
    require(sum(v for (h,q,c),v in counts.items() if h == 1) == 900, "positive h")
    require(sum(v for (h,q,c),v in counts.items() if h == 0) == 1528, "zero h")
    require(all(h == 0 for h,q,c in counts if c), "positive cut h")
    require(sum(counts.values()) == sum(
        (1, 1, 2, 5, 15)[len(m-b)] for b in qualifying for m in matchings if b < m
    ), "partition count")


if __name__ == "__main__":
    check_terminals()
    check_matchings()
