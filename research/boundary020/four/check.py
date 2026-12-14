"""Finite cases for the four-position switching theorem. Standard library only."""

from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, product


def dyadic(x):
    return x >= 4 and x & (x - 1) == 0


@cache
def ring(m, far):
    return any(dyadic(3*m + far + 3*x + y)
               for x in range(m - far + 1) for y in range(far + 1))


def check_cycles(size, bound):
    # Each tuple is (length of arc 0, length of arc 1, preferred exit).
    # Name arc 0 by its preference at the incoming intersection.
    options = [(j, d-j, end) for d in range(3, bound+1)
               for j in range(1, d) for end in range(2)]
    choices = list(product(range(2), repeat=size))
    count = 0
    for case in product(options, repeat=size):
        count += 1
        for arcs in choices:
            m = sum(turn[a] for turn, a in zip(case, arcs))
            f = sum(arcs[i] != turn[2] or arcs[(i+1) % size] != 0
                    for i, turn in enumerate(case))
            if ring(m, f):
                break
        else:
            raise ValueError(("cycle", size, case))
    print("cycle length", size, "maximum degree", bound, "ordered cases", count)


def switch(s, subset):
    # The neighbors are independent. The only internal edges are the spokes.
    n = s + sum(subset)
    j = len(subset)
    return any(dyadic(3*n + j + 3*k) for k in range(n - 2*j + 1))


def check_stars():
    count = 0
    failures = []
    for s in range(3, 9):
        for degrees in combinations_with_replacement(range(3, s+1), s):
            count += 1
            if not any(switch(s, subset) for j in (1, 2, 4, 5)
                       for subset in combinations(degrees, j)):
                failures.append((s, degrees))
    if failures != [(5, (4, 4, 4, 4, 4))]:
        raise ValueError(("stars", failures))
    print("star multisets", count, "remaining cases", failures)


def check_averages():
    floors = []
    for s in range(15, 30):
        b = 0 if s % 2 or s < 20 else 1 if s == 20 else 5 if s == 22 else 4
        n = s - b
        factor = 1 - Fraction(2, n - 1)
        degree = Fraction(5*(85-s), 4) - Fraction(5*s, n)
        bound = s + factor * degree
        if not (factor > 0 and degree > 0 and bound > 85):
            raise ValueError(("averaging", s, n, bound))
        floors.append(bound // 1)
    print("six-circuit lower bounds rounded down", floors)


if __name__ == "__main__":
    check_cycles(3, 8)
    check_cycles(4, 5)
    check_stars()
    check_averages()
