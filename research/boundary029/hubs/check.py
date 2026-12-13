"""Weighted four-face enumeration at adjacent C vertices."""
from itertools import combinations_with_replacement


def shapes(a, b, c, d):
    # 0 and 1 are the centers. At 0 the off-center tips are 2 and 3,
    # at 1 they are 4 and 5. Residual arcs close the two central faces.
    fixed = [(0, 1, 1), (0, 2, a), (0, 3, b), (1, 4, c), (1, 5, d),
             (2, 4, 9-a-c), (3, 5, 9-b-d)]
    p, q = 10-a-b, 10-c-d
    yield fixed + [(2, 3, p), (4, 5, q)]
    for h in (1, 3, 4, 5):
        for i in range(1, p-h):
            for j in range(1, q-h):
                for u, v in ((4, 5), (5, 4)):
                    yield fixed + [(2, 6, i), (6, 7, h), (7, 3, p-h-i),
                                   (u, 6, j), (7, v, q-h-j)]


def allowed(edges):
    neighbors = [[] for _ in range(8)]
    for i, (x, y, length) in enumerate(edges):
        assert length > 0
        neighbors[x].append((y, length, i))
        neighbors[y].append((x, length, i))
    counts = [0] * len(edges)

    def visit(vertices, path, length):
        for y, weight, i in neighbors[vertices[-1]]:
            total = length + weight
            if y == vertices[0] and vertices[1] < vertices[-1]:
                if total < 10 or total in (16, 32):
                    return False
                if total == 10:
                    for j in path + [i]:
                        counts[j] += 1
                        if counts[j] > (2 if 0 in edges[j][:2] or
                                        1 in edges[j][:2] else 3):
                            return False
            if y > vertices[0] and y not in vertices:
                if not visit(vertices + [y], path + [i], total):
                    return False
        return True

    return all(visit([v], [], 0) for v in range(8))


if __name__ == '__main__':
    pairs = ((1, 3), (1, 4), (3, 4), (4, 4))
    survivors = []
    tested = 0
    for first, second in combinations_with_replacement(pairs, 2):
        possible = {second} if first == (4, 4) else {second, second[::-1]}
        for other in sorted(possible):
            key = first + other
            for graph in shapes(*key):
                tested += 1
                if allowed(graph):
                    if len(graph) != 9:
                        raise AssertionError((key, graph))
                    survivors.append(''.join(map(str, key)))
    print(tested, 'tested, survivors', *survivors)
    if survivors != '1313 1331 1341 1414 1441 1434 1444 3434'.split():
        raise AssertionError(survivors)
