"""Check every short-return rejection, then enumerate all compatible choices."""

import argparse
from collections import Counter
import gzip
from itertools import combinations
from pathlib import Path
from runpy import run_path
import subprocess
import tempfile
import sys

HERE = Path(__file__).resolve().parent
CONTROL = HERE.parents[1] / "boundary020/four/seventeen.py"
ALTERNATE = "--adjacent" in sys.argv
if ALTERNATE:
    CONTROL = HERE / "adjacent.py"
ADJ = run_path(str(CONTROL))["build"]()
PORTS = {v for v, ns in enumerate(ADJ) if len(ns) == 2}
CENTERS = (28, 33, 43, 48, 53, 58, 63, 68, 73)


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def generate():
    edges = "".join(f"{u} {v}\n" for u, ns in enumerate(ADJ) for v in sorted(ns) if u < v)
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "make"
        subprocess.run(["g++", "-std=c++17", "-O3", str(HERE / "generate.cpp"),
                        "-o", str(exe)], check=True)
        return subprocess.check_output([str(exe)], input=edges.encode())


def path(data):
    size = data[0]
    vertices = data[1:size+1]
    require(size > 0 and len(vertices) == len(set(vertices)) == size, vertices)
    require(all(v in range(len(ADJ)) for v in vertices), vertices)
    require(all(v in ADJ[u] for u, v in zip(vertices, vertices[1:])), vertices)
    return vertices, data[size+1:]


def check_witnesses(payload):
    require(len(ADJ) == 92 and set(CENTERS) <= PORTS, "control")
    possible = set()
    for p in CENTERS:
        for q in range(len(ADJ)):
            if p == q:
                continue
            bound = 23 if q in CENTERS else 13 if q in PORTS else 12
            for d in range(1, bound+1):
                if d > 1 or q not in ADJ[p]:
                    possible.add((p, q, d))
    pairs = []
    for row in payload.decode().splitlines():
        kind, *fields = row.split()
        data = list(map(int, fields))
        if kind == "S":
            p, q, d = data[:3]
            witness, rest = path(data[3:])
            require(not rest and (witness[0], witness[-1]) == (p, q), row)
            require(d + len(witness) - 1 in (4, 8, 16, 32, 64, 128), row)
            possible.remove((p, q, d))
        else:
            require(kind == "P", row)
            pairs.append(data)
    routes = sorted(possible)
    require(len(routes) == (108 if ALTERNATE else 111), "remaining routes")
    require(all(q not in CENTERS and d <= 12 for p, q, d in routes), "separation")
    compatible = [set() for _ in routes]
    for j, i in combinations(range(len(routes)), 2):
        if routes[i][0] != routes[j][0]:
            compatible[j].add(i)

    for data in pairs:
        i, j = data[:2]
        require(0 <= j < i < len(routes), data)
        p, q, d = routes[i]
        s, t, e = routes[j]
        a, rem = path(data[2:])
        b, rem = path(rem)
        require(not rem and not set(a).intersection(b), data)
        endpoints = a[0], a[-1], b[0], b[-1]
        require(endpoints in ((p, s, q, t), (p, t, q, s)), data)
        require(d + e + len(a) + len(b) - 2 in (4, 8, 16, 32, 64, 128), data)
        compatible[j].remove(i)
    print("single and pair witnesses", len(payload.splitlines()) - len(pairs), len(pairs))
    print("remaining routes and compatible pairs", len(routes), sum(map(len, compatible)))
    return routes, compatible


def bonus(radius):
    if radius < 1:
        return 0
    # Radius three can still have layers of sizes 1, 2, 2.
    extra = (radius + 1)//4 if radius >= 4 else 0
    size = 2*radius - 1 + extra
    return max(0, size - 3)


def enumerate_choices(routes, compatible, cubic):
    full = bonus(11)
    penalty = [full - bonus(min(11, d - 2 - int(q in PORTS))) for p, q, d in routes]
    counts = Counter()

    def worst(indices, used, loss):
        counts[used] += 1
        best = loss
        for j in indices:
            # compatible[j] contains only indices above j.
            best = max(best, worst(indices & compatible[j], used+1, loss+penalty[j]))
        return best

    initial = {i for i, (p, q, d) in enumerate(routes) if not cubic or q in PORTS}
    bound = len(CENTERS)*full - worst(initial, 0, 0)
    print("cubic on the control" if cubic else "general", "choices by size",
          sorted(counts.items()), "additional vertices", bound)
    require(bound == (154 if cubic else 126), "ball bound")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regenerate", action="store_true")
    parser.add_argument("--adjacent", action="store_true")
    args = parser.parse_args()
    payload = gzip.decompress((HERE / ("adjacent.txt.gz" if ALTERNATE else "paths.txt.gz")).read_bytes())
    if args.regenerate:
        require(payload == generate(), "generator does not reproduce the certificate")
    records, edges = check_witnesses(payload)
    for restricted in (False, True):
        enumerate_choices(records, edges, restricted)
