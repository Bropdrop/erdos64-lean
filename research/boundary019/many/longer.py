"""Exact turn sums for the nine- and ten-position argument."""

from itertools import combinations_with_replacement


def menu(g, d):
    return {
        n
        for visited in (d + 1, g - d + 1)
        for n in range(2 * visited, 3 * visited + 1)
    }


def check():
    positions = [(g, d) for g in (9, 10) for d in range(1, g // 2 + 1)]
    for count, required in ((2, {32}), (4, set(range(48, 73)))):
        seen = 0
        for turns in combinations_with_replacement(positions, count):
            sums = {0}
            for g, d in turns:
                sums = {x + y for x in sums for y in menu(g, d)}
            if not required <= sums:
                raise ValueError((turns, required - sums))
            seen += 1
        print(count, "turns,", seen, "multisets checked")
    for g, d in positions:
        for e in (1, 2):
            sums = {x + y for x in menu(g, d) for y in menu(5, e)}
            if (16 not in sums) != ((g, d, e) == (10, 5, 2)):
                raise ValueError((g, d, e))
    print("18 mixed pairs checked")


if __name__ == "__main__":
    check()
