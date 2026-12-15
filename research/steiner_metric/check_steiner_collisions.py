from itertools import combinations
import json

arms = ((1, 2), (3, 4), (5, 6))
base = [(0, a) for a, b in arms] + [(a, b) for a, b in arms]
slots = tuple(range(1, 7))
arm = {v: i for i, pair in enumerate(arms) for v in pair}
depth = {a: 1 for a, b in arms} | {b: 2 for a, b in arms}

def has_cycle(n, edges, k):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    def dfs(root, path, seen):
        v = path[-1]
        if len(path) == k:
            return path if root in adj[v] else None
        for u in sorted(adj[v]):
            if u > root and u not in seen:
                ans = dfs(root, path + [u], seen | {u})
                if ans:
                    return ans
        return None
    for r in range(n):
        ans = dfs(r, [r], {r})
        if ans:
            return ans
    return None

def groups(remaining):
    if not remaining:
        yield ()
        return
    a, *tail = remaining
    yield from groups(tuple(tail))
    for k in (2, 3):
        for others in combinations(tail, k - 1):
            group = (a,) + others
            if len({arm[v] for v in group}) < k:
                continue
            if sum(depth[v] == 1 for v in group) > 1:
                continue
            left = tuple(v for v in tail if v not in others)
            for rest in groups(left):
                yield (group,) + rest

stats = {}
excess_examples = []
for gs in groups(slots):
    q = sum(len(g) - 1 for g in gs)
    edges = base + [(7 + i, v) for i, g in enumerate(gs) for v in g]
    n = 7 + len(gs)
    bad = next((k for k in (3, 4, 8) if has_cycle(n, edges, k)), None)
    stats[(q, bad)] = stats.get((q, bad), 0) + 1
    if q > 2:
        assert bad == 8, (gs, bad)
        excess_examples.append({'groups': gs, 'C8': has_cycle(n, edges, 8)})
    else:
        assert not has_cycle(n, edges, 3)
        assert not has_cycle(n, edges, 4)
result = {
    'local_assignments': sum(stats.values()),
    'distribution': [
        {'collision_excess': q, 'forbidden_cycle': k, 'count': v}
        for (q, k), v in sorted(stats.items(), key=lambda z: (z[0][0], str(z[0][1])))
    ],
    'all_excess_at_least_three_have_C8': True,
    'excess_cases': excess_examples,
}
print(json.dumps(result, indent=2))
