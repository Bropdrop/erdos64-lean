#!/usr/bin/env python3
"""Generate short dyadic path certificates, in a fixed vertex order."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent


def model(name):
    graph = {}

    def add(x, y):
        graph.setdefault(x, set()).add(y)
        graph.setdefault(y, set()).add(x)

    def bead(prefix, start=None):
        def vertex(a):
            return start if start and a == "v" else prefix + a

        for a, b in "va ab bw cv wd ac cu ud db".split():
            add(vertex(a), vertex(b))

    if name == "H15":
        bead("A")
        bead("B")
        add("Av", "Bv")
        add("Aw", "Z")
        add("Z", "Bw")
    elif name == "F3":
        for i in "012":
            bead(i + "0", "X" if i == "0" else None)
            bead(i + "1")
            if i != "0":
                add("X", i + "0v")
            add(i + "0w", i + "1v")
            add(i + "1w", "Y")
    else:
        raise ValueError("bad name")
    return graph


def paths(graph):
    for x in sorted(graph):
        best = {}

        def visit(p):
            end = p[-1]
            if x < end and len(p) in (3, 5, 9, 17):
                # Prefer a length >= 4, then shortest length and dictionary order.
                if end not in best or len(p) in (5, 9, 17) and (
                    len(best[end]) == 3 or len(best[end]) > len(p)
                ):
                    best[end] = p
            if len(p) < 17:
                for z in sorted(graph[end] - set(p)):
                    visit(p + [z])

        visit([x])
        for y in sorted(graph):
            if x < y:
                yield best[y]


if __name__ == "__main__":
    with (ROOT / "paths.txt").open("w", encoding="ascii", newline="\n") as out:
        for name in ("H15", "F3"):
            for path in paths(model(name)):
                print(name, *path, file=out)
