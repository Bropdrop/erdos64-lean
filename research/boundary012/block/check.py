#!/usr/bin/env python3
"""Check the linked twelve-cycle theorem in README.md."""
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
import subprocess
import tempfile

BROAD = range(1, 6)
BASE = 1024
POWERS = tuple(1 << k for k in range(2, 11))
GOAL = sum(1 << p for p in POWERS)
EXITS = tuple(i for i in range(12) if i % 6)


def distance(a, b):
    return min((a-b) % 12, (b-a) % 12)


def sums(turns):
    bits = 1
    for d in turns:
        bits = (bits << (1+d)) | ((bits << (13-d)) if d else 0)
    return bits


def even_failure(turns):
    return (sum(turns) + len(turns)) % 2 == 0 and not sums(turns) & GOAL


def broad_sums(n, low, bits, parity):
    """Nondecreasing free turns. Bit BASE-k records an attainable k."""
    if not n:
        yield bits, parity
        return
    for d in range(low, 6):
        new = (bits >> (1+d)) | (bits >> (13-d))
        yield from broad_sums(n-1, d, new, (parity+1+d) % 2)


def checks_at_length(n):
    types = set()
    for phase in range(4):
        fixed = tuple(i for j in range(n) if (i := (phase+j) % 4) % 2)
        types.add((fixed.count(1), fixed.count(3)))
    for a, b in sorted(types):
        bits = 1 << BASE
        for d in (1,)*a + (3,)*b:
            bits = (bits >> (1+d)) | (bits >> (13-d))
        yield from broad_sums(n-a-b, 1, bits, 0)


def long_checks():
    # Five turns contribute at most 60. An attainable single contribution
    # or sum of further contributions suffices to complete the segment.
    options = [{sums((q,)) for q in range(7)}, set()]
    for d, x, y in product(range(1, 7), range(7), range(7)):
        for tail in ((), (1,), (3,), (1, 1), (3, 3)):
            options[1].add(sums((d, x, y) + tail))

    alternate = {sums((d, e, x)) for d, e, x in
                 product(BROAD, range(2, 7), range(7))}
    options[1].update(alternate)

    def sets(items, parity):
        family = {v for v in items if ((v & -v).bit_length() - 1) % 2 == parity}
        return (family, sum(1 << ((v & -v).bit_length() - 1)
                            for v in set(w & -w for w in family)))

    tables = {key: sets(options[0] | (options[1] if key[0] else set()), key[1])
              for key in product((False, True), range(2))}
    count = 0
    exceptions = []
    for n in range(7, 56):
        for bits, parity in checks_at_length(n):
            count += 1
            family, minimums = tables[n >= 12, parity]
            # Bit j of usable indicates an attainable scheduled sum p-j.
            usable = 0
            for p in POWERS:
                usable |= bits >> (BASE-p)
            if minimums & ~usable:
                if any(not extra & usable for extra in family):
                    minimum = BASE - bits.bit_length() + 1
                    if n != 23 or minimum < 105:
                        raise ValueError(("long check", n, minimum))
                    if any(not extra & usable for extra in options[0] | alternate
                           if ((extra & -extra).bit_length()-1) % 2 == parity):
                        raise ValueError(("single exception", n, minimum))
                    exceptions.append((n, minimum))
    print("Prescribed multisets checked", count, "exceptional pairs", sorted(exceptions))


def compare(left, right, word, t):
    i, h, x, a = left
    j, k, y, b = right
    if x > y:
        x, y, a, b = y, x, b, a
    ends = ((distance(a, b),) if x == y else
            (distance(a, word[x]),) + word[x+1:y] + (distance(b, 0),))
    d = distance(i, j)

    def allowed(fixed):
        if x == y and len(fixed) == 1:
            # A two-block comparison of even parity.
            if fixed[0] != 6 or distance(a, b) != 6:
                return False
        return even_failure(fixed + ends)

    if i == j:
        return h and k and allowed((2*t,))
    if d >= 5 and h and k:
        # Asymmetric parallel links may require two disjoint child arcs.
        if x != y or distance(a, b) >= 5:
            costs = (4,) if t == 1 else ((8,) if d == 5 else (6, 8))
            turns = (d,) + ends
            if (sum(turns) + len(turns)) % 2 == 0:
                if any(not (sums(turns) << step) & GOAL for step in costs):
                    return True
        # Antipodal parallel links give a comparison through the child alone.
        if d == 6:
            if allowed((6,)) or (t == 1 and allowed((4,))):
                return True
            if t == 3 and x == y and a == b:
                return True  # same child exit
    return allowed((d,) + (t,)*(h+k))


