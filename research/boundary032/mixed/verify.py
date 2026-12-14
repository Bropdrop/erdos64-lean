"""Local short balanced circuits after arbitrary deletions of faces."""
from functools import lru_cache
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
OLD = HERE.parents[1] / "boundary029"


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def triangle():
    """Run the three-face core census for both parities with one specified wide join."""
    source = (OLD / "small/check.py").read_text()
    parity = "if (sum(t[:m]) + sum(row[0] for row in data) + m) % 2:"
    require(source.count(parity) == 1, parity)
    scope = {"__name__": "all_triangles"}
    exec(source.replace(parity, "if False:"), scope)
    tried = kept = 0
    for kind, widths, points, gaps in scope["candidates"](3, 0):
        if kind[0] != "L":
            continue
        tried += 1
        if scope["issue"](scope["graph"](widths, points, gaps), 3):
            continue
        require(kind in ("LUX", "LYU"), kind)
        require(gaps == ((3, 3), (3, 3), (4, 4)), gaps)
        kept += 1
    print("triangle patterns", tried, "surviving", kept, flush=True)
    require(kept == 8, kept)


def lifts(order):
    old = OLD / "lifts"
    source = (old / "check.cpp").read_text()
    hook = "    auto test = [&]() {"
    reject = "if (!ok) return false;"
    require(source.count(hook) == 1 and source.count(reject) == 1, "source layout")
    source = source.replace(hook, '#include "more.inc"\n' + hook)
    source = source.replace(reject, "if (!ok && !longer(i)) return false;")
    with tempfile.TemporaryDirectory() as tmp:
        cpp, binary = Path(tmp) / "lifts.cpp", Path(tmp) / "lifts"
        cpp.write_text(source)
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        "-I", HERE, cpp, "-o", binary], check=True)
        wanted = (old / "counts.txt").read_text()
        for m in order:
            section = "order " + wanted.split("order ")[m - 4]
            require(section.startswith("order " + str(m) + " "), section)
            run = subprocess.run([binary, str(m)], stdout=subprocess.PIPE, text=True, check=True)
            require(run.stdout == section, run.stdout)
            print(section.splitlines()[0], "same tilings", flush=True)


def extra_sites(six, b, first):
    """Check three or more sites on the required wide partner."""
    base = six["core"](b)
    g = six["graph"](base)
    sites = [row for row in six["sites"](g) if not set(row).intersection(range(first, first + 4))]

    @lru_cache(None)
    def possible(u, v, d):
        def search(t, n, seen):
            if t == v:
                return n > 10 and n not in (16, 32)
            if n >= 32:
                return True
            return all(search(w, n + 1, seen | (1 << w)) for w in g[t] if not (seen >> w) & 1)
        return search(u, d, 1 << u)

    def visit(t, left, used, gaps, new):
        if len(gaps) >= 2 and possible(t, first, left):
            paths = gaps + [[t, *range(new, new + left - 1), first]]
            require(not six["valid"](base + paths), (b, first, paths))
        for row in sites:
            vertices = sum(1 << i for i in row)
            if used & vertices:
                continue
            for u, v in ((row[0], row[-1]), (row[-1], row[0])):
                # The remaining budget includes the new site and a closing gap.
                for d in range(1, left - len(row) + 1):
                    if possible(t, u, d):
                        path = [t, *range(new, new + d - 1), u]
                        visit(v, left - d - len(row) + 1, used | vertices,
                              gaps + [path], new + d - 1)
    visit(first + 3, 7, 0, [], 44)


def six_faces():
    six = runpy.run_path(str(OLD / "six/check.py"))
    # Replay the checks for one or two sites, including simultaneous placements.
    six["main"]()
    for b in (34, 39, 43, 46, 51, 54, 58, 63):
        for start in (16, 40, 20, 24):
            extra_sites(six, b, start)
    print("extra site tests", 32, "passed", flush=True)


if __name__ == "__main__":
    require(not sys.argv[1:] or sys.argv[1:] in ([str(m)] for m in range(5, 9)), sys.argv)
    order = [int(sys.argv[1])] if sys.argv[1:] else range(5, 9)
    triangle()
    lifts(order)
    if 6 in order:
        six_faces()
