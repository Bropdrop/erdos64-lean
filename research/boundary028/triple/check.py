"""Exhaust the six runs on a switch cycle described in README.md."""
from collections import Counter


def prefixes(n):
    if n <= 0:
        yield ()
    else:
        for start in ((2,), (3, 1)):
            for tail in prefixes(n - len(start)):
                yield (start + tail)[:n]


def check(n, word):
    # The long case uses a path on n=18 vertices, even if the actual
    # component has length exactly 18. Smaller cases use the whole cycle.
    graph = [{} for _ in range(n)]
    for v in range(n if n < 18 else n - 1):
        w = (v + 1) % n
        graph[v][w] = graph[w][v] = 0
    runs = [tuple(j % n for j in range(2*i, 2*i + 2*k + 2))
            for i, k in enumerate(word)]
    ends = {v for run in runs for v in (run[0], run[-1])}
    assert len(ends) == 2 * len(word)
    # A terminal vertex of the path can still have another incident
    # nonprivate edge outside the path. Leave that possibility open.
    reserved = {v for v in ends if len(graph[v]) == 2}
    order = sorted(range(len(runs)), key=lambda i: -word[i])
    counts = Counter()

    def allowed(a, b, owner, closing):
        """Test an added edge before insertion. Positive labels mark
        private edges. Only a closing step can create an owner's face.
        """
        seen = {a}
        found = 0

        def search(v, length, marked):
            nonlocal found
            if v == b:
                if length < 10 or length in (16, 32):
                    return False
                if length == 10 and marked:
                    if not closing or marked != owner or found:
                        return False
                    found += 1
                return True
            if length == 32:
                return True
            for w, tag in graph[v].items():
                if w not in seen:
                    seen.add(w)
                    if not search(w, length + 1, marked | tag):
                        return False
                    seen.remove(w)
            return True

        return search(a, 1, owner)

    def level(depth):
        counts[depth] += 1
        if depth == len(order):
            raise AssertionError((n, word, graph))

        i = order[depth]
        run = runs[i]
        start, end = run[0], run[-1]
        used = set(run)

        def extend(x, length):
            closing = length == 1
            private = x == start or closing
            tag = 1 << i if private else 0
            for y in ([end] if closing else range(len(graph) + 1)):
                if not closing and y in used:
                    continue
                existing = graph[x].get(y)
                if existing is not None:
                    if private or existing:
                        continue
                    used.add(y)
                    extend(y, length - 1)
                    used.remove(y)
                    continue

                if ((x in reserved and x != start) or
                        (y in reserved and not closing)):
                    continue
                fresh = y == len(graph)
                if len(graph[x]) == 3 or (not fresh and len(graph[y]) == 3):
                    continue
                if not fresh and not allowed(x, y, tag, closing):
                    continue
                if fresh:
                    graph.append({})
                graph[x][y] = graph[y][x] = tag
                if closing:
                    level(depth + 1)
                else:
                    used.add(y)
                    extend(y, length - 1)
                    used.remove(y)
                del graph[x][y], graph[y][x]
                if fresh:
                    graph.pop()

        extend(start, 11 - len(run))

    level(0)
    result = [counts[i] for i in range(7)]
    print(n, ''.join(map(str, word)), *result)
    return counts


if __name__ == '__main__':
    total = Counter()
    for n in (12, 14):
        total.update(check(n, (2,) * 6))
    words = sorted(prefixes(6))
    assert len(set(words)) == len(words) == 21
    for word in words:
        total.update(check(18, word))
    print('total', *[total[i] for i in range(7)])
