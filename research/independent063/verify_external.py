#!/usr/bin/env python3
"""Packet 063: exact finite boundary-path certificate (standard library)."""
from itertools import combinations
from math import comb
import json

N = 24
RINGS = [tuple(range(0, 7)), tuple(range(7, 12)),
         tuple(range(12, 17)), tuple(range(17, 24))]
LINKS = [(0, 7), (2, 9), (4, 11), (1, 12), (3, 14), (5, 17), (6, 20)]
ADJ = [set() for _ in range(N)]
for a, b in LINKS + [(r[i], r[(i+1) % len(r)]) for r in RINGS for i in range(len(r))]:
    ADJ[a].add(b)
    ADJ[b].add(a)
PORTS = [i for i in range(N) if len(ADJ[i]) == 2]
assert PORTS == [8, 10, 13, 15, 16, 18, 19, 21, 22, 23]
GROUP = {a: i for i, r in enumerate(RINGS) for a in r}


def spectrum(a, b):
    lengths = set()
    def dfs(v, seen, d):
        if v == b:
            lengths.add(d)
            return
        for w in ADJ[v]:
            if not (seen >> w) & 1:
                dfs(w, seen | (1 << w), d+1)
    dfs(a, 1 << a, 0)
    return lengths


S = {p: spectrum(*p) for p in combinations(PORTS, 2)}
assert len(S) == 45
for s in S.values():
    assert min(s) <= 7 and max(s) >= 18 and max(s) <= 23
    assert max(b-a for a, b in zip(sorted(s), sorted(s)[1:])) <= 5
    for q in (3, 5):
        assert {l % q for l in s} == set(range(q))

# Each external ring contributes one arc plus one link; one extra link remains.
TYPES = [(2, 5), (3, 4), (2, 7), (3, 6), (4, 5)]
POWERS = [4, 8, 16, 32, 64, 128, 256]  # total length <= 7*30+1+23

def compositions(m, k):
    if k == 1:
        yield (m,)
    else:
        for i in range(m+1):
            for t in compositions(m-i, k-1):
                yield (i,) + t


def target_mask(s, powers):
    return sum(1 << a for a in {p-l for p in powers for l in s if p > l})

F = {p: target_mask(s, POWERS) for p, s in S.items()}
WINDOW = {2**(k-2)-c: 2**k for k in (5, 6, 7) for c in (2, 3, 4)}
EXPECTED = [5,0,4,0,0,0,0,254,1162,770,128,2,0,0,0,254,2584,11450,34068,68438,88190,77116,49784,24299,8579,1966,194,2,0,0,0]
small_exceptions = []
rows = []
for m in range(31):
    bad = 0
    single_target_bad = 0
    W = {p: target_mask(s, [WINDOW[m]]) for p,s in S.items()} if m in WINDOW else {}
    for counts in compositions(m, 5):
        a = 1 << 1
        for (x, y), n in zip(TYPES, counts):
            for _ in range(n):
                a = (a << x) | (a << y)
        for pair, f in F.items():
            if not a & f:
                bad += 1
                if m <= 2:
                    small_exceptions.append([m, list(pair), list(counts)])
                if m == 7:
                    assert GROUP[pair[0]] != GROUP[pair[1]]
            if W and not a & W[pair]:
                single_target_bad += 1
    assert bad == EXPECTED[m]
    assert single_target_bad == 0
    rows.append(dict(m=m, cases=45*comb(m+4,4), failures=bad,
                     exact_target=WINDOW.get(m)))

assert [e[1] for e in small_exceptions if e[0] == 0] == [[15,16],[18,19],[21,22],[21,23],[22,23]]
assert sorted((tuple(e[1]), tuple(e[2])) for e in small_exceptions if e[0] == 2) == sorted([
    ((21,22),(0,0,0,1,1)), ((21,23),(1,0,1,0,0)),
    ((21,23),(0,1,0,0,1)), ((22,23),(0,0,0,1,1))])
print(json.dumps(dict(ports=PORTS, spectra={f'{a}-{b}': sorted(s) for (a,b),s in S.items()},
    total_cases=sum(r['cases'] for r in rows), rows=rows,
    small_exceptions=small_exceptions), indent=2))
