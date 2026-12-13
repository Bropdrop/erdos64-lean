"""Test every size-four switch in the through-edge census of packet 028."""
from itertools import combinations, permutations
from pathlib import Path


def common(a, b):
    return 4 - (a ^ b).bit_length()


def overlap(p, q):
    return 1 + common(p[0], q[0]) + common(p[1], q[1])


def main():
    census = Path(__file__).resolve().parents[2] / "boundary028" / "multi" / "cores.txt"
    four = five = single = 0
    for line in census.read_text().splitlines():
        size, _, _, *pairs = line.split()
        if int(size) != 4:
            continue
        four += 1
        data = [(int(t[0], 16), int(t[1], 16)) for t in pairs]
        if len({(x//8, y//8) for x, y in data}) < 3:
            continue
        if any(overlap(p, q) == 5 for p, q in combinations(data, 2)):
            print(*pairs, "five-edge intersection")
            five += 1
        elif any(overlap(p, q) == overlap(p, r) == 3 and overlap(q, r) == 1
                 for p, q, r in permutations(data, 3)):
            print(*pairs, "single common edge of two three-edge intersections")
            single += 1
        else:
            raise ValueError(("surviving switch", line))
    print("size four", four, "excluded switches", five, single)
    if (four, five, single) != (39, 7, 3):
        raise ValueError((four, five, single))


if __name__ == "__main__":
    main()
