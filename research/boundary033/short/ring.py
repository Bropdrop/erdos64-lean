"""Extra wide meeting induced by a long arc of an H ring."""
from itertools import combinations
from pathlib import Path
import subprocess
import tempfile

from verify import HERE, circuit, protected, require


def main():
    for k in (3, 4):
        for m in range(k + 6, 14 if k == 3 else 13):
            rows = []
            for cuts in combinations(range(7, m), k - 1):
                w = tuple(1 if i in (0, *cuts) else 3 for i in range(m))
                states, misses = circuit(w, protected=True, wide=True)
                require(not misses, (w, misses))
                rows.append(states)
            print("units", k, "order", m, "rows", len(rows), "states", sum(rows), flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / "ring"
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        HERE / "ring.cpp", "-o", binary], check=True)
        subprocess.run([binary], check=True)
    protected(3)


if __name__ == "__main__":
    main()
