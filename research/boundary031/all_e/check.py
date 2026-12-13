"""Generate all path and return masks for circuits made entirely of E blocks."""
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from pieces import block, E, graph, require, OLD


def rows(k):
    faces, marks = block(k)
    g = graph(faces)
    require(len(set().union(*map(set, faces))) - 2 * len(marks) <= 12, k)
    ends = {v: (j, t) for j, p in enumerate(marks) for t, v in enumerate(p)}
    returns, paths = [], []
    for i, (p, q) in enumerate(marks):
        r = 0
        table = [[0] * 4 for _ in marks]

        def walk(v, length, seen):
            nonlocal r
            if length and v in ends:
                j, b = ends[v]
                if i == j:
                    if length > 1:
                        r |= 1 << length
                    return
                if not seen >> marks[j][1-b] & 1:
                    table[j][2*a+b] |= 1 << length
            for w in g[v]:
                if not seen >> w & 1:
                    walk(w, length+1, seen | (1 << w))

        for a, v in enumerate((p, q)):
            walk(v, 0, 1 << v)
        require(r >> 9 & 1, (k, i))
        returns.append(r)
        paths.append(table)

    for i, row in enumerate(paths):
        for j, x in enumerate(row):
            if i != j:
                require((x[0] | x[1] | x[2] | x[3]) & 4094, (k, i, j))
                yield returns[i], returns[j], *x
                yield returns[i], returns[j], x[1], x[0], x[3], x[2]


def main():
    profiles = sorted({row for k in E for row in rows(k)})
    print("all E profiles", len(profiles), flush=True)
    data = "".join(" ".join(map(str, r)) + "\n" for r in profiles)
    with tempfile.TemporaryDirectory() as temp:
        binary = Path(temp) / "test"
        header = Path(temp) / "products.h"
        old = (OLD / "regroup/products.cpp").read_text()
        header.write_text(old[:old.index("void flexible()")])
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        "-include", str(header), str(HERE / "test.cpp"), "-o", str(binary)], check=True)
        subprocess.run([str(binary)], input=data, text=True, check=True)


if __name__ == "__main__":
    main()
