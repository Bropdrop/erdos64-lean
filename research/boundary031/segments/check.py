"""Long circuits after adjoining three-face paths and their double links."""
from itertools import combinations
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pieces import block, require, D, E, OLD

routes = runpy.run_path(str(OLD / "long/check.py"))["routes"]
cycles = runpy.run_path(str(OLD / "long/check.py"))["cycles"]


def profiles(kinds, flexible, bound):
    words = set()
    for k in kinds:
        marks = range(len(block(k)[1]))
        for i in marks:
            inc = cycles(k, i, block)
            require(8 in inc[i], (k, i))
            require(sum(bool(v & {8, 12, 16}) for j, v in enumerate(inc) if i != j) >= 4, (k, i))
            require(16 in inc[i] or sum(8 in v for j, v in enumerate(inc) if i != j) >= 3, (k, i))
        for i, j in combinations(marks, 2):
            paths = list(routes(k, i, j, block))
            require(len({(x+y+d) % 2 for x, y, d, t in paths}) == 1 + flexible, (k, i, j))
            if not flexible:
                for r in set(marks) - {i, j}:
                    require(any(d <= 12 and r not in t for x, y, d, t in paths), (k, i, j, r))
            require(len(set().union(*(t for x, y, d, t in paths if d <= bound))) >= 3, (k, i, j))
            for reverse in range(2):
                paths = [(y, x, d, t) for x, y, d, t in paths]
                for w in range(2):
                    low = min(d + (w ^ x) for x, y, d, t in paths)
                    require(any(2*low-3 <= d <= low+9 for x, y, d, t in paths), (k, i, j, w))
                    # The long chain can interfere with at most one exterior
                    # neighbor per flexible position. Use this only at D or E.
                    options = {4*(d+8*s) + 2*(x ^ w) + y
                               for x, y, d, t in paths
                               for s in range(max(1, len(t)) if bound == 15 else 1)
                               if d + 8*s <= 60}
                    words.add(tuple(sorted(options)))
    return words


def data():
    rows = []
    for kinds, flexible, bound in [("OTB", False, 12), ("PRSVWX", False, 12),
                                    ("UQ", True, 12), (E + D, True, 15)]:
        words = profiles(kinds, flexible, bound)
        print("ED" if flexible and bound == 15 else kinds, "profiles", len(words), flush=True)
        rows.append(str(len(words)))
        for row in sorted(words):
            rows.append(" ".join(map(str, [len(row), *row])))
    return "\n".join(rows) + "\n"


def main():
    with tempfile.TemporaryDirectory() as temp:
        binary = Path(temp) / "segments"
        old = (OLD / "segments/check.cpp").read_text()
        header = Path(temp) / "recurrence.h"
        header.write_text(old[:old.index("int main()")])
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        "-include", str(header), str(Path(__file__).with_suffix(".cpp")), "-o", str(binary)], check=True)
        subprocess.run([str(binary)], input=data(), text=True, check=True)


if __name__ == "__main__":
    main()
