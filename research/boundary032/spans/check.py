"""Nonoverlap of returns on degree-two intervals of the wide-contact graph."""
import argparse
from collections import defaultdict
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from research.boundary031.chains.spans import pairs, prune, require


def block():
    """Both boundary joins have width three. Both exterior choices are fixed."""
    for b in product(range(2), repeat=6):
        lengths = set()
        for x in product(range(2), repeat=5):
            line = (0, *x, 0)
            joins = sum(a ^ c ^ twist for a, c, twist in zip(line, line[1:], b))
            lengths.add(5 + 2 * sum(x) + 3 * joins)
        parity = (5 + sum(b)) % 2
        require(all(i % 2 == parity for i in lengths), (b, lengths))
        require(set(range(16 - parity, 24, 2)) <= lengths, (b, lengths))
    print("five free faces, 64 boundary and twist patterns")


def exceptions():
    """Large t and large s follow directly from interval ratios."""
    failures = {}
    for j in (0, 1):
        for t in range(4, 19):
            r = t + j
            least = 5*t + j
            steps = (t - 4) // 2
            for s in range(least, 8*r + 19):
                low = 2*s + 2*r + 7 - 12*steps
                high = 5*s - 4*t - 5
                if 1 << (low-1).bit_length() > high:
                    failures.setdefault((j, t), []).append(s)
    return failures


# Optional independent proof of the small-count cases, without any separation.
def words(sizes):
    """Exclude every listed (size, number of thin joins, protections) row."""
    states = defaultdict(set)
    for w, b in product((1, 3), repeat=2):
        for d, _ in pairs(w, b):
            states[w, b, int(w == 1), 1].add((1 << d, 0))
    targets = sum(1 << i for i in (2, 4, 6, 8, 10, 16, 32, 64, 128, 256))
    for s in range(2, 26):
        nxt = defaultdict(set)
        for (w, a, k, t), row in states.items():
            k += int(a == 1)
            if k > 4:
                continue
            for b in (1, 3):
                for d, e in pairs(a, b):
                    for x, y in row:
                        for left, right in ((x, y), (y, x)):
                            p = (left | right << a) << d
                            q = (right | left << a) << e
                            nxt[w, b, k, t].add((p, q))
                            if t < 4:
                                nxt[w, b, k, t+1].add((p, 0))
        states = {key: list(prune(row)) for key, row in nxt.items()}
        for (w, b, k, t), row in states.items():
            if w != b or (s, k, t) not in sizes:
                continue
            for x, y in row:
                for z in (x | y << w, y | x << w):
                    require(z.bit_length() % 2 == 0 or z & targets, (s, k, t, z))
    print("protected circuit rows verified", len(sizes))


def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for a in range(n+1):
        for tail in compositions(n-a, k-1):
            yield (a, *tail)


def links(i, n):
    """Even spine nodes are contacts. Odd nodes are faces."""
    x, y = 2*i+1, 2*i+2*n-1
    yield x, y
    if n >= 6:
        yield x-1, y
        yield x, y+1


def triples(m):
    for gaps in compositions(m-15, 7):
        i = gaps[0]
        choices = []
        for extra, gap in zip(gaps[1::2], gaps[2::2]):
            choices.append(links(i, extra+5))
            i += extra + 5 + gap
        for outer, *inner in product(links(0, m), *choices):
            if len(set(sum(inner, outer))) != 8:
                continue
            x, y = outer
            losses = [(min(y, b)-max(x, a)-1)//2 for a, b in inner]
            if all(12 <= m-d <= 14 for d in losses):
                yield outer, inner


def single_word(outer, selected, rest):
    def section(i, j):
        step = 1 if i < j else -1
        return list(range(i, j + step, step))

    def double(i, j):
        return [-1] if i % 2 and j % 2 else []

    x, y = outer
    a, b = selected
    nodes = section(x, a) + double(a, b) + section(b, y) + double(y, x)
    thin = {-1} | {u for u in (*outer, *selected) if u % 2 == 0}
    fixed = {u if u % 2 else v for u, v in rest}
    word = []
    for i, v in enumerate(nodes):
        if v % 2 == 0 or v == -1:
            continue
        left, right = nodes[i-1], nodes[(i+1) % len(nodes)]
        short = 1 + sum(u in thin and abs(v-u) == 1 for u in (left, right))
        word.append((1 if left in thin else 3, short, v in fixed))
    require(sum(f for _, _, f in word) == 2, word)
    start = next(i for i, (_, _, f) in enumerate(word) if f)
    return word[start:] + word[:start]


def forces_hit(word):
    # Rotate to the first protection, so there is only one initial choice.
    w, d, fixed = word[0]
    require(fixed, word)
    states = {(1 << d, 0)}
    for i in range(1, len(word)):
        a, d, fixed = word[i]
        e = 10 - d - a - word[(i+1) % len(word)][0]
        nxt = set()
        for x, y in states:
            for left, right in ((x, y), (y, x)):
                nxt.add(((left | right << a) << d,
                         0 if fixed else (right | left << a) << e))
        states = nxt
    targets = sum(1 << i for i in (2, 4, 6, 8, 10, 16, 32, 64, 128))
    return all(z.bit_length() % 2 == 0 or z & targets
               for x, y in states for z in (x | y << w, y | x << w))


def independent():
    counts = []
    for m in range(16, 20):
        count = 0
        for outer, inner in triples(m):
            count += 1
            require(any(forces_hit(single_word(outer, e, [f for f in inner if f != e]))
                        for e in inner), (m, outer, inner))
        counts.append(count)
    require(counts == [4, 46, 13, 4], counts)
    print("three inner links, counts for 16 through 19 faces", counts)
    failed = exceptions()
    require(failed == {
        (0, 4): [25, 26, 27, 28, 29], (0, 5): [25, 26, 27, 28, 29, 30, 56],
        (0, 6): [30, 31], (1, 4): [24, 25, 26, 27, 28, 29],
        (1, 5): [26, 27, 28, 29, 30, 55, 56], (1, 6): [31]
    }, failed)
    print("without separation, outstanding sizes", failed)
    sizes = set()
    for k in (3, 4):
        for t, low, high in ((2, 16, 22), (3, 17, 24), (4, 22, 25)):
            if k == 4 and t == 4:
                continue
            sizes.update((s, k, t) for s in range(low, high+1))
    words(sizes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--independent", action="store_true")
    args = parser.parse_args()
    block()
    if args.independent:
        independent()
