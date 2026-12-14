"""Check the explicit trails in FOUR.md. Uses only the standard library."""

from itertools import combinations, pairwise
from pathlib import Path


def check_trails() -> None:
    if not __debug__:
        raise RuntimeError("Run without -O so that all assertions execute")
    text = Path(__file__).with_name("FOUR.md").read_text(encoding="utf-8")
    rows = text.split("```text\n")[1].split("\n```")[0].splitlines()[1:]
    graphs = {
        "I": "xz xw yz yw zw Axyz Bxyw",
        "II": "xy yz Axzw Bxzw Cyzw Dxyw",
    }
    roots = {("I", "x"), ("I", "z"), ("II", "x"), ("II", "y"), ("II", "w")}
    for row in rows:
        before, after = row.split("|")
        name, root, *two = before.split()
        roots.remove((name, root))
        four = after.split()
        edges = {
            frozenset((star[0], other))
            for star in graphs[name].split()
            for other in star[1:]
        }
        neighbors = sorted(set.union(*(set(e) for e in edges if root in e)) - {root})
        assert len(neighbors) == 4
        assert len(two) == 6 and len(four) == 2
        for word in two + four:
            assert word[0] == word[-1] == root and set("xyzw") <= set(word)
            used = [frozenset(pair) for pair in pairwise(word)]
            assert len(used) == len(set(used)) and set(used) <= edges
        for word, pair in zip(two, combinations(neighbors, 2)):
            assert word.count(root) == 2 and sorted([word[1], word[-2]]) == list(pair)
        matchings = set()
        for word in four:
            start, first, second, end = word.split(root)
            assert not start and not end
            pairs = frozenset(frozenset([s[0], s[-1]]) for s in (first, second))
            assert frozenset.union(*pairs) == set(neighbors)
            matchings.add(pairs)
        assert len(matchings) == 2
    assert not roots
    print("FOUR.md verified 40 trails across five rooted cases")


if __name__ == "__main__":
    check_trails()
