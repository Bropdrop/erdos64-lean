"""Exclude all ten-cycle paired covers whose adjacent paths meet in prefixes."""
from collections import defaultdict
from itertools import product

from check import lengths, require


def branches(a, b):
    # Possible common prefix lengths for two paths which share a and b
    # steps, respectively, with a fixed path. All three start together.
    if a == b:
        return set(range(a + 1, 11))
    return {min(a, b)}


def local_states():
    labels = [(i, 1, 0) for i in range(10)]
    allowed = lengths(labels, labels[-1], labels[0], set(range(1, 33)))
    domain = [[h for h in range(1, 16) if 32 + inc - 2*h in allowed]
              for inc in (0, 1, 1, 2)]
    for a, b, c, d in product(*domain):
        left = branches(a, c) & branches(b, d)
        right = branches(a, b) & branches(c, d)
        if left and right:
            yield (min(left), min(right), a, b, c, d)


def adjacent(a, b):
    if a[1] + b[0] > 11:
        return False
    for j in (0, 1):
        if max(a[2+j], a[4+j], a[1]) + max(b[2+2*j], b[3+2*j], b[0]) >= 16+j:
            return False
    return True


def append_edge(choices, state):
    # Integer bit j means total gain j. Coordinates are original edge,
    # odd return and even return. Only two substituted consecutive edges
    # incur a loss at the vertex between them.
    plain, odd, even = choices
    _, _, a, b, c, d = state
    return (plain | odd | even,
            (plain << 15) | ((odd << 15) >> (2*a)) | ((even << 15) >> (2*c)),
            (plain << 16) | ((odd << 16) >> (2*b)) | ((even << 16) >> (2*d)))


def cyclic_part(words):
    # A cyclic solution has a shift by one place in each direction.
    while words:
        prefixes = {w[:-1] for w in words}
        suffixes = {w[1:] for w in words}
        keep = {w: info for w, info in words.items()
                if w[:-1] in suffixes and w[1:] in prefixes}
        if len(keep) == len(words):
            break
        words = keep
    return words


def tests(width):
    # A width-w block spans w+1 consecutive edges. Additional pairwise
    # disjoint substitutions can use the remaining 8-w vertices.
    banned = set()
    for k in range((8-width)//2 + 1):
        for i in range(k + 1):
            for power in (16, 32, 64):
                gain = power - 10 - 15*k - i
                if gain >= 0:
                    banned.add(gain)
    short = {power - 2*(width + 1) for power in (16, 32, 64)}
    return sum(1 << b for b in banned), sum(1 << b for b in short if b >= 0)


def main():
    states = list(local_states())
    require(len(states) == 542, len(states))
    words = {(): ((1, 1 << 15, 1 << 16), (1 << 15, 1 << 16))}
    for width in range(1, 8):
        extensions = defaultdict(list)
        if width == 1:
            extensions[()] = list(range(len(states)))
        else:
            for w in words:
                extensions[w[:-1]].append(w[-1])
        forbidden, direct = tests(width)
        candidates = {}
        for w, (any_edges, all_returns) in words.items():
            for j in extensions[w[1:]]:
                state = states[j]
                if width == 2 and not adjacent(states[w[-1]], state):
                    continue
                any_next = append_edge(any_edges, state)
                if (any_next[0] | any_next[1] | any_next[2]) & forbidden:
                    continue
                all_next = append_edge((0, *all_returns), state)[1:]
                if (all_next[0] | all_next[1]) & direct:
                    continue
                candidates[w + (j,)] = (any_next, all_next)
        words = cyclic_part(candidates)
        print("width", width, "candidates", len(candidates),
              "after shifts", len(words), flush=True)
        if not words:
            return
    raise ValueError("the prefix test has surviving words")


if __name__ == "__main__":
    main()
