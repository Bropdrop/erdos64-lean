"""Shortest interval of F2 faces carrying overlapping spans."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from research.boundary030.chains.check import (
    getcores, graph, issue, orderings, partner, prune, require
)


def short_mixed():
    h = (1, 3, 3, 3, 3)
    d = ((2, 4), (1, 5), (1, 3), (1, 3), (1, 3))
    tested = 0
    for _, p in orderings(5):
        if issue(graph(h, p, d), 5):
            continue
        for g, records in getcores("XLLLL", h, p, d):
            if not any(o == {1} and len(site) == 4 for o, site, _, _ in records):
                continue
            tested += 1
            for owners, site, run, request in records:
                if request == "or" and run == 1 and not any(
                        partner(g, records, owners, site, t) for t in (0, 1)):
                    break
            else:
                raise ValueError((p, records))
    require(tested == 8, tested)
    print("five-face mixed tilings rejected", tested)


def links(i, j):
    if j - i >= 4:
        yield 2*i + 1, 2*j + 1
    if j - i >= 5:
        yield 2*i, 2*j + 1
        yield 2*i + 1, 2*j + 2


def crossing():
    count = 0
    for m in range(6, 9):
        for b in range(4, m-1):
            for c in range(1, min(b, m-5)+1):
                for triple in product(links(0,m-1), links(0,b), links(c,m-1)):
                    if len(set(sum(triple, ()))) < 6:
                        continue
                    for flips in product(range(2), repeat=m-1):
                        for glues in product(range(2), repeat=3):
                            count += 1
                            check_core(m, triple, (0, *flips), glues)
    require(count == 28160, count)
    print("crossing placements rejected", count)


def check_core(m, links, flips, glues):
    runs = [list(range(4*i, 4*i+4)) for i in range(m+1)]
    single = [[4*(m+1)+2*i, 4*(m+1)+2*i+1] for i in range(m)]
    sites = []
    lines = runs.copy()
    for i, bit in enumerate(flips):
        sites.extend([runs[i][1:3], single[i]])
        lines.append([runs[i][3*bit], runs[i+1][0]])
        lines.append([runs[i][3-3*bit], *single[i], runs[i+1][3]])
    sites.append(runs[m][1:3])
    ident = {}
    for (a,b), bit in zip(links, glues):
        ident.update(zip(sites[a], sites[b][::1-2*bit]))
    adj = [set() for _ in range(6*m+4)]
    for line in lines:
        for u,v in zip(line, line[1:]):
            x,y = ident.get(u,u), ident.get(v,v)
            adj[x].add(y)
            adj[y].add(x)
    require(max(map(len,adj)) > 3 or issue([[(v,1) for v in a] for a in adj],m),
            (m, links, flips, glues))


def pairs(a, b):
    if a == b == 3:
        return [(1, 3)]
    if a + b == 4:
        return [(1, 5), (2, 4)]
    return [(2, 6), (3, 5)]


def masks():
    states = defaultdict(set)
    for first, b in product((1, 3), repeat=2):
        for d, e in pairs(first, b):
            states[first, b, int(first == 1), 1].add((1 << d, 0))
    targets = sum(1 << i for i in (2, 4, 6, 8, 10, 16, 32, 64, 128, 256, 512))
    failures = defaultdict(list)
    for m in range(2, 62):
        nxt = defaultdict(set)
        for (w, a, k, r), row in states.items():
            k += int(a == 1)
            if k > 2:
                continue
            for b in (1, 3):
                for d, e in pairs(a, b):
                    for x, y in row:
                        for i, j in ((x, y), (y, x)):
                            p = (i | j << a) << d
                            q = (j | i << a) << e
                            nxt[w, b, k, r].add((p, q))
                            if r < 4:
                                nxt[w, b, k, r+1].add((p, 0))
        states = {key: list(prune(row)) for key, row in nxt.items()}
        bad = set()
        for (w, b, k, r), row in states.items():
            if w == b and k > 0:
                for x, y in row:
                    for z in (x | y << w, y | x << w):
                        if z.bit_length() % 2 == 1 and not z & targets:
                            bad.add((k, r))
        for key in bad:
            failures[key].append(m)
    for key in sorted(failures):
        print("width-one joins, protected faces", key, "exceptions", failures[key])
    for k, r, start, exceptions in (
            (1, 2, 9, []), (1, 3, 15, []), (1, 4, 20, [28]),
            (2, 1, 8, []), (2, 2, 11, [12, 13, 14]), (2, 3, 15, []),
            (2, 4, 21, [27, 28])):
        require([m for m in failures[k,r] if m >= start] == exceptions, (k,r))


if __name__ == "__main__":
    short_mixed()
    crossing()
    masks()