def check_direct(word, events):
    """Construct the actual prefix subgraph and verify a simple 32-cycle."""
    if any(h for _, h, _, _ in events):
        raise ValueError(("not all direct", events))
    n = 1 + max(x for _, _, x, _ in events)
    edges = [set() for _ in range(12*n)]

    def link(a, b):
        edges[a].add(b)
        edges[b].add(a)

    for i in range(n):
        for j in range(12):
            link(12*i + j, 12*i + (j+1) % 12)
        if i+1 < n:
            link(12*i + word[i], 12*(i+1))
    for i, _, x, a in events:
        link(i, 12*x + a)

    def find(path):
        if len(path) == 32:
            return path if path[0] in edges[path[-1]] else None
        for y in sorted(edges[path[-1]]):
            if y > path[0] and y not in path:
                found = find(path + [y])
                if found:
                    return found
        return None

    for root in range(len(edges)):
        cycle = find([root])
        if cycle and len(cycle) == len(set(cycle)) == 32 and all(
                cycle[(j+1) % 32] in edges[x] for j, x in enumerate(cycle)):
            return
    raise ValueError(("missing witness", word, events))


def even_masks(t):
    checked = 0
    all_masks = set()

    def extend(choices, counts, events):
        nonlocal checked
        if sum(counts) > 8:
            raise ValueError(("even excess", t, counts))
        if t == 1 and sum(counts) == 8:
            check_direct(word, events)
            checked += 1
        else:
            all_masks.add(tuple(counts))
        for j, choice in enumerate(choices):
            i, h, _, _ = choice
            if counts[i] + 2-h > 2:
                continue
            nxt = [b for b in choices[j+1:] if compare(choice, b, word, t)]
            counts[i] += 2-h
            extend(nxt, counts, events + (choice,))
            counts[i] -= 2-h

    for a, b in product(BROAD, repeat=2):
        word = (0, 4-t, a, t, b, 4-t, 0)
        events = []
        for i, h in product(EXITS, range(2)):
            turns = (distance(i, 0),) + (t,)*h
            for x in range(2-h, 7-h):
                for angle in range(12):
                    if even_failure(turns + word[1:x] + (distance(angle, 0),)):
                        events.append((i, h, x, angle))
        extend(events, [0]*12, ())
    print("Turn", t, "direct layouts with verified 32-cycle", checked)
    return all_masks


def odd_masks():
    source = Path(__file__).with_name("cluster.cpp")
    print("cluster.cpp SHA-256", sha256(source.read_bytes()).hexdigest())
    with tempfile.TemporaryDirectory() as directory:
        binary = Path(directory) / "cluster"
        subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror",
                        str(source), "-o", str(binary)], check=True)
        result = subprocess.check_output([str(binary)], text=True)
    masks = {1: set(), 3: set()}
    for line in result.splitlines():
        tag, t, *values = line.split()
        if tag == "Totals":
            print("Odd turn", t, "words, extreme pairs, search nodes", *values)
        elif tag == "Mask":
            masks[int(t)].add(tuple(map(int, values[0])))
        else:
            raise ValueError(line)
    return masks


def histogram(masks):
    return sorted(Counter(map(sum, masks)).items())


def main():
    long_checks()
    odd = odd_masks()
    for t in (1, 3):
        even = even_masks(t)
        if not odd[t]:
            raise ValueError(("missing masks", t))
        print("Turn", t, "even weights", histogram(even), "odd weights >= 12", histogram(odd[t]))
        for o, p, sign in product(odd[t], range(12), (1, -1)):
            need = tuple(2 * (i in EXITS) - o[(p + sign*i) % 12] for i in range(12))
            if need in even:
                raise ValueError(("compatible", t, o, need))
    print("No complementary masks")


if __name__ == "__main__":
    main()
