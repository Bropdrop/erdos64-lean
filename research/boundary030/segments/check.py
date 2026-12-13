"""Generate the profiles for the large-order calculation and verify the local bounds."""
from itertools import combinations
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(DIR.parent / "higher"))
from blocksD import block, require, D

helpers = runpy.run_path(str(DIR.parent / "long/check.py"))
routes = helpers["routes"]
cycles = helpers["cycles"]


def profiles(kinds):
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
            require(len({(x+y+d) % 2 for x, y, d, t in paths}) == 1 + (k in ("U", "Q") or k in D), (k, i, j))
            if k not in ("U", "Q") and k not in D:
                for r in set(marks) - {i, j}:
                    require(any(d <= 12 and r not in t for x, y, d, t in paths), (k, i, j, r))
            require(len(set().union(*(t for x, y, d, t in paths if d <= (15 if k in D else 12)))) >= 3, (k, i, j))
            for reverse in range(2):
                paths = [(y, x, d, t) for x, y, d, t in paths]
                for w in range(2):
                    low = min(d + (w ^ x) for x, y, d, t in paths)
                    require(any(2*low-3 <= d <= low+9 for x, y, d, t in paths), (k, i, j, w))
                    words.add(tuple(sorted({4*d + 2*(x ^ w) + y for x, y, d, t in paths})))
    return words


def main():
    data = []
    for group in ("OTB", "RSVWX", "UQ", D):
        words = profiles(group)
        print("D" if group is D else group, "profiles", len(words), flush=True)
        data.append(str(len(words)))
        for row in sorted(words):
            data.append(" ".join(map(str, [len(row), *row])))
    with tempfile.TemporaryDirectory() as temp:
        binary = Path(temp) / "segments"
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        str(DIR / "check.cpp"), "-o", str(binary)], check=True)
        subprocess.run([str(binary)], input="\n".join(data)+"\n", text=True, check=True)


if __name__ == "__main__":
    main()
