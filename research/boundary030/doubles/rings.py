"""Balanced triangles and squares through merged blocks."""
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from functools import lru_cache
from itertools import product

from check import block, graph, join, paths, require


@lru_cache(None)
def matrix(k, i, j, reverse, avoid=None):
    """Travel from mark i to mark j and cross to the next block."""
    result = [0] * 4
    for a, b, p in paths(k, i, j, avoid):
        result[2 * a + (b ^ reverse)] |= 1 << p
        result[2 * a + (1 ^ b ^ reverse)] |= 1 << (p + 1)
    return tuple(result)


def members(x):
    while x:
        yield (x & -x).bit_length() - 1
        x &= x - 1


@lru_cache(None)
def add(x, y):
    z = 0
    for p in members(x):
        z |= y << p
    return z


def mul(x, y):
    return tuple(
        add(x[2 * i], y[j]) | add(x[2 * i + 1], y[j + 2])
        for i, j in product(range(2), repeat=2)
    )


def profiles(k):
    m = len(block(k)[1])
    return sorted({
        matrix(k, i, j, t)
        for i, j, t in product(range(m), range(m), range(2))
        if i != j
    })


def parity(m, contains_u):
    if contains_u:
        return 2
    require(m[0], m)
    values = {v % 2 for v in members(m[0])}
    require(len(values) == 1, m)
    return values.pop()


def candidates(q, p):
    """All pairs of rows with matching parity and no short or dyadic hit."""
    good = [0, 0, 0]
    bound = max(x.bit_length() for m, _ in p for x in m)
    rows = [[0] * max(65, bound) for _ in range(4)]
    for i, (m, u) in enumerate(p):
        bit = 1 << i
        good[u] |= bit
        for j, x in enumerate(m):
            for k in members(x):
                rows[j][k] |= bit
    good = [good[0] | good[2], good[1] | good[2], good[0] | good[1] | good[2]]

    @lru_cache(None)
    def fail(j, x):
        invalid = 0
        for k in members(x):
            for v in (*range(11), 16, 32, 64):
                if v >= k:
                    invalid |= rows[j][v - k]
        return invalid

    for m, r in q:
        mask = good[r]
        for j in (0, 3, 1, 2):
            mask &= ~fail((0, 2, 1, 3)[j], m[j])
            if not mask:
                break
        for v in members(mask):
            yield (m, r), p[v]
    fail.cache_clear()


def has_24(g, a, b):
    """Seek a simple path of length 23 between the ends of the marked edge."""
    def visit(v, n, used):
        if v == b:
            return n == 23
        if n >= 23:
            return False
        return any(
            visit(w, n + 1, used | (1 << w))
            for w in g[v] if not (used >> w) & 1
        )

    return b in g[a] and visit(a, 0, 1 << a)


def last_triangles(rows):
    total = passed = 0
    pairs = set()
    for i, j in product(range(10), repeat=2):
        if i >= j:
            continue
        for s, r, e, t, z in product(range(1, 5), range(1, 5), range(2), range(2), range(2)):
            total += 1
            m = mul(matrix("U", i, j, e), matrix("O", 0, s, t))
            p = matrix("O", 0, r, z)
            if ((m, 2), (p, parity(p, False))) not in rows:
                continue
            pairs.add((i, j))
            passed += 1
            require(j < 9, (i, j))
            # In the first union, marks 0..8 come from U and the others
            # are marks 1..4 of the first O. Mark i of U is still at i.
            u, o = block("U"), block("O")
            h = join(u, o, [(j, 0, (-1) ** e)])
            faces, marks = join(h, o, [(i, r, (-1) ** z), (8 + s, 0, (-1) ** t)])
            require(marks[7] == u[1][9], marks)
            require(has_24(graph(faces), *marks[7]), (i, j, s, r, e, t, z))
    require((total, passed) == (5760, 92), (total, passed))
    print("UOO", total, "24-cycle witnesses", passed, "U mark pairs", sorted(pairs))


def chorded():
    profiles = {}
    for k in "OTB":
        indices = range(len(block(k)[1]))
        for i, j, t in product(indices, indices, range(2)):
            if i == j:
                continue
            full = matrix(k, i, j, t)
            variants = profiles.setdefault((k, full), set())
            for r in indices:
                if r != i and r != j:
                    variants.add(matrix(k, i, j, t, r))
    data = [str(len(profiles))]
    for (k, full), variants in sorted(profiles.items()):
        small = [x for x in sorted(variants)
                 if not any(y != x and all(not (a & ~b) for a, b in zip(y, x)) for y in variants)]
        data.append(f"{k} {len(small)}")
        data.extend(" ".join(map(str, m)) for m in [full] + small)
    with TemporaryDirectory() as tmp:
        binary = str(Path(tmp) / "chords")
        source = str(Path(__file__).with_name("chords.cpp"))
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        source, "-o", binary], check=True)
        result = subprocess.run([binary], input="\n".join(data), text=True,
                                stdout=subprocess.PIPE, check=True)
        print(result.stdout.strip())


def main():
    single = [(k, m) for k in "OTBU" for m in profiles(k)]
    rows = {}
    first = {}
    last = {}
    for k, m in single:
        last.setdefault((m, parity(m, k == "U")), set()).add(k)
        for h, n in single:
            p = mul(m, n)
            row = p, parity(p, "U" in (k, h))
            rows.setdefault(row, set()).add(k + h)
            if k in "BU":
                first.setdefault(row, set()).add(k + h)
    print("matrices", len(single), "products", len(rows), "first products", len(first))
    q = sorted(first)
    require(not any(candidates(q, sorted(rows))), "surviving chordless square")
    triangles = set(candidates(q, sorted(last)))
    for x, y in triangles:
        require(first[x] == {"UO"} and last[y] == {"O"}, (x, y, first[x], last[y]))
    print("squares", 0, "triangle row pairs", len(triangles))
    last_triangles(triangles)
    chorded()


if __name__ == "__main__":
    main()
