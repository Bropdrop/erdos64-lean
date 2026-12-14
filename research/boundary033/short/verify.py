"""Triangles and squares in the simple quotient on clean paths."""
from collections import defaultdict
from itertools import product
from pathlib import Path
from types import FunctionType
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from research.boundary029.small.check import getcores, graph, issue, layouts, require
from research.boundary030.chains.check import circuit, pairs, prune


def triangles():
    # Three lengths up to the dihedral action on three places.
    for m in range(9, 14):
        counts = []
        for a in range(1, m // 3 + 1):
            for b in range(a, (m - a) // 2 + 1):
                w = tuple(1 if i in (0, a, a + b) else 3 for i in range(m))
                states, misses = circuit(w)
                require(not misses, (w, misses))
                counts.append(states)
        print("three arms", m, len(counts), sum(counts), flush=True)


def protected(units=4):
    # A prescribed number of unit joins in boundary032/parallel/check.py.
    states = defaultdict(set)
    for first, b in product((1, 3), repeat=2):
        for d, e in pairs(first, b):
            for u in ([d, e] if d >= 3 else [d]):
                states[first, b, int(first == 1)].add((1 << u, 0))
    targets = sum(1 << i for i in (16, 32, 64, 128, 256, 512))
    for m in range(2, 60):
        nxt = defaultdict(set)
        for (w, a, k), row in states.items():
            k += int(a == 1)
            if k > units:
                continue
            for b in (1, 3):
                for d, e in pairs(a, b):
                    for x, y in row:
                        for i, j in ((x, y), (y, x)):
                            nxt[w, b, k].add(((i | j << a) << d, (j | i << a) << e))
        states = {key: list(prune(row)) for key, row in nxt.items()}
        if m >= 14:
            for w in (1, 3):
                for x, y in states[w, w, units]:
                    for z in (x | y << w, y | x << w):
                        require(z.bit_length() % 2 == 0 or z & targets, (m, w, z))
    label = {3: "three", 4: "four"}[units]
    print(f"protected {label}-arm lengths 14 through 59 passed", flush=True)


def records():
    # All compatible order-five and order-six rows of the local tiling test.
    data = defaultdict(set)
    source = HERE.parents[1] / "boundary029/lifts/counts.txt"
    for line in source.read_text().splitlines():
        if not line.startswith("tilings"):
            continue
        _, d, widths, _, shortcut, odd, _, _ = line.split()
        m, w = len(d), int(widths)
        k = m - w.bit_count()
        if k in (3, 4):
            require(shortcut == "0" or k == 4 and shortcut == "2", line)
            data[m, k, d, w, int(shortcut)].add(int(odd))
    require(len(data) == 6, data)
    return data


def cores(m, k, word, w, diagonal):
    # Perimeter joins have their usual indices. The extra join, if
    # present, follows them and may have any opposite pair as owners.
    short = tuple(map(int, word))
    joins = [(i, (i + 1) % m) for i in range(m)] + ([diagonal] if diagonal else [])
    indices = [[j for j, edge in enumerate(joins) if i in edge] for i in range(m)]
    # Use the original geometric expansion with this specific diagonal.
    env = dict(getcores.__globals__, shapes=lambda order, extra: joins)
    expand = FunctionType(getcores.__code__, env)
    for symbols in product("UXY", repeat=k + bool(diagonal)):
        unused = iter(symbols)
        letters = "".join("L" if (w >> i) & 1 else next(unused) for i in range(len(joins)))
        widths = [3 if c == "L" else 1 for c in letters]
        options = []
        for i, ids in enumerate(indices):
            extra = tuple(int(letters[j] == ("X" if i == joins[j][0] else "Y")) for j in ids)
            ways = layouts(tuple(widths[j] for j in ids), extra)
            total = 10 - widths[i] - widths[(i - 1) % m]
            options.append([g for g in ways if min(g[0], total - g[0]) == short[i]])
        if not all(options):
            continue
        for t in product(range(2), repeat=len(joins)):
            points = [[2*j + (0 if i == joins[j][0] else t[j]) for j in ids]
                      for i, ids in enumerate(indices)]
            for gaps in product(*options):
                if (sum(t[:m]) + sum(r[0] for r in gaps) + m) % 2:
                    continue
                if issue(graph(widths, points, gaps), m):
                    continue
                for g, requests in expand(letters, widths, points, gaps):
                    yield letters, joins, g, requests


def outside(arm, letters, joins, requests, masks):
    """Recover single-edge sites and compulsory extensions from a tiling."""
    counts = [0] * len(arm)
    for (a, b), symbol in zip(joins, letters):
        counts[a] += symbol in "LX"
        counts[b] += symbol in "LY"
    free, add = defaultdict(list), defaultdict(list)
    fixed = iter(i for i, x in enumerate(letters) if x != "U")
    for owners, path, length, status in requests:
        group = arm[next(iter(owners))]
        if len(owners) == 2:
            h = next(fixed)
            require(set(joins[h]) == owners, owners)
            if length == 3:
                wide = joins[h][int(letters[h] == "Y")]
                group = arm[wide]
        elif length == 3 and status == "must":
            counts[next(iter(owners))] += 1
        if length == 1:
            free[group].append(path)
        elif status == "must":
            add[group].append(path)
    if sum(1 << i for i, n in enumerate(counts) if n == 1) in masks:
        yield free, add


def attach(g, path):
    rail = [path[0], *range(len(g), len(g) + 6), path[-1]]
    g.extend(set() for _ in range(6))
    for v, u in zip(rail, rail[1:]):
        g[v].add(u)
        g[u].add(v)
    return rail


def augmented(m, k, arm, diagonal, g, add, free):
    sizes = [arm.count(a) + len(add[a]) for a in range(k)]
    if max(sizes) >= 3:
        tasks = [None]
    else:
        tasks = [(a, j, s) for a in range(k) for j in range(len(add[a])) for s in (1, 3)]
    for task in tasks:
        slots = []
        h = [row.copy() for row in g]
        for a in range(k):
            for path in free[a]:
                slots.append((a, 0, *path))
            for j, run in enumerate(add[a]):
                rail = attach(h, run)
                if task and task[:2] == (a, j):
                    s = task[2]
                    slots.append((a, 1, *rail[s + 1:s + 3]))
                    slots.append((a, 1, *(rail[5:7] if s == 1 else rail[1:3])))
                    rail = attach(h, rail[s:s + 4])
                for s in range(1, 6):
                    slots.append((a, 1, *rail[s:s + 2]))
        available = 0 if k == 3 else 3
        if diagonal:
            available ^= 1 << (arm[diagonal[0]] % 2)
        edges = [(x, y) for x in range(len(h)) for y in sorted(h[x]) if y > x]
        yield (len(h), len(edges), len(slots), available, *(x for row in edges + slots for x in row))


def small():
    for (m, k, word, w, shortcut), masks in records().items():
        arm = [sum((w >> h) & 1 == 0 for h in range(i)) % k for i in range(m)]
        diagonals = [None] if not shortcut else [
            (i, j) for i in range(m) for j in range(i + 1, m) if (arm[i] - arm[j]) % 4 == 2]
        count = total = 0
        for diagonal in diagonals:
            for letters, joins, g, requests in cores(m, k, word, w, diagonal):
                for free, add in outside(arm, letters, joins, requests, masks):
                    count += 1
                    for row in augmented(m, k, arm, diagonal, g, add, free):
                        yield row
                        total += 1
        print("word", word, "arms", k, "tilings", count, "extension tests", total, flush=True)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        def build(name):
            binary = Path(tmp) / name
            subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                            HERE / (name + ".cpp"), "-o", binary], check=True)
            return binary

        rows = list(small())
        data = [str(len(rows))] + [" ".join(map(str, row)) for row in rows]
        subprocess.run([build("extend")], input="\n".join(data) + "\n", text=True, check=True)
        subprocess.run([build("diagonal")], check=True)
    triangles()
    protected()


if __name__ == "__main__":
    main()
