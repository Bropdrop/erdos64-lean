"""Exhaust all short positive cycles of hexagons with possible chords."""
from itertools import product


def main():
    tests = 0
    for m in range(3, 10):
        for bits in product((0, 1), repeat=m):
            if (m + sum(bits)) % 2:
                continue
            tests += 1
            for x in product((0, 1), repeat=m):
                if x[0] or (m == 4 and x[1] and x[3]):
                    continue
                length = m + 2 * sum(x) + sum(
                    x[i] ^ x[(i + 1) % m] ^ bits[i] for i in range(m))
                if length >= 4 and (length & (length - 1)) == 0:
                    break
            else:
                raise ValueError((m, bits))
    print("Short positive cycles checked", tests)


if __name__ == "__main__":
    main()
