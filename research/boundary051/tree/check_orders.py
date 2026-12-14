"""Check the four-color matching entries in README.md by tracing the eight ends."""

from itertools import permutations
from pathlib import Path


def works(word, choice):
    assert sorted(word) == list("AABBCCPP")
    # Form the actual two matchings on eight sites and follow their union.
    site = 0
    seen = set()
    for step in range(8):
        if site in seen:
            return False
        seen.add(site)
        if step % 2 == 0:
            site = (site + (1 if site % 2 == choice else -1)) % 8
        else:
            site = next(i for i in range(8) if i != site and word[i] == word[site])
    return site == 0


def check():
    rows = [
        [cell.strip() for cell in line.strip("|").split("|")]
        for line in Path(__file__).with_name("README.md").read_text().splitlines()
        if line.startswith("|") and not line.startswith("|---")
    ]
    suffix, first, cols, r1, r2, r3, order, third = rows
    assert set(suffix[1:]) == {"".join(p) for p in permutations("ABCC")}
    assert len(suffix) == len(first) == 13
    for tail, number in zip(suffix[1:], first[1:]):
        assert works("PABP" + tail, int(number))

    assert set(cols[1:]) == {"".join(p) for p in permutations("BBC")}
    assert {r[0] for r in (r1, r2, r3)} == {"".join(p) for p in permutations("AAC")}
    assert all(len(r) == 4 for r in (cols, r1, r2, r3))
    for r in (r1, r2, r3):
        for col, number in zip(cols[1:], r[1:]):
            word = "P" + r[0] + "P" + col[::-1]
            if number == "—":
                assert not works(word, 0) and not works(word, 1)
            else:
                assert works(word, int(number))

    assert set(order[1:]) == {
        "".join(p) for p in permutations("AABBC") if p[:p.index("C")].count("A") == 1
    }
    assert len(order) == len(third) == 11
    for middle, number in zip(order[1:], third[1:]):
        assert works("P" + middle + "PC", int(number))
    assert works("PCAABBPC", 1) and works("PAABBCPC", 0)
    assert works("PACACBBP", 0)
    print("Verified 12 two-split, 9 opposite-arc, 10 straddling and 3 other orders.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This checker requires assertions.")
    check()
