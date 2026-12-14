"""Triangles and squares through a D with the new three-face pieces."""
from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from pieces import block, graph, require, D, E, OLD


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
    left, right = set(), set()
    require(len(D) == 30, D)
    for k in list("OTPBURSVWXQ") + D:
        faces, marks = block(k)
        name = k if isinstance(k, str) else "D"
        g = graph(faces)
        if name == "D":
            require(len(set().union(*map(set, faces))) == 48 and len(marks) == 16, k)
        lengths = [through(g, *p) for p in marks]
        if name == "D":
            left.update(lengths)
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
    for k in E:
        faces, marks = block(k)
        g = graph(faces)
        right.update(through(g, *m) for m in marks)
    print("D and E return sets", len(left), len(right), flush=True)
    for x, y in product(left, right):
        require(any((x >> n) & (y >> (t - n)) & 1
                    for t in (16, 32, 64) for n in range(1, t)), (x, y))
    return rows


def main():
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / "squares"
        header = Path(tmp) / "products.h"
        # Use the same nonnegative sumset and reduction routines as packet 030.
        old = (OLD / "regroup/products.cpp").read_text()
        header.write_text(old[:old.index("void flexible()")])
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        "-include", str(header), str(HERE / "squares.cpp"), "-o", str(binary)], check=True)
        subprocess.run([str(binary)], input="\n".join(wide_rows())+"\n", text=True, check=True)


if __name__ == "__main__":
    main()
