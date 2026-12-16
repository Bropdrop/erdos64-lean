"""Enumerate the intersection types of two six-cycles through path 0-1-2."""
from itertools import combinations, permutations
from collections import Counter


def spectrum(paths):
    adj = {}
    for path in paths:
        for a, b in zip(path, path[1:]):
            adj.setdefault(a, set()).add(b)
            adj.setdefault(b, set()).add(a)

    lengths = set()
    def search(start, path):
        for v in adj[path[-1]]:
            if v == start and len(path) >= 3:
                lengths.add(len(path))
            elif v > start and v not in path:
                search(start, path + (v,))

    for v in adj:
        search(v, (v,))
    return lengths


def verify():
    counts = Counter()
    controls = {}
    for k in range(4):
        for shared in permutations((3, 4, 5), k):
            for positions in combinations(range(3), k):
                internal = [6, 7, 8]
                for i, v in zip(positions, shared):
                    internal[i] = v
                paths = [(0, 1, 2), (2, 3, 4, 5, 0), (2, *internal, 0)]
                lengths = spectrum(paths)
                edges = {frozenset((x, y)) for path in paths
                         for x, y in zip(path, path[1:])}
                if not lengths & {4, 8}:
                    left, _, right = internal
                    assert (left == 3 or right == 5 or
                            frozenset((3, left)) in edges or
                            frozenset((5, right)) in edges), paths
                counts['types'] += 1
                if internal[0] == 3 or internal[-1] == 5:
                    continue
                counts['both ends differ'] += 1
                forbidden = lengths & {3, 4, 8}
                assert forbidden, (paths, lengths)
                if len(forbidden) == 1:
                    controls.setdefault(min(forbidden), (internal, sorted(lengths)))
    print(dict(counts), controls)
    assert counts == {'types': 34, 'both ends differ': 22}
    assert set(controls) == {3, 4, 8}
    crossing = 0
    for k in range(3):
        for shared in permutations((6, 7), k):
            for positions in combinations(range(2), k):
                internal = [8, 9]
                for i, v in zip(positions, shared):
                    internal[i] = v
                paths = [(0, 1, 2, 3, 4, 5, 0), (0, 6, 7, 3),
                         (1, *internal, 4)]
                assert spectrum(paths) & {3, 4, 8}
                crossing += 1
    print(f'{crossing} crossing-pole overlap types verified')
    # Independently enumerate cycles in the book plus one exterior path.
    checked = 0
    for arms in range(3, 7):
        book = [(0, 2+2*i, 3+2*i, 1) for i in range(arms)]
        for target, offsets in [(4, {2, 4, 6}), (5, {3, 5, 7})]:
            for length in range(1, 33):
                ear = (2, *range(2+2*arms, 2+2*arms+length-1), target)
                expected = {6} | {length+k for k in offsets}
                assert spectrum(book + [ear]) == expected, (arms, ear)
                checked += 1
    print(f'{checked} exact book-plus-path spectra verified')


if __name__ == '__main__':
    verify()
