"""Multiple links incident to a P, then to a surviving double E. See README.md."""

from collections import Counter
from functools import lru_cache
import importlib.util
from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from pieces import E, block, graph, join, require

# Use the path insertion test from packet 029. The module name "check"
# is already used by the marked-piece library.
spec = importlib.util.spec_from_file_location(
    "small", HERE.parents[1] / "boundary029/small/check.py"
)
small = importlib.util.module_from_spec(spec)
spec.loader.exec_module(small)


BASIC = "OTBUPRSVWXQ"
START = len(BASIC)


def scan():
    kinds = list(BASIC) + E
    pairs = [(4, j) for j in range(START)]
    pairs.extend((START + i, j) for i in range(len(E)) for j in range(5))
    data = [str(len(kinds))]
    for k in kinds:
        f, m = block(k)
        g = graph(f)
        data.append(f"{k if isinstance(k, str) else 'E'} {len(g)} {len(m)}")
        for row in g:
            data.append(" ".join(map(str, [len(row), *sorted(row)])))
        data.extend(f"{x} {y}" for x, y in m)
    data.append(str(len(pairs)))
    data.extend(f"{i} {j}" for i, j in pairs)
    data.append(str(START))
    with tempfile.TemporaryDirectory() as tmp:
        binary = str(Path(tmp) / "scan")
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        str(HERE / "scan.cpp"), "-o", binary], check=True)
        result = subprocess.run([binary], input="\n".join(data), text=True,
                                stdout=subprocess.PIPE, check=True)
    lines = iter(result.stdout.splitlines())
    for i, j in pairs:
        tag, *raw = next(lines).split()
        a, b, singles, n, *counts = map(int, raw)
        require(tag == "SCAN" and (i, j) == (a, b), (i, j, a, b))
        rows = []
        for _ in range(n):
            tag, *raw = next(lines).split()
            a, b, x, y, s, u, v, t = map(int, raw)
            require(tag == "CASE" and (i, j) == (a, b), (i, j, a, b))
            rows.append(((x, y, s), (u, v, t)))
        yield i, kinds[j], singles, counts, rows
    cross = next(lines)
    require(cross == "EE 112858 13384 89565728 24969", cross)
    print(cross)
    require(next(lines, None) is None, "trailing scanner rows")


def symmetries(k):
    """Permutations of marked edges and the common orientation change."""
    if k == "P":
        yield list(range(9)), 0
        yield [1, 0, 2, 8, 7, 6, 5, 4, 3], 1
    elif k == "O":
        for h, r in product(range(5), range(2)):
            yield [(h + (-1)**r * i) % 5 for i in range(5)], r
    else:
        require(k == "T", k)
        for swap, r in product(range(2), repeat=2):
            image = [1 + 3 * (a ^ swap) + (2 - b if r else b)
                     for a in (0, 1) for b in range(3)]
            yield [0] + image, r


def canonical(k, links):
    orbit = []
    for (p, x), (q, y) in product(symmetries("P"), symmetries(k)):
        image = tuple(sorted((p[i], q[j], s ^ x ^ y) for i, j, s in links))
        orbit.append(image)
        if k == "P":
            orbit.append(tuple(sorted((j, i, s) for i, j, s in image)))
    return min(orbit)


def cores(k, rows):
    """Canonical doubles between P and k."""
    seen = set()
    for links in rows:
        if any(i < 2 and j < {"O": 0, "T": 1, "P": 2}[k] for i, j, s in links):
            continue
        pair = canonical(k, links)
        if pair not in seen:
            seen.add(pair)
            yield k, *pair[0], *pair[1]


def cycle_counts(faces):
    g = graph(faces)
    counts = Counter()

    def visit(v, n, seen):
        for w in g[v]:
            if w == root and n >= 3:
                counts[n] += 1
            elif w > root and not (seen >> w) & 1:
                visit(w, n + 1, seen | (1 << w))

    for root in range(len(g)):
        visit(root, 1, 1 << root)
    require(min(counts) == 10 and counts[10] == 2 * len(faces), counts)
    require(not counts[16] and not counts[32], counts)
    return counts


