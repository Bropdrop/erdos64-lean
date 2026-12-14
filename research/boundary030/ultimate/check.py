"""Generate all marked paths for a segment containing the new double block."""
from itertools import combinations
from pathlib import Path
import subprocess
import sys
import tempfile

DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(DIR.parent / "higher"))
from blocksD import D, block, graph, require


def matrices(k):
    faces, marks = block(k)
    g = graph(faces)
    flags = [0]*len(g)
    for i, (u, v) in enumerate(marks):
        require(len(g[u]) == len(g[v]) == 2 and v in g[u] and not flags[u] and not flags[v],
                (k, u, v))
        flags[u] = flags[v] = 1 << i
    for i, j in combinations(range(len(marks)), 2):
        first, last = marks[i], marks[j]
        costs = [0]*4
        plain = [0]*4

        def visit(v, seen, d, extra):
            if v in last:
                y = last.index(v)
                plain[2*x+y] |= 1 << d
                if k in D:
                    # extra counts the last mark but not the first.
                    n = extra.bit_count()-1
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
        if k in D:
            require(all((v & int("aa"*64, 16)) and (v & int("55"*64, 16)) for v in costs),
                    ("missing parity", k, i, j))
        yield plain, costs


def prune(rows):
    # Retain a subset for both endpoint choices, up to a twist at the join.
    out = []
    for a, b in sorted(rows, key=lambda p: (sum(v.bit_count() for v in p), p)):
        if not any((a & s == s and b & t == t) or (a & t == t and b & s == s)
                   for s, t in out):
            out.append((a, b))
    return out


def main():
    require(len(D) == 30, D)
    full, ends, middle = set(), set(), set()
    for k in list("OTBURSVWXQ") + D:
        for (a,b,c,d), costs in matrices(k):
            if k in D:
                full.add(tuple(v & ((1 << 128)-1) for v in costs))
            # Both orientations, headed from an outer join toward D.
            for p,q,r,s in [(a,b,c,d), (a,c,b,d)]:
                x = (p | r << 1, q | s << 1)
                y = (r | p << 1, s | q << 1)
                ends.update((tuple(sorted(x)), tuple(sorted(y))))
                middle.add(x+y)
    reduced = prune(ends)
    print("D profiles", len(full), "middle", len(middle),
          "boundary", len(ends), "retained", len(reduced), flush=True)
    data = [f"{len(full)} {len(reduced)} {len(middle)}"]
    for row in sorted(full):
        data.append(" ".join(str(v) for x in row for v in (x & ((1 << 64)-1), x >> 64)))
    for row in reduced + sorted(middle):
        require(all(0 < v < 1 << 64 for v in row), row)
        data.append(" ".join(map(str, row)))
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / "segments"
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        str(DIR / "check.cpp"), "-o", str(binary)], check=True)
        subprocess.run([str(binary)], input="\n".join(data)+"\n", text=True, check=True)


if __name__ == "__main__":
    main()
