"""Independent uncompressed tests for the sharp examples in RAILS.md."""

from collections import Counter
from functools import cache
from itertools import pairwise


def edges(word):
    """Vertices are (level, rail). The main rail has label -1."""
    for i in range(len(word) - 1):
        for a in [-1, *set(word)]:
            yield (i, a), (i + 1, a)
    for i, a in enumerate(word):
        yield (i, -1), (i, a)


def cycles(word):
    # Each cycle is completed by exactly one last edge.
    graph = {}
    result = Counter()
    for first, end in edges(word):
        graph.setdefault(first, set())
        graph.setdefault(end, set())

        def visit(v, seen, target=end):
            if v == target:
                result[len(seen)] += 1
                return
            for j in graph[v] - seen:
                visit(j, seen | {j})

        visit(first, {first})
        graph[first].add(end)
        graph[end].add(first)
    return result


@cache
def bound(m):
    if m == 0:
        return 1
    size = min(bound(a) + bound(m - 1 - a) for a in range(m))
    return 1 << ((2 * m + 1) * (size - 2) + 1).bit_length()


def check_cycle(word, path, power):
    assert path[0] == path[-1] and len(path) == power + 1
    assert len(set(path)) == power and power >= 4 and power & (power - 1) == 0
    available = {frozenset(e) for e in edges(word)}
    assert all(frozenset(e) in available for e in pairwise(path))


def build(word, left, right, starts):
    outer = word[left]
    assert outer == word[right] and left < right
    p = [(left, -1)]
    i = left
    for a, b in starts:
        assert i < a < b < right and word[a] == word[b] != outer
        p.extend((j, -1) for j in range(i + 1, a + 1))
        p.extend((j, word[a]) for j in range(a, b + 1))
        p.append((b, -1))
        i = b
    p.extend((j, -1) for j in range(i + 1, right + 1))
    p.extend((j, outer) for j in range(right, left - 1, -1))
    p.append((left, -1))
    check_cycle(word, p, 2 * (right - left + 1 + len(starts)))


def controls():
    for m in range(1, 9):
        n = bound(m)
        if m == 1:
            build([0, 0], 0, 1, [])
            continue
        a, b = min(((bound(i), bound(m - 1 - i)) for i in range(m)), key=sum)
        h = a + b - 2
        assert n >= 2 + (2 * m + 1) * h
        word = [i % m for i in range(n)]
        word[n - b] = word[a - 1]
        outer = word[a - 1]
        starts = []
        for t in range(a, a + 2 * m * h, 2 * m):
            positions = {}
            for i in range(t, t + 2 * m):
                k = word[i]
                if k == outer:
                    continue
                if k in positions:
                    starts.append((positions[k], i))
                    break
                positions[k] = i
        assert len(starts) == h
        build(word, a - 1, n - b, starts)
    for r in range(2, 25):
        p = 1 << (2 * r * r + r - 1).bit_length()
        d = (p - 1) // r * r
        h = p - 1 - d
        build(
            [i % r for i in range(d + 1)],
            0,
            d,
            [(1 + 2 * j * r, 1 + (2 * j + 1) * r) for j in range(h)],
        )


if __name__ == "__main__":
    words = [
        "0",
        "010101",
        "0101012",
        "010101232323",
        "0101012323234",
        "010101232323454545",
        "010121232343454565050",
        "010101232323454545676767",
    ]
    for m, word in enumerate(words, 1):
        counts = cycles(list(map(int, word)))
        print(m, len(word), sum(counts.values()), sorted(counts))
        assert all(d & (d - 1) for d in counts)
    assert len(words[6] + "787878") == 27 and not set(words[6]) & set("78")
    controls()
    print("pure recurrence through m=16:", *[bound(i) for i in range(17)])