def blocked(faces, marks):
    """Choose a mark where no external ten-cycle is possible."""
    g = graph(faces)
    owners = [{i for i, f in enumerate(faces) if x in f} for x, y in marks]

    @lru_cache(None)
    def paths(a):
        # All simple path lengths up to 31 from a to each core vertex.
        lengths = [set() for _ in g]

        def visit(v, n, seen):
            lengths[v].add(n)
            if n < 31:
                for w in g[v]:
                    if not (seen >> w) & 1:
                        visit(w, n + 1, seen | (1 << w))

        visit(a, 0, 1 << a)
        return lengths

    @lru_cache(None)
    def gaps(a, b):
        return [d for d in range(1, 8)
                if all(d + t > 10 and d + t not in (16, 32) for t in paths(a)[b])]

    tests = 0
    for k, (x, y) in enumerate(marks):
        if 23 not in paths(y)[x]:
            continue

        def extend(v, used, left, arcs):
            nonlocal tests
            if arcs and left in gaps(v, x):
                tests += 1
                if small.check_new(g, arcs + [(v, x, left)]):
                    return True
            if left >= 3:
                for j, edge in enumerate(marks):
                    if owners[j] & used:
                        continue
                    for a, b in (edge, edge[::-1]):
                        for w in gaps(v, a):
                            if w <= left - 2 and extend(
                                b, used | owners[j], left - w - 1, arcs + [(v, a, w)]
                            ):
                                return True
            return False

        if not extend(y, owners[k], 9, []):
            return k, tests
    raise ValueError(("no obstruction", faces, marks))


def main():
    short_blocks = {}
    accepted = []
    report = {}
    second = {k: Counter() for k in "OTBUP"}
    returns = Counter()
    exceptions = Counter()
    insertions = 0
    for i, k, singles, counts, rows in scan():
        if i == 4:
            if k in "RSVWXQ":
                require(singles == 0 and not rows, k)
                short_blocks[k] = tuple(counts)
                continue
            if k == "B":
                require(singles == 0, k)
            if k in "BU":
                require(not rows, k)
            initial = len(accepted)
            rejected = 0
            for row in cores(k, rows):
                f, m = block(row)
                c = cycle_counts(f)
                if c[24]:
                    mark, tests = blocked(f, m)
                    insertions += tests
                    rejected += 1
                else:
                    require(all(n % 8 for n in c) and any(n % 2 for n in c), row)
                    accepted.append(row)
            report[k] = (*counts, len(rows), rejected, len(accepted) - initial)
            continue
        returns[k] += singles
        require(len(counts) <= 4, counts)
        second[k].update(dict(enumerate(counts)))
        for links in rows:
            exceptions[i - START, k] += 1
            f, m = join(block(E[i - START]), block(k), [(a, b, (-1)**s) for a, b, s in links])
            require(blocked(f, m) == (0, 0), (i, k, links))

    require(short_blocks == {
        "R": (7020, 3180, 1200, 0), "S": (6756, 3350, 1252, 0, 4, 0),
        "V": (6700, 3644, 1018, 0, 2, 0), "W": (6644, 3486, 468, 0),
        "X": (6682, 3544, 654, 0), "Q": (400, 0, 2, 0),
    }, short_blocks)
    require(report == {
        "O": (80, 80, 80, 4, 0), "T": (460, 460, 460, 12, 47),
        "P": (1306, 922, 922, 9, 103), "B": (1544, 808, 0, 0, 0),
        "U": (176, 0, 0, 0, 0),
    }, report)
    require(accepted == E and insertions == 27, (len(accepted), insertions))
    totals = {k: tuple(t[j] for j in range(4)) for k, t in second.items()}
    require(returns == {"O": 10030, "T": 14006, "B": 0, "U": 717, "P": 18000}, returns)
    require(totals == {"O": (4550, 30, 0, 0), "T": (51064, 8, 168, 0),
                       "B": (161456, 0, 4244, 0), "U": (55390, 0, 242, 0),
                       "P": (215570, 0, 5796, 0)}, totals)
    require(exceptions == {(0, "T"): 4, (1, "O"): 10, (6, "O"): 10,
                           (18, "T"): 4, (36, "O"): 10}, exceptions)
    print("P with short blocks", short_blocks)
    print("P pairs", report, "complete gap tests", insertions)
    print("E single-link candidates", dict(returns))
    print("E cases", len(accepted), "pairs", totals, "blocked", dict(exceptions))


if __name__ == "__main__":
    main()
