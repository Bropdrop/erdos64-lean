#!/usr/bin/env python3
"""Test the three incoming chains at a branch and the parity of hanging trees."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations_with_replacement
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[2] / "boundary014/forest/check.py"
spec = spec_from_file_location("forest014", SOURCE)
base = module_from_spec(spec)
spec.loader.exec_module(base)


def main():
    print("Source SHA-256 for boundary014/forest/check.py", sha256(SOURCE.read_bytes()).hexdigest())
    trees = base.fringe()
    leaf = ((1, 1), ())
    even = {tree for tree, (m, y) in trees.items() if not ((m | y) & 0b101010)}
    base.require(even == {leaf}, "unexpected hanging tree without odd-depth marks")
    print("Hanging trees, those without an odd-depth mark", len(trees), len(even))
    sides = set()
    for k in range(5):
        for children in combinations_with_replacement(sorted(set(trees.values())), k):
            for marks in base.MARKS:
                if k + sum(marks) >= 1:
                    side = base.add_children(marks, children)
                    if side is not None:
                        sides.add(side)
    seq = {base.EMPTY}
    for length in range(1, 4):
        seq = {base.combine(base.lift(x), side) for x in seq for side in sides} - {None}
        print("Chain length and exact masks", length, len(seq))
    count = 0
    for three in combinations_with_replacement(sorted(seq), 3):
        base.require(base.add_children(base.EMPTY, three) is None, ("compatible chains", three))
        count += 1
    print("Incompatible unordered triples", count)


if __name__ == "__main__":
    main()
