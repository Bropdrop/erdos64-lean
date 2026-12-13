"""Local marked triangle and the uniform pairing-rate inequality."""
from collections import Counter, defaultdict
from pathlib import Path
import subprocess
import sys


def require(ok, item):
    if not ok:
        raise ValueError(item)


def check_triangle():
    # T has center (2,1), and mark 2 on the first rail is (6,7).
    def image(i, v):
        return ((i-1) % 3, 8-v) if v in (1, 2) else (i, v)

    adjacent = defaultdict(set)
    faces = set()
    for i in range(3):
        for start in (4, 10):
            cycle = [image(i, v) for v in [0, 1, 2, 3, *range(start, start+6)]]
            require(len(set(cycle)) == 10, cycle)
            faces.add(frozenset(cycle))
            for j, x in enumerate(cycle):
                y = cycle[j-1]
                adjacent[x].add(y)
                adjacent[y].add(x)
    marks = [((i, v), (i, v+1)) for i in range(3) for v in (4, 8, 10, 12, 14)]
    ends = {x for mark in marks for x in mark}
    require(len(adjacent) == 42 and len(ends) == 30, len(adjacent))
    require(all(y in adjacent[x] for x, y in marks), marks)
    for v, neighbors in adjacent.items():
        require(len(neighbors) == 3 - (v in ends), (v, neighbors))

    counts = Counter()

    def visit(root, v, path):
        for w in adjacent[v]:
            if w == root and len(path) >= 3 and path[1] < path[-1]:
                counts[len(path)] += 1
                if len(path) == 10:
                    require(frozenset(path) in faces, path)
            elif w > root and w not in path:
                visit(root, w, path + [w])

    for root in adjacent:
        visit(root, root, [root])
    require(len(faces) == counts[10] == 6 and min(counts) == 10, counts)
    require(all(k % 8 for k in counts), counts)
    print("marked triangle lengths", sorted(counts.items()), flush=True)


if __name__ == "__main__":
    check_triangle()
    checker = Path(__file__).resolve().parents[2] / "boundary030/selection/control.py"
    subprocess.run([sys.executable, "-B", str(checker)], check=True)
