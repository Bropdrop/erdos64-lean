"""Finite local lemma for paths with no shortenings by one or two.

The chord test covers the middle 13 vertices of a 31-vertex path.
The outside test starts with a 10-vertex path and one neighbor outside it.
It tries to finish degree three at all the outside vertices, refusing
four consecutive outside vertices on any simple path from the first.
One search forbids savings from one through six, the other forbids a gain of one.
A surviving leaf is an error, never a proof of exclusion.
"""


def verify(mode):
    size = 31 if mode == "chords" else 10
    adj = [{j for j in (i - 1, i + 1) if 0 <= j < size} for i in range(size)]
    counts = dict(nodes=0, depth=0, cycle=0, end_path=0)

    def has_path(start, target, lengths, outside_only=False):
        """target=None asks for a simple path to any vertex."""
        limit = max(lengths)
        seen = {start}

        def dfs(v, length):
            if target is None or v == target:
                if length in lengths:
                    return True
                if target is not None:
                    return False
            if length == limit:
                return False
            for w in adj[v]:
                if w in seen or (outside_only and w < size):
                    continue
                seen.add(w)
                if dfs(w, length + 1):
                    return True
                seen.remove(w)
            return False

        return dfs(start, 0)

    def extend(i, j):
        if has_path(i, j, (3, 7, 15)):
            counts["cycle"] += 1
            return
        adj[i].add(j)
        adj[j].add(i)
        forbidden = range(3, 9) if mode == "shorter" else (7, 8, 10)
        if mode == "chords":
            forbidden = (28, 29)
        if mode != "chords" and has_path(size, None, (3,), outside_only=True):
            counts["depth"] += 1
        elif has_path(0, size - 1, forbidden):
            counts["end_path"] += 1
        else:
            visit()
        adj[i].remove(j)
        adj[j].remove(i)

    def visit():
        counts["nodes"] += 1
        if mode == "chords":
            # Pick a central uncovered vertex in the middle 13.
            for v in sorted(range(9, 22), key=lambda i: abs(i - 15)):
                if len(adj[v]) == 2:
                    for w in range(size):
                        # Spans 2,3 save one,two. Span 7 closes an 8-cycle.
                        if abs(v - w) in (4, 5, 6, 8, 9):
                            extend(v, w)
                    return
            raise RuntimeError(f"surviving chords: {adj}")

        for v in range(size, len(adj)):
            if len(adj[v]) < 3:
                break
        else:
            raise RuntimeError(f"surviving configuration: {adj}")
        for w in range(len(adj)):
            if w != v and w not in adj[v]:
                extend(v, w)
        fresh = len(adj)
        adj.append(set())
        extend(v, fresh)
        adj.pop()

    if mode == "chords":
        visit()
        return counts

    # Reflection of the base preserves root depth and all length tests.
    for i in range(size // 2):
        adj.append({i})
        adj[i].add(size)
        visit()
        adj[i].remove(size)
        adj.pop()
    return counts


if __name__ == "__main__":
    for test in ("chords", "shorter", "longer"):
        print(test, verify(test))
