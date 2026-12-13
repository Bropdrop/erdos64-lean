#!/usr/bin/env python3
"""Exhaust endpoint pairs when the longer return has at most 12 blocks."""
from collections import Counter

WEIGHTS = {"T": (2, 3), "N": (2, 5), "F": (3, 4)}


def has_power(word):
    lengths = {0}
    for turn in word:
        lengths = {n+w for n in lengths for w in WEIGHTS[turn]}
    return any(n >= 4 and n & (n-1) == 0 for n in lengths)


def suffixes(word=""):
    if len(word) >= 2:
        yield word
    if len(word) == 11:
        return
    if not word.endswith("T"):
        yield from suffixes(word + "T")
    if not word.endswith("NNNNN"):
        yield from suffixes(word + "N")
    if "T" not in word[-5:] and "F" not in word[-5:]:
        yield from suffixes(word + "F")


def closer_turn(old, to_forward):
    """The possible distances between backward and new contacts."""
    if old == "T":
        if to_forward != "T":
            raise ValueError("unexpected triangle turn")
        return {"T"}
    # Fix the forward contact at 0 in the pentagon.
    kind = {1: "N", 2: "F", 3: "F", 4: "N"}
    return {kind[(u-v) % 5] for u in kind for v in kind if u != v
            and kind[u] == old and kind[v] == to_forward}


def main():
    counts = Counter()
    first = Counter()
    for w in suffixes():
        for x in "TNF":
            if x == "T":
                if "T" in (w[0], w[-1]) or "F" in w[:5]:
                    continue
            counts["long tested"] += 1
            if has_power(x+w):
                continue
            first[len(w)+1] += 1
            # The second target is w[i]. At least two later turns
            # are needed since the quotient is simple.
            for i in range(len(w)-2):
                for y in ("T" if w[i] == "T" else "NF"):
                    if y == "T" and w[-1] == "T":
                        continue
                    counts["short tested"] += 1
                    if has_power(y+w[i+1:]):
                        continue
                    end = {"T": "T", "N": "F", "F": "N"}[w[-1]]
                    for z in sorted(closer_turn(w[i], y)):
                        third = x+w[:i]+z+end
                        counts["third tested"] += 1
                        if not has_power(third):
                            raise ValueError((w, x, i, y, z, third))
    print("Long failures by order", sorted(first.items()))
    print("Closing words checked", sorted(counts.items()))
    print("No surviving pair")


if __name__ == "__main__":
    main()
