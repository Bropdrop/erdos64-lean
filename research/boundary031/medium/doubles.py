"""Apply the segment test from packet 030 to all 191 types, focused on D and E."""
from itertools import combinations
from pathlib import Path
import subprocess
import sys
import tempfile

DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(DIR.parent))
from pieces import D, E, block, graph, require

DOUBLES = D + E


def matrices(k):
    faces, marks = block(k)
    g = graph(faces)
    flags = [0]*len(g)
    for i, (u, v) in enumerate(marks):
        require(len(g[u]) == len(g[v]) == 2 and v in g[u] and not flags[u] and not flags[v],
                (k, u, v))
        flags[u] = flags[v] = 1 << i
    distinguished = k in DOUBLES
    for i, j in combinations(range(len(marks)), 2):
        first, last = marks[i], marks[j]
        costs = [0]*4
        plain = [0]*4
        adjacent = [0]*4

        def visit(v, seen, d, extra):
            if v in last:
                y = last.index(v)
                plain[2*x+y] |= 1 << d
                n = extra.bit_count()-1
                adjacent[2*x+y] |= (257 if n >= 2 else 1) << d
                if distinguished:
                    # extra counts the last mark but not the first.
                    detours = ((1 << (8*(n+1)))-1)//255
                    for r in range(4):
                        costs[r] |= detours << (d + (x ^ (r >> 1)) + (y ^ (r & 1)))
                return
            for w in g[v]:
                if not (seen >> w & 1):
                    visit(w, seen | (1 << w), d+1, extra | flags[w])

        for x, v in enumerate(first):
            visit(v, (1 << first[0]) | (1 << first[1]), 0, 0)
        require(any(v & ((1 << 12)-1) for v in plain), ("no short path", k, i, j))
        if distinguished:
            require(all((v & int("aa"*64, 16)) and (v & int("55"*64, 16)) for v in costs),
                    ("missing parity", k, i, j))
        yield plain, adjacent, costs


def orientations(table, ends, middle):
    # Both orientations, from the outside toward the distinguished position.
    a,b,c,d = table
    for p,q,r,s in [(a,b,c,d), (a,c,b,d)]:
        x = (p | r << 1, q | s << 1)
        y = (r | p << 1, s | q << 1)
        ends.update((tuple(sorted(x)), tuple(sorted(y))))
        middle.add(x+y)


def main():
    require((len(D),len(E)) == (30,150), (D,E))
    full, ends, middle, ys, xs = set(), set(), set(), set(), set()
    outside = set()
    for k in list("OTBPURSVWXQ") + DOUBLES:
        for plain, adjacent, costs in matrices(k):
            if k in DOUBLES:
                full.add(tuple(v & ((1 << 128)-1) for v in costs))
            # At order five the last outside block keeps both endpoints fixed.
            # Choose a pair with a short path, maximizing the number of options.
            outside.add(max((v for v in plain if v & 4095), key=lambda v: (v.bit_count(), -(v & -v))))
            orientations(plain, ends, middle)
            orientations(adjacent, ys, xs)
    print("all profiles", *(len(rows) for rows in (full, ends, middle, ys, xs)), flush=True)
    data = [f"{len(full)} {len(ends)} {len(middle)}"]
    for row in sorted(full):
        data.append(" ".join(str(v) for x in row for v in (x & ((1 << 64)-1), x >> 64)))
    for group in [(ends, middle), (ys, xs)]:
        if group[0] is ys:
            data.append(f"{len(ys)} {len(xs)}")
        for row in sorted(group[0]) + sorted(group[1]):
            require(all(0 < v < 1 << 63 for v in row), row)
            data.append(" ".join(map(str, row)))
    data.append(str(len(outside)))
    data.extend(map(str, sorted(outside)))
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / "segments"
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        str(DIR / "segments.cpp"), "-o", str(binary)], check=True)
        subprocess.run([str(binary)], input="\n".join(data)+"\n", text=True, check=True)


if __name__ == "__main__":
    main()
