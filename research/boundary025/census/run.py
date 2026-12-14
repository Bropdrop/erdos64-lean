"""Rebuild four-miss cores, check neighboring faces and test actual extensions."""
from collections import Counter
from pathlib import Path
import os
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "adjacent"))
from check import prune, require


def replay(binary):
    result = subprocess.run([binary], check=True, capture_output=True, text=True)
    counts = list(map(int, result.stderr.split()))
    require(counts == [1, 3, 7, 18, 25, 70, 165, 233, 467, 596, 963, 788, 831,
                       418, 624, 401, 328, 150, 244, 237, 214], counts)
    print("prefix counts", counts, flush=True)
    stored = HERE / "cores.txt"
    require(result.stdout == stored.read_text(), "four-miss census changed")
    lines = result.stdout.splitlines()
    cores, candidates = prune(stored)
    require(len(cores) == len(lines) == 214 and len(candidates) == 66, "census")
    tests = []
    for i, (core, line) in enumerate(zip(cores, lines)):
        v = 0
        if i in candidates:
            v = 13 if i in {113, 177, 178} else 11
            require(len(core.graph[v]) == 2, (i, v))
            require(any(v in face for face, _ in core.neighbors), (i, v, "off face"))
        tests.append(f"{v} {line}\n")
    answer = subprocess.check_output([binary, "--extend"], text=True, input="".join(tests))
    require(answer == (HERE / "extensions.txt").read_text(), "extension census changed")
    rows = answer.splitlines()
    require(len(rows) == len(lines), "extension row count")
    found = Counter()
    for i, row in enumerate(rows):
        extra, *choices = row.split()
        require(choices == (["00"] if i in candidates else []), (i, choices))
        require(len(extra) == 40 and set(extra) <= {"0", "1"}, i)
        found.update((1, 3, 4, 5)[j % 4] for j, b in enumerate(extra) if b == "1")
    print("possible extra contact positions by shared length", sorted(found.items()))
    print("two missing turns at a single center in all 66 radius-two candidates")
    print("every face has a face with at least five misses within distance two")


def main():
    with TemporaryDirectory() as tmp:
        binary = str(Path(tmp) / "census")
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-Wall",
                        "-Wextra", "-pedantic", str(HERE / "check.cpp"), "-o", binary],
                       check=True)
        replay(binary)


if __name__ == "__main__":
    main()
