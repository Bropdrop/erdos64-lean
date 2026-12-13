#!/usr/bin/env python3
"""Check all short ordered row strings returning to a singleton."""
from collections import Counter

W = ((2, 5), (3, 4), (3, 4, 6, 7), (2, 5, 6), (3, 5, 6), (4, 5, 7), (1,))


def require(test, case):
    if not test:
        raise ValueError(case)


def hits(rows):
    sums = {0}
    for row in rows:
        sums = {a + b for a in sums for b in W[row]}
    return any(n >= 4 and not (n & (n - 1)) for n in sums)


def strings(rows=(), run=0):
    if len(rows) >= 2:
        yield rows
    if len(rows) == 10:
        return
    yield from strings(rows + (int(run % 4 == 2),), run + 1)
    for theta in (2, 3):
        yield from strings(rows + (theta,), 0)


def regular_exceptions(rows):
    # A regular exit to position i uses rows i+1,...,t and any
    # closing turn at i. Python tuple subscripts start at zero.
    for i in range(1, len(rows) - 1):
        for close in (range(2) if rows[i - 1] < 2 else range(2, 6)):
            if not hits(rows[i:] + (close,)):
                yield len(rows) - i + 1, close


def main():
    count = 0
    failures = Counter()
    joint = []
    redirects = Counter()
    for r in strings():
        count += 1
        if hits(r + (6,)):
            continue
        t = len(r)
        failures[t] += 1
        # When the endpoint is T, either exit row can be the other one.
        for last in ((2, 3) if r[-1] >= 2 else (r[-1],)):
            for n, close in regular_exceptions(r[:-1] + (last,)):
                joint.append(("".join(map(str, r)), last, n, close))
                s = t - n + 1
                if n == 3:
                    for changed in (0, 1):
                        require(hits(r[:s - 1] + (changed, 1, 6)), (r, s, changed))
                else:
                    require(hits(r[:-1] + (6,)), r)
                    require(set(regular_exceptions(r[:-1])) <= {(5, 0), (3, 0)}, r)
        # A single available non-predecessor exit must be 0 at F
        # or 2 at T, with a preceding T.
        if r[-1] not in (0, 2) or r[-2] < 2:
            continue
        if t == 2:
            require(r in ((2, 0), (3, 2)), r)
            continue
        require(r[-2:] == (3, 0), r)
        q = r[:-2] + (2,)
        redirects[t] += 1
        require(hits(q + (6,)) and not list(regular_exceptions(q)), q)
        for last in (0, 2, 3):
            require(hits(q + (last, 6)), (q, last))

    expected = [(s, 0, n, 0) for s in ("001000", "300100") for n in (3, 5)]
    require(sorted(joint) == expected, joint)
    print("Ordered strings", count, "singleton exceptions", sorted(failures.items()))
    print("Joint exceptions", sorted(joint), "redirects", sorted(redirects.items()))


if __name__ == "__main__":
    main()
