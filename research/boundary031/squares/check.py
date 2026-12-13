"""Combine both orientations of E with its neighbors, then test detours."""
from collections import defaultdict
from functools import cache
from itertools import product
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
FLEX = HERE.parent / "flexible"
sys.path.insert(0, str(FLEX))
from rows import data, keys, require, block

paths = runpy.run_path(str(FLEX / "check.py"))["paths"]


def triples(pairs, details):
    # Direct E from i to j. At either end, keep every placement giving
    # a surviving row. Leave the two twists at the opposite vertex free.
    both = defaultdict(set)
    for a, b in pairs:
        if any(t == 0 for _, _, _, t in details[b]):
            for n, i, j, twist in details[a]:
                both[n, i, j].add((twist, a, b))
    for n, i, j in sorted(both):
        if i < j:
            for (s, _, w), (t, x, y) in product(sorted(both[n, j, i]), sorted(both[n, i, j])):
                yield n, i, j, s, t, x, y, w


def detours(details, filename):
    @cache
    def upper(row):
        bound = {}
        for term in details[row]:
            counts = {}
            for x, y, d, mask in paths(term):
                key = x, y, d
                counts[key] = min(counts.get(key, 100), mask.bit_count())
            require(not bound or counts.keys() == bound.keys(), row)
            for key, value in counts.items():
                bound[key] = max(bound.get(key, 0), value)
        return [(x, y, d, h) for (x, y, d), h in bound.items()]

    @cache
    def lower(n, i, j, t):
        best = {}
        for x, y, d, mask in paths((n, i, j, t)):
            key = x, y, d
            best[key] = max(best.get(key, 0), mask.bit_count())
        return [(x, y, d, h) for (x, y, d), h in best.items()]

    def wins(n, i, j, s, t, x, y, w, h, u):
        first = lower(n, i, j, t)
        for (b, e, l, _), (c, z, r, m), (f, g, d, _) in product(upper(y), upper(h), upper(w)):
            other = l + r + d + (e ^ c ^ u) + (z ^ g)
            for o, q, v, used in first:
                length = other + v + (o ^ f ^ s) + (q ^ b)
                if length in (24, 40, 48, 56):
                    aim = 32 if length == 24 else 64
                    if length + 8*(used - m) >= aim:
                        return True
        return False

    total = 0
    with filename.open() as stream:
        for line in stream:
            row = tuple(map(int, line.split()))
            require(len(row) == 10 and wins(*row), row)
            total += 1
    require(total == 541752, total)
    print("squares with simultaneous detours", total)


def main():
    rows, details = data()
    for k in keys:
        faces, marks = block(k)
        u = len(set().union(*map(set, faces))) - 2*len(marks)
        name = k if isinstance(k, str) else "D" if len(k) == 5 else "E"
        require(u <= dict(O=0, T=2, P=4, U=8, B=8, D=16).get(name, 12), k)
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / "squares"
        header = Path(tmp) / "products.h"
        source = (FLEX / "triangles.cpp").read_text()
        header.write_text(source[:source.index("int main()")])
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        "-include", str(header), str(HERE / "test.cpp"), "-o", str(binary)], check=True)
        table = Path(tmp) / "rows"
        table.write_text("".join(" ".join(map(str, r)) + "\n" for r in rows))
        result = subprocess.run([str(binary), str(table), "pairs"], text=True, check=True,
                                stdout=subprocess.PIPE)
        pairs = [tuple(map(int, r.split())) for r in result.stdout.splitlines()]
        tasks = "".join(" ".join(map(str, r)) + "\n" for r in triples(pairs, details))
        output = Path(tmp) / "cases"
        with output.open("w") as out:
            subprocess.run([str(binary), str(table), "triples"], text=True, check=True,
                           input=tasks, stdout=out)
        detours(details, output)


if __name__ == "__main__":
    main()
