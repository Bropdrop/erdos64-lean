"""Enumerate the chordless balanced lift patterns of orders four to seven."""

from itertools import product


def require(condition, subject):
    if not condition:
        raise ValueError(subject)


def lifts(short, joins):
    m = len(short)
    for switches in product((0, 1), repeat=m):
        # A one chooses the long arc. Changing one choice flips both joins.
        arcs = tuple(8 - d if bit else d for d, bit in zip(short, switches))
        bridges = sum(joins[i] ^ switches[i] ^ switches[(i+1) % m] for i in range(m))
        yield sum(arcs) + bridges, switches


def check(m):
    total = residual = 0
    for short in product((1, 3), repeat=m):
        for joins in product((0, 1), repeat=m):
            if (m + sum(joins)) % 2:
                continue
            total += 1
            usable = set()
            for length, switches in lifts(short, joins):
                if length in (4, 8, 16, 32):
                    break
                if length == 24:
                    usable.update(enumerate(switches))
            else:
                residual += 1
                context = (m, short, joins)
                # Every face has three shared edges other than the two on
                # the circuit. The short arc contains one iff its length is 3.
                for i, d in enumerate(short):
                    require((i, 1) in usable and (d == 1 or (i, 0) in usable), context)
                if m == 4:
                    require(short[0] == short[2] and short[1] == short[3], context)
                    require(1 in short, context)
    require(total == 2 ** (2*m-1), (m, total))
    require(residual == {4: 8, 5: 16, 6: 1, 7: 0}[m], (m, residual))
    print("order", m, "even patterns", total, "requiring detour", residual)


if __name__ == "__main__":
    for order in range(4, 8):
        check(order)
