"""Order seven with three steps and a possible chord."""
from itertools import product

from eight import segments, sweep, unhit

DYADIC = sum(1 << n for n in (4, 8, 16, 32, 64))
EVEN = sum(1 << n for n in range(0, 65, 2))


def close(x, y, twist):
    return (y | x << 1) if twist else (x | y << 1)


def seven_units():
    words = misses = alternatives = 0
    for p in range(1, 6):
        for lengths in product(range(1, 8), repeat=6):
            words += 1
            x, y = 1 << p, 0
            for d in lengths:
                x, y = (x | y << 1) << d, (y | x << 1) << (8 - d)
            twist = not (close(x, y, False) & EVEN)
            z = close(x, y, twist)
            if not z or z & ~EVEN:
                raise ValueError((p, lengths, twist, z))
            if z & DYADIC:
                continue
            misses += 1
            # Change the arc at zero and protect the other chord end.
            for q in range(2, 6):
                for bit in (0, 1):
                    d = lengths[q - 1]
                    if (8 - d if bit else d) > 5:
                        continue
                    alternatives += 1
                    x, y = 0, 1 << (8 - p)
                    for i, d in enumerate(lengths, 1):
                        x, y = (x | y << 1) << d, (y | x << 1) << (8 - d)
                        if i == q:
                            x, y = (0, y) if bit else (x, 0)
                    # Start bit was one, so invert the closing test only.
                    z = close(x, y, not twist)
                    if z & ~EVEN or not z & DYADIC:
                        raise ValueError((p, lengths, twist, q, bit, z))
    print("seven unit joins", words, "first misses", misses, "second tests", alternatives)


def main():
    seven_units()
    table = segments(26)
    total = [0, 0]
    for k in range(7, 11):
        pending = []
        for s in range(max(k, 8), 28):
            ordinary = unhit(table, s, k)
            if k == 10:
                ordinary.pop((3, 3), None)
            if not ordinary:
                continue
            pending.append(s)
            total[0] += sweep(table, s, k, 2, ordinary, gain=24)
            if k < 10 and s > max(k, 9):
                total[1] += sweep(table, s, k, 3, ordinary, gain=24)
        print("unit joins", k, "ordinary misses at orders", pending)
    print("order-seven translations", *total)


if __name__ == "__main__":
    main()
