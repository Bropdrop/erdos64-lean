"""Exhaust the four-switch residue lemma and check the small perimeter estimates."""
from collections import Counter
from itertools import product


def require(ok, context):
    if not ok:
        raise ValueError(context)


def block(short, bits, switches):
    # External choices are fixed. Each switch changes both contacts.
    flags = (0,) + switches + (0,)
    arcs = sum(d if x else 8-d for d, x in zip(short, switches))
    joins = sum(b ^ x ^ y for b, x, y in zip(bits, flags, flags[1:]))
    return arcs + joins


def four():
    counts = Counter()
    for short in product((1, 3), repeat=4):
        for bits in product((0, 1), repeat=5):
            base = block(short, bits, (0,)*4)
            residues = Counter((block(short, bits, x)-base) % 8
                               for x in product((0, 1), repeat=4))
            require(set(residues) == {0, 2, 4, 6}, (short, bits, residues))
            counts[min(residues.values())] += 1
    print("four-switch boundary patterns", sum(counts.values()),
          "by minimum choices per residue", sorted(counts.items()))


def detours():
    # Only numerical checks. The paper proves existence of the safe edges.
    for m in range(5, 13):
        loss = 6 if m in (6, 7) else 4 if m == 8 else 2
        for length in range(8, 8*m+1, 8):
            power = 1 << (length-1).bit_length()
            demand = (power-length)//8
            n = max(1, length//2 - m - loss)
            available = max((2*n+6)//7, 3 if n >= 6 else 1)
            require(demand <= available, (m, length, demand, available))
    for m in range(13, 19):
        safe = 2*(m-5) - 1 - m//2
        for length in range(8, 8*m+1, 8):
            power = 1 << (length-1).bit_length()
            require((power-length)//8 <= safe, (m, length, safe))
    print("detour inequalities checked for all multiples of eight at orders 5 to 18")


if __name__ == "__main__":
    four()
    detours()
