"""Finite checks for CHAIN_K4.md. Python 3, standard library only."""

from collections import Counter
from itertools import combinations, permutations, product


def compositions(total, parts):
    if parts == 1:
        yield (total,)
    else:
        for x in range(1, total - parts + 2):
            for rest in compositions(total - x, parts - 1):
                yield (x, *rest)


# Index an arm by the two triangular faces using it.
PAIRS = list(combinations(range(4), 2))
RELABELLINGS = [
    tuple(PAIRS.index(tuple(sorted((p[i], p[j])))) for i, j in PAIRS)
    for p in permutations(range(4))
]


def canonical(x):
    return all(x <= tuple(x[i] for i in perm) for perm in RELABELLINGS)


def check_arithmetic():
    """Test a relaxation with errors independent, arms only lower bounded.

    At totals <= 20, triangle and quadrilateral errors must have equal
    sums, triangle errors must have even sum, and one quadrilateral
    must beat the powers of the two triangles giving it. Try all such
    errors, without imposing actual power levels or realizable weights.
    """
    counts = Counter()
    for total in range(6, 21):
        for arm in compositions(total, 6):
            counts["ordered assignments"] += 1
            if not canonical(arm):
                continue
            counts["up to permutation"] += 1
            tri = [sum(x for x, ij in zip(arm, PAIRS) if v in ij) for v in range(4)]
            quad = [total - arm[j] - arm[5 - j] for j in range(3)]
            assert sum(tri) == sum(quad) == 2 * total
            errors = lambda length: range(1, (length + 1) // 2)
            ts = list(product(*(errors(k) for k in tri)))
            qs = list(product(*(errors(k) for k in quad)))
            # All powers are multiples of 16. The sum of triangle
            # errors is even since each arm weight occurs twice.
            for st, sq in product(set(map(sum, ts)), set(map(sum, qs))):
                if st % 2 == 0 and (st - sq) % 16 == 0:
                    assert st == sq
            qs_by_sum = {}
            for e in qs:
                qs_by_sum.setdefault(sum(e), []).append(e)
            for t in ts:
                if sum(t) % 2:
                    continue
                for q in qs_by_sum.get(sum(t), []):
                    counts["error tuples"] += 1
                    for r, (i, j) in enumerate(PAIRS):
                        # A larger quadrilateral power is at least
                        # the sum of the two triangle powers.
                        if t[i] + t[j] - q[min(r, 5 - r)] >= 8 * arm[r]:
                            raise AssertionError((arm, t, q, i, j))
    print(dict(counts))


def check_control():
    """Build a 21-edge weighted subdivision and traverse every cycle."""
    arms = [(1, 4), (4, 32), (4, 32), (4, 32), (6, 33), (2, 65)]
    graph = [{} for _ in range(4)]
    for ij, (length, weight) in zip(PAIRS, arms):
        x, y = sorted(set(range(4)) - set(ij))
        for unit in range(length):
            if unit == length - 1:
                z = y
                w = weight - 4 * unit
            else:
                z = len(graph)
                graph.append({})
                w = 4
            assert w >= 4 and z not in graph[x]
            graph[x][z] = graph[z][x] = w
            x = z
    assert sum(map(len, graph)) == 42

    def walk(path, lengths):
        x, first = path[-1], path[0]
        for y, w in graph[x].items():
            if y == first and len(path) >= 3 and path[1] < path[-1]:
                yield lengths + [w]
            elif y > first and y not in path:
                yield from walk(path + [y], lengths + [w])

    seen = []
    for start in range(len(graph)):
        for weights in walk([start], []):
            # Compute actual sumsets independently of the interval formula.
            sums = {0}
            for w in weights:
                sums = {a + b for a in sums for b in range(w, 2 * w)}
            assert not any(n >= 4 and n & (n - 1) == 0 for n in sums)
            assert sums == set(range(sum(weights), 2 * sum(weights) - len(weights) + 1))
            seen.append((len(weights), min(sums), max(sums)))
    assert len(seen) == 7
    print("21-edge control", sorted(seen))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check_arithmetic()
    check_control()
