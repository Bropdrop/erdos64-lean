"""Closed checker for the reduced rooted assertions, independent of generate.py."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from math import factorial
from pathlib import Path
import sys


def parse(text, width, n):
    if text == "-":
        return ()
    assert len(text) % width == 0
    edges = tuple(tuple(map(int, text[k:k + width])) for k in range(0, len(text), width))
    assert edges == tuple(sorted(edges))
    for e in edges:
        assert e == tuple(sorted(set(e))) and min(e) >= 0 and max(e) < n
    return edges


def valid_cuts(n, direct, triples):
    for k in range(2, n // 2 + 1):
        for side in combinations(range(n), k):
            cost = sum(0 < len(set(side).intersection(e)) < len(e)
                       for e in direct + triples)
            if cost < 5:
                return False
    return True


def prove_row(n, row):
    first, second, *data = row.split()
    ordinary = parse(first, 2, n)
    stars = parse(second, 3, n)
    assert len(set(ordinary)) == len(ordinary)
    assert valid_cuts(n, ordinary, stars)
    assert len(data) == n
    edges = list(ordinary)
    for i, triple in enumerate(stars):
        edges.extend((v, n + i) for v in triple)
    extra = n + len(stars)

    for root, masks in enumerate(data):
        incidences = [i for i, e in enumerate(edges) if root in e]
        assert len(incidences) == 4
        masks = masks.split(".")
        assert len(masks) == 9
        tests = [(pair, ()) for pair in combinations(incidences, 2)]
        for e in incidences[1:]:
            first_pair = (incidences[0], e)
            other_pair = tuple(f for f in incidences if f not in first_pair)
            tests.append((first_pair, other_pair))
        for (one, two), word in zip(tests, masks):
            selected = int(word, 16)
            assert 0 < selected < 2 ** len(edges)
            used = {i for i in range(len(edges)) if selected >> i & 1}
            assert used.intersection(incidences) == set(one + two)
            blocks = [{v} for v in range(extra + 1)]
            deg = [0] * (extra + 1)
            for i in used:
                u, v = edges[i]
                if i in two:
                    u, v = extra, (v if u == root else u)
                deg[u] += 1
                deg[v] += 1
                if blocks[u] != blocks[v]:
                    merged = blocks[u] | blocks[v]
                    for x in merged:
                        blocks[x] = merged
            assert min(deg[:n]) > 0
            assert all(d % 2 == 0 for d in deg)
            assert blocks[root] == {v for v, d in enumerate(deg) if d > 0}
    return ordinary, stars


def relabel(edges, perm):
    return tuple(sorted(tuple(sorted(map(perm.__getitem__, edge))) for edge in edges))


def verify(n):
    rows = Path(__file__).with_name(f"trails-{n}.txt").read_text(encoding="ascii").splitlines()
    labels = list(permutations(range(n)))
    # For each input row record *all* completions at its least direct labeling.
    certified = set()
    labelled = 0
    for row in rows:
        p, t = prove_row(n, row)
        images = [relabel(p, lab) for lab in labels]
        least = min(images)
        orbit = {(least, relabel(t, lab)) for lab, q in zip(labels, images) if q == least}
        assert certified.isdisjoint(orbit)
        certified.update(orbit)
        labelled += len(orbit) * len(set(images))

    # Independent enumeration of all direct subsets and all possible multisets of triples.
    reached = 0
    seen_pairs = set()
    for h in range(0, (4 * n) // 3 + 1, 2):
        pairs = tuple(combinations(range(n), 2))
        for p in combinations(pairs, (4 * n - 3 * h) // 2):
            if p in seen_pairs:
                continue
            deg = Counter(a for e in p for a in e)
            if any(d > 4 for d in deg.values()):
                continue
            copies = set(relabel(p, lab) for lab in labels)
            assert p == min(copies)
            seen_pairs.update(copies)
            rem = tuple(4 - deg[i] for i in range(n))
            offers = list(combinations([i for i, x in enumerate(rem) if x], 3))
            for t in combinations_with_replacement(offers, h):
                count = [0] * n
                for i, j, k in t:
                    count[i] += 1
                    count[j] += 1
                    count[k] += 1
                if tuple(count) != rem or not valid_cuts(n, p, t):
                    continue
                assert (p, t) in certified, (p, t)
                certified.remove((p, t))
                reached += len(copies)
    assert reached == labelled and not certified and len(labels) == factorial(n)
    print(f"{n} marks: {reached} labeled hypergraphs, {len(rows)} representatives, "
          f"{9 * n * len(rows)} masks checked")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run the verifier without -O")
    for m in map(int, sys.argv[1:] or [5, 6]):
        verify(m)
