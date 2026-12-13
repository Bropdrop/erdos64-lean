"""Compute all full and restricted block matrices and invoke the product tests."""
from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "higher"))
from blocksD import D, block, graph, require


def parity(m, mixed):
    if mixed:
        return 2
    require(m[0], m)
    sign = (m[0] & -m[0]).bit_length() - 1
    for i, cell in enumerate(m):
        forbidden = 0x5555555555555555 if (sign ^ (i >> 1) ^ i) & 1 else 0xAAAAAAAAAAAAAAAA
        require(not cell & forbidden, m)
    return sign % 2


def matrices(k):
    """Profiles with both orientations at the outgoing join."""
    faces, marks = block(k)
    g = graph(faces)
    for i, j in product(range(len(marks)), repeat=2):
        if i == j:
            continue
        first, last = marks[i], marks[j]
        mat = [0] * 4
        avoid = [[0] * 4 for _ in marks]

        def travel(v, seen, n):
            if v in last:
                pos = last.index(v)
                mat[2 * a + pos] |= 1 << n
                mat[2 * a + 1 - pos] |= 1 << (n + 1)
                # Both ends of an intervening mark are used together.
                for h, p in enumerate(marks):
                    if not (seen >> p[0]) & 1 and h != j:
                        avoid[h][2 * a + pos] |= 1 << n
                        avoid[h][2 * a + 1 - pos] |= 1 << (n + 1)
                return
            for w in g[v]:
                if not (seen >> w) & 1:
                    travel(w, seen | (1 << w), n + 1)

        for a, v in enumerate(first):
            travel(v, (1 << first[0]) | (1 << first[1]), 0)
        yield i, j, tuple(mat), avoid
        flipped = [(z[1], z[0], z[3], z[2]) for z in avoid]
        yield i, j, (mat[1], mat[0], mat[3], mat[2]), flipped


def through(g, a, b):
    """Lengths around a mark, excluding the edge itself."""
    answers = set()

    def walk(v, n, seen):
        if v == b:
            if n > 1:
                answers.add(n)
            return
        for w in g[v]:
            if not (seen >> w) & 1:
                walk(w, n + 1, seen | (1 << w))

    walk(a, 0, 1 << a)
    require(9 in answers and max(answers) < 64, answers)
    return sum(1 << n for n in answers)


def wide_rows():
    """Compute all terminal matrices from a given initial mark in one traversal."""
    rows = []
    forbid, large = set(), set()
    require(len(D) == 30, D)
    for k in list("OTBURSVWXQ") + D:
        faces, marks = block(k)
        name = k if isinstance(k, str) else "D"
        g = graph(faces)
        if name == "D":
            require(len(set().union(*map(set, faces))) == 48 and len(marks) == 16, k)
        lengths = [through(g, *p) for p in marks]
        # These witnesses restrict the neighbors in chorded bipartite squares.
        if name in "RSVWX":
            large.update(lengths)
        if name in "RSVWX" or name == "B":
            forbid.update(lengths)
        if name == "T":
            forbid.update(lengths[1:])
        terminals = {v: (j, t) for j, p in enumerate(marks) for t, v in enumerate(p)}
        pairs = set()
        for i, first in enumerate(marks):
            mat = [[0] * 4 for _ in marks]

            def travel(v, n, seen):
                if n and v in terminals:
                    j, t = terminals[v]
                    if not (seen >> marks[j][1 - t]) & 1:
                        mat[j][2 * a + t] |= 1 << n
                        mat[j][2 * a + 1 - t] |= 1 << (n + 1)
                for w in g[v]:
                    if not (seen >> w) & 1:
                        travel(w, n + 1, seen | (1 << w))

            for a, v in enumerate(first):
                travel(v, 0, (1 << first[0]) | (1 << first[1]))
            for j, x in enumerate(mat):
                if i != j:
                    require(all(0 < y < 1 << 64 and not y & 1 for y in x), x)
                    pairs.add((lengths[i], lengths[j], *x))
                    pairs.add((lengths[i], lengths[j], x[1], x[0], x[3], x[2]))
        for pair in sorted(pairs):
            rows.append(name + " " + " ".join(map(str, pair)))
    for x, y in product(large, forbid):
        require(any((x >> n) & (y >> (t - n)) & 1
                    for t in (16, 32, 64) for n in range(1, t)), (x, y))
    return rows


def main():
    rows = []
    for k in "OTBURSVWXQ":
        full = set()
        for i, j, m, choices in matrices(k):
            p = parity(m, k in "UQ")
            require(all(0 < x < 1 << 64 and not x & 1 for x in m), m)
            for h, t in enumerate(choices):
                if i != h and j != h:
                    full.add((p, m, tuple(t), k == "O" or (k == "T" and 0 in (i, j))))
        print(k, len(full))
        for p, m, t, neighbor in sorted(full):
            rows.append(k + " " + " ".join(map(str, [p, *m, *t, int(neighbor)])))
    with tempfile.TemporaryDirectory() as tmp:
        binary = str(Path(tmp) / "products")
        source = str(Path(__file__).with_name("products.cpp"))
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        source, "-o", binary], check=True)
        result = subprocess.run([binary], input="\n".join(rows) + "\n", text=True,
                                stdout=subprocess.PIPE, check=True)
        print(result.stdout.strip())
        data = wide_rows()
        result = subprocess.run([binary, "D"], input="\n".join(data) + "\n", text=True,
                                stdout=subprocess.PIPE, check=True)
        print(result.stdout.strip())


if __name__ == "__main__":
    main()
