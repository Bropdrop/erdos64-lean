"""Direct four-turn check of the first two large scales using bit sets."""

from itertools import combinations_with_replacement


def menu(g, d):
    return sum(1 << n for n in set(range(2*(d+1), 3*(d+1)+1)) |
               set(range(2*(g-d+1), 3*(g-d+1)+1)))


def plus(left, right):
    result = 0
    while left:
        bit = left & -left
        result |= right << (bit.bit_length() - 1)
        left ^= bit
    return result


for D in (16, 32):
    turns = {(g, d): menu(g, d) for g in range(D + 1, (4*D - 1)//3 + 1)
             for d in range(1, (3*g - D)//6 + 1)}
    # Commutativity allows menu pairs to be cached. Every quadruple
    # splits into two pairs. Equal sumsets can be merged exactly.
    pairs = {plus(a, b) for a, b in combinations_with_replacement(turns.values(), 2)}
    needed = sum(1 << length for length in range(6*D, 8*D + 1))
    # If A contains A' then A+B contains A'+B. Verify just the
    # minimal pair sets, in order of increasing cardinality.
    minimal = []
    for pair in sorted(pairs, key=int.bit_count):
        if all(smaller & ~pair for smaller in minimal):
            minimal.append(pair)
    count = 0
    for first, second in combinations_with_replacement(minimal, 2):
        actual = plus(first, second)
        if needed & ~actual:
            raise ValueError((D, first, second, needed & ~actual))
        count += 1
    print(D, "scale,", len(turns), "turns,", len(pairs), "pairs,", len(minimal), "minimal,", count, "tests")
