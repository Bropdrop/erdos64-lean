#!/usr/bin/env python3
"""Check all new closure weights for two adjacent uncovered vertices."""
import sys
sys.dont_write_bytecode = True

from singleton import W, regular_exceptions, require, strings


def merged_checks():
    # X=7 and Y=8 are the two uncovered vertices.
    theta = [(5, 0, 6), (5, 1, 2, 6), (5, 3, 4, 6)]
    special = (5, 6, 8, 9)
    tests = [
        ([(0, 1, 2, 3, 4, 0)], [(7, 0), (7, 1)], 2,
         {3: W[3], 4: W[1], 7: W[1], 8: W[5]}),
        (theta, [(7, 1), (7, 2)], 0,
         {3: W[2], 4: W[2], 7: W[5], 8: special}),
        (theta, [(7, 1), (8, 4)], 0,
         {2: W[2], 3: W[2], 7: W[5], 8: W[5]}),
    ]
    for paths, contacts, start, targets in tests:
        graph = [set() for _ in range(9)]
        for path in paths + contacts + [(7, 8)]:
            for v, w in zip(path, path[1:]):
                graph[v].add(w)
                graph[w].add(v)

        def lengths(v, w, seen):
            if v == w:
                yield len(seen)
            else:
                for z in graph[v] - seen:
                    yield from lengths(z, w, seen | {z})

        for end, wanted in targets.items():
            require(set(wanted) <= set(lengths(start, end, {start})), (paths, end))
    print("Checked 12 merged return menus.")


def hits_with(rows, closure):
    values = set(closure)
    for r in rows:
        values = {a + b for a in values for b in W[r]}
    return any(n >= 4 and not (n & (n - 1)) for n in values)


def main():
    merged_checks()
    expected = ["00", "03", "30", "33", "0010", "0020", "0200"]
    count = 0
    failures = []
    for r in strings():
        count += 1
        require(hits_with(r, (5, 6, 8, 9)), ("merged", r))
        if hits_with(r, (2,)):
            continue
        failures.append("".join(map(str, r)))
        for last in ((2, 3) if r[-1] >= 2 else (r[-1],)):
            require(not list(regular_exceptions(r[:-1] + (last,))), (r, last))
    require(sorted(failures) == sorted(expected), failures)
    print("Checked both new closures on", count, "strings. Exceptions", sorted(failures))


if __name__ == "__main__":
    main()
