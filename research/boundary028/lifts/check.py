"""All shortest balanced circuits of orders 5 through 8 in the block graph."""
from collections import Counter
from itertools import product


# Lower bounds for remaining marks in the two basic arcs, before a chord.
SLOTS = {1: (0, 2), 2: (0, 2), 3: (1, 2), 4: (1, 1)}


def forced(counts):
    # At most one outside neighbor can pair slots of two given origins.
    origins = Counter(sig for i, sig in counts)
    return any(n >= origins[sig] for (i, sig), n in counts.items())


def basic(word, targets, ends, blocked):
    counts = Counter()
    for i, d in enumerate(word):
        for a, n in enumerate(SLOTS[d]):
            if ends >> i & 1 and (blocked >> i & 1) == a:
                n -= 1
            if n < 0:
                return True  # Impossible chord location.
            sig = tuple(x for x in targets if x >> i & 1 == a)
            if n and sig:
                counts[i, sig] += n
    return forced(counts)


def arcs(d):
    # Incoming endpoint, outgoing endpoint, length, mask of additional marks.
    if d % 2:
        return [(0, 0, d, int(d == 3)), (1, 1, 8-d, 6)]
    right = (1, 3) if d == 2 else (3, 1)
    return [(u, v, x+y+5*(u != v), int(x == 3)+2*(y == 3)+12*(u != v))
            for u, x in enumerate((1, 3)) for v, y in enumerate(right)]


def direct(length):
    return length <= 10 or length in (16, 32, 64)


def extra(word, joins, pending):
    data = [arcs(d) for d in word]

    def chord_slots(k):
        if k < 0:
            return [0]
        if blocked < 0:
            return [t for t in (1, 2, 4, 8) if any(mask & t for _, _, _, mask in data[k])]
        a = blocked >> k & 1
        return [t for t in (1, 2, 4, 8)
                if any(u == v == a and mask & t for u, v, _, mask in data[k])]

    records = []
    for path in product(*data):
        length = sum(w+(v ^ path[(k+1) % len(word)][0] ^ (joins >> k & 1))
                     for k, (_, v, w, _) in enumerate(path))
        if direct(length) or length == 24:
            records.append((length, [t[3] for t in path]))
    for i, j, blocked in pending:
        for left, right in product(chord_slots(i), chord_slots(j)):
            good = [(w, y) for w, y in records if not (y[i] & left and y[j] & right)]
            if any(w != 24 for w, _ in good):
                continue
            counts = Counter()
            for k in range(len(word)):
                for t in (1, 2, 4, 8):
                    if (k == i and t == left) or (k == j and t == right):
                        continue
                    sig = tuple(r for r, (_, y) in enumerate(good) if y[k] & t)
                    if sig:
                        counts[k, sig] += 1
            if not forced(counts):
                raise ValueError((word, joins, i, j, blocked, left, right))


def check(m):
    choices = range(1 << m)
    change = [x ^ (x >> 1) ^ ((x & 1) << (m-1)) for x in choices]
    trials = second = 0
    for word in product(range(1, 5), repeat=m):
        if any(word > word[i:]+word[:i] or word > word[i::-1]+word[:i:-1]
               for i in range(m)):
            continue
        lengths = [sum(8-d if x >> i & 1 else d for i, d in enumerate(word))
                   for x in choices]
        for joins in choices:
            if (joins.bit_count()+lengths[0]) % 2:
                continue
            trials += 1
            hits, targets = [], []
            for x, w in enumerate(lengths):
                length = w+(joins ^ change[x]).bit_count()
                if direct(length):
                    hits.append(x)
                if length == 24:
                    targets.append(x)
            pending = []
            if not hits:
                pending.append((-1, -1, -1))
            for i in range(m):
                for j in range(i+2, m-int(i == 0)):
                    if not hits:
                        pending.append((i, j, -1))
                        continue
                    ends = (1 << i) | (1 << j)
                    blocked = hits[0] & ends
                    if any(x & ends != blocked for x in hits):
                        continue
                    good = [x for x in targets if x & ends != blocked]
                    if not basic(word, good, ends, blocked):
                        pending.append((i, j, blocked))
            if pending:
                second += 1
                extra(word, joins, pending)
    print("order", m, "patterns", trials, "extra tests", second, flush=True)


if __name__ == "__main__":
    for order in range(5, 9):
        check(order)
