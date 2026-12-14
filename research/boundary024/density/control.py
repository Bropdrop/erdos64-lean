"""Enumerate simple cycles in the subcubic local control on 52 vertices."""

from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path


def graph():
    neighbors = [set() for _ in range(52)]
    for line in Path(__file__).with_suffix(".txt").read_text().splitlines():
        a, b = map(int, line.split())
        if not 0 <= a < b < 52 or b in neighbors[a]:
            raise ValueError(line)
        neighbors[a].add(b)
        neighbors[b].add(a)
    for i in range(10):
        if not {(i-1) % 10, (i+1) % 10} <= neighbors[i] or len(neighbors[i]) != 3:
            raise ValueError((i, neighbors[i]))
    return neighbors


def cycles(neighbors):
    # The first vertex is least. Choose the orientation with smaller second
    # vertex than last before returning. This counts every cycle once.
    def visit(path):
        for w in neighbors[path[-1]]:
            if w == path[0] and len(path) >= 3 and path[1] < path[-1]:
                yield path
            elif w > path[0] and w not in path:
                yield from visit(path + [w])

    for v in range(len(neighbors)):
        yield from visit([v])


def main():
    neighbors = graph()
    turns = defaultdict(set)
    counts = Counter()
    for cycle in cycles(neighbors):
        counts[len(cycle)] += 1
        for j, v in enumerate(cycle):
            turn = (v, frozenset((cycle[j-1], cycle[(j+1) % len(cycle)])))
            turns[turn].add(len(cycle))
    degrees = Counter(map(len, neighbors))
    missing = sorted((i, j) for i in range(10) for j in (-1, 1)
                     if 10 not in turns[i, frozenset(((i+j) % 10, max(neighbors[i])))])
    all_turns = {(v, frozenset(pair)) for v, row in enumerate(neighbors)
                 for pair in combinations(row, 2)}
    absent = {t for t in all_turns if 10 not in turns[t]}
    for t in all_turns:
        if not (turns[t] & {17, 33} and turns[t] & {18, 34}):
            raise ValueError((t, turns[t]))
        if t in absent and (len(neighbors[t[0]]) != 3 or not {33, 34} <= turns[t]):
            raise ValueError((t, turns[t]))
    print('turns with both witnesses', len(all_turns), 'missing with 33 and 34', len(absent))
    print('degrees', sorted(degrees.items()))
    print('cycles', sorted(counts.items()))
    print('missing exterior turns at (position, direction)', missing)
    if (min(counts) != 10 or 16 in counts or 32 in counts or len(missing) != 4
            or degrees != {2: 34, 3: 18} or len(absent) != 11 or counts[10] != 10):
        raise ValueError('control check failed')


if __name__ == '__main__':
    main()
