"""Exclude triangles through E and the doubled triangle-group/ordinary side."""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from pathlib import Path
import subprocess
import tempfile

from rows import data, keys, block, graph, require


@cache
def paths(term):
    k, i, j, flip = term
    faces, marks = block(keys[k])
    g = graph(faces)
    extra = {x: 1 << r for r, z in enumerate(marks) if r not in (i, j) for x in z}

    def visit(v, seen, mask, d):
        if v in marks[j]:
            yield a, marks[j].index(v) ^ flip, d, mask
            return
        for w in g[v]:
            if not seen >> w & 1:
                yield from visit(w, seen | (1 << w), mask | extra.get(w, 0), d+1)

    result = []
    for a, v in enumerate(marks[i]):
        result.extend(visit(v, (1 << v) | (1 << marks[i][1-a]), 0, 0))
    return result


@cache
def other_two(second, third):
    # Charge all three joins here, indexed by the two ends of the E path.
    result = [defaultdict(set) for _ in range(4)]
    for (b, y, e, v), (c, z, f, w) in product(paths(second), paths(third)):
        for a, x in product(range(2), repeat=2):
            cost = e + f + (x ^ b) + (y ^ c) + (z ^ a)
            result[2*a+x][cost].add((v.bit_count(), w.bit_count()))
    return result


def imbalance(triple):
    first, second, third = triple
    rest = other_two(second, third)
    for a, x, d, u in paths(first):
        n = u.bit_count()
        for total in (24, 56):
            for p, q in rest[2*a+x].get(total-d, ()):
                if 2*max(n, p, q) > n+p+q:
                    return True
    return False


def simultaneous(triple, neighbors):
    first, second, third = triple
    k, i, j, twist = first
    blocked = neighbors[k, i] | neighbors[k, j]
    rest = other_two(second, third)

    @cache
    def independent(mask):
        if not mask:
            return 0
        bit = mask & -mask
        others = mask ^ bit
        without = others & ~neighbors[k, bit.bit_length()-1]
        return max(independent(others), 1 + independent(without))

    for a, x, d, u in paths(first):
        n = independent(u & ~blocked)
        if any(total - d - 8*t in rest[2*a+x]
               for total in (32, 64) for t in range(1, n+1)):
            return True
    return False


def verify(triples, details):
    counts = Counter()
    survivors = []
    number = 0
    for triple in triples:
        for t in product(*(details[x] for x in triple)):
            number += 1
            require(keys[t[0][0]] in keys[41:] and all(keys[r[0]] in ('T', 'P') for r in t[1:]), t)
            if not imbalance(t):
                survivors.append(t)
            counts[tuple(keys[r[0]] for r in t[1:])] += 1
    neighbors = defaultdict(int)
    for (k, i, j, twist), _, _ in survivors:
        neighbors[k, i] |= 1 << j
        neighbors[k, j] |= 1 << i
    print("Profile triples", len(triples), "placements", number, "types", sorted(counts.items()))
    print("After imbalance", len(survivors), "potential edges", sum(
        x.bit_count() for x in neighbors.values()) // 2)
    for triple in survivors:
        require(simultaneous(triple, neighbors), triple)
    print("No triangle through E and a different type survives.")


def main():
    rows, details = data()
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / "triangles"
        source = Path(__file__).with_name("triangles.cpp")
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        str(source), "-o", str(binary)], check=True)
        content = "".join(" ".join(map(str, r)) + "\n" for r in rows)
        run = subprocess.run([str(binary)], input=content, text=True,
                             stdout=subprocess.PIPE, check=True)
        triples = [tuple(map(int, r.split())) for r in run.stdout.splitlines()]
    require(len(triples) == 7168, len(triples))
    verify(triples, details)


if __name__ == "__main__":
    main()
