"""Independent finite falsification checks for STEINER_METRIC.md.

Normalized labelled exhaustive coverage through seven vertices; seeded larger
samples. This checks the inequality, not the entire written proof.
"""
from itertools import combinations
from collections import deque
import json
import random


def has_path(adj, source, target, length):
    def visit(v, used, left):
        if left == 0:
            return v == target
        for w in adj[v]:
            if (used >> w) & 1:
                continue
            if w == target and left != 1:
                continue
            if visit(w, used | (1 << w), left - 1):
                return True
        return False
    return visit(source, 1 << source, length)


def allowed_edge(adj, a, b):
    return all(not has_path(adj, a, b, length) for length in (2, 3, 7))


def check_graph(adj):
    n = len(adj)
    distances = []
    for source in range(n):
        d = [-1] * n
        d[source] = 0
        queue = deque([source])
        while queue:
            v = queue.popleft()
            for w in adj[v]:
                if d[w] < 0:
                    d[w] = d[v] + 1
                    queue.append(w)
        if min(d) < 0:
            return 0, 0
        distances.append(d)
    deficit = sum(3 - len(v) for v in adj)
    triples = 0
    equality = 0
    for a, b, c in combinations([v for v in range(n) if len(adj[v]) <= 2], 3):
        # For three terminals the minimum connected-subgraph edge count is
        # exactly min_v(d(v,a)+d(v,b)+d(v,c)): a minimum tree's center gives
        # one inequality; the union of shortest paths gives the other.
        tau = min(distances[v][a] + distances[v][b] + distances[v][c]
                  for v in range(n))
        triples += 1
        if n + deficit < 2 * tau + 4:
            raise AssertionError({"graph": [sorted(v) for v in adj],
                                  "terminals": [a, b, c], "tau": tau,
                                  "deficit": deficit})
        equality += n + deficit == 2 * tau + 4
    return triples, equality


def exhaustive(n):
    adj = [set() for _ in range(n)]
    checked = triples = equality = 0

    def row(v):
        nonlocal checked, triples, equality
        if v == n:
            got, eq = check_graph(adj)
            if got:
                checked += 1
                triples += got
                equality += eq
            return
        candidates = [w for w in range(v+1, n) if len(adj[w]) < 3]
        for count in range(min(3 - len(adj[v]), len(candidates)) + 1):
            for selected in combinations(candidates, count):
                added = []
                for w in selected:
                    if not allowed_edge(adj, v, w):
                        break
                    adj[v].add(w)
                    adj[w].add(v)
                    added.append(w)
                else:
                    row(v+1)
                for w in added:
                    adj[v].remove(w)
                    adj[w].remove(v)

    # Root-neighbor normalization is isomorphism-surjective: relabel the
    # neighbors of vertex zero to 1,...,degree(0). No other symmetry pruning.
    for degree in range(1, min(3, n-1)+1):
        for w in range(1, degree+1):
            adj[0].add(w)
            adj[w].add(0)
        row(1)
        for w in range(1, degree+1):
            adj[0].remove(w)
            adj[w].remove(0)
    return {"n": n, "connected_normalized_graphs_with_triples": checked,
            "triples": triples, "equality_cases": equality}


def samples(count=2000, seed=9112215):
    rng = random.Random(seed)
    checked = triples = equality = 0
    for _ in range(count):
        n = rng.randrange(8, 41)
        adj = [set() for _ in range(n)]
        # A uniformly selected available parent gives a subcubic tree.
        available = [0]
        for v in range(1, n):
            parent = rng.choice(available)
            adj[v].add(parent)
            adj[parent].add(v)
            if len(adj[parent]) == 3:
                available.remove(parent)
            available.append(v)
        pairs = list(combinations(range(n), 2))
        rng.shuffle(pairs)
        for a, b in pairs:
            if b in adj[a] or len(adj[a]) == 3 or len(adj[b]) == 3:
                continue
            if allowed_edge(adj, a, b):
                adj[a].add(b)
                adj[b].add(a)
        got, eq = check_graph(adj)
        checked += 1
        triples += got
        equality += eq
    return {"seed": seed, "sampled_graphs": checked, "triples": triples,
            "equality_cases": equality}


if __name__ == "__main__":
    for n in range(3, 8):
        print(json.dumps(exhaustive(n)), flush=True)
    print(json.dumps(samples()), flush=True)
